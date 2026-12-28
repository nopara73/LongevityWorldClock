"""Tests of the screening supplement, with no fitting or scoring of a clock."""

import json
import os
from dataclasses import replace

import numpy as np
import pytest

from research.audit import direct
from research.calibrate import artificial, null_marker
from research.cohort import Frame
from research.fit import Design, Set, Unsupported, bend, limits
from research.implications import implications, shape
from research.medical import ICON, agreement, check_batches, evaluate, judgments
from research.permutations import (
    age_residuals,
    allocation,
    exchange_sets,
    randomizations,
    refit,
    shuffled,
)
from research.plain import description
from research.results import bh
from research.review import (
    EFFORT,
    MODEL,
    QUESTION,
    answer,
    combine,
    expand,
    on_curve,
    payload,
    plan,
)
from research.search import collect, null_summary, search

compiled = pytest.mark.skipif(
    not os.getenv("LWC_REFIT"), reason="Set LWC_REFIT to test the native permutation kernel"
)


def example():
    # Two studies with distinct follow-up and unequal cluster sizes.
    # All three two-person units are interchangeable, the three-person
    # unit is unmatched. Singletons can move between studies too.
    rng = np.random.default_rng(99)
    unit = np.repeat(np.arange(6), [2, 1, 3, 2, 1, 2])
    n = unit.size
    wave = np.where(unit < 3, "a", "b")
    return Frame(
        wave,
        np.array([50, 25, 44, 45, 55, 46, 24, 56, 36, 21, 64.0]),
        rng.normal(size=n),
        rng.uniform(0.1, 10, n),
        rng.random(n) < 0.5,
        np.zeros(n, bool),
        np.where(unit < 3, 3, 9),
        unit,
        np.array([0, 0, 0, 1, 1, 1]),
        wave == "a",
    )


def test_common_end_is_independent_of_death():
    f = example()
    f.limit[:6] = [9, 9, 9, 3, 9, 9]
    f.died[:6] = [True, True, False, True, False, True]
    f.time[:6] = [0.5, 7, 7, 1, 8.999, 5]
    f.delayed[5] = True
    cap, known = limits(f)
    np.testing.assert_array_equal(cap[:6], [9, 9, 9, 3, 9, 0])
    np.testing.assert_array_equal(known[:6], [9, 9, 7, 3, 8, 0])
    # A late entry contributes neither a death nor a survivor after its
    # administrative cutoff. A death at the cutoff contributes that month.
    ix = known[:6] >= 7
    np.testing.assert_array_equal(np.minimum(f.time[:6][ix], 7), [0.5, 7, 7, 7])
    assert not (known[3] >= 4)
    assert limits(replace(f, died=~f.died))[0].tolist() == cap.tolist()


def test_derivative_changes_direction_at_most_once():
    x = np.linspace(-1, 2, 3000)
    for knot in [0.05, 0.5, 0.97]:
        d = np.diff(bend(x, knot)) / np.diff(x)
        assert np.min(np.diff(d)) > -1.0e-9
        assert np.isclose(d[0], 0) and np.isclose(d[-1], 1)
        for b, c in [(2, -3), (-3, 5), (1, 2), (-1, -1)]:
            signs = np.sign(b + c * d)
            assert (np.diff(signs) != 0).sum() <= 1


def test_exact_assignments_preserve_vectors_and_cross_studies():
    f = example()
    ix = np.arange(len(f))
    groups = exchange_sets(f, ix, 430)
    count, exact = allocation(groups, 99)
    assert exact and count == 11
    (a,) = randomizations(groups, len(f), 99, 32)
    assert len(np.unique(a, axis=0)) == 12
    assert (f.wave[a] != f.wave).any()
    for row in a:
        np.testing.assert_array_equal(np.sort(row), ix)
        for group in groups:
            for dest in group:
                src = row[dest]
                assert np.unique(f.unit[src]).size == 1
                assert np.all(np.diff(f.age[src]) >= 0)
            if len(group) == 1:
                np.testing.assert_array_equal(row[group], group)
    values, stats = shuffled(f, ix, 99, 430)
    assert stats["between"] > 0 and stats["between"] == stats["cross"]
    assert stats["movable"] == len(f) - 3
    assert stats["exact"]
    np.testing.assert_array_equal(values[0], f.value)
    mean, sd, z = age_residuals(f.age, f.value)
    np.testing.assert_allclose(values, mean + sd * z[a], atol=1e-11)
    # No survival information can influence assignment or the age fit.
    b, _ = shuffled(replace(f, time=f.time[::-1], died=~f.died), ix, 99, 430)
    np.testing.assert_array_equal(values, b)
    # Neither population nor stratum labels determine the exchanges.
    c, _ = shuffled(
        replace(f, wave=np.repeat("one", len(f)), stratum=np.zeros_like(f.stratum)), ix, 99, 430
    )
    np.testing.assert_array_equal(values, c)


