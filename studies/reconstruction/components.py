"""Paired audit of fixed development-selected component counts within method 2."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from lwc.combined import SIDES, scale

from .alternatives import em, simulate
from .consistency import inputs
from .unified import AUX, _ranks

# Selected by grouped cross-validation in development before this audit.
COMPONENTS = {1: 3, 2: 5}


def challenge(database, private, sex):
    k = COMPONENTS[sex]
    with np.load(private / f"four-paired-{sex}-2.npz") as data:
        local = data["lab"]
    clock, model, train, donors, people, masked, _, _ = inputs(database, private, sex, "paired")
    z, _, sizes = _ranks(train, donors, model.columns)
    means, _ = model.latent([], model.columns, None, train.exam_age.to_numpy())
    fit, history = em(z.to_numpy() - means, model.covariance, components=k)
    np.savez(
        private / f"mixture-k{k}-{sex}.npz",
        probability=fit.probability,
        center=fit.center,
        covariance=fit.covariance,
        loglik=history,
    )
    rich = (
        pd.read_parquet(database / f"private-{sex}" / "recorded.parquet").loc[people.index].copy()
    )
    rich.columns = [int(c) if c.isnumeric() else c for c in rich]
    rich[list(AUX)] = np.nan

    def run(values):
        stats, expected, counts, lab = simulate(
            model,
            train,
            donors,
            people,
            masked,
            values,
            clock,
            scale(clock),
            None,
            sizes,
            fit,
            None,
            tilt=False,
        )
        np.testing.assert_allclose(lab, local, atol=1e-12, rtol=1e-12)
        return stats[0], expected[0], counts

    partial, expected, count = run(masked)
    restored, _, later = run(rich)
    np.savez(
        private / f"components-paired-{sex}.npz",
        partial=partial,
        restored=restored,
        expected=expected,
        count=count,
        later=later,
        components=k,
        probability=fit.probability,
    )
    print("finished", sex, k, len(people), flush=True)


def paired_groups(original, two, candidate):
    """Define membership before revealing any outcomes or additional measurements."""
    from .reveal import bands

    return {"original": bands(original), "two": bands(two), "regrouped": bands(candidate)}


def audit(database, private, sex):
    from .four_way import GROUPS, errors, load
    from .gaps import contributions, observations, products

    k = COMPONENTS[sex]
    old, valid = load(private, "paired", sex, [1, 2])
    with np.load(private / f"components-paired-{sex}.npz") as result:
        new = dict(result)
    if int(new["components"]) != k:
        raise ValueError("Unexpected development choice")
    clock, model, _, _, p, _, restore, _ = inputs(database, private, sex, "paired")
    if not p.index.is_unique or len(p) != len(valid):
        raise ValueError("Participant mismatch")
    records = {2: old[2], k: new}
    for record in records.values():
        for stage, counts in (("partial", "count"), ("restored", "later")):
            ok = np.isfinite(record[stage][:, 0])
            np.testing.assert_array_equal(ok, record[counts] > 0)
            valid &= ok
    original = old[1]["partial"][valid, 0]
    fixed = old[1]["restored"][valid, 0]
    two = old[2]["partial"][valid, 0]
    actual = contributions(clock, observations(database / f"private-{sex}", p, model.keys))[valid]
    hidden = restore[model.keys].to_numpy()[valid]
    visible = np.isfinite(actual) & ~hidden
    wave = p.wave.to_numpy()[valid]
    groups, counts = [], []
    for number, record in records.items():
        x, lo, hi, _ = record["partial"][valid].T
        restored = record["restored"][valid, 0]
        y = record["expected"][valid]
        measured, estimated = products(visible, hidden, actual, y, wave)[:, 0]
        gap = np.where(hidden, y - actual, 0.0).sum(axis=1)
        lost = (record["count"] == 0) | (record["later"] == 0)
        label = dict(sex=SIDES[sex - 1], components=number)
        counts.append(
            dict(
                **label,
                eligible=len(valid),
                unscorable=lost.sum(),
                common=valid.sum(),
                partial_lost=(record["count"] == 0).sum(),
                richer_lost=(record["later"] == 0).sum(),
                actual=measured,
                estimated=estimated,
                recovery=estimated / measured,
                hidden_score_mae=np.abs(gap).mean(),
                hidden_score_rmse=np.sqrt(np.mean(gap**2)),
            )
        )
        memberships = paired_groups(original, two, x)
        for rule, subset in memberships.items():
            for name in GROUPS:
                use = subset[name]
                for target, ref in [("fixed", fixed), ("own", restored)]:
                    base = two[use] if target == "fixed" else None
                    metrics = errors(x[use], ref[use], base, lo[use], hi[use])
                    groups.append(
                        dict(
                            **label,
                            groups=rule,
                            target=target,
                            group=name,
                            people=use.sum(),
                            shared_original=(use & memberships["original"][name]).sum(),
                            shared_two=(use & memberships["two"][name]).sum(),
                            **metrics,
                        )
                    )
    return groups, counts


def report(database, private, output):
    rows, coverage = [], []
    for sex in COMPONENTS:
        values, summary = audit(database, private, sex)
        rows.extend(values)
        coverage.extend(summary)
    output.mkdir(exist_ok=True, parents=True)
    for name, data in (("components", rows), ("component-coverage", coverage)):
        pd.DataFrame(data).to_csv(output / f"{name}.csv", index=False, float_format="%.10g")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("private", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    for sex in COMPONENTS:
        challenge(args.database, args.private, sex)
    report(args.database, args.private, args.output)


if __name__ == "__main__":
    main()
