"""Offline replay. No API calls, person records or clock fitting."""

from collections import Counter
from pathlib import Path

import numpy as np

from research.review import compact

from . import atlas, gp, guide, hazard_checks, report
from .collect import archived_curves, original, relative_fat, tests
from .conflicts import decide, overlap, shared
from .corpus import ACTIVE, BEACHBODY, HERE
from .identities import MERGES
from .input_review import combined
from .intake import intake
from .parts import outcome
from .protocol import HIGH, LOW, STATE, direction
from .results import build, register_digest
from .reviewer import intervals, read
from .score import project, unique_mesh
from .sweep import sweep
from .valley import search, simplex


def regressions():
    row = dict(mc=[0.0, 0.3], q=0.05, predicts=True)
    fingerprint = register_digest([row])
    assert fingerprint == register_digest([dict(row, mc=[0.0, 0.1 + 0.2])])
    assert fingerprint != register_digest([dict(row, mc=[0.0, 0.30000001])])
    assert fingerprint != register_digest([dict(row, q=0.05000000000000001)])
    assert fingerprint != register_digest([dict(row, predicts=False)])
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


def input_regressions():
    import pandas as pd

    from lwc.assays import collection_totals, urine_clearance

    # Contact with the limit on two distinct curves cannot create a crossing.
    pref = dict(kind="preference", source=1, mode="toward", lo=None, hi=5, accepted=[True, True])
    risk = dict(pref, mode="cross", kind="reference", accepted=[True, False])
    row = dict(
        input="albumin",
        n=2,
        limits=[5],
        capacity=0,
        patterns=[[1, [[1, 0, 0, 0]]], [1, [[1, 1, 1, 0]]]],
    )
    assert outcome(row, [pref, risk], 0)["conflicts"] == 0
    row["patterns"][0][1][0][2] = 1
    assert outcome(row, [pref, risk], 0)["conflicts"] == 1
    assert outcome(row, [pref, risk], 1)["conflicts"] == 0
    # Strict loss of either capacity is a veto even without source limits.
    # Keep the observed numerator. Do not allow FVC below FEV1 or use a flat tail.
    x = dict(fev1=np.array([3.0, 4.0]), fvc=np.array([4.0, 5.0]))
    curve = dict(x=[0, 0.5, 1.0, 1.1], score=[2.0, 1.0, 0.0, -1.0], measured=[1, 3])

    def lungs(c):
        tab = sweep(83, 1, x, [22, 22], c, "fvc", [])
        return outcome(tab, [], 0)["conflicts"]

    assert lungs(curve) == 2
    assert lungs(dict(curve, score=[2.0, 1.0, 1.0, -1.0])) == 0
    assert lungs(dict(curve, measured=[2, 4])) == 0
    # Fixed and rounded parts must not be mistaken for a slope.
    cap = dict(
        albumin=np.array([4.0, 4.0]), height=np.array([160.0, 160.0]), mass=np.array([65.0, 75.0])
    )
    score = dict(x=[80.0, 120.0], score=[2.0, 1.0], measured=[0, 2])
    r = dict(pref, source=58, kind="avoid", mode="less", hi=None)
    chk = sweep(7569, 2, cap, [22, 22], score, "mass", [r])
    assert outcome(chk, [r], 0)["signs"] == []
    # A zero-volume interval within a completed collection still contributes time.
    d = pd.DataFrame(
        dict(
            URXVOL1=[20.0, 20.0],
            URXVOL2=[0.0, 0.0],
            URXVOL3=[30.0, 30.0],
            URDTIME1=[20.0, 20.0],
            URDTIME2=[10.0, np.nan],
            URDTIME3=[20.0, 20.0],
            URXUCR=[90.0, 90.0],
        )
    )
    vol, minutes = collection_totals(d)
    assert vol.tolist() == [50, 50] and minutes.iloc[0] == 50 and np.isnan(minutes.iloc[1])
    np.testing.assert_allclose(urine_clearance(d, pd.Series([1.0, 1.0])), [90, np.nan])