def test_age_alone_cannot_earn_credit():
    z = artificial(48)
    rows, _ = collect(replace(z, value=z.age.copy()))
    assert not rows
    rows, _ = collect(replace(z, value=np.full(len(z), 123.0)))
    assert not rows
    assert not search(replace(z, limit=np.zeros(len(z), int)))["tested"]


def test_search_ranks_ties_and_repeats_one_search_per_draw():
    scores = np.array(
        [[8.0, 6.0, 2.0], [7.0, 7.0, 7.0], [1.0, 8.0, 4.0], [1.0, 2.0, 9.0], [-1.0, -1.0, -1.0]]
    )
    d = null_summary(scores)
    assert d["p"] == 3 / 5 and d["empty"] == 1 and d["exceed"] == 2
    assert null_summary(np.ones((21, 1)))["p"] == 1.0
    assert null_summary(np.array([[9.0], [1.0], [4.0]]))["p"] == 1 / 3


def test_bh_has_two_separate_families_and_one_test_for_reversible_scale():
    rows = [
        dict(
            metric=k,
            sex=s,
            p=p,
            draws=999,
            exceed=int(1000 * p) - 1 if p else None,
            exchange={"exact": True},
        )
        for s in (1, 2)
        for k, p in [(53, 0.006 if s == 1 else 0.27), (31, 0.04), (6636, 0.04), (7, None)]
    ]
    bh(rows)
    np.testing.assert_allclose(
        [r["q"] for r in rows], [0.018, 0.06, 0.06, 1.0, 0.405, 0.12, 0.12, 1.0]
    )
    assert sum(r["predicts"] for r in rows) == 1


def case(k=53, s=1):
    x = dict(
        coef=[1, -2],
        knots=[-10.0, 0.0, 10.0],
        cuts=np.linspace(-10.0, 10.0, 9).tolist(),
        covariance=(np.eye(2) * 0.01).tolist(),
        age_knots=[20.0, 80.0],
        age_marker=[50.0, -15.0],
    )
    return dict(
        metric=k,
        sex=s,
        model=x,
        winning=dict(n=100, deaths=12, month=36),
        critical=2.0,
        predicts=True,
        p=0.01,
    )


def local():
    return dict(age=60.0, radius=5, n=88, bounds=[31.0, 51.0], settings=["community"])


def replay(r, verdict):
    info = combine(r["metric"], [on_curve(r, local())])
    sex = "men" if r["sex"] == 1 else "women"

    def fake(req):
        assert req["tools"] == [] and req["tool_choice"] == "none" and not req["store"]
        assert req["model"] == MODEL and req["reasoning"] == {"effort": EFFORT}
        assert not set(req).intersection(
            {"previous_response_id", "conversation", "instructions", "prompt"}
        )
        record = info["description"]
        assert req["input"].startswith(QUESTION + "\n\n") and record in req["input"]
        assert req["input"] == info["input"] and "Context #" in req["input"]
        assert not any(
            x in record.lower() for x in ("clock", "reward", "intervention", "target", "advice")
        )
        assert req["text"]["format"]["schema"]["required"] == [sex]
        assert all(
            a not in record
            for a in ("kgf, age", "age 60", "% interval", "q-value", "p-value", "Verdict")
        )
        return dict(
            id="synthetic-test",
            model=MODEL,
            status="completed",
            output=[
                dict(
                    type="message",
                    content=[
                        dict(
                            type="output_text",
                            text=json.dumps(
                                {
                                    sex: dict(
                                        verdict=verdict,
                                        doc=next(
                                            (
                                                v["doc"]
                                                for v in info["sources"]["additional"]
                                                if v["compare"]
                                            ),
                                            0,
                                        )
                                        if verdict != "silent"
                                        else 0,
                                        reason="Synthetic test of a recorded answer.",
                                    )
                                }
                            ),
                        )
                    ],
                )
            ],
        )

    return expand(answer(info, fake))[r["sex"]]


