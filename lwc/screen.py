"""The significance screen tests the predeclared orientation without flipping the score."""

from scipy.stats import false_discovery_control

from .files import RESULTS, read_json, write_json
from .phases import counts
from .rank import Cluster, pairs
from .splits import mortality_records, sample

PHASE1 = {98, 1222, 2489}
PHASE2 = {125, 1235, 960}


def design(universe, k):
    if k == 94 and "hdl_stratum" in universe:
        second = universe.wave.eq("II-1976")
        u = universe[~second | universe.hdl_stratum.notna()].copy()
        u.loc[second, "stratum"] = u.loc[second, "hdl_stratum"]
        return u
    if k not in PHASE1 | PHASE2:
        return universe
    phase = 1 if k in PHASE1 else 2
    rows = universe.wave.eq("III")
    u = universe[~rows | universe[f"unit{phase}"].gt(0)].copy()
    u.loc[rows, ["stratum", "psu"]] = u.loc[rows, [f"design{phase}", f"unit{phase}"]].values
    return u


def test_one(frame, x, w, r):
    k = r["metric"]
    base = design(frame, k)
    take = (
        base.sex.eq(r["sex"])
        & mortality_records(base)
        & base.age.ge(r["first_age"])
        & base.age.le(r["last_age"] or 79)
        & x.loc[base.index, k].notna()
    )
    f = base[take].copy()
    f["weight"] = w.loc[f.index, k]
    score = x.loc[f.index, k].to_numpy(float) * r["sign"]
    p = pairs(f) if len(f) else None
    out = dict(
        metric=k,
        sex=r["sex"],
        name=r["name"],
        sign=r["sign"],
        age_from=r["first_age"],
        age_to=r["last_age"],
        n=len(f),
        deaths=int(f.dead.sum()),
        pairs=0,
        p=None,
        c=None,
        lo=None,
        hi=None,
        unweighted=None,
        waves=sorted(f.wave.unique()),
    )
    if p is not None:
        cluster = Cluster(f, base, p)
        out.update(
            **p.stats(f), **cluster.estimate(p, score), unweighted=float(p.credits(score).mean())
        )
    return out


def adjust(rows):
    for sex in (1, 2):
        tests = [row for row in rows if row["sex"] == sex]
        if not tests:
            continue
        # Keep non-estimable hypotheses in the family with a conservative p=1.
        adj = false_discovery_control(
            [r["p"] if r["p"] is not None else 1 for r in tests], method="bh"
        )
        for row, q in zip(tests, adj, strict=True):
            row["q"] = float(q)
            row["pass"] = bool(q <= 0.05 and row["c"] is not None and row["c"] > 0.5)
    return rows


def run():
    frame, x, w = sample()
    rows = read_json(RESULTS / "phases.json")["rows"]
    tests = adjust([test_one(frame, x, w, row) for row in rows if row["r10"]])
    summary = counts(tests, lambda r: r["pass"])
    write_json(RESULTS / "screening.json", dict(summary=summary, tests=tests))
    print(summary)


if __name__ == "__main__":
    run()