def lipid_checks(early, linked):
    """The adult-use match identifies the formula. It cannot promote a related estimate."""
    rows = {d["result"]["metric"]: d for d in early["new"] if "rwapob" in d["raw"]}
    data = read("rwapob.json")
    assert rows.keys() == {d["metric"] for d in data["estimates"] + data["related"]}
    assert not rows.keys() & {k for k, _ in linked}
    assert {k for k, d in rows.items() if d["result"]["decisions"][8]["allow"]} == {7605, 7607}
    assert {k for k, d in rows.items() if "availability" in d["result"]} == {7605}
    for entry in rows.values():
        raw, result = entry["raw"], entry["result"]
        assert raw["parents"] == [v["metric"] for v in raw["inputs"]]
        lp = next(v for v in raw["inputs"] if v["metric"] == 99)
        assert (lp["raw"], lp["unit"]) == (
            (2047, "mg/dL") if "mass_factor" in raw["rwapob"] else (102, "nmol/L")
        )
        assert all(result["decisions"][i]["allow"] for i in range(2, 8))
        if result["decisions"][8]["allow"]:
            assert result["decisions"][8]["doc"] == 78
    for k, parents, raw in [
        (7605, [1235, 99, 98], 12029),
        (7606, [99, 98], 12030),
        (7607, [97, 99, 98], 12031),
    ]:
        assert rows[k]["raw"]["raw"] == raw and rows[k]["raw"]["parents"] == parents
        assert [v["unit"] for v in rows[k]["raw"]["inputs"]] == (
            ["mmol/L"] if len(parents) == 3 else []
        ) + ["nmol/L", "mg/dL"]
    assert len({(d["year"], d.get("tg"), d.get("mass_factor")) for d in data["estimates"]}) == len(
        data["estimates"]
    )
    current = rows[7605]["result"]
    assert current["definition"].startswith("11.65 × TG + 0.215 × Lp(a) + 0.736 × ApoB.")
    assert rows[7606]["result"]["definition"].startswith("(20 × ApoB + 6 × Lp(a)) / 20.")
    assert current["decisions"][9]["source"] == "https://doi.org/10.1093/eurjpc/zwag547"
    availability = current["availability"]
    assert all(not r["available"] and r["total"] == 0 for r in availability["by_sex"])
    phase1, phase2 = availability["nhanes_iii"]["by_phase"]
    assert phase1[0] > 0 == phase2[0] and phase1[1] == 0 < phase2[1]
    assert {r["raw"]: r["choices"][0]["metric"] for r in early["aliases"]} == {
        12044: 1235,
        12045: 97,
        12046: 99,
        12047: 7615,
    }


