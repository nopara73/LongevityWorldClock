"""Validate published aggregates and the scope boundary without opening a participant file."""

import math
from collections import Counter

import numpy as np

from lwc.files import RESULTS, read_json
from lwc.screen import FDR, seen_rows

from .calibrate import CASES, N_DRAW, N_SIM, SEED
from .example import age_trends
from .implications import contrast, shape
from .medical import agreement, batches, evaluate
from .results import DATA, SHARED, ident, months, seal, summarize
from .search import DRAWS
from .search import SEED as SEARCH_SEED


def close(a, b, eps=1e-8):
    if not math.isclose(a, b, rel_tol=eps, abs_tol=eps):
        raise ValueError(f"Numerical reconciliation failed: {a} and {b}")


def multiplicity(rows, sex):
    """Independent sorted BH calculation, from largest to smallest p."""
    subset = {r["metric"]: r for r in rows if r["sex"] == sex}
    real = sorted(
        [r for k, r in subset.items() if k not in SHARED], key=lambda r: r.get("p") or 1.0
    )
    last = 1.0
    for i in reversed(range(len(real))):
        v = real[i]
        last = min(last, (v.get("p") or 1.0) * len(real) / (i + 1))
        close(last, v["q"])
    for k, master in SHARED.items():
        if k in subset:
            assert subset[k]["q"] == subset[master]["q"]
    for r in subset.values():
        assert r["predicts"] == (r["q"] <= FDR)
        assert not r["pass13"] or r["predicts"]
        if r["p"] is not None:
            close((r["exceed"] + 1) / (r["draws"] + 1), r["p"])
            assert 0 <= r["mc"][0] <= r["mc"][1] <= 1
        else:
            assert not r["predicts"] and r["unsupported"]


def track(a, series, review):
    for key, value in evaluate(a, review).items():
        assert value == a[key], (ident(a), key)
    assert len(series) == a["tested"]
    assert len(set(x["month"] for x in series)) == len(series)
    assert [x["month"] for x in series] == sorted(x["month"] for x in series)
    last = a["n"]
    for x in series:
        assert 0 < x["month"] <= len(series) + sum(a["unavailable"].values())
        assert a["n"] >= x["eligible"] >= x["n"] >= x["deaths"] >= x["earlier"] >= 0
        assert x["eligible"] - x["n"] == x["lost"] and x["n"] <= last
        last = x["n"]
        assert -1e-8 <= x["line"] <= x["partial"] + 1e-8 <= 1.0000001
        close(x["r2"], 1 - (1 - x["r2_age"]) * (1 - x["partial"]))
        assert x["stat"] >= 0 and math.isfinite(x["stat"])
    assert a["seed"] == SEARCH_SEED + 2 * SHARED.get(a["metric"], a["metric"]) + a["sex"]
    if not series:
        assert a["winning"] is None and a["p"] is None
        return
    w = a["winning"]
    win = next(x for x in series if x["month"] == w["month"])
    close(max(x["stat"] for x in series), win["stat"])
    for key, value in win.items():
        close(value, w[key])
    assert a["n"] == w["n"] + a["insufficient"] + a["lost"] + a["delayed"]
    assert w["lost"] == a["lost"] and a["clinical"] <= w["n"]
    ex = a["exchange"]
    n, b = ex["n"], ex["draws"]
    assert n <= a["n"] - a["delayed"] and ex["units"] <= n and w["n"] <= n
    assert 1 <= ex["studies"] <= ex["waves"] and 1 <= a["source_count"] <= ex["waves"]
    assert 0 <= ex["between"] <= ex["cross"] <= ex["moved"] <= ex["movable"] * b <= n * b
    assert ex["between"] <= b * ex["across_study"] <= b * ex["crossable"] <= b * ex["movable"]
    assert ex["exact"] or b == DRAWS
    if a["p"] is None:
        assert a["unsupported"]
        return
    assert ex["movable"] > 0 and ex["moved"] > 0
    # Verify actual cross-origin swaps wherever matching units were available.
    assert bool(ex["crossable"]) == bool(ex["cross"])
    assert bool(ex["across_study"]) == bool(ex["between"])
    assert b == a["draws"] and 0 <= a["exceed"] <= b
    assert ex["spread"][0] >= 0 and ex["spread"][1] >= ex["spread"][0]
    assert a["critical_mc"][0] <= a["critical"] <= a["critical_mc"][1]
    close(a["critical"] ** 2, a["max95"])
    below, above = a["bracket"]
    assert (above is None) == (a["exceed"] == 0)
    assert (below is None) == (a["exceed"] == b)
    assert below is None or below <= w["stat"] + 1e-7
    assert above is None or above >= w["stat"] - 1e-7
    assert a["largest"] >= a["max95"] or a["exchange"]["exact"]
    m = a["model"]
    close(w["r2"], 1 - m["sse"] / m["sst"])
    close(w["partial"], 1 - m["sse"] / m["sse0"])
    v = np.asarray(m["cross"])
    close(w["stat"], float(v @ np.linalg.solve(m["variance"], v)), eps=2e-6)
    assert m["knots"] == m["cuts"][::4]
    assert min(np.linalg.eigvalsh(m["covariance"])) > 0
    context = shape(m)
    if context["bend"] is not None:
        assert m["knots"][0] < context["bend"] < m["knots"][-1]


