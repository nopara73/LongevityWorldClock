"""Offline replay. No API calls, person records or clock fitting."""

from pathlib import Path

import numpy as np

from research.review import compact

from . import atlas, gp, report
from .collect import relative_fat, tests
from .conflicts import decide, overlap, shared
from .corpus import ACTIVE, BEACHBODY, HERE
from .intake import intake
from .protocol import HIGH, LOW, STATE, direction
from .results import build
from .reviewer import intervals, read
from .score import project, unique_mesh
from .valley import search, simplex


def regressions():
    gp.verify()
    rng = np.random.default_rng(566)
    # Check branch-and-bound against every possible split, including both monotone fits.
    for n in (5, 9, 16):
        for _ in range(8):
            z = rng.normal(size=(n, n))
            matrix = z.T @ z + np.eye(n)
            diffs = rng.normal(size=n)
            best = search(matrix, diffs)
            exact = min(simplex(matrix, diffs, i, i)[0] for i in range(n + 1))
            np.testing.assert_allclose(best[0], exact, atol=1e-7)
    z = np.array([0.01, 0.072, np.nextafter(0.072, 1), 0.08, 0.21])
    np.testing.assert_array_equal(unique_mesh(z), z[[0, 1, 3, 4]])
    assert intervals(
        dict(x=[1, 2, 3, 4, 5, 6, 7], score=[8, 4, 3, 3, 4, 6, 12], measured=[1, 6])
    ) == [[2, 3], [6, 4]]
    # Test the interval logic with synthetic scores, independently of the source readings.
    pref = dict(kind="preference", mode="toward", lo=2, hi=6, accepted=[True, True])
    risk = dict(kind="risk", mode="cross", lo=None, hi=7, accepted=[True, False])
    arms = [[3, 8]]

    def verdict(*rules):
        return decide(arms, rules, 0)["verdict"]

    assert verdict(pref, pref) == "unconfirmed"
    assert verdict(risk) == "silent"
    assert verdict(pref, dict(risk, kind="points")) == "unconfirmed"
    assert verdict(dict(pref, kind="clinical")) == "opposite"
    assert verdict(pref, risk) == "opposite"
    assert decide(arms, [pref, risk], 1)["verdict"] == "unconfirmed"
    assert verdict(pref, dict(risk, hi=8)) == "unconfirmed"
    assert verdict(pref, dict(risk, hi=3)) == "unconfirmed"
    assert verdict(pref, dict(risk, mode="less", lo=3, hi=6, kind="trial")) == "unconfirmed"
    assert not list(shared([[2, 6]], [[6, 9], [5, 1]]))
    assert list(shared([[7, 1]], [[5, 2]])) == [[5, 2]]
    assert overlap(dict(risk, lo=5, hi=None), [[7, 2]]) == [[5, 2]]
    groups = dict(risk, bins=[[3, 4], [7, 8]])
    assert overlap(groups, arms) == [[7, 8]]
    assert not overlap(groups, [[4, 8], [3, 7], [3, 3]])
    assert decide([], [], 0)["verdict"] == "silent"
    assert decide([], [], 0, True)["verdict"] == "unavailable"


def selection_checks(early, r):
    assert set(early["active_sources"]) == ACTIVE and len(ACTIVE) == 101
    assert {x["metric"] for x in early["assessments"] if BEACHBODY in x["matched_pages"]} == {447}
    (estimate,) = [x for x in early["new"] if x["raw"]["urls"] == [BEACHBODY]]
    assert estimate["raw"]["parents"] == [447] and estimate["result"]["exit"] == 2
    pairs = {int(k): set(map(tuple, x["pairs"])) for k, x in r["steps"].items()}
    assert pairs[14] <= pairs[13] <= pairs[12] <= pairs[11]
    cases = {(d["metric"], d["sex"]): d for d in r["comparisons"]}
    assert cases.keys() == pairs[12]
    assert pairs[12] - pairs[13] == {
        p for p, d in cases.items() if d["first"]["verdict"] in ("opposite", "unavailable")
    }
    for which in ("first", "repeat"):
        assert cases[447, 1][which]["verdict"] == "opposite"
        assert cases[1064, 1][which]["verdict"] == "unavailable"
    assert (447, 2) not in cases
    assert (9, 2) not in pairs[13] and cases[9, 2]["repeat"]["verdict"] != "opposite"
    assert {(2719, 2), (1235, 2), (85, 2), (87, 1), (1125, 1)} <= pairs[14]
    assert not {93, 1229, 1230} & {k for k, _ in pairs[13]}
    assert r["steps"]["13"]["count"] == [82, 90, 100]
    assert r["steps"]["14"]["count"] == [64, 70, 76]