def test_implications_use_age_and_observed_units_not_medical_expectations():
    r = case()
    i = implications(r, local())
    assert i["age_reference_reading"] == 40 and i["reference_age_years"] == 60
    assert i["sex"] == "Men" and i["unit"] == "kgf"
    assert "rises to 40.0 kgf, then falls" in i["relationship"]
    assert i["comparisons"][0][:2] == [31.0, 50.0]
    assert i["comparisons"][1][2] > 0 and i["comparisons"][2][2] < 0
    assert all(31 <= lo < hi <= 50 and a <= dt <= b for lo, hi, dt, a, b in i["comparisons"])
    assert i == implications(
        dict(r, p=0.7, q=0.8, expected=["range"], decision="Old answer", raw_p=0.20), local()
    )
    assert set(i) == {
        "biomarker",
        "sex",
        "unit",
        "measurement",
        "setting",
        "reference_age_years",
        "follow_up_months",
        "age_reference_reading",
        "relationship",
        "meaning",
        "columns",
        "comparisons",
        "changes",
    }
    r["model"]["coef"] = [-2, 4]
    assert "falls to 40.0 kgf, then rises" in implications(r, local())["relationship"]
    r["model"]["coef"] = [0.0, 0.0]
    assert "stays flat" in implications(r, local())["relationship"]
    r["model"]["coef"] = [-1, 0]
    assert shape(r["model"])["direction"] == "high"
    assert all(pair[2] < 0 for pair in implications(r, local())["comparisons"])


def test_shared_scale_maps_back_to_original_readings_by_sex():
    for sex in [1, 2]:
        r = case(31, sex)
        m = r["model"]
        m.update(knots=[-0.1, 0, 0.1], cuts=np.linspace(-0.1, 0.1, 9), age_marker=[0.5, 0.0])
        facts = dict(local(), bounds=[0.4, 0.6])
        a = implications(r, facts)
        b = implications(dict(r, metric=6636), facts)
        assert b["unit"] == "%" and b["age_reference_reading"] == 24 + 12 * (sex - 1)
        for raw, converted in zip(a["comparisons"][:3], b["comparisons"][:3], strict=True):
            np.testing.assert_allclose(
                converted[:2], 64 + 12 * (sex - 1) - 20 / np.array(raw[:2]), atol=0.001
            )
            assert raw[2:] == converted[2:]


def test_sleep_choices_stop_before_linkage_and_never_enter_the_test_family():
    from lwc.catalogue import assessment, lookup
    from lwc.files import ROOT, read_json
    from research.intake import availability, baseline
    from research.medical import batches
    from research.results import DATA, months

    prior = read_json(ROOT / "provenance/sleep-screen.json")
    changed = {v["metric"] for v in prior["prior_ledger"]}
    assert changed == {71, 73, 75, 6480, 6481, 7066, 7285}
    _, stages, _, evidence = assessment()
    assert changed | {72, 74} <= stages[4] - stages[5]
    assert {76, 77, 80, 2097, 6483, 6484, 7478} <= stages[5]
    assert all(evidence[5][k]["reason"] for k in changed)
    for table in ("recognition", "reviews", "linkage"):
        assert changed.isdisjoint(lookup(table))
    assert changed.isdisjoint(v["metric"] for v in availability())
    reviews = batches()
    for ledger in (baseline(), months(), *reviews):
        assert changed.isdisjoint(k for k, _ in ledger)
    tests = read_json(DATA / "screening.json")["tests"]
    assert changed.isdisjoint(t["metric"] for t in tests)
    expected = read_json(ROOT / "provenance/sleep-review-plan.json")
    # Preserve the two original approvals. Eligibility for a new review is
    # determined by this edition's full, sex-specific mortality screen.
    eligible = {(t["metric"], t["sex"]) for t in tests if t["predicts"]}
    for name, run in zip(("judgments", "repeat"), reviews, strict=True):
        archive = ROOT / "provenance" / f"superseded-step-13-estimates-{name}.jsonl"
        earlier = [json.loads(line) for line in archive.read_text("utf8").splitlines()]
        assert plan(earlier) == expected
        assert {(1454, 2), (7085, 2)} <= {
            (v["metric"], case["sex"]) for v in earlier for case in v["cases"]
        }
        assert set(run) == eligible


