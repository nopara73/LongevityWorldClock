"""Private diagnostics on the people actually tested. No outcome, cutoff or fitting code."""

from collections import defaultdict
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

from ..files import sha256, write_json
from .database import COVERAGE, read_table, scale, verify
from .register import describe, fields


@dataclass
class Distribution:
    ages: np.ndarray
    sorted_values: np.ndarray
    counts: np.ndarray

    @classmethod
    def observed(cls, ages, x):
        use = np.flatnonzero(np.isfinite(x))
        order = use[np.argsort(x[use], kind="stable")]
        a = np.floor(ages[order]).astype(int)
        if np.any((a < 0) | (a >= 128)):
            raise ValueError("Unrecognized examination ages")
        return cls(a, x[order], np.bincount(a, minlength=128))

    def weighted(self, mass):
        use = mass[self.ages] > 0
        ages = self.ages[use]
        x = self.sorted_values[use]
        p = mass[ages] / self.counts[ages]
        p = p / p.sum()
        cdf = np.cumsum(p)
        return x, cdf, float(x @ p), float(x[np.searchsorted(cdf, 0.5 - 1e-12)])


def contrast(left, right):
    """Give both sexes' separate comparisons identical single-year age distributions."""
    mass = np.minimum(left.counts, right.counts)
    result = dict(overlap=mass.sum(), years=np.count_nonzero(mass))
    if mass.sum() == 0:
        return result
    x, a, m1, q1 = left.weighted(mass)
    y, b, m2, q2 = right.weighted(mass)

    # Evaluate only at the end of a tie. Both empirical distributions are right continuous.
    def gap(x, a, y, b):
        return (a - np.r_[0, b][np.searchsorted(y, x, side="right")]).max()

    result.update(
        left_mean=m1,
        right_mean=m2,
        left_median=q1,
        right_median=q2,
        ks=max(gap(x, a, y, b), gap(y, b, x, a)),
    )
    return result


def summary(x):
    v = x[np.isfinite(x)]
    if not v.size:
        return {}
    unique, c = np.unique(v, return_counts=True)
    return dict(
        zip(
            ("minimum", "p05", "q1", "median", "q3", "p95", "maximum"),
            np.quantile(v, [0, 0.05, 0.25, 0.5, 0.75, 0.95, 1]),
            strict=True,
        ),
        distinct=len(unique),
        largest_tie=int(c.max()),
        at_minimum=int(c[0]),
        integer_fraction=np.isclose(v, np.rint(v), rtol=0, atol=1e-8).mean(),
    )


def panels(folder):
    for wave in COVERAGE:
        p = read_table(folder, wave, "people")
        a = read_table(folder, wave, "before")
        b = read_table(folder, wave, "qualified")
        if (
            not p.index.equals(a.index)
            or not a.index.equals(b.index)
            or not a.columns.equals(b.columns)
        ):
            raise ValueError("Profile misalignment")
        for k in a:
            label = scale(p, k)
            sources = label if wave == "CRELES-2005" and k in (1125, 7153) else p.source
            for source in sources.unique():
                use = sources.eq(source)
                yield wave, source, k, label[use].iloc[0], p[use], a.loc[use, k], b.loc[use, k]
    # These panels have different time origins and must never augment a baseline.
    mayo = pd.read_parquet(folder / "Mayo-PBC.parquet").rename(columns={"age": "exam_age"})
    for k in [95, 122, 123, 1235]:
        yield "Mayo-PBC", "Mayo-PBC", k, "Mayo-PBC", mayo, mayo[str(k)], mayo[str(k)]
    personal = pd.read_parquet(folder / "individual.parquet")
    adm = read_table(folder, "Boston-MIMIC", "people")
    for k, g in personal.groupby("metric"):
        z = (
            g.rename(columns={"age": "exam_age"})
            .set_index("uid")
            .join(adm[["sex"]], validate="1:1")
        )
        yield "Boston-MIMIC", "Boston/draw", k, "Boston/draw", z, z.valuenum, z.valuenum
    prior = pd.read_parquet(folder / "prior-grip.parquet")
    for wave, g in prior.groupby("wave"):
        p = read_table(folder, wave, "people").loc[g.index]
        for site, r in p.groupby("site"):
            z = g.loc[r.index].rename(columns={"first_exam_age": "exam_age"}).assign(sex=r.sex)
            label = f"{wave}/prior-{int(site)}"
            yield "HealthABC-EE1", label, 53, label, z, z.first_grip, z.first_grip
    a, b = [read_table(folder, "repeat", name) for name in ("reported", "paired")]
    people = read_table(folder, "III", "people").loc[a.index]
    for source, p in people.groupby("source"):
        label = source + "/repeat"
        for k in a.columns.drop("days"):
            if a.loc[p.index, k].notna().any():
                yield "III", label, k, label, p, a.loc[p.index, k], b.loc[p.index, k]


