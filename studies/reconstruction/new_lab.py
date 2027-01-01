"""Test method 2 when the new lab has supplied no comparison readings."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from lwc.combined import SIDES, scale

from .alternatives import Mixture, fit_mixture, normal_values, simulate
from .components import COMPONENTS
from .consistency import inputs
from .unified import AUX, Transfer


def outside(train, people):
    """Exclude entire waves including all sites, and any repeated source identifiers."""
    keep = ~(train.wave.isin(people.wave) | train.source.isin(people.source))
    if not train.partition.eq("development").all() or len(train.index.intersection(people.index)):
        raise ValueError("Training overlap or partition failure")
    return train.loc[keep]


def select_blocks(p):
    """Do not separate related sites or strip all grip data in a single split."""
    return np.select([p.wave.isin(["G", "H"]), p.wave.eq("III")], ["continuous", "third"], "other")


def record_path(private, tag, sex, k):
    if k not in (2, COMPONENTS[sex]):
        raise ValueError("Unexpected component count for this sex")
    prefix = "outside" if k == 2 else f"outside-k{k}"
    return private / f"{prefix}-{tag}-{sex}.npz"


def estimate(database, private, sex, tag, clock, model, train, donors, p, masked, k=2):
    path = record_path(private, tag, sex, k)
    subset = outside(train, p)
    print(tag, sex, "outside target waves", len(subset), "of", len(train), flush=True)
    if tag == "personal":
        if len(subset) != len(train):
            raise ValueError("Later waves in training")
        filename = f"em-{sex}.npz" if k == 2 else f"mixture-k{k}-{sex}.npz"
        with np.load(private / filename) as fit:
            mix = Mixture(fit["probability"], fit["center"], fit["covariance"])
    else:
        train = subset
        donors = donors.loc[train.index]
        reduced = Transfer.fit(train, donors, model.keys)
        print("lost inputs", set(model.columns) - set(reduced.columns), flush=True)
        model = reduced
        mix, _ = fit_mixture(model, train, donors, components=k)
    if len(mix.probability) != k:
        raise ValueError("Mismatched mixture")
    rich = pd.read_parquet(database / f"private-{sex}" / "recorded.parquet").loc[p.index].copy()
    rich.columns = [int(c) if c.isnumeric() else c for c in rich]
    rich[list(AUX)] = np.nan

    def run(raw):
        stats, expected, count, lab = simulate(
            model,
            train,
            donors,
            p,
            masked,
            raw,
            clock,
            scale(clock),
            None,
            None,
            mix,
            None,
            tilt=False,
            use_local=False,
        )
        if len(lab):
            raise ValueError("Local readings used")
        available = np.isfinite(normal_values(model, p, raw)).sum(axis=1)
        return stats[0], expected[0], count, available

    partial, expected, count, known = run(masked)
    restored, _, later, known_later = run(rich)
    np.savez(
        path,
        partial=partial,
        restored=restored,
        expected=expected,
        count=count,
        later=later,
        training=len(train),
        probability=mix.probability,
        known=known,
        known_later=known_later,
    )
    print("finished", tag, sex, len(p), flush=True)


def run_checks(database, private, sex, k=2):
    clock, model, train, donors, p, masked, _, _ = inputs(database, private, sex, "personal")
    estimate(database, private, sex, "personal", clock, model, train, donors, p, masked, k)


def strict(database, private, sex, k=2):
    clock, model, train, donors, p, masked, _, _ = inputs(database, private, sex, "paired")
    blocks = select_blocks(p)
    for name in np.unique(blocks):
        use = blocks == name
        estimate(database, private, sex, name, clock, model, train, donors, p[use], masked[use], k)


def assemble(private, tag, sex, p, model, masked, rich, k=2):
    blocks = select_blocks(p) if tag == "paired" else np.full(len(p), "personal")
    combined = {}
    training = []
    for name in np.unique(blocks):
        use = blocks == name
        with np.load(record_path(private, name, sex, k)) as source:
            if len(source["probability"]) != k:
                raise ValueError("Mismatched saved component count")
            for key in (
                "partial",
                "restored",
                "count",
                "later",
                "expected",
                "known",
                "known_later",
            ):
                if key in source:
                    values = source[key]
                elif tag == "personal" and key in ("known", "known_later"):
                    raw = masked if key == "known" else rich
                    values = np.isfinite(normal_values(model, p, raw)).sum(axis=1)
                else:
                    raise ValueError(key)
                if len(values) != int(use.sum()):
                    raise ValueError("Different test group")
                if key not in combined:
                    combined[key] = np.empty((len(p), *values.shape[1:]), values.dtype)
                combined[key][use] = values
            training.append(
                dict(
                    sample=tag,
                    sex=SIDES[sex - 1],
                    block=name,
                    development=int(source["training"]),
                    participants=use.sum(),
                    unscorable=((source["count"] == 0) | (source["later"] == 0)).sum(),
                    no_partial_predictors=(combined["known"][use] == 0).sum(),
                    no_richer_predictors=(combined["known_later"][use] == 0).sum(),
                )
            )
    return combined, training


def evaluate(database, private, sex, tag, *, compare=False):
    from .four_way import GROUPS, errors, load
    from .gaps import contributions, observations, products
    from .reveal import bands

    clock, model, _, _, p, masked, restore, _ = inputs(database, private, sex, tag)
    rich = pd.read_parquet(database / f"private-{sex}" / "recorded.parquet").loc[p.index].copy()
    rich.columns = [int(k) if k.isnumeric() else k for k in rich]
    rich[list(AUX)] = np.nan
    old, valid = load(private, tag, sex, [1, 2])
    current, training = assemble(private, tag, sex, p, model, masked, rich)
    methods = {"original": old[1], "local": old[2], "outside": current}
    if compare:
        challenger, splits = assemble(private, tag, sex, p, model, masked, rich, COMPONENTS[sex])
        for key in ("known", "known_later"):
            np.testing.assert_array_equal(challenger[key], current[key])
        for base, alternative in zip(training, splits, strict=True):
            for key in ("block", "development", "participants"):
                if base[key] != alternative[key]:
                    raise ValueError("Different training or evaluation block")
            base["cv_unscorable"] = alternative["unscorable"]
        methods["outside_cv"] = challenger
        if tag == "paired":
            with np.load(private / f"components-paired-{sex}.npz") as result:
                if int(result["components"]) != COMPONENTS[sex]:
                    raise ValueError("Unexpected local comparison")
                methods["local_cv"] = dict(result)
    if not p.index.is_unique or len(p) != len(valid):
        raise ValueError("Participant mismatch")
    partial_valid = np.isfinite(old[1]["restored"][:, 0])
    for v in methods.values():
        for state, count in (("partial", "count"), ("restored", "later")):
            ok = np.isfinite(v[state][:, 0])
            np.testing.assert_array_equal(ok, v[count] > 0)
            valid &= ok
            if state == "partial":
                partial_valid &= ok
    original = old[1]["partial"][valid, 0]
    common = old[1]["restored"][valid, 0]
    local = old[2]["partial"][valid, 0]
    two = current["partial"][valid, 0]
    design = (
        p.loc[valid, ["wave", "stratum", "psu"]].reset_index(drop=True)
        if compare and tag == "personal"
        else None
    )
    fixed_groups = {"original": bands(original), "local": bands(local)}
    if compare:
        # Freeze original membership even when a version loses a richer estimate.
        fixed_groups["original_all"] = {
            name: take[valid] for name, take in bands(old[1]["partial"][:, 0]).items()
        }
        fixed_groups["two"] = bands(two)
    baseline = two if compare else local
    actual = contributions(clock, observations(database / f"private-{sex}", p, model.keys))[valid]
    hidden = restore[model.keys].to_numpy()[valid]
    visible = np.isfinite(actual) & ~hidden
    wave = p.wave.to_numpy()[valid]
    rows, checks, support = [], [], []
    for method, v in methods.items():
        x, lo, hi, _ = v["partial"][valid].T
        y = v["restored"][valid, 0]
        prediction = v["expected"][valid]
        measured, predicted = products(visible, hidden, actual, prediction, wave)[:, 0]
        gap = np.where(hidden, prediction - actual, 0.0).sum(axis=1)
        lost = (v["count"] == 0) | (v["later"] == 0)
        lab = dict(sample=tag, sex=SIDES[sex - 1], method=method)
        if compare:
            lab["components"] = COMPONENTS[sex] if method.endswith("_cv") else 2
            if method == "original":
                lab["components"] = 0
        # Define both groups once using the outside model. The main sample has
        # only two such records, so restrict the breakdown to the pooled audit.
        if tag == "paired":
            known = current["known"][valid] > 0
            for supported in (False, True):
                take = known == supported
                groups = {"all": take}
                if compare:
                    groups["highest tenth"] = take & fixed_groups["original_all"]["highest tenth"]
                for name, subset in groups.items():
                    details = {}
                    if compare:
                        details = dict(group=name, shift=(y - x)[subset].mean())
                    support.append(
                        dict(
                            **lab,
                            outside_predictors=supported,
                            people=subset.sum(),
                            fixed_mae=np.abs(x - common)[subset].mean(),
                            absolute_change=np.abs(y - x)[subset].mean(),
                            hidden_score_mae=np.abs(gap)[subset].mean(),
                            width=(hi - lo)[subset].mean(),
                            **details,
                        )
                    )
        checks.append(
            dict(
                **lab,
                eligible=len(p),
                partial_lost=(v["count"] == 0).sum(),
                richer_lost=(v["later"] == 0).sum(),
                unscorable=lost.sum(),
                common=valid.sum(),
                measured=measured,
                predicted=predicted,
                recovery=predicted / measured,
                hidden_score_mae=np.abs(gap).mean(),
                hidden_score_rmse=np.sqrt(np.mean(gap**2)),
            )
        )
        memberships = {**fixed_groups, "regrouped": bands(x)}
        if compare:
            # A failed reveal need not discard a valid prediction against the fixed target.
            partial_error = v["partial"][partial_valid, 0] - old[1]["restored"][partial_valid, 0]
            checks[-1].update(
                no_predictors=(current["known"] == 0).sum(),
                common_no_predictors=(current["known"][valid] == 0).sum(),
                common_partial=partial_valid.sum(),
                partial_fixed_mae=np.abs(partial_error).mean(),
            )
        for rule, subsets in memberships.items():
            for name in GROUPS:
                use = subsets[name]
                for target, ref in [("fixed", common), ("own", y)]:
                    stats = errors(
                        x[use],
                        ref[use],
                        baseline[use] if target == "fixed" else None,
                        lo[use],
                        hi[use],
                        design if name == "all" and target == "fixed" else None,
                    )
                    if compare:
                        stats["shared_two"] = (use & memberships["two"][name]).sum()
                        stats["no_predictors"] = (use & (current["known"][valid] == 0)).sum()
                    rows.append(
                        dict(
                            **lab,
                            groups=rule,
                            target=target,
                            group=name,
                            people=use.sum(),
                            shared_original=(use & memberships["original"][name]).sum(),
                            shared_local=(use & memberships["local"][name]).sum(),
                            **stats,
                        )
                    )
    return rows, checks, training, support


def report(database, private, output, *, compare=False):
    output.mkdir(parents=True, exist_ok=True)
    prefix = "new-lab-cv" if compare else "new-lab"
    tables = {prefix + suffix: [] for suffix in ("", "-coverage", "-splits", "-support")}
    for tag in ["personal", "paired"]:
        for sex in [1, 2]:
            for table, rows in zip(
                tables.values(), evaluate(database, private, sex, tag, compare=compare), strict=True
            ):
                table.extend(rows)
    for name, table in tables.items():
        pd.DataFrame(table).to_csv(output / f"{name}.csv", index=False, float_format="%.10g")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("private", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument(
        "--compare", action="store_true", help="Use frozen CV counts and saved two-component runs"
    )
    args = parser.parse_args()
    for sex in [1, 2]:
        k = COMPONENTS[sex] if args.compare else 2
        run_checks(args.database, args.private, sex, k)
        strict(args.database, args.private, sex, k)
    report(args.database, args.private, args.output, compare=args.compare)


if __name__ == "__main__":
    main()