def test_exact_result_access_and_ingredient_closure():
    from lwc.backfill import COMPONENTS
    from lwc.catalogue import assessment
    from lwc.files import ROOT, lines, read_json
    from lwc.inputs import DERIVED, DIRECT, ingredients
    from research.records import Evidence

    _, stages, _, _ = assessment()
    before, kept = stages[6:8]
    removed = before - kept
    assert {
        81,
        82,
        83,
        84,
        98,
        7428,
        107,
        6462,
        6932,
        88,
        89,
        7,
        8,
        1021,
        1088,
        7113,
        7118,
        7215,
        7216,
    } <= kept
    assert {1599, 1594, 6629, 1222, 2489, 7430, 1033, 1055, 1091, 1073, 6517, 674} <= removed
    # A component can be ineligible for an earlier reason, such as height.
    # A calculation cannot inherit an unavailable result from a device or a lab.
    field = {v: k for k, v in DIRECT.items()} | COMPONENTS
    for k in kept.intersection(DERIVED):
        assert not {field[name] for name in ingredients(k)} & removed, k
    history = read_json(ROOT / "provenance/access-screen.json")
    changes = {r["metric"] for r in history["prior_ledger"]}
    assert changes <= removed
    info = read_json(ROOT / "research/release.json")
    screen = Evidence(info, info["clock"])
    metrics = screen.early.catalogue["metrics"]
    entered = {k for k, m in metrics.items() if 7 in m["decisions"]}
    passed = {k for k in entered if metrics[k]["decisions"][7]["allow"]}
    assert entered == before | {7564, 7565, 7567, 7568}
    assert passed == kept
    assert all(metrics[k]["exit"] == 7 for k in changes)
    for k in changes:
        route = screen.early.catalogue["routes"][metrics[k]["decisions"][7]["route"]]
        assert route["unverified"] and route["reference"].startswith("https://")
    assert all(
        changes.isdisjoint(r["metric"] for r in lines(label))
        for label in ("recognition", "reviews", "linkage", "medicine")
    )
    assert changes.isdisjoint(screen.register)
    assert all(k not in changes for k, _ in screen.rows)


def test_screening_pin_rejects_clock_changes_and_altered_enrollment(monkeypatch):
    from lwc.files import RESULTS, ROOT, read_json
    from research import publish

    enrollment = read_json(RESULTS / "availability.json")
    removed = read_json(ROOT / "provenance/sleep-screen.json")["availability"]
    monkeypatch.setattr(publish, "git", lambda *args: json.dumps(enrollment + removed))
    catalog = {"results/availability.json", "evidence/decisions.jsonl"}
    publish.check_catalogue("previous", catalog)
    for file in ("results/lock.json", "results/formula-primary-men.json", "evidence/files.json"):
        with pytest.raises(ValueError, match="Clock or unsealed"):
            publish.check_catalogue("previous", catalog | {file})
    enrollment[0]["by_sex"][0]["development"] += 1
    with pytest.raises(ValueError, match="acquisition"):
        publish.check_catalogue("previous", catalog)
    monkeypatch.setattr(publish, "sha256", lambda f: "changed")
    with pytest.raises(ValueError, match="unsealed"):
        publish.check_catalogue("previous", catalog)


def test_sleep_schedule_changes_recorded_sleep_even_with_uninterrupted_nights():
    from lwc.sleep import summarize

    def week(*, weekend=7, late=False, doze=False):
        # Codes 1 and 2 represent wake and sleep. Each night crosses midnight.
        days = {}
        for i in range(1, 9):
            day = np.ones(1440, dtype="uint8")
            day[: (weekend if i > 6 else 7) * 60] = 2
            if not late or i <= 5:
                day[23 * 60 :] = 2
            if doze:
                day[360:380] = 1
            days[i] = day
        return summarize(days)

    regular = week()
    weekend = week(weekend=9)
    assert regular[0] == 480 and weekend[0] == pytest.approx(480 + 240 / 7)
    assert regular[2:5] == [0, 0, 0]
    assert weekend[2] > 0 and weekend[4] == pytest.approx(weekend[2] / 2)
    assert regular[-1] == 100 and weekend[-1] < 100
    assert week(late=True)[3] > 0
    assert week(doze=True)[1] == 20
    assert week(weekend=6, doze=True)[1] < 20


