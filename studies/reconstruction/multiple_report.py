"""Publish only grouped measurements and diagnostics from simultaneous hiding."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from lwc.combined import SIDES

from .multiple import METHODS
from .paired_report import REFERENCE
from .transfer_report import weighted


def read(folder, stem):
    t = pd.concat([pd.read_csv(folder / f"{stem}-{sex}.csv") for sex in (1, 2)], ignore_index=True)
    t["sex"] = t.sex.map(dict(enumerate(SIDES, 1)))
    if t.sex.isna().any():
        raise ValueError("Unknown sex")
    return t


def check(pairs, masks):
    group = ["sex", "study", "mask"]
    if masks.duplicated(group).any() or pairs.duplicated([*group, "a", "b"]).any():
        raise ValueError("Repeated test")
    checked = (
        pairs[group + ["donors"]]
        .drop_duplicates()
        .merge(masks, on=group + ["donors"], how="outer", indicator=True)
    )
    if (
        not checked._merge.eq("both").all()
        or not (checked.with_predictor <= checked.participants).all()
    ):
        raise ValueError("Inconsistent panel masks")
    cross = pairs[pairs.kind.eq("across")].copy()
    cross[["a", "b"]] = np.sort(cross[["a", "b"]].to_numpy(), axis=1)
    if cross.duplicated(["sex", "study", "a", "b"]).any():
        raise ValueError("Repeated across-panel test")
    if (pairs.individual + pairs.unsupported > pairs.observed).any():
        raise ValueError("Incorrect matched counts")
    no = pairs.donors.eq(0)
    for method in METHODS[1:]:
        np.testing.assert_allclose(
            pairs.loc[no, "original"], pairs.loc[no, method], rtol=0, atol=0, equal_nan=True
        )
        if not pairs.original.isna().equals(pairs[method].isna()):
            raise ValueError("Unmatched predicted pairs")
    if (pairs[["actual", *METHODS]].abs() > 1 + 1e-8).any().any():
        raise ValueError("Invalid correlation")


def summarize(data):
    f = data.dropna(subset=["actual", *METHODS]).copy()
    stats = dict(
        comparisons=len(f),
        unestimable=len(data) - len(f),
        matched=f.individual.sum(),
        fallback=f.donors.eq(0).sum(),
        fallback_matched=f.loc[f.donors.eq(0), "individual"].sum(),
    )
    for method in METHODS:
        f[method] = (f[method] - f.actual).abs()
        stats[method] = weighted(f, method, "individual")
        if method != "original":
            stats[method + "_better"] = int((f[method] < f.original).sum())
            stats[method + "_worse"] = int((f[method] > f.original).sum())
    return stats


def summaries(pairs):
    main = []
    detail = []
    for (sex, kind), part in pairs.groupby(["sex", "kind"]):
        for scope in ["both_terms", "underlying"]:
            group = part[part[scope]]
            for subset, rows in [
                ("all", group),
                ("paired only", group[group.donors > 0]),
                ("fallback", group[group.donors == 0]),
            ]:
                main.append(dict(sex=sex, kind=kind, scope=scope, subset=subset, **summarize(rows)))
        terms = part[part.both_terms].copy()
        terms[["left", "right"]] = np.sort(terms[["panel_a", "panel_b"]].to_numpy(), axis=1)
        for (a, b), g in terms.groupby(["left", "right"]):
            detail.append(dict(sex=sex, kind=kind, panel_a=a, panel_b=b, **summarize(g)))
    return pd.DataFrame(main), pd.DataFrame(detail)


def by_study(pairs):
    main = pairs[pairs.both_terms]
    return pd.DataFrame(
        [
            dict(sex=sex, study=study, kind=kind, **summarize(block))
            for (sex, study, kind), block in main.groupby(["sex", "study", "kind"])
        ]
    )


def report(folder, out):
    out.mkdir(parents=True, exist_ok=True)
    comparisons = read(folder, "pairs")
    tests = read(folder, "masks")
    check(comparisons, tests)
    names = pd.read_csv(REFERENCE / "measurements.csv")[
        ["sex", "metric", "name", "unit"]
    ].drop_duplicates()
    summary, groups = summaries(comparisons)
    studies = by_study(comparisons)
    calculated = read(folder, "derived")
    totals = (
        calculated.groupby(["sex", "metric", "method"])[["individual", "errors", "covered"]]
        .sum()
        .reset_index()
    )
    if not totals.groupby(["sex", "metric"]).individual.nunique().eq(1).all():
        raise ValueError("Different people for a formula")
    totals["mae"] = totals.pop("errors") / totals.individual
    totals["coverage_pct"] = 100 * totals.pop("covered") / totals.individual
    derived = totals.merge(names, on=["sex", "metric"], validate="many_to_one")
    comparisons["age_only"] = (
        comparisons.observed - comparisons.individual - comparisons.unsupported
    )
    comparisons.loc[comparisons.individual < 10, ["actual", *METHODS]] = np.nan
    for key in ["a", "b"]:
        comparisons = comparisons.merge(
            names[["sex", "metric", "name"]].rename(columns={"metric": key, "name": "name_" + key}),
            on=["sex", key],
            how="left",
            validate="many_to_one",
        )
        if comparisons["name_" + key].isna().any():
            raise ValueError("Unmapped quantity")
    for table in (groups, studies):
        table.loc[table.matched < 10, list(METHODS)] = np.nan
    for file, frame in [
        ("summary", summary),
        ("panels", groups),
        ("studies", studies),
        ("pairs", comparisons),
        ("derived", derived),
        ("tests", tests),
    ]:
        frame.to_csv(out / f"{file}.csv", index=False, lineterminator="\n", float_format="%.8g")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    report(args.folder, args.out)
