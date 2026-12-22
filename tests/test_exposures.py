"""Reconcile the exposure revision and keep its measurement boundaries explicit."""

import hashlib
import json

import numpy as np
import pandas as pd
import pytest

from lwc import source
from lwc.catalogue import lookup, replay
from lwc.compare_access import BEHAVIOR, BEHAVIOR_LOCK, LAST, LAST_LOCK, LOCK, PRIOR
from lwc.files import RESULTS, ROOT, read_json, sha256
from lwc.inputs import FIELDS
from lwc.measure import continuous, design_weight
from lwc.score import formula
from lwc.trace import Ledger
from paper.measurements import measurements
from paper.research import catalogue
from paper.study import Study


def test_every_previously_excluded_exposure_is_accounted_for():
    ledger = read_json(ROOT / "provenance/behavior-history.json")
    assert ledger["edition"] == BEHAVIOR
    assert ledger["commit"] == "61914a532eedbffaaf2738a118b18725159bca3d"
    for row in ledger["development"].values():
        assert row["retained"] == pytest.approx((row["c"] - 0.5) / (row["full"] - 0.5))
    # Computed independently from the archived decisions and behavior_exclusions ledgers.
    previous = {k: sorted(v) for k, v in ledger["prior_stops"].items()}
    assert hashlib.sha256(json.dumps(previous, sort_keys=True).encode()).hexdigest() == (
        "bf2096b2fa7a8e25785cb88937793c93f22d8681f6f69b6c57d001034c56162d"
    )
    other = set(previous.pop("other"))
    exposure = {i for group in previous.values() for i in group}
    assert len(exposure) == 556 and not other & exposure
    # The historical bridge and its results must stay frozen.
    past = read_json(ROOT / "provenance/behavior-comparison.json")
    assert past["prior"] == BEHAVIOR and past["prior_lock"] == BEHAVIOR_LOCK
    assert past["current_lock"] == LAST_LOCK
    assert set(ledger["now_behavior"]) == {40, 43, 44, 46, 49, 524}
    assert ledger["aliases"] == {"1459": 1436}
    revised = read_json(ROOT / "provenance/screening-revision.json")
    archived = Ledger()
    _, stages, _ = replay()
    active = stages[2] & exposure
    grouped = archived.grouped.metrics.keys() & exposure
    assert (len(active), len(grouped)) == (153, 403) and active | grouped == exposure
    assert active <= stages[2] - stages[3]
    assert {804, 817, 828, 837} <= set(ledger["external_readings"]) <= active
    assert set(revised["behavior"]["dose"]) <= stages[2] - stages[3]
    assert all(archived.metric(k)["exit"] == 3 for k in grouped)
    assert set(revised["behavior"]["dose_archived"]) <= archived.grouped.metrics.keys()
    assert not {1459} & stages[1] and 1436 in stages[1]
    assert {1512, 1517, 1530, 2125, 2376, 2377, 1488} <= stages[2] - stages[3]
    assert {7, 81, 83, 111, 117} <= stages[3]
    for side in ("men", "women"):
        assert {1512, 2125} <= set(revised["study"]["finalists"][side])
        assert {t["metric"] for t in formula(side)["terms"]}.isdisjoint(exposure)


def test_walk_and_performance_protocols():
    _, stages, _ = replay()
    assert {39, 64, 911, 6472, 942, 943} <= stages[3]
    review = read_json(ROOT / "provenance/screening-revision.json")["behavior"]
    nine = {7132, 7133, 7134, 7198, 47, 6547, 6883, 6953, 6510}
    assert nine == set(review["activity"]) <= stages[2] - stages[3]
    assert {42, 75, 6481, 6550, 7066} == set(review["borderline"]) <= stages[3]
    assert set(review["prior"]) - stages[3] == nine | set(review["dose"])
    assert stages[3] - set(review["prior"]) == {7199, 7200, 7201}
    assert {7197, 40, 43, 44, 46, 49, 524} <= stages[2] - stages[3]
    assert {39, 64, 911} <= stages[7]
    measures = catalogue()["metrics"]
    assert measures[64]["exit"] == measures[39]["exit"] == 8
    assert measures[911]["women"]["mortality"]["pass"]
    assert "usual" in lookup("linkage")[64]["detail"].lower()
    # These synthetic times make the short split appear much faster than the full walk.
    for wave, column in (("A", "MSXWTIME"), ("B", "MSXW20TM")):
        frame = pd.DataFrame(
            {
                "wave": wave,
                "sex": 2,
                "BMXHT": 165.0,
                "BMXWT": 70.0,
                column: [6.096, 0.0, np.nan],
                "MSXW08TM": 1.0,
            }
        )
        readings = {}
        empty = pd.Series(np.nan, index=frame.index)
        continuous(
            frame, readings.__setitem__, lambda k, out=readings, blank=empty: out.get(k, blank)
        )
        np.testing.assert_allclose(readings[64], [1.0, np.nan, np.nan])
        assert readings.get(911, empty).isna().all()


