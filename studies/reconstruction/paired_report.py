"""Summarize matched pairs and derived outputs. Keep participant data private."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from lwc.combined import SIDES

from .transfer_report import weighted

METHODS = ("original", "paired", "residual")
REFERENCE = Path(__file__).parent / "transfer"


def read(folder, name):
    data = pd.concat(pd.read_csv(folder / f"{name}-{i}.csv") for i in (1, 2))
    data["sex"] = data.sex.map(dict(enumerate(SIDES, 1)))
    data["method"] = data["method"].replace("observed", "paired")
    return data


def paired(frame):
    old = pd.read_csv(REFERENCE / "correlations.csv")
    keys = ["sex", "study", "panel", "a", "b"]
    grouped = {}
    for method in METHODS:
        data = frame[frame.method == method].set_index(keys).sort_index()
        if method == "original":
            first = data
        else:
            pd.testing.assert_frame_equal(
                first[["individual", "observed", "actual_r"]],
                data[["individual", "observed", "actual_r"]],
            )
        grouped[method] = data.profile_r
    r = (
        first.drop(
            columns=[
                "method",
                "profile_r",
                "profile_upper",
                "profile_lower",
                "actual_upper",
                "actual_lower",
            ]
        )
        .assign(**grouped)
        .reset_index()
    )
    merged = r.merge(
        old, on=keys, suffixes=("", "_old"), how="outer", validate="one_to_one", indicator=True
    )
    if not merged._merge.eq("both").all():
        raise ValueError("Unexpected pair inventory")
    for key in ["observed", "individual", "both_terms"]:
        if not merged[key].equals(merged[key + "_old"]):
            raise ValueError("Different population")
    visible = merged.individual >= 10
    for x, y in [("original", "profile_r"), ("actual_r", "actual_r_old")]:
        np.testing.assert_allclose(merged.loc[visible, x], merged.loc[visible, y], atol=1e-7)
    for m in METHODS[1:]:
        if not r[m].isna().equals(r.original.isna()):
            raise ValueError("Changed correlation support")
    names = old[keys + ["name_a", "name_b"]]
    return names.merge(r, on=keys, validate="one_to_one")


def summary(result):
    rows = []
    f = result.dropna(subset=["actual_r", *METHODS]).copy()
    for m in METHODS:
        f[m] = (f[m] - f.actual_r).abs()
    for side, sex in f.groupby("sex"):
        for kind in ("both_terms", "underlying"):
            eligible = sex[sex[kind]]
            for panel, group in [
                ("All", eligible),
                ("Outside glucose", eligible[eligible.panel.ne("glucose")]),
                *eligible.groupby("panel"),
            ]:
                stats = dict(
                    sex=side,
                    scope=kind,
                    panel=panel,
                    pairs=len(group),
                    individual=group.individual.sum(),
                    without_template=group.donors.eq(0).sum(),
                )
                for m in METHODS:
                    stats[m] = weighted(group, m, "individual")
                    if m != "original":
                        stats[m + "_better"] = (group[m] < group.original).sum()
                        stats[m + "_worse"] = (group[m] > group.original).sum()
                rows.append(stats)
    return pd.DataFrame(rows)


def derived(rows):
    ref = pd.read_csv(REFERENCE / "measurements.csv")
    labels = ref[["sex", "metric", "name", "unit"]].drop_duplicates()
    totals = []
    for (sex, metric, method), g in rows.groupby(["sex", "metric", "method"]):
        expect = ref[(ref.metric == metric) & (ref.sex == sex)]
        n = g.individual.sum()
        if n != expect.individual.sum():
            raise ValueError("Changed derived population")
        totals.append(
            dict(
                sex=sex,
                metric=metric,
                method=method,
                individual=n,
                mae=weighted(g, "mae", "individual"),
                coverage_pct=100 * g.covered.sum() / n,
                width=weighted(g, "width", "individual"),
                ks_points=weighted(g, "ks_points", "individual"),
            )
        )
    return pd.DataFrame(totals).merge(labels, on=["sex", "metric"], validate="many_to_one")


def report(folder, out):
    out.mkdir(parents=True, exist_ok=True)
    raw = read(folder, "pairs")
    results = paired(raw)
    tables = {"summary": summary(results), "derived": derived(read(folder, "derived"))}
    results.loc[results.individual < 10, ["actual_r", *METHODS]] = np.nan
    tables["pairs"] = results
    tables["glucose"] = raw.loc[
        raw.actual_upper.notna() & (raw.individual >= 10),
        [
            "sex",
            "study",
            "method",
            "donors",
            "individual",
            "actual_r",
            "profile_r",
            "actual_upper",
            "profile_upper",
            "actual_lower",
            "profile_lower",
        ],
    ]
    for name, table in tables.items():
        table.to_csv(out / f"{name}.csv", index=False, float_format="%.8g", lineterminator="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    report(args.folder, args.out)
