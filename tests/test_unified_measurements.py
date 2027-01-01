"""Artificial studies and the published, aggregated measurement audit."""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from lwc.combined import SIDES
from lwc.splits import partition
from studies.reconstruction.age_bias import personal
from studies.reconstruction.database import check_pairing, materialize, read_blocks
from studies.reconstruction.frozen import instrument
from studies.reconstruction.paired import AdjustedPairing
from studies.reconstruction.profiles import Marginal
from studies.reconstruction.transfer_check import joint_r, ks_points, study_test
from studies.reconstruction.unified import (
    Transfer,
    _screen,
    batches,
    bounded_pair,
    derive,
    panels,
    scope,
    study_ids,
)


def cohort():
    i = np.arange(440)
    g = np.random.default_rng(311)
    p = pd.DataFrame(
        dict(
            wave=np.where(i < 220, "A", "III"),
            sex=1,
            age=20 + i % 60,
            exam_age=20 + i % 60,
            weight=1 + i,
        ),
        index=[f"mock-{j}" for j in i],
    )
    p["source"] = p.wave
    p["study"] = study_ids(p)
    p["partition"] = partition(p)
    u = g.normal(size=len(i))
    v = pd.DataFrame(
        {
            9: 70 + 5 * u,
            1239: 25 + 4 * u + g.normal(size=len(i)),
            1253: 80 + g.normal(size=len(i)),
            27: np.nan,
            884: np.nan,
        },
        index=p.index,
    )
    v[118] = 100 * v[1239] / v[1253]
    return p, v, [9, 118, 1239]


def test_all_native_values_and_sources_survive_but_an_entire_missing_panel_is_predicted(tmp_path):
    p, v, keys = cohort()
    v.loc[p.wave.eq("III"), [118, 1239, 1253]] = np.nan
    v.iloc[-1, :] = np.nan
    target = tmp_path / "records"
    counts, coverage = materialize(p, v, keys, target)
    assert counts.people.sum() == counts.complete.sum() == len(p)
    assert counts.individualized.sum() == len(p) - 1
    # The last person's prediction uses age alone. Joint donors still exist.
    assert counts.adjusted.sum() == 220
    assert counts.unnecessary.sum() == 220
    assert counts.fallback.sum() == 0
    original = tmp_path / "original"
    materialize(p, v, keys, original, adjusted=False)
    difference = check_pairing(original, target)
    assert difference["reordered"] == difference["changed_composites"] == 220
    assert coverage.query('wave=="III" and metric==118').individual.item() == 219
    assert pd.read_parquet(target / "people.parquet").equals(p)
    all_indices = []
    pred = np.zeros(len(p))
    for ix, draws in read_blocks(target):
        all_indices.extend(ix)
        np.testing.assert_allclose(draws[118], 100 * draws[1239] / draws[1253])
        pred[ix] = draws[1239].mean(axis=1)
    assert sorted(all_indices) == list(range(len(p)))
    assert np.corrcoef(pred[220:-1], v[9].to_numpy()[220:-1])[0, 1] > 0.8
    np.testing.assert_array_equal(pred[:220].round(9), v[1239].to_numpy()[:220].round(9))


def test_leave_study_out_does_not_fit_hidden_assay_or_infer_unseen_protocol_calibration():
    p, v, keys = cohort()

    def check(x):
        log = []
        ans, _ = study_test(p, x, keys, "III", pairing_log=log)
        assert (
            sum(row["fields"] for row in log) == x.loc[p.wave.eq("III"), scope(keys)].count().sum()
        )
        return next(r for r in ans if r["metric"] == 1239)

    original = check(v)
    # Change every hidden reading together, including development rows and the ratio.
    large = v.copy()
    large.loc[p.wave.eq("III"), 1239] += 300
    large[118] = 100 * large[1239] / large[1253]
    other = check(large)
    assert original["actual"] == other["individual"] == 220
    assert other["width"] == original["width"]
    assert other["baseline"] == original["baseline"]
    assert other["bias"] == pytest.approx(original["bias"] - 300)
    # The study is the only source of the urine panel. No mean substitution.
    v.loc[p.wave.eq("A"), [118, 1239, 1253]] = np.nan
    missing = check(v)
    assert missing["unsupported"] == 220 and missing["individual"] == 0


def test_another_natural_gap_can_prevent_pairing_of_a_hidden_panel():
    p, v, keys = cohort()
    train = p.loc[p.partition.eq("development") & p.wave.eq("A")]
    test = p.loc[p.wave.eq("III")]
    donors = v.loc[train.index].copy()
    donors.loc[train.index[::2], 9] = np.nan
    donors.loc[train.index[1::2], [118, 1253]] = np.nan
    model = Transfer.fit(train, donors, keys)
    hidden = panels(keys)["urine"]
    visible = v.loc[test.index].drop(columns=list(hidden))
    visible.loc[test.index[:10], 9] = np.nan
    pairing = AdjustedPairing(model, train, donors, test, hidden)
    for _ix, g, _ in batches(model, test, visible, keys, hidden=hidden, pairing=pairing):
        np.testing.assert_allclose(g[118], 100 * g[1239] / g[1253])
    log = pairing.audit(test)
    assert log.method.iloc[:10].eq("no_joint_sample").all()
    assert log.method.iloc[10:].eq("adjusted").all()
    assert log.missing_inputs.iloc[:10].eq(3).all()