def geometry(ts, cc):
    assert set(cc) == {k for k, t in ts.items() if t["winning"]}
    assert set(HIGH) | set(LOW) | STATE == {k for k, s in ts}
    for k, _s in ts:
        direction(k)
    for (k, s), c in cc.items():
        t = ts[k, s]
        assert c["month"] == t["winning"]["month"]
        ref = t["model"]["rms"]
        assert c["n"] == ref["quantified"]
        if "unavailable" in c:
            assert (k, s) in {(1064, 1), (7234, 1)}
            continue
        assert c["excluded"] == ref["assay"]["flagged"]
        assert c["n"] + c["excluded"] == t["winning"]["n"]
        assert sum(c["histogram"]) == c["n"]
        if k == 6636:
            assert c == relative_fat(cc[31, s])
        else:
            np.testing.assert_allclose(c["limits"], ref["bounds"], atol=1e-7)
        x, m, sd, y = [np.asarray(c[z]) for z in ("x", "mean", "se", "score")]
        assert (
            np.isfinite([x, m, sd, y]).all()
            and min(np.diff(x)) > 0
            and min(sd) >= 0
            and min(y) >= 0
        )
        a, b = c["measured"]
        assert c["limits"] == [x[a], x[b - 1]]
        mn = min(y[a:b])
        left, right = np.flatnonzero(y[a:b] == mn)[[0, -1]] + a
        np.testing.assert_allclose(c["minimum"], [x[left], x[right]])
        assert np.all(np.diff(y[: left + 1]) <= 0) and np.all(np.diff(y[left:]) >= 0)
        d = direction(k)
        assert c["capacity"] == d
        if d:
            assert np.all(d * np.diff(y) <= 0)
            assert y[0 if d < 0 else -1] == mn
        elif k != 6636:
            expected = project(np.hypot(m - min(m[a:b]), sd), slice(a, b))
            np.testing.assert_allclose(y, expected, atol=2e-8)
        for i, j in intervals(c):
            assert x[a] <= i <= x[b - 1] and x[a] <= j <= x[b - 1]
            assert np.interp(i, x, y) > np.interp(j, x, y)
    assert all(cc[1125, s]["excluded"] and cc[1125, s]["limits"][0] > 0 for s in (1, 2))
    assert (
        all(direction(k) == 1 for k in (53, 7074, 81, 82, 84))
        and direction(165) == -1
        and not direction(83)
    )


def verify():
    regressions()
    ts = tests()
    cc = atlas.curves()
    geometry(ts, cc)
    early = intake(ts)
    assert compact(early) == compact(read("entry.json"))
    r = build(ts, cc)
    assert compact(r) == compact(read("results.json"))
    selection_checks(early, r)
    hold = read("hold.json")
    assert hold["through"] == r["through"] == 14 and r["edition"] == hold["clock"]
    data = atlas.dataset()
    shown = {
        (d["k"], s) for d in data["items"] for s, a in enumerate(d["sexes"], 1) if a["stage"] == 15
    }
    assert shown == set(map(tuple, r["steps"]["14"]["pairs"]))
    assert {
        (d["k"], s) for d in data["items"] for s, a in enumerate(d["sexes"], 1) if a["stage"] >= 14
    } == set(map(tuple, r["steps"]["13"]["pairs"]))
    fold = next(r for r in data["items"] if r["k"] == 447)["sexes"][0]
    assert {e["source"] for e in fold["evidence"] if e["focus"]} == {70, 102}
    for d in data["items"]:
        for a in d["sexes"]:
            if "x" in a:
                assert (
                    len(a["x"]) == len(a["before"]) == len(a["after"])
                    and np.isfinite([a["x"], a["before"], a["after"]]).all()
                )
                assert d["wide"][0] <= a["limit"][0] and d["wide"][1] >= a["limit"][1]
    for name, text in report.report(data).items():
        assert (HERE / name).read_text("utf8") == text, name
    atlas.render(data=data)
    assert Path(atlas.BASE / "index.html").stat().st_size > 0
    print("Verified all gates and curves.", r["steps"]["14"]["count"])


if __name__ == "__main__":
    verify()
