"""Offline replay. No API calls, person records or clock fitting."""

from pathlib import Path

import numpy as np

from research.review import compact

from . import atlas, gp, report
from .collect import relative_fat, tests
from .corpus import HERE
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
    assert compact(intake(ts)) == compact(read("entry.json"))
    r = build(ts, cc)
    assert compact(r) == compact(read("results.json"))
    hold = read("hold.json")
    assert hold["through"] == r["through"] == 14 and r["edition"] == hold["clock"]
    data = atlas.dataset()
    shown = {
        (d["k"], s) for d in data["items"] for s, a in enumerate(d["sexes"], 1) if a["stage"] == 15
    }
    assert shown == set(map(tuple, r["steps"]["14"]["pairs"]))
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