def test_only_accessible_recommendations_enter_either_filter():
    from lwc.files import lines
    from research.accessible import ACTIVE, EXCLUDED, RECHECK, SCOPED, library, revise
    from research.medical import batches

    documents = library()
    assert len(documents) == 99 and EXCLUDED == {13}
    assert {d["doc"] for d in documents} == ACTIVE
    prior = lines("recognition")
    assert {r["metric"] for r in prior if r["doc"] in EXCLUDED} == set(RECHECK)
    for original in prior:
        item = revise(original)
        assert item["doc"] not in EXCLUDED
        if item["allow"]:
            assert item["doc"] in ACTIVE
            if item["doc"] in SCOPED:
                assert item["doc"] == 83 and "table 3" in item["locator"].lower()
    for run in batches():
        for case in run.values():
            src = case["batch"]["sources"]
            for clause in [src["assessment"], *src["additional"]]:
                assert clause["doc"] in ACTIVE
                if clause["doc"] in SCOPED:
                    if clause["doc"] == 83:
                        # The published consensus table is available, but its supplement is not.
                        assert clause == src["assessment"]
                        assert clause["locator"] == "VasCog-NP, table 3, language"
                        assert not clause["compare"]
                    else:
                        assert (
                            clause["doc"] == 25
                            and clause["locator"] == "Life’s Essential 8, scoring table"
                        )


def test_paired_survival_prompt_is_the_entire_input():
    cases = []
    for s, ref, edges in ((1, 57, [47.80, 66]), (2, 60, [50.6, 69.4])):
        r = case(9, s)
        r["model"].update(age_marker=[ref, 0.0], coef=[-1, 0.0])
        cases.append(on_curve(r, dict(local(), bounds=edges)))
    item = combine(9, cases)
    full = payload(item)["input"]
    assert full.startswith("Does any of our 99 sources recommend moving in the opposite direction?")
    assert (
        "Lower resting heart rate was associated with longer survival, down to 48 bpm in men and 51 bpm in women."
        in full
    )
    assert "Context #31" in full and "Context #71" in full
    assert "Supported comparisons" in full
    assert item["question"] == QUESTION
    single = payload(combine(9, cases[1:]))
    assert "in men" not in single["input"] and "51 bpm in women." in single["input"]
    assert single["text"]["format"]["schema"]["required"] == ["women"]
    with pytest.raises(ValueError):
        combine(9, cases[::-1])
    with pytest.raises(ValueError):
        payload(dict(item, input=full + " Please vote yes."))


def test_turns_and_uncertain_arms_are_kept_distinct():
    r = case(100)
    r["model"].update(age_marker=[15.4417, 0.0])
    cl = dict(local(), bounds=[11.255, 18.3])
    facts = implications(r, cl)
    text = description(100, [on_curve(r, cl)])
    assert "longest near 15.4 g/dL in men" in text
    assert "Both lower and higher readings were associated with shorter survival." in text
    assert [a["readings"][-1] for a in facts["changes"]] == [15.442, 15.442]
    assert "uncertain" in description(100, [on_curve(dict(r, critical=400), cl)])
    flat = case()
    flat["model"]["coef"] = [0.0, 0.0]
    assert "did not vary" in description(53, [on_curve(flat, local())])
    p = on_curve(r, cl)
    p["profile"]["resolved"] = [True, False]
    assert "above that value was uncertain" in description(100, [p])
    p["profile"]["kind"] = "trough"
    assert "increase in survival above" in description(100, [p])
    p["profile"]["resolved"] = [True, True]
    assert "shortest near" in description(100, [p])


def test_score_and_age_orders_never_extrapolate_an_example():
    r = case(7483, 2)
    r["model"].update(age_marker=[1.0, 0.0])
    a = implications(r, dict(local(), bounds=[0.0, 3.9]))
    assert all(v in range(4) for row in a["comparisons"] for v in row[:2])
    with pytest.raises(ValueError, match="outside fitted"):
        implications(r, dict(local(), age=90.0))
    with pytest.raises(ValueError, match="No usable"):
        implications(r, dict(local(), bounds=[23, 41]))


@pytest.mark.parametrize("key,kept", [("aligned", True), ("silent", True), ("opposite", False)])
def test_decision_uses_the_isolated_answer_only(key, kept):
    r = case()
    saved = replay(r, key)
    got = evaluate(r, saved)
    assert got["pass13"] is kept and got["judgment"] == key
    mc = evaluate(dict(r, critical_mc=[0.5, 90.0]), saved)
    assert mc["borderline"] and mc["pass13"] is kept
    with pytest.raises(ValueError, match="Changed evidence"):
        evaluate(dict(r, critical=3.2), saved)
    with pytest.raises(ValueError, match="Missing sex-specific"):
        evaluate(dict(r, sex=2), saved)
    with pytest.raises(ValueError, match="Unexpected judgment"):
        evaluate(dict(r, predicts=False), saved)
    assert not evaluate(dict(r, predicts=False), None)["pass13"]