@pytest.mark.parametrize("reverse", [False, True])
def test_hydroxycotinine_never_overwrites_hematocrit(monkeypatch, reverse):
    panels = {
        "COT_J": pd.DataFrame({"LBXHCT": [9.0, 1.0], "LBXCOT": [25.0, 50.0]}, index=[20, 10]),
        "CBC_J": pd.DataFrame({"LBXHCT": [40.0, 41.0]}, index=[10, 20]),
        "PBCD_J": pd.DataFrame({"LBXBCD": [0.4, 0.2], "LBXBPB": [2.0, 1.0]}, index=[20, 10]),
    }
    files = [name + ".xpt" for name in panels]
    panels["DEMO_J"] = pd.DataFrame({"RIDAGEYR": [55, 35]}, index=[10, 20])
    monkeypatch.setattr(source, "xpt", panels.__getitem__)
    monkeypatch.setattr(source, "MANIFEST", files[::-1] if reverse else files)
    frame = source.continuous("J")
    assert frame["LBXHCT"].tolist() == [40.0, 41.0]
    assert frame["LBXCOT"].tolist() == [50.0, 25.0]
    assert frame["LBXBPB"].tolist() == [1.0, 2.0]
    assert frame["LBXBCD"].tolist() == [0.2, 0.4]


def test_metals_use_their_actual_subsamples():
    d = pd.DataFrame(
        {
            "weight": [1.0],
            "lead_weight": [2.0],
            "PBCD_WTSH2YR": [3.0],
            "UM_WTSA2YR": [4.0],
            "UCOT_WTSA2YR": [5.0],
            "L06HM_WTSHM4YR": [6.0],
        }
    )
    assert design_weight(d, "II-1976", 1512).item() == 2
    for k in (1512, 2125, 2145):
        assert design_weight(d, "H", k).item() == design_weight(d, "I", k).item() == 3
        assert design_weight(d, "J", k).item() == 1
    for k in (2475, 1539):
        assert design_weight(d, "B", k).item() == 6 and design_weight(d, "H", k).item() == 4
    assert design_weight(d, "J", 2168).item() == 5


def test_paired_updates_belong_to_this_fit():
    for stem, tag, digest in (("revision", LAST, LAST_LOCK), ("access", PRIOR, LOCK)):
        records = read_json(ROOT / f"provenance/{stem}-comparison.json")
        assert records["prior"] == tag and records["prior_lock"] == digest
        assert records["current_lock"] == sha256(RESULTS / "lock.json")
        for side in ("men", "women"):
            audit = read_json(RESULTS / f"audit-{side}.json")
            for group in ("audit", "later"):
                row = records[side][group]["all"]
                assert 0 < row["pairs"] <= audit[group]["all"]["pairs"]
                assert row["n"] <= audit[group]["all"]["n"]
                c = row["estimates"]
                diff = row["deltas"]["current-prior"]
                assert diff["diff"] == pytest.approx(c["current"]["c"] - c["prior"]["c"])
                assert diff["lo"] < 0 < diff["hi"]
            if stem == "revision":
                assert records[side]["audit"]["both_measured"]["n"] == (
                    1736 if side == "men" else 0
                )


def test_measurement_guide_tracks_the_actual_arrays():
    body = measurements(Study())
    common, women = body.split("| Also needed for women |")
    assert "| Also needed for men |" not in body
    men = ""
    for side, more in (("men", men), ("women", women.split("## Shared")[0])):
        cells = [
            tuple(c.strip() for c in line.split("|")[1:3])
            for line in (common + more).splitlines()
            if line.startswith("| ") and "What to enter" not in line
        ]
        fields = formula(side)["fields"]
        assert sorted(cells) == sorted(FIELDS[k][:2] for k in fields)
        assert (
            f"**{len(fields)} readings**" in common
            if side == "men"
            else f"**{len(fields)}**" in common
        )
