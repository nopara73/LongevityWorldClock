"""Test method 2 when the new lab has supplied no comparison readings."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from lwc.combined import SIDES, scale

from .alternatives import Mixture, fit_mixture, normal_values, simulate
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


def estimate(database, private, sex, tag, clock, model, train, donors, p, masked):
    subset = outside(train, p)
    print(tag, sex, "outside target waves", len(subset), "of", len(train), flush=True)
    if tag == "personal":
        if len(subset) != len(train):
            raise ValueError("Later waves in training")
        with np.load(private / f"em-{sex}.npz") as fit:
            mix = Mixture(fit["probability"], fit["center"], fit["covariance"])
    else:
        train = subset
        donors = donors.loc[train.index]
        reduced = Transfer.fit(train, donors, model.keys)
        print("lost inputs", set(model.columns) - set(reduced.columns), flush=True)
        model = reduced
        mix, _ = fit_mixture(model, train, donors)
    assert len(mix.probability) == 2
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
        private / f"outside-{tag}-{sex}.npz",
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


def run_checks(database, private, sex):
    clock, model, train, donors, p, masked, _, _ = inputs(database, private, sex, "personal")
    estimate(database, private, sex, "personal", clock, model, train, donors, p, masked)


def strict(database, private, sex):
    clock, model, train, donors, p, masked, _, _ = inputs(database, private, sex, "paired")
    blocks = select_blocks(p)
    for name in np.unique(blocks):
        use = blocks == name
        estimate(database, private, sex, name, clock, model, train, donors, p[use], masked[use])


def assemble(private, tag, sex, p, model, masked, rich):
    blocks = select_blocks(p) if tag == "paired" else np.full(len(p), "personal")
    combined = {}
    training = []
    for name in np.unique(blocks):
        use = blocks == name
        with np.load(private / f"outside-{name}-{sex}.npz") as source:
            assert len(source["probability"]) == 2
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


def evaluate(database, private, sex, tag):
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
    for v in methods.values():
        for state, count in (("partial", "count"), ("restored", "later")):
            ok = np.isfinite(v[state][:, 0])
            np.testing.assert_array_equal(ok, v[count] > 0)
            valid &= ok
    original = old[1]["partial"][valid, 0]
    common = old[1]["restored"][valid, 0]
    local = old[2]["partial"][valid, 0]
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
        # Define both groups once using the outside model. The main sample has
        # only two such records, so restrict the breakdown to the pooled audit.
        if tag == "paired":
            known = current["known"][valid] > 0
            for supported in (False, True):
                take = known == supported
                support.append(
                    dict(
                        **lab,
                        outside_predictors=supported,
                        people=take.sum(),
                        fixed_mae=np.abs(x - common)[take].mean(),
                        absolute_change=np.abs(y - x)[take].mean(),
                        hidden_score_mae=np.abs(gap)[take].mean(),
                        width=(hi - lo)[take].mean(),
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
        memberships = {"original": bands(original), "local": bands(local), "regrouped": bands(x)}
        for rule, subsets in memberships.items():
            for name in GROUPS:
                use = subsets[name]
                for target, ref in [("fixed", common), ("own", y)]:
                    stats = errors(
                        x[use],
                        ref[use],
                        local[use] if target == "fixed" else None,
                        lo[use],
                        hi[use],
                    )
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


def report(database, private, output):
    output.mkdir(parents=True, exist_ok=True)
    tables = {"new-lab": [], "new-lab-coverage": [], "new-lab-splits": [], "new-lab-support": []}
    for tag in ["personal", "paired"]:
        for sex in [1, 2]:
            for table, rows in zip(
                tables.values(), evaluate(database, private, sex, tag), strict=True
            ):
                table.extend(rows)
    for name, table in tables.items():
        pd.DataFrame(table).to_csv(output / f"{name}.csv", index=False, float_format="%.10g")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("private", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    for sex in [1, 2]:
        run_checks(args.database, args.private, sex)
        strict(args.database, args.private, sex)
    report(args.database, args.private, args.output)


if __name__ == "__main__":
    main()
