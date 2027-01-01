"""Group the personal masking experiment by the estimate available before disclosure."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t

from lwc.combined import SIDES, scale
from studies.reconstruction.frozen import instrument

from .age_bias import conceal, load_comparison, years


def sampling_units(folder, sex, keys, first, usable):
    """Recover the survey design in the same row order as personal_check."""
    p = pd.read_parquet(folder / "people.parquet")
    v = pd.read_parquet(folder / "recorded.parquet")
    if not p.index.equals(v.index) or not p.sex.eq(sex).all():
        raise ValueError("Misaligned participant records")
    v.columns = [int(k) if k.isnumeric() else k for k in v]
    later = p.partition.eq("later")
    _, count = conceal(v[later], keys, 38580 + sex)
    people = p[later].loc[count >= 2]
    np.testing.assert_array_equal(count[count >= 2], first["panels"])
    np.testing.assert_array_equal(people.age, first["age"])
    return people.loc[usable, ["wave", "stratum", "psu"]].reset_index(drop=True)


def margin(design, influence):
    """Taylor 95% half-width for equal participant weights and two PSUs per stratum."""
    if design.isna().any().any():
        raise ValueError("Missing survey identifiers")
    units = design.assign(z=influence).groupby(["wave", "stratum", "psu"]).z.sum()
    strata = units.groupby(level=[0, 1])
    if not strata.size().eq(2).all():
        raise ValueError("Expected paired sampling units")
    differences = strata.max() - strata.min()
    return t.ppf(0.975, len(differences)) * np.linalg.norm(differences)


def bands(partial):
    """The grouping variable must never depend on the revealed measurements."""
    low, high = np.quantile(partial, [0.1, 0.9])
    return {
        "all": np.ones(len(partial), bool),
        "rounds to 40": (partial >= 39.5) & (partial < 40.5),
        "lowest tenth": partial <= low,
        "highest tenth": partial >= high,
        "below 80": partial < 80,
        "below 35": partial < 35,
        **{
            f"{n} to under {n + 10}": (partial >= n) & (partial < n + 10) for n in range(35, 85, 10)
        },
        "85 or more": partial >= 85,
    }


def summaries(partial, restored, design=None):
    for name, take in bands(partial).items():
        x, y = partial[take], restored[take]
        if not len(x):
            continue
        diff = y - x
        row = dict(
            group=name,
            people=len(x),
            partial=x.mean(),
            restored=y.mean(),
            change=diff.mean(),
            median_change=np.median(diff),
            mean_absolute=np.abs(diff).mean(),
        )
        # Include sampling units with no people in the band. Sample quantiles
        # move with the data, so leave the two tail summaries descriptive.
        z = np.zeros(len(take))
        if design is not None and not name.endswith("tenth"):
            z[take] = (diff - diff.mean()) / len(x)
            d = margin(design, z)
            row.update(change_low=diff.mean() - d, change_high=diff.mean() + d)
        if name in ("all", "below 80") and np.ptp(x) > 0:
            dx = x - x.mean()
            residual = diff - diff.mean()
            extra = (dx @ residual) / (dx @ dx)
            row["slope"] = 1 + extra
            if design is not None:
                z[take] = dx * (residual - extra * dx) / (dx @ dx)
                d = margin(design, z)
                row.update(slope_low=1 + extra - d, slope_high=1 + extra + d)
        yield row


def report(database, private, out):
    rows = []
    for sex, side in enumerate(SIDES, 1):
        clock = instrument(side)
        keys = [term["metric"] for term in clock["terms"]]
        for tag in ("personal", "paired"):
            first, last, usable = load_comparison(private, side, tag)
            # 'after' in the saved experiment means after hiding the panels.
            partial, restored = [
                np.nanmean(years(scale(clock), a["scores"][usable]), axis=1) for a in (last, first)
            ]
            design = None
            if tag == "personal":
                design = sampling_units(database / f"private-{sex}", sex, keys, first, usable)
            rows.extend(
                dict(sex=side, sample=tag, **r) for r in summaries(partial, restored, design)
            )
    pd.DataFrame(rows).to_csv(
        out / "reveal.csv", index=False, float_format="%.8g", lineterminator="\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("database", "private", "report"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    report(args.database, args.private, args.report)