def selection_checks(early, r):
    assert set(early["active_sources"]) == ACTIVE and len(ACTIVE) == 101
    assert {x["metric"] for x in early["assessments"] if BEACHBODY in x["matched_pages"]} == {447}
    (estimate,) = [x for x in early["new"] if x["raw"]["urls"] == [BEACHBODY]]
    assert estimate["raw"]["parents"] == [447] and estimate["result"]["exit"] == 2
    pairs = {int(k): set(map(tuple, x["pairs"])) for k, x in r["steps"].items()}
    lipid_checks(early, pairs[11])
    devices = {
        row["result"]["metric"]: row["result"]
        for row in early["new"]
        if "device_protocol" in row["raw"]
    }
    assert {k for k, m in devices.items() if m["exit"] == 7} == {7596}
    assert {k for k, m in devices.items() if "availability" in m} == {7593, 7594, 7595}
    assert not devices.keys() & {k for k, _ in pairs[11]}
    for k, m in devices.items():
        assert m["decisions"][2]["allow"]
        if k != 7596:
            assert m["decisions"][8]["doc"] == (73 if k in {7601, 7604} else 24)
        for v in m.get("availability", {}).get("by_sex", []):
            assert not v["available"] and v["total"] == 0 and not v["waves"]
    assert pairs[14] <= pairs[13] <= pairs[12] <= pairs[11]
    cases = {(d["metric"], d["sex"]): d for d in r["comparisons"]}
    from .additional import EXTRA
    from .retests import validate

    retested = validate(r["tests"], {k for k, s in pairs[11]})
    assert pairs[12] == {(k, s) for k, s in pairs[11] if k in retested}
    assert cases.keys() == pairs[13]
    assert pairs[13] - pairs[14] == {
        p for p, d in cases.items() if d["first"]["verdict"] in ("opposite", "unavailable")
    }
    for which in ("first", "repeat"):
        assert cases[447, 1][which]["verdict"] == "opposite"
        assert (1064, 1) not in pairs[12]
        assert cases[119, 2][which]["verdict"] == "aligned"
        assert cases[7080, 2][which]["verdict"] == "opposite"
        assert cases[7080, 2][which]["parts"][1]["conflicts"] == 2214
    assert (447, 2) not in cases
    assert (9, 2) not in pairs[14] and cases[9, 2]["repeat"]["verdict"] != "opposite"
    assert {(1235, 2), (85, 2), (87, 1), (1125, 1)} <= pairs[14]
    assert {(97, 1), (97, 2)} <= pairs[12] - pairs[13]
    assert not set(MERGES) & {k for k, _ in pairs[11]}
    assert not {93, 1229, 1230} & {k for k, _ in pairs[14]}
    assert r["steps"]["12"]["count"] == [103, 103, 103]
    assert r["steps"]["13"]["count"] == [86, 90, 96]
    assert r["steps"]["14"]["count"] == [48, 51, 56]
    checks = {p: inputs for p, inputs in (combined() | EXTRA).items() if p in pairs[13]}
    assert (len({k for k, _ in checks}), len(checks), sum(map(len, checks.values()))) == (
        39,
        70,
        177,
    )
    assert set(checks) == {p for p, d in cases.items() if "parts" in d["first"]}
    assert set(checks) & pairs[14] == {(k, s) for k in (118, 129, 6628) for s in (1, 2)} | {
        (7074, 1),
        (7088, 2),
    }
    assert {(81, 1), (81, 2), (82, 1), (82, 2)} <= pairs[14]
    assert not {(83, 1), (83, 2), (7235, 1), (7235, 2), (6705, 2)} & pairs[14]
    for pair, vs in checks.items():
        for run in ("first", "repeat"):
            case = cases[pair][run]
            assert tuple(v["input"] for v in case["parts"]) == vs
            veto = any(v["conflicts"] for v in case["parts"])
            assert case["verdict"] == ("opposite" if veto else case["whole"]["verdict"])
        assert cases[pair]["first"]["parts"] == cases[pair]["repeat"]["parts"]
    assert {r["metric"] for r in r["tests"]["rows"]} == {k for k, s in pairs[11]}
    assert {r["metric"] for r in r["tests"]["auxiliary"]} == {
        26,
        558,
        1253,
        7191,
        1277,
        1571,
        1588,
        -10069,
        -10071,
    }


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


