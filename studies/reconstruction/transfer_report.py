"""Publish aggregate coverage and whole-study panel tests. No participant rows."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from lwc.combined import SIDES, eligible
from lwc.profiles.register import labels

from .domains import panel_ids
from .unified import scope


def weighted(f, key, weight):
    keep = f[key].notna() & f[weight].gt(0)
    if not keep.any():
        return np.nan
    return np.average(f.loc[keep, key], weights=f.loc[keep, weight])


def summarize(f, r):
    """Average percentage improvements by numbers of actual comparable readings."""
    f = f.copy()
    f["gain"] = 100 * (1 - f.mae / f.baseline_mae.where(f.baseline_mae > 0))
    use = f.gain.notna()
    n = f.individual.sum()
    return dict(
        actual=f.actual.sum(),
        individual=n,
        age_only=f.age_only.sum(),
        unsupported=f.unsupported.sum(),
        gain_pct=weighted(f, "gain", "individual"),
        covered_pct=100 * f.covered.sum() / n if n else np.nan,
        ks_points=weighted(f, "ks_points", "individual"),
        pairs=r.absolute_error.count(),
        correlation_error=weighted(r, "absolute_error", "individual"),
        tests=int(use.sum()),
        better=int((f.gain > 0).sum()),
        worse=int((f.gain < 0).sum()),
        tied=int((f.gain == 0).sum()),
    )


def results(out, report, *, released=False):
    report.mkdir(exist_ok=True, parents=True)
    overall = []
    panels = []
    items = []
    pairs = []
    coverage = []
    people = []
    routes = []
    panels_by_sex = panel_ids(released=released)
    for sex, side in enumerate(SIDES, 1):
        keys = panels_by_sex[sex - 1]
        terms = {term["metric"]: term["name"] for term in eligible(side)}
        names = {k: terms.get(k, labels()[k][0]) for k in scope(keys)}
        c = pd.read_csv(out / f"coverage-{sex}.csv")
        b = pd.read_csv(out / f"people-{sex}.csv")
        f = pd.read_csv(out / f"held-{sex}.csv")
        r = pd.read_csv(out / f"links-{sex}.csv")
        if not f.actual.eq(f.individual + f.age_only + f.unsupported).all():
            raise ValueError("Missing test outcomes")
        if (f.individual.gt(0) & f.mae.isna()).any():
            raise ValueError("Missing test evaluation")
        group = ["study", "metric"]
        actual = c.groupby(group)["observed"].sum()
        tested = f.groupby(group).actual.sum().reindex(actual.index, fill_value=0)
        if not tested.equals(actual):
            raise ValueError("Unaccounted observed result")
        base = c[["observed", "individual", "calculated", "age_only", "missing"]].sum(axis=1)
        if not base.groupby(c.metric).sum().eq(b.people.sum()).all() or set(c.metric) != set(names):
            raise ValueError("Incomplete grid")
        seen = f[f.role.eq("marker")]
        links = r[r.both_terms]
        if "adjusted" in b:
            if not b[["adjusted", "unnecessary", "fallback"]].sum(axis=1).eq(b.people).all():
                raise ValueError("Pairing did not account for everyone")
            log = pd.read_csv(out / f"routes-{sex}.csv")
            for col in ("people", "fields", "markers"):
                if not log[col].eq(log[col].astype(int)).all():
                    raise ValueError("Fractional panel test count")
                log[col] = log[col].astype(int)
            by = ["study", "panel"]
            for sample, count in ((f, "fields"), (seen, "markers")):
                expected = sample.groupby(by).actual.sum()
                actual = log.groupby(by)[count].sum()
                if not expected.equals(actual[actual > 0]):
                    raise ValueError("Missing held-out pairing counts")
            log["sex"] = side
            routes.append(log)
        for grouping in ([], ["panel"], ["study"], ["study", "panel"]):
            blocks = seen.groupby(grouping) if grouping else [((), seen)]
            for fields, g in blocks:
                tag = dict(
                    zip(grouping, fields if isinstance(fields, tuple) else (fields,), strict=True)
                )
                q = links
                for key, val in tag.items():
                    q = q[q[key].eq(val)]
                row = dict(sex=side, study="All", panel="All")
                row.update(tag)
                row.update(summarize(g, q))
                if len(grouping) > 1:
                    panels.append(row)
                else:
                    overall.append(row)
        f["sex"] = r["sex"] = side
        f.insert(4, "name", f.metric.map(names))
        f.insert(5, "unit", f.metric.map(lambda k: labels()[k][1]))
        r.insert(5, "name_a", r.a.map(names))
        r.insert(6, "name_b", r.b.map(names))
        # Keep singleton and very small group estimates in the private audit only.
        # They still contribute to all totals and are never screened out of testing.
        detail = [
            "mae",
            "baseline_mae",
            "bias",
            "baseline",
            "ks_points",
            "covered",
            "width",
            "median_r",
        ]
        for prefix, count in [("", "individual"), ("age_", "age_only")]:
            f.loc[f[count] < 10, [prefix + k for k in detail]] = np.nan
        r.loc[r.individual < 10, ["actual_r", "profile_r", "absolute_error"]] = np.nan
        items.append(f)
        pairs.append(r)
        c.insert(0, "sex", side)
        b.insert(0, "sex", side)
        c.insert(5, "name", c.metric.map(names))
        coverage.append(c)
        people.append(b)
    if routes:
        if len(routes) != len(SIDES):
            raise ValueError("Different panel test methods by sex")
        pd.concat(routes, ignore_index=True).to_csv(
            report / "routes.csv", index=False, lineterminator="\n"
        )
    for name, frames in [
        ("measurements", items),
        ("correlations", pairs),
        ("grid", coverage),
        ("people", people),
    ]:
        pd.concat(frames, ignore_index=True).to_csv(
            report / f"{name}.csv", index=False, float_format="%.7g", lineterminator="\n"
        )
    for name, rows in [("summary", overall), ("panels", panels)]:
        table = pd.DataFrame(rows)
        table.loc[
            table.individual < 10, ["gain_pct", "covered_pct", "ks_points", "correlation_error"]
        ] = np.nan
        table.to_csv(report / f"{name}.csv", index=False, float_format="%.7g", lineterminator="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("report", type=Path)
    parser.add_argument("--released", action="store_true", help="Replay the pre-screen panels")
    args = parser.parse_args()
    results(args.out, args.report, released=args.released)
