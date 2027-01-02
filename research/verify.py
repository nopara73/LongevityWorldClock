"""Validate published aggregates and the scope boundary without opening a participant file."""

import math
from collections import Counter

import numpy as np

from lwc.files import read_json
from lwc.screen import FDR, seen_rows

from .calibrate import CASES, N_DRAW, N_SIM, SEED
from .curves import SIMULATIONS, predictions
from .example import age_trends
from .fit import shape_score
from .implications import contrast, shape
from .intake import availability, baseline
from .medical import agreement, batches, evaluate
from .results import DATA, SHARED, ident, months, seal, summarize
from .review import PASS
from .search import DRAWS
from .search import SEED as SEARCH_SEED
from .smoothing import PENALTIES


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


def check_smooth(m, w):
    c = m["smooth"]
    x, y, slope = (np.asarray(c[key]) for key in ("x", "y", "slope"))
    assert x.shape == y.shape == slope.shape and np.all(np.isfinite(x + y + slope))
    assert "age_marker" not in m and c["reference"] == m["knots"][1]
    assert np.all(np.diff(x) > 0) and abs(y[x == c["reference"]][0]) < 1e-8
    np.testing.assert_allclose(np.array(c["nodes"])[[0, -1]], m["knots"][::2])
    assert c["max_error"] <= 5.0e-5 and c["feasibility"] <= 1.0e-4
    # For monotone cubic Hermite interpolation, both endpoint slopes
    # must stay in the same 0-to-three-times-secant box used on export.
    sec = np.diff(y) / np.diff(x)
    for d in (slope[1:], slope[:-1]):
        assert np.all(sec * d >= -1.0e-11) and np.all(abs(d) <= 3 * abs(sec) + 1.0e-10)
    direction = np.sign(np.diff(y)[abs(np.diff(y)) > 1.0e-9])
    assert np.all(np.diff(direction) <= 0)
    if c["turn"] is not None:
        assert c["turn"] in x
        close(float(y.max()), float(y[x == c["turn"]][0]))
    assert 2 <= c["fold_count"] <= 5
    assert 2 <= c["knots"] == c["distinct"] <= w["n"]
    assert len(c["mse"]) == len(PENALTIES) and np.all(np.isfinite(c["mse"]))
    close(c["penalty"], PENALTIES[np.argmin(c["mse"])])
    assert (
        c["simulations"] == SIMULATIONS
        and 0 < c["multiplier_mc"][0] <= c["multiplier"] <= c["multiplier_mc"][1]
    )
    assert len(c["nodes"]) == len(c["pilot"]) == len(c["factor"])
    central = (x >= c["nodes"][0]) & (x <= c["nodes"][-1])
    mu, lo, hi = predictions(c, x[central])
    assert np.all(np.isfinite(lo + hi)) and np.all((lo <= mu) & (mu <= hi))
    np.testing.assert_allclose(y[central], mu, atol=1e-8)
    for field in ("partial", "r2"):
        close(c[field], w[field])
    close(c["sse"], m["sse"])


def check_score(m, w):
    """Replay the entire absolute-score calculation from the released aggregates."""
    from .rms import POINTS, curve, domain

    r = m["rms"]
    grid = r["grid"]
    assert r["month"] == w["month"] and r["quantified"] > 0
    assert r["quantified"] + r["assay"]["flagged"] == w["n"]
    assert r["check_mean"] < 1e-5 and r["check_se"] < 1e-8
    assert np.all(np.diff(grid) > 0)
    assert len(r["se"]) == len(grid) and min(r["se"]) >= 0
    assert [grid[0], grid[-1]] == r["bounds"]
    assert grid[0] >= m["smooth"]["x"][0] - 1e-9 and grid[-1] <= m["smooth"]["x"][-1] + 1e-9
    d = r["diffusion"]
    assert np.isfinite(d["tau2"]) and d["tau2"] >= 0 and d["df"] > 0
    assert np.isfinite(d["noise"]) and d["noise"] >= 0
    assert (d["noise"] == 0) == ("boundary" in d)
    assert (d["gain"] is None) == (d.get("boundary") == "unbounded likelihood")
    assert r["illustration"]["n"] == w["n"]
    assert r["age_basis_mean"][0] == 1 and "age" not in r["illustration"]
    for j in (0, -1):
        close(r["covariance"][j][0][0], r["se"][j] ** 2)
        assert np.linalg.eigvalsh(r["covariance"][j])[0] >= -1e-8
    saved = r["summary"]
    c = curve(m)
    assert np.isfinite(c.y).all() and c.y.min() >= 0 and c.y.max() <= w["month"] + 1e-10
    assert (c.se >= 0).all()
    assert saved["grid"] == POINTS
    bounds = domain(m)
    np.testing.assert_allclose(saved["bounds"], bounds, atol=2e-12, rtol=2e-13)
    replay = {
        "best": c.minimum(bounds),
        "score": float(c.at(np.clip(saved["best"][0], *bounds))),
        "movement": max(abs(c.raw - c.y)),
        "error": (c.raw - c.y) @ (c.raw - c.y),
    }
    for key, value in replay.items():
        np.testing.assert_allclose(saved[key], value, atol=1e-8, rtol=1e-8)
    assert np.allclose(c.at(c.x), c.y, rtol=1e-12, atol=1e-12)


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
        close(value, a["model"]["screen"][key] if key in ("partial", "r2") else w[key])
    check_smooth(a["model"], w)
    check_score(a["model"], w)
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
    close(w["stat"], shape_score(v, np.asarray(m["variance"])), eps=2e-6)
    assert m["knots"] == m["cuts"][::4]
    assert min(np.linalg.eigvalsh(m["screen"]["covariance"])) > 0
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
    close(sum(z["n"] * z["months"] for z in g["groups"]) / w["n"], 0.0, eps=1.0e-7)
    assert np.all(np.diff([v["mean"] for v in g["groups"]]) > 0)
    close(g["reference"], r["model"]["smooth"]["reference"])
    counts = g["counts"][str(t)]
    assert counts["early"] == r["earlier_excluded"]
    assert counts["equal"] == w["deaths"] - w["earlier"]
    assert counts["later"] + counts["alive"] + w["deaths"] == w["n"]
    for z in g["examples"]:
        x, y = age_trends(r["model"], g, [z["age"]])
        close(x[0], z["weaker"])
        close(y[0], z["stronger"])
        close(y[0] - x[0], contrast(r["model"], r["critical"], 45, 30)["delta"])
    for x, q in list(g["thresholds"].items()) + [("tail", g["tail"])]:
        u, v = (65.0, 55.0) if x == "tail" else (float(x), g["reference"])
        for k, a in contrast(r["model"], r["critical"], u, v).items():
            close(q[k], a)