def verify(generated=None):
    regressions()
    input_regressions()
    ts = tests()
    cc = atlas.curves()
    # Check the immutable review archive too, including retired comparisons.
    old = {(r["metric"], r["sex"]): r for r in original()}
    geometry(old, {**cc, **archived_curves()})
    assert set(cc) == {p for p, t in ts.items() if t["winning"]}
    bounds = {(r["metric"], r["sex"], r["input"]): r["range"] for r in read("sweeps.json")["rows"]}
    for tag, example in read("illustrations.json").items():
        k, s = map(int, tag.split("-"))
        for u in ("a", "b"):
            for v, x in {**example["st"], example["v"]: example[u]}.items():
                lo, hi = bounds[k, s, v]
                assert lo <= x <= hi
    for row in read("sweeps.json")["rows"] + read("additional-sweeps.json")["rows"]:
        assert row["n"] == cc[row["metric"], row["sex"]]["n"] and row["range"][0] <= row["range"][1]
    early = intake(ts)
    assert compact(early) == compact(read("entry.json"))
    r = build(ts, cc)
    assert compact(r) == compact(read("results.json"))
    selection_checks(early, r)
    hold = read("hold.json" if (HERE / "hold.json").is_file() else "baseline.json")
    assert hold["through"] == r["through"] == 14 and r["edition"] == hold["clock"]
    data = atlas.dataset()
    hazard_checks.verify(ts, cc, data)
    counts = early["counts"] + [r["steps"][str(i)]["count"][2] for i in range(11, 15)]
    assert [row[2] for row in data["guide"]["steps"]] == counts
    raw_ids = {row[0] for row in data["guide"]["raw"]}
    assert all(m[4] in raw_ids for m in data["guide"]["measurements"])
    g = data["guide"]
    assert g["records"].keys() == raw_ids
    catalogue = guide.current().catalogue
    assert catalogue["aliases"] == {2719: 97, 7090: 81, 7055: 6628}
    assert not catalogue["aliases"].keys() & g["paths"].keys()
    for k, target in catalogue["aliases"].items():
        raw = g["redirects"][k]
        assert g["records"][raw][1] == [target]
        assert g["notes"][g["records"][raw][0]][0] == MERGES[k][3]
        assert target in g["paths"]
    assert g["records"][10077][1] == [97]  # Later rediscovery of the VLDL formula.
    for k, m in catalogue["metrics"].items():
        name, raw_id, trail, _ = g["paths"][k]
        assert (name, raw_id) == (m["name"], m["raw"])
        assert len(trail) == min(10, m["exit"])
        assert all(g["notes"][i][0] for i in trail)
        if k in g["extra"]:
            assert all(url.count("#") <= 1 for i in trail for url in g["notes"][i][1:])
    assert {k for k, m in catalogue["metrics"].items() if m["exit"] == 11} == {
        item["k"] for item in data["items"]
    }
    assert all(group in raw_ids for _, group, _, _ in g["grouped"].values())
    assert all(set(r[1]) <= g["paths"].keys() for r in g["records"].values())
    assert 84 in g["records"][9051][1] and 97 in g["records"][9057][1]
    assert 87 in g["records"][9297][1]
    repo = HERE.parents[1]

    def content(path):
        if generated is None:
            return (repo / path).read_text("utf8")
        return generated[path]

    readme = content("README.md")
    assert f"[Interactive Guide]({guide.SITE}#guide)" in readme.splitlines()[2]
    for i, n in enumerate(counts, 1):
        label = f"{n:,}" if i == 1 else f"{n:,} biomarkers"
        path = "inventory/individual" if i == 1 else f"step-{i}/kept"
        assert readme.count(f"[{label}]({guide.SITE}#{path})") == 1, i
    sources = content("docs/recognition.md")
    groups = Counter(m[3] for m in data["guide"]["measurements"] if m[2] > 9)
    assert groups.keys() <= ACTIVE
    for source, n in groups.items():
        assert f"[{n}]({guide.SITE}#step-9/kept?source={source})" in sources, source
    for i in range(11, 15):
        assert {
            (d["k"], s)
            for d in data["items"]
            for s, a in enumerate(d["sexes"], 1)
            if a["stage"] > i
        } == set(map(tuple, r["steps"][str(i)]["pairs"])), i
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
        assert content((HERE / name).resolve().relative_to(repo).as_posix()) == text, name
    atlas.render(data=data)
    assert Path(atlas.BASE / "index.html").stat().st_size > 0
    print("Verified all gates and curves.", r["steps"]["14"]["count"])


if __name__ == "__main__":
    verify()