def test_same_submission_same_profile_distribution_even_if_batch_position_changes():
    p, v, keys = cohort()
    train = p.loc[p.partition.eq("development")]
    donors = v.loc[train.index]
    model = Transfer.fit(train, donors, keys)
    procedures = p.iloc[:3][["wave", "source", "sex"]]
    submitted = v.iloc[:3].copy()
    submitted[[118, 1239, 1253]] = np.nan
    submitted[9] = [63, 72, 63]
    dummy = {"terms": [{"metric": 118, "x": [0, 200], "y": [0, 1]}]}
    result, mode = personal(model, train, donors, procedures, submitted, dummy, steps=4)
    assert (mode == "adjusted").all()
    assert np.isfinite(result).all() and not np.array_equal(result[0], result[1])
    np.testing.assert_equal(result[0], result[2])


def test_no_test_participants_fit_the_model_or_influence_the_rank_scales():
    p, v, keys = cohort()
    with pytest.raises(ValueError, match="development"):
        Transfer.fit(p, v, keys)
    tr = p.partition.eq("development")
    model = Transfer.fit(p[tr], v[tr], keys)
    other = Transfer.fit(p[tr].assign(weight=1), v[tr], keys)
    np.testing.assert_array_equal(model.covariance, other.covariance)
    assert model.laws[1239, "III"] is not model.laws[1239, "ABC"]
    hidden = panels(keys)["urine"]

    def estimates(data):
        return np.concatenate([x[118] for _, x, _ in batches(model, p, data, keys, hidden=hidden)])

    np.testing.assert_array_equal(estimates(v), estimates(v.drop(columns=list(hidden))))


def test_hidden_ingredients_and_formula_validity():
    blocks = panels([53, 7074, 28, 474, 6628, 21, 7088, 127, 128, 129, 972, 1022, 2719])
    assert {53, 7191, 7074} <= blocks["grip"]
    assert {108, 972, 1022} <= blocks["blood_count"]
    assert {26, 27, 21, 28, 474, 6628, 7088} <= blocks["body"]
    assert {127, 128, 129, "transferrin", "uibc"} <= blocks["iron"]
    assert 97 in blocks["lipids"]
    draws = derive(
        "A",
        {97: np.array([100.0, 400.0]), 53: np.array([40.0, 60.0]), 7191: np.array([30.0, 20.0])},
        [2719, 7074],
    )
    np.testing.assert_equal(draws[2719], [20.0, np.nan])
    np.testing.assert_equal(draws[7074], [70.0, 80.0])
    assert not _screen({97: np.array([580.0])}, {97})


def test_conditional_results_count_every_person_once():
    a = np.array([[0.0, 0.0, np.nan, np.nan], [4.0, 4.0, 4.0, 4.0]])
    assert ks_points(np.array([0.0, 4.0]), a) == pytest.approx(0)
    assert ks_points(np.array([0.0, 0.0]), a) == pytest.approx(50)
    assert joint_r(a, a * 2) == pytest.approx(1)


def test_extreme_constraints_preserve_the_data_support():
    law = Marginal.fit(np.arange(6.0, 50.0))
    args = ((7191, 53), [7191], [law], np.array([3.0]), np.array([[0.02]]))
    assert bounded_pair(*args, {53: 5.0}, 128) is None
    result = bounded_pair(*args, {53: 9.0}, 128)
    assert np.all((result >= 6.0) & (result <= 9.0))
    # With two unknown hands the two values must remain in the right order.
    both = bounded_pair(
        (7191, 53), [7191, 53], [law, law], np.array([1.0, -1.0]), np.eye(2), {}, 128
    )
    assert np.all(both[:, 0] <= both[:, 1])


def test_whole_study_audit_counts_every_measurement_once():
    root = Path(__file__).resolve().parents[1] / "studies/reconstruction/transfer"
    people = pd.read_csv(root / "people.csv")
    grid = pd.read_csv(root / "grid.csv")
    hidden = pd.read_csv(root / "measurements.csv")
    by_panel = pd.read_csv(root / "panels.csv")
    summary = pd.read_csv(root / "summary.csv")
    group = ["sex", "study", "wave", "source"]
    counts = ["observed", "calculated", "individual", "age_only", "missing"]
    cells = grid.merge(people[group + ["people"]], on=group, validate="many_to_one", how="left")
    assert cells[counts].sum(axis=1).eq(cells.people).all()
    assert (cells.partial <= cells.individual + cells.age_only + cells.calculated).all()
    assert not cells.duplicated(group + ["metric"]).any()
    assert (people.all_individual <= people.individualized).all()
    assert (people.individualized <= people.complete).all()
    assert (people.individualized + people.age_only_people <= people.people).all()
    for sex in SIDES:
        keys = [item["metric"] for item in instrument(sex)["terms"]]
        rows = cells[cells.sex == sex]
        assert set(rows.metric) == set(scope(keys))
        assert set(rows[rows.role == "marker"].metric) == set(keys)
        assert rows.groupby("metric").people.sum().eq(people[people.sex == sex].people.sum()).all()
    assert hidden.actual.eq(hidden.individual + hidden.unsupported + hidden.age_only).all()
    keys = ["sex", "study", "metric"]
    expected = cells.groupby(keys)["observed"].sum()
    assert hidden.groupby(keys).actual.sum().reindex(expected.index, fill_value=0).equals(expected)
    totals = ["actual", "individual", "age_only", "unsupported"]
    for keys, table in [
        (["sex", "study", "panel"], by_panel),
        (["sex"], summary.query("study == 'All' and panel == 'All'")),
    ]:
        actual = hidden[hidden.role == "marker"].groupby(keys)[totals].sum()
        pd.testing.assert_frame_equal(actual, table.groupby(keys)[totals].sum())
