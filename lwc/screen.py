"""Step 10: a two-sided, shape-adjusted test of ranking survival among peers.

Only measurements, weights and survey design define the possible score
functions. No person's age, cohort or time of death enters a score.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.stats import false_discovery_control

from .age import counts, quantiles
from .clinical import single_exam
from .files import RESULTS, read_json, write_json
from .measure import landmarks
from .rank import Cluster, pairs, weights
from .splits import folds, mortality_records, sample
from .turn import KNOTS, margin_test, nested
from .turn import score as score

FDR = 0.05

PHASE1 = {98, 1222, 2489}
PHASE2 = {125, 1235, 960, 7077}


def design(universe, k):
    if k == 154 and "SWSP1" in universe:
        early = universe.wave.eq("I-1971")
        u = universe[~early | universe.SWSP1.gt(0)].copy()
        early = u.wave.eq("I-1971")
        u.loc[early, ["stratum", "psu"]] = u.loc[early, ["RVSTRTA1", "REVPSU1"]].values
        return u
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


def seen_rows(routes):
    return [
        dict(metric=r["metric"], sex=q["sex"], name=r["name"], unit=r["unit"])
        for r in routes
        for q in r["by_sex"]
        if q["available"]
    ]


def branch_evidence(f, base, p, x, report):
    """Check ordering inside each side without turning a fitted extremum into a cutoff.

    Use the largest prespecified tail wholly on that side. Both orientations
    and all seven candidate splits per side enter the interval correction.
    Failure to resolve one side is not evidence for a plateau.
    """
    if report["bend"] is None:
        return []
    cuts = quantiles(x, weights(f), KNOTS[1:-1])
    low = cuts[cuts <= report["bend"]]
    high = cuts[cuts >= report["bend"]]
    arms = []
    for j, side in enumerate((low, high)):
        pick = None
        if len(side):
            cutoff = side[-1] if j == 0 else side[0]
            use = x <= cutoff if j == 0 else x >= cutoff
            part = p.selected(use[p.earlier] & use[p.later])
            if part is not None:
                sign = (1 if j else -1) * (1 if report["direction"] == "tails" else -1)
                stats = Cluster(f, base, part).estimate(part, x * sign, family=2 * len(cuts))
                stats.pop("p")
                pick = dict(
                    n=int(use.sum()),
                    pairs=len(part.w),
                    cut=float(cutoff),
                    adverse="high" if sign > 0 else "low",
                    supported=stats["lo"] is not None and stats["lo"] > 0.5,
                    **stats,
                )
        arms.append(pick)
    return arms


def test_one(frame, x, w, r):
    k = r["metric"]
    base = design(frame, k)
    take = base.sex.eq(r["sex"]) & mortality_records(base) & x.loc[base.index, k].notna()
    f = base.loc[take].copy()
    f["weight"] = w.loc[f.index, k]
    y = x.loc[f.index, k].to_numpy(float)
    p = pairs(f) if len(f) else None
    out = dict(
        metric=k,
        sex=r["sex"],
        name=r["name"],
        unit=r.get("unit", ""),
        n=len(f),
        deaths=int(f.dead.sum()),
        pairs=0,
        training_pairs=0,
        p=None,
        c=None,
        lo=None,
        hi=None,
        curve=None,
        direction=None,
        shape=None,
        bend=None,
        arms=[],
        unweighted=None,
        waves=sorted(f.wave.unique()),
    )
    if p is None:
        if not len(f):
            out["reason"] = "No linked development readings"
        elif not f.dead.sum():
            out["reason"] = "No deaths in development"
        else:
            out["reason"] = "No comparable peer pairs"
        return out
    out["training_pairs"] = len(p.w)
    result = nested(
        y, f.weight.to_numpy(float), np.unique(f.wave, return_inverse=True)[1], folds(f), p
    )
    if result is None:
        out["reason"] = (
            "Insufficient comparable pairs or variation to fit and test a curve in separate folds"
        )
        return out
    report, held, test = result
    out.update(report)
    out["shape"] = "single-turn"
    out.update(test.stats(f))
    estimate = Cluster(f, base, test).estimate(test, held)
    # The C interval conditions on the learned scores. Never use that
    # interval (or its nominal p-value) for adaptive model selection.
    estimate.pop("p")
    out.update(estimate)
    out["unweighted"] = float(test.credits(held).mean())
    out["median"] = float(quantiles(y, weights(f), [0.5])[0])
    out["arms"] = branch_evidence(f, base, p, y, out)
    out.update(margin_test(p, Cluster(f, base, p), y, report))
    if out["p"] is None:
        out["reason"] = (
            "Too few independent sampling units with events for the spline test"
            if out["design_df"] < report["rank"]
            else "Insufficient variation for the spline test"
        )
    return out


def fat_scale(ratio, r):
    """Report the same waist/height fit on the tape-estimated fat scale.

    Conditional on sex, RFM = a − 20/(waist/height). The two *targets*
    of central adiposity and body fat differ, but here their evidence is
    identical. Change only the axis. No refit and no second hypothesis.
    """
    from copy import deepcopy

    a = 64 if r["sex"] == 1 else 76

    def convert(v):
        return float(a - 20 / v) if v is not None else None

    out = dict(deepcopy(ratio), **r, shared_test=31)
    if out["curve"]:
        out["median"] = convert(out["median"])
        for row in [out, *out["folds"]]:
            curve = row["curve"]
            curve["rfm_offset"] = a
            curve["support"] = [convert(v) for v in curve["support"]]
            row["plateaus"] = [convert(v) for v in row["plateaus"]]
            row["bend"] = convert(row["bend"])
        for arm in out["arms"]:
            if arm is not None:
                arm["cut"] = convert(arm["cut"])
    return out


def report_once(frame, x, w, rows, extra=None, *, progress=False):
    out = {}
    keys = {(r["metric"], r["sex"]) for r in rows}
    if len(keys) != len(rows):
        raise ValueError("Duplicate test in peer screen")
    for n, row in enumerate(rows, start=1):
        k, s = row["metric"], row["sex"]
        if k == 6636 and (31, s) in keys:
            continue
        out[k, s] = test_one(*single_exam(frame, x, w, k, extra), row)
        if progress and n % 25 == 0:
            print(f"Sex {s} · {n} of {len(rows)} curves", flush=True)
    for r in rows:
        k, s = r["metric"], r["sex"]
        if (k, s) in out:
            continue
        if k != 6636 or (31, s) not in out:
            raise AssertionError("Missing test")
        keep = frame.sex.eq(s) & mortality_records(frame)
        lhs, rhs = x.loc[keep, 31], x.loc[keep, 6636]
        used = keep & x[31].notna()
        if (
            not lhs.isna().equals(rhs.isna())
            or not np.allclose(
                64 + 12 * (s - 1) - 20 / lhs, rhs, atol=1e-10, rtol=0, equal_nan=True
            )
            or not np.array_equal(w.loc[used, 31], w.loc[used, 6636])
        ):
            raise ValueError("Relative fat mass and waist/height no longer share the same test")
        out[k, s] = fat_scale(out[31, s], r)
    return [out[r["metric"], r["sex"]] for r in rows]


def adjust(rows):
    for sex in (1, 2):
        tests = [row for row in rows if row["sex"] == sex]
        if not tests:
            continue
        # Count one hypothesis per distinct signal. Participants without
        # usable mortality comparisons cannot reduce the family size.
        unique = [r for r in tests if "shared_test" not in r]
        original = {r["metric"]: r for r in unique if "metric" in r}
        adj = false_discovery_control(
            [r["p"] if r["p"] is not None else 1 for r in unique], method="bh"
        )
        for row, q in zip(unique, adj, strict=True):
            row["q"] = float(q)
            row["predicts"] = bool(q <= FDR and row["c"] is not None and row["c"] > 0.5)
            if row["p"] is not None:
                row["reason"] = (
                    "Peer ranking supported"
                    if row["predicts"]
                    else "The curve did not beat chance on other development participants"
                    if row["c"] <= 0.5
                    else "No clear signal after correction"
                )
        for r in tests:
            if "shared_test" in r:
                source = original[r["shared_test"]]
                if any(r[v] != source[v] for v in ("n", "deaths", "pairs", "c", "p")):
                    raise ValueError("A shared test cannot have separate evidence")
                r.update({key: source[key] for key in ("q", "predicts", "reason")})
    return rows


def screen(frame, x, w, rows, extra=None):
    return adjust(report_once(frame, x, w, rows, extra))


def by_sex(arg):
    _, rows = arg
    return report_once(*sample("development"), rows, landmarks(), progress=True)


def run(workers=1):
    rows = seen_rows(read_json(RESULTS / "availability.json"))
    # Both sexes must use the full survey design, including PSUs with
    # no observed member of a domain. Use a separate worker per sex.
    jobs = [(s, [r for r in rows if r["sex"] == s]) for s in (1, 2)]
    if workers == 1:
        groups = [by_sex(job) for job in jobs]
    else:
        with ProcessPoolExecutor(max_workers=2) as pool:
            groups = list(pool.map(by_sex, jobs))
    output = {(t["metric"], t["sex"]): t for group in groups for t in group}
    tests = adjust([output[r["metric"], r["sex"]] for r in rows])
    summary = counts(tests, lambda r: r["predicts"])
    write_json(RESULTS / "mortality.json", dict(summary=summary, tests=tests))
    print(summary)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=1)
    run(**vars(parser.parse_args()))