def comparisons(distributions):
    for (metric, sex), by_source in distributions.items():
        for (left, x), (right, y) in combinations(by_source.items(), 2):
            for stage in x:
                yield dict(
                    metric=metric,
                    sex=sex,
                    left=left,
                    right=right,
                    stage=stage,
                    **contrast(x[stage], y[stage]),
                )


def repeats(folder):
    """Same-person differences within each protocol. Never estimate retest reliability here."""

    def paired(source, metric, first, second, sex=None):
        d = second - first
        keep = d.notna()
        return dict(
            source=source,
            metric=metric,
            sex=sex,
            n=int(keep.sum()),
            first=first[keep].median(),
            second=second[keep].median(),
            change=d[keep].median(),
            absolute_change=d[keep].abs().median(),
        )

    second = read_table(folder, "repeat", "paired")
    first = read_table(folder, "III", "qualified").loc[second.index]
    people = read_table(folder, "III", "people").loc[second.index]
    for (source, sex), p in people.groupby(["source", "sex"]):
        for k in second.columns.intersection(first.columns):
            if second.loc[p.index, k].notna().any():
                yield paired(source, k, first.loc[p.index, k], second.loc[p.index, k], sex)
    # Dedicated repeat sheets lack a common sex and exact-age linkage.
    # Use the same people twice, and never compare arms or sites as one test.
    for path in sorted(folder.glob("grip.*.parquet")):
        d = pd.read_parquet(path)
        if path.stem == "grip.dominant":
            for visit in ["second", "third"]:
                yield paired(path.stem, visit, d["first"], d[visit])
        else:
            for k in ("best", "sum", "other", "hand1", "hand2"):
                yield paired(path.stem, k, d[k + "_1"], d[k + "_2"])
    leg = pd.read_parquet(folder / "fixed-site-leg.parquet")
    for side in ["left", "right"]:
        yield paired("fixed site", side, leg[side + "1"], leg[side + "2"])


def save(folder, name, outputs, scripts):
    target = folder / name
    target.mkdir(exist_ok=True)
    for file, rows in outputs.items():
        pd.DataFrame(rows).to_csv(target / f"{file}.csv", index=False)
    write_json(
        target / "checks.json",
        dict(
            input=sha256(folder / "manifest.json"),
            scripts={s: sha256(Path(__file__).with_name(s)) for s in scripts},
            results={f: sha256(target / f"{f}.csv") for f in outputs},
        ),
    )


def audit(folder):
    verify(folder)
    counts = []
    distributions = defaultdict(dict)
    routes = {w: fields(folder, w) for w in [*COVERAGE, "Mayo-PBC"]}
    for wave, source, k, protocol, p, before, after in panels(folder):
        if not p.sex.isin([1, 2]).all() or p.exam_age.isna().any():
            raise ValueError("Missing comparison strata")
        metadata = describe(wave, k, routes[wave])
        for sex in (1, 2):
            take = p.sex.eq(sex)
            age = p.exam_age[take].to_numpy(float)
            a, b = before[take].to_numpy(float), after[take].to_numpy(float)
            old, new = np.isfinite(a), np.isfinite(b)
            common = old & new
            counts.append(
                dict(
                    **metadata,
                    wave=wave,
                    source=source,
                    protocol=protocol,
                    sex=sex,
                    examined=len(a),
                    reported=old.sum(),
                    qualified=new.sum(),
                    lost=(old & ~new).sum(),
                    gained=(new & ~old).sum(),
                    changed=(common & ~np.isclose(a, b, rtol=1e-12, atol=1e-12)).sum(),
                    **{"before_" + i: v for i, v in summary(a).items()},
                    **summary(b),
                )
            )
            if not (old | new).any():
                continue
            if source in distributions[k, sex]:
                raise ValueError("Source key collision")
            distributions[k, sex][source] = {
                "reported": Distribution.observed(age, a),
                "qualified": Distribution.observed(age, b),
                "same_before": Distribution.observed(age[common], a[common]),
                "same_after": Distribution.observed(age[common], b[common]),
            }
    rows = list(comparisons(distributions))
    save(
        folder,
        "audit",
        dict(register=counts, contrasts=rows, paired=list(repeats(folder))),
        ["audit.py", "register.py"],
    )
    print(f"{len(counts)} register rows and {len(rows)} pairwise contrasts")