def worked_grip(r, g):
    w = r["winning"]
    t = w["month"]
    largest = r["maxima"]
    assert len(largest) == r["draws"] and sorted(largest) == largest
    assert sum(v >= w["stat"] - 1e-8 for v in largest) == r["exceed"]
    close(r["max95"], sorted(largest + [w["stat"]])[len(largest) - (1 + len(largest)) // 20])
    assert sum(z[3] for z in g["figure"]) == r["n"]
    assert all(len(z) == 4 and z[3] >= 5 for z in g["figure"])
    assert sum(z[3] for z in g["figure"] if z[0]) == r["deaths"]
    assert sum(z["n"] for z in g["groups"]) == w["n"]
    assert sum(z["n"] for z in g["source"]) == w["n"]
    assert len(g["groups"]) == 5 and len(g["examples"]) == 2
    for field in ("mean", "months"):
        close(sum(z["n"] * z[field] for z in g["groups"]) / w["n"], 0.0, eps=1.0e-7)
    counts = g["counts"][str(t)]
    assert counts["early"] == r["earlier_excluded"]
    assert counts["equal"] == w["deaths"] - w["earlier"]
    assert counts["later"] + counts["alive"] + w["deaths"] == w["n"]
    for z in g["examples"]:
        x, y = age_trends(r["model"], [z["age"]])
        close(x[0], z["grip"])
        close(y[0], z["months"])
    for x, q in list(g["thresholds"].items()) + [("tail", g["tail"])]:
        u, v = (20.0, 10.0) if x == "tail" else (float(x), 0.0)
        for k, a in contrast(r["model"], r["critical"], u, v).items():
            close(q[k], a)


def check_calibration(c):
    assert c["draws"] == N_DRAW and c["seed"] == SEED
    assert set(c["cases"]) == set(CASES)
    for v in c["cases"].values():
        assert 0 <= v["p01"] <= v["hits"] <= v["n"] == N_SIM
        assert sum(v["bins"]) == N_SIM and len(v["bins"]) == 10
        assert v["lo"] <= v["hits"] / v["n"] <= v["hi"]


def full_check():
    prior = {ident(r): r for r in read_json(RESULTS / "screening.json")["tests"]}
    entry = [ident(r) for r in seen_rows(read_json(RESULTS / "availability.json"))]
    report = read_json(DATA / "screening.json")
    for k, v in seal().items():
        assert report[k] == v, k
    assert report["through"] == 13 and set(entry) == set(prior)
    traces = months()
    assert set(traces) == {k for k in entry if k[0] not in SHARED}
    reviews, repeat = batches()
    assert report["agreement"] == agreement(reviews, repeat)
    for group, s in (("overall", None), ("men", 1), ("women", 2)):
        matches = [
            (reviews[k]["judgment"], repeat[k]["judgment"])
            for k in reviews
            if s is None or k[1] == s
        ]
        records = report["agreement"][group]
        assert records["total"] == len(matches)
        assert sum(a == b for a, b in matches) == records["same_verdict"]
        assert (
            sum(
                (a in {"no", "controversial"}) == (b in {"no", "controversial"}) for a, b in matches
            )
            == records["same_decision"]
        )
    tests = {ident(r): r for r in report["tests"]}
    assert set(reviews) == {k for k, r in tests.items() if r["predicts"]}
    for k, t in tests.items():
        assert t["n"] == prior[k]["n"] and t["deaths"] == prior[k]["deaths"]
        key = (SHARED.get(k[0], k[0]), k[1])
        if key != k:
            assert t["shared"] == key[0] and t["winning"] == tests[key]["winning"]
        track(t, traces[key], reviews.get(k))
        if k in reviews:
            assert t["pass13"] == (reviews[k]["judgment"] == "yes")
    assert Counter(ident(t) for t in report["tests"]) == Counter(entry)
    for sex in (1, 2):
        multiplicity(report["tests"], sex)
    for name, v in summarize(report["tests"]).items():
        assert report[name] == v, name
    worked_grip(tests[53, 1], read_json(DATA / "grip.json"))
    audit = read_json(DATA / "audit.json")
    assert audit["entered"] == len(entry)
    assert audit["examples"] == len(reviews)
    assert audit["fits"] == sum(bool(x["winning"]) and "shared" not in x for x in tests.values())
    assert audit["grip_months"] == tests[53, 1]["tested"]
    assert max(audit["maximum_scaled_disagreement"].values()) < 2e-6
    check_calibration(read_json(DATA / "calibration.json"))
    print(
        f"{len(entry)} pooled decisions, {sum(len(v) for v in traces.values()):,} monthly fits. No clock model loaded."
    )


if __name__ == "__main__":
    full_check()