def check_calibration(c):
    assert c["draws"] == N_DRAW and c["seed"] == SEED
    assert set(c["cases"]) == set(CASES)
    for v in c["cases"].values():
        assert 0 <= v["p01"] <= v["hits"] <= v["n"] == N_SIM
        assert sum(v["bins"]) == N_SIM and len(v["bins"]) == 10
        assert v["lo"] <= v["hits"] / v["n"] <= v["hi"]


def original_assay_digest():
    """Verify the archived screening seal across extraction of collection_totals.

    Inline the one helper in its original caller, checking the call, return
    and exact body against the archived source hash. No numerical changes pass.
    """
    from hashlib import sha256

    from lwc.files import ROOT

    source = (ROOT / "lwc/assays.py").read_text("utf8")
    first, rest = source.split("    total, minutes = collection_totals(d)\n")
    tail, helper = rest.split("\n\ndef collection_totals(d):\n")
    body, last = helper.split("    return total, minutes\n")
    assert body.startswith(
        '    """Return the volume and elapsed minutes behind the clearance measurement."""\n'
    )
    original = first + body.split("\n", 1)[1] + tail + last
    return sha256(original.encode()).hexdigest()


def review_transport_migration(archived, current):
    """Pin both sides of the API-to-Codex transition for the archived screen.

    Only the submission path and offline receipt checks changed. The archived
    requests and dual responses are replayed by batches() in full_check.
    """
    from pathlib import Path

    from lwc.files import sha256

    from . import codex_review

    old = dict(archived)
    for name, before, after in (
        (
            "medical.py",
            "7a8560dac725bf5971dad0253117dc7fdcc52391c5f4441c16a5aa3b3d392f1f",
            "a0b572843f41317a588a11eb033a7bba012480f99b3ba92afca0ab3b56868216",
        ),
        (
            "review.py",
            "9e484675309a7c3edff70f19a0f3046a492cfdca59a02e0deefaf7dbc207880c",
            "bba101774480fbd8968c5ec3eba785d69bf88b57dc2748c94ba6f8d1fe9f35d8",
        ),
    ):
        assert old[name] == before and current[name] == after, name
        old[name] = after
    assert (
        sha256(Path(codex_review.__file__))
        == "0583a4bd8279ebb0a2645e4523750722f865fe7e9155157d36a98eb7b8af4259"
    )
    return old == current


def full_check():
    prior = baseline()
    entry = [ident(r) for r in seen_rows(availability())]
    report = read_json(DATA / "screening.json")
    for k, v in seal().items():
        if k == "inputs" and v["lwc/assays.py"] != report[k]["lwc/assays.py"]:
            v["lwc/assays.py"] = original_assay_digest()
        if k == "procedure" and report[k] != v:
            assert review_transport_migration(report[k], v)
        else:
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
        assert sum((a in PASS) == (b in PASS) for a, b in matches) == records["same_decision"]
    tests = {ident(r): r for r in report["tests"]}
    assert set(reviews) == {k for k, r in tests.items() if r["predicts"]}
    for k, t in tests.items():
        assert t["n"] == prior[k]["n"] and t["deaths"] == prior[k]["deaths"]
        key = (SHARED.get(k[0], k[0]), k[1])
        if key != k:
            assert t["shared"] == key[0] and t["winning"] == tests[key]["winning"]
        track(t, traces[key], reviews.get(k))
        if k in reviews:
            assert t["pass13"] == (reviews[k]["judgment"] in PASS)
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
