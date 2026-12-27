"""Check what the test reports, including time windows and hidden inputs."""

from collections import Counter

import pytest

from lwc.backfill import COMPONENTS
from lwc.catalogue import CRITERIA, GATES, POSITION, Decisions, assessment, lookup
from lwc.files import RESULTS, lines, read_json
from lwc.inputs import DIRECT, bill, panel_ids
from lwc.trace import Ledger, public_record


def test_current_condition_and_direction_are_separate_questions():
    _, stages, _, records = assessment()
    history = POSITION["personal_history"]
    trend = POSITION["progression"]
    assert (history, trend, POSITION["behavior"]) == (3, 4, 5)
    past = stages[history - 1] - stages[history]
    change = stages[history] - stages[trend]
    now = stages[trend]
    # Life events, family history and composite inputs are included.
    assert {6827, 6830, 6835, 6953, 7044, 7555, 7559, 7560, 6707, 6509, 162} <= past
    # A present examination or usual pattern can reflect a history.
    assert {6510, 1512, 7043, 6833, 75, 19, 53, 6462} <= now
    assert {78, 6914, 6915, 6916, 7227, 7522, 7523, 7524, 7561, 7562, 7563} <= change
    assert {6581, 6582} <= now
    assert {17, 18, 6467, 7244, 7247, 7251} <= now
    assert {7, 8, 6932, 7538} <= now
    assert past.isdisjoint(records[trend]) and change <= records[trend].keys()
    assert 7043 in stages[trend] - stages[POSITION["behavior"]]
    for stage, stopped in ((history, past), (trend, change)):
        assert all(records[stage][k]["reason"] for k in stopped)
        assert all(stopped.isdisjoint(v) for i, v in records.items() if i > stage)
        for name in ("recognition", "reviews", "linkage", "medicine"):
            assert stopped.isdisjoint(lookup(name))


def test_same_duration_can_give_two_different_quantities():
    ledger = Ledger()
    for raw, target, decision in (
        (10127, 19, "alias"),
        (10179, 7575, "retain"),
        (10180, 7561, "retain"),
        (10183, 7522, "alias"),
    ):
        item = ledger.raw[raw]
        assert item["source"] and item["parent"] in ledger.raw
        (row,) = ledger.quant[raw]
        assert (row["metric"], row["decision"]) == (target, decision)
        result = public_record(ledger.metric(target))
        assert result["decisions"][5]["allow"] == (target in (19, 7575))
    assert public_record(ledger.metric(6953))["exit"] == 4
    assert public_record(ledger.metric(64))["exit"] == 6


def test_training_on_longitudinal_data_does_not_require_a_personal_baseline():
    ledger = Ledger()
    for metric, article in ((6581, "54870"), (6582, "73420")):
        record = public_record(ledger.metric(metric))
        assert record["exit"] == 8
        assert all(record["decisions"][n]["allow"] for n in range(4, 8))
        assert not record["decisions"][8]["allow"]
        assert record["decisions"][5]["source"].endswith(article)


@pytest.mark.parametrize(
    ("metric", "gate"),
    [(19, "personal_history"), (17, "progression"), (7044, "progression"), (7522, "behavior")],
)
def test_omitted_and_premature_judgments_are_rejected(metric, gate):
    primary, stages, _, _ = assessment()
    audit = Decisions(primary)
    row = audit.votes[metric]
    if gate in row:
        del row[gate]
    else:
        row[gate] = audit.votes[7][gate]
    with pytest.raises(ValueError, match="Missing or premature " + gate):
        audit.apply(stages[:2], {})


def test_grouped_members_follow_the_same_order():
    archive = Ledger().grouped
    for row in archive.entries.values():
        if row.get("current"):
            assert set(row["current"]) == {"metric", *GATES[: row["exit"] - 2]}


def test_stopped_measurements_cannot_return_as_model_inputs():
    _, stages, _, _ = assessment()
    removed = stages[2] - stages[4]
    roots = {**{f: k for k, f in DIRECT.items()}, **COMPONENTS}
    tests = read_json(RESULTS / "screening.json")["tests"]
    assert all(t["metric"] not in removed for t in tests)
    for sex in (1, 2):
        inputs = bill(panel_ids(tests, sex))
        assert removed.isdisjoint(roots[f] for f in inputs)
        assert set(inputs).isdisjoint({"prior_grip", "grip_time"})


def test_no_change_to_an_unrelated_screening_decision():
    """Reconcile both new filters against the archived first exclusions."""
    from lwc.editions import aligned
    from lwc.files import ROOT

    obj = read_json(ROOT / "provenance/edition-comparison.json")
    prior = obj["previous"]
    _, stages, _, _ = assessment()
    # Recreate the historical membership before estimate-specific Step 2 identities.
    aliases = read_json(ROOT / "provenance/estimator-aliases.json")["former_aliases"]
    restored = {r["metric"] for r in aliases if r["decision"] == "retain"}
    assert len(restored) == 61 and restored <= stages[1]
    stages = [stages[0], *(step - restored for step in stages[1:])]
    delta = obj["from_previous"]
    old_counts = aligned(prior["counts"])
    assert len(stages) == len(CRITERIA) - 3 == len(delta)
    assert delta[3:5] == [None, None]
    # Restore the historical Step 6 decisions only for this comparison.
    # The sleep fraction already stopped at access in that edition.
    archive = read_json(ROOT / "provenance/sleep-screen.json")
    sleep = {r["metric"] for r in archive["prior_ledger"]}
    linked = {r["metric"] for r in archive["availability"]}
    assert sleep - linked == {7285}
    assert sleep <= stages[4] - stages[5]
    access = read_json(ROOT / "provenance/access-screen.json")
    before_access = {
        7: {r["metric"] for r in access["prior_ledger"]},
        8: {r["metric"] for r in access["recognition"] if r["allow"]},
        9: {r["metric"] for r in access["availability"]},
    }
    assert before_access[9] < before_access[8] < before_access[7] <= stages[6] - stages[7]
    stopped = stages[2] - stages[4]
    for i, verdict in enumerate(delta):
        if verdict is None:
            continue
        a, b = set(verdict["added"]), set(verdict["removed"])
        historical = stages[i] | (linked if i >= 7 else sleep if i >= 5 else set())
        historical |= before_access.get(i, set())
        assert len(historical) == obj["current"]["counts"][i]
        assert len(historical) - len(a) + len(b) == old_counts[i]
        assert a <= historical and not historical & b
        if i > 4:
            assert not a and b <= stopped
    assert not delta[0]["removed"]
    additions = set(delta[0]["added"])
    assert additions <= {r["raw"] for r in lines("inventory") if r.get("parent")}
    entries = {t["entry"] for t in aliases}
    actions = Counter(
        "alias" if t["entry"] in entries else t["decision"]
        for t in lines("quantification")
        if t["raw"] in additions
    )
    assert actions["retain"] == len(delta[1]["added"])
    assert actions.total() == len(additions) == actions["retain"] + actions["alias"]