def test_isolation_and_replay_fail_closed(tmp_path):
    r = case()
    saved = replay(r, "silent")
    batch = saved["batch"]
    for field in ("question", "model", "effort", "receipt", "request_sha256", "input"):
        with pytest.raises(ValueError):
            expand(dict(batch, **{field: "altered"}))
    with pytest.raises(ValueError, match="Changed response"):
        evaluate(r, dict(saved, judgment="aligned"))
    second = replay(case(7, 2), "aligned")
    f = tmp_path / "checks.jsonl"
    f.write_text("\n".join(json.dumps(t["batch"]) for t in [saved, second]), encoding="utf8")
    with pytest.raises(ValueError, match="Reused"):
        judgments(f)
    req = combine(r["metric"], batch["cases"])
    with pytest.raises(ValueError, match="tool"):
        answer(req, lambda _: dict(status="completed", output=[dict(type="web_search_call")]))
    with pytest.raises(ValueError, match="unavailable"):
        answer(req, lambda _: dict(status="completed", previous_response_id="not-isolated"))
    with pytest.raises(ValueError, match="Missing or extra"):
        expand(dict(batch, answers={"women": batch["answers"]["men"]}))


def test_one_joint_call_cannot_rescue_either_sex(tmp_path):
    first, second = case(), case(53, 2)
    calls = []
    joint = combine(53, [on_curve(r, local()) for r in [first, second]])

    def fake(req):
        calls.append(req["input"])
        data = {
            "men": {"verdict": "opposite", "doc": 17, "reason": "A."},
            "women": {"verdict": "aligned", "doc": 17, "reason": "B."},
        }
        return dict(
            id="one-request",
            model=MODEL,
            status="completed",
            output=[
                dict(type="message", content=[dict(type="output_text", text=json.dumps(data))])
            ],
        )

    response = answer(joint, fake)
    assert calls == [joint["input"]]
    assert "in men and women" in calls[0] and calls[0].count("survival was longest") == 1
    f = tmp_path / "two.jsonl"
    f.write_text(json.dumps(response), encoding="utf8")
    reviews = judgments(f)
    assert set(reviews) == {(53, 1), (53, 2)}
    assert not evaluate(first, reviews[53, 1])["pass13"]
    assert evaluate(second, reviews[53, 2])["pass13"]
    with pytest.raises(ValueError, match="Duplicate"):
        f.write_text((json.dumps(response) + "\n") * 2, encoding="utf8")
        judgments(f)


def test_primary_controls_selection_and_repeat_only_measures_agreement():
    primary = {(53, 1): replay(case(), "aligned")}
    repeated = replay(case(), "opposite")
    # Distinct synthetic response receipts. Inputs must be identical.
    repeated["batch"]["receipt"] = "1" * 64
    repeat = {(53, 1): repeated}
    lock = plan([primary[53, 1]["batch"]])
    check_batches(primary, repeat, lock)
    assert evaluate(case(), primary[53, 1])["pass13"]
    assert not evaluate(case(), repeat[53, 1])["pass13"]
    assert ICON["aligned"] == "✅" and ICON["opposite"] == "❌"
    with pytest.raises(ValueError, match="Missing or extra"):
        check_batches(primary, {}, lock)
    with pytest.raises(ValueError, match="Reused"):
        check_batches(primary, primary, lock)
    with pytest.raises(ValueError, match="Wrong prompt"):
        check_batches(primary, repeat, dict(lock, passes=["silent"]))
    a = {
        (k, i): {"judgment": v}
        for k, i, v in [(53, 1, "aligned"), (7, 1, "silent"), (8, 2, "opposite")]
    }
    b = {
        (k, i): {"judgment": v}
        for k, i, v in [(53, 1, "aligned"), (7, 1, "aligned"), (8, 2, "aligned")]
    }
    stats = agreement(a, b)
    assert stats["overall"]["total"] == 3 and stats["overall"]["same_verdict"] == 1
    assert stats["overall"]["same_decision"] == 2
    assert stats["men"]["different"] == [[7, 1]] and not stats["men"]["changed"]
    assert stats["women"]["changed"] == [[8, 2]]
    assert stats["men"]["table"]["silent"]["aligned"] == 1


@compiled
def test_full_refit_for_observed_and_shuffled_rows():
    f = null_marker(artificial(338), 834)
    # Survey strata with 1, 2 and many units, including empty domain units.
    f.stratum = np.r_[np.repeat(np.arange(100), 2), np.arange(100, 110), np.repeat(110, 151)]
    ix = np.flatnonzero(limits(f)[0] > 0)
    values, meta = shuffled(f, ix, 8, 45)
    assert meta["between"] > 0 and meta["cross"] == meta["between"]
    scores = refit(f, ix, values)
    assert scores.shape == (9, 48)
    for j in [0, 2, 8]:
        g = replace(f, value=values[j].copy())
        design = Design.make(g)
        # Compare every month. Reuse only the same permutation.
        for t in range(1, 49):
            take = np.flatnonzero(limits(g)[1] >= t)
            try:
                py = Set(g, take).at(g, t, design).row
            except Unsupported:
                assert scores[j, t - 1] == -1
            else:
                np.testing.assert_allclose(py["stat"], scores[j, t - 1], rtol=1.0e-8)
                if t in (7, 21, 30):
                    np.testing.assert_allclose(direct(g, t)["stat"], scores[j, t - 1], rtol=1.0e-8)


@compiled
def test_population_labels_cannot_change_the_pool_or_the_inference():
    f = artificial(365)
    # Five people per cluster in one cohort, four in a second.
    ix = (f.wave == 0) | ((f.wave == 1) & (np.arange(len(f)) % 5 > 0))
    reduced = Frame(**{k: (v if k == "stratum" else v[ix]) for k, v in vars(f).items()})
    out = search(reduced, draws=39, seed=12)
    assert out["winning"] and out["p"] is not None
    assert out["exchange"]["studies"] == 2 and out["exchange"]["between"] == 0
    assert out["exchange"]["crossable"] == 0 and out["exchange"]["moved"] > 0
    # The sampling units that exist are the only restriction. Joining
    # or renaming studies must not turn the same evidence into a pass or fail.
    joined = replace(reduced, wave=np.zeros_like(reduced.wave))
    check = search(joined, draws=39, seed=12)
    assert check["exchange"]["studies"] == 1
    for key in ["winning", "exceed", "p", "critical", "largest"]:
        assert out[key] == check[key]


@compiled
def test_population_differences_are_eligible_signals():
    f = artificial(35)
    rng = np.random.default_rng(40)
    f.value = rng.normal(size=len(f)) + f.wave * 3.0
    f.died[:] = True
    f.time = 1 + 3 * f.wave + rng.uniform(0.0, 1.0, len(f))
    f.limit[:] = 12
    out = search(f, draws=99, seed=125)
    assert out["p"] == 0.01 and out["exchange"]["between"] > 0
    assert out["winning"]["partial"] > 0.65


def test_estimates_with_new_information_have_independent_decisions():
    from lwc.catalogue import replay
    from lwc.files import lines
    from lwc.methods import identity_map, validate_estimators
    from research.intake import baseline

    _, stages, _ = replay()
    groups = lines("estimators")
    readings = {row["metric"] for g in groups for row in g["estimates"]}
    assert readings <= stages[1]
    assert {6636, 6698, 6699, 6706, 116, 7482, 7569, 93, 1224, 1229, 1230} <= readings
    proposals = lines("quantification")
    mapping = identity_map(proposals)
    assert set(mapping).isdisjoint(readings)
    assert mapping[558] == 9 and mapping[6637] == 31
    entries = {r["entry"]: r for r in proposals}
    entry = next(
        i for i, r in entries.items() if r.get("metric") == 6698 and r["decision"] == "retain"
    )
    assert entries[entry]["raw"] == 8446
    with pytest.raises(ValueError, match="merged estimate"):
        validate_estimators(
            {**entries, entry: dict(entries[entry], decision="alias", metric=6636)}, groups
        )
    assert 6698 in stages[8] - stages[9] and 6699 in stages[9]
    linked = baseline()
    assert all((k, s) in linked for k in (93, 1224, 1229, 1230, 7482, 7569) for s in (1, 2))
    assert {6698, 6699}.isdisjoint(k for k, _ in linked)
