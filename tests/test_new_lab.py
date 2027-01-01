from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from studies.reconstruction.alternatives import Mixture, simulate
from studies.reconstruction.new_lab import outside, record_path, select_blocks
from studies.reconstruction.profiles import Marginal
from studies.reconstruction.unified import Transfer


def test_hold_out_wave_and_source_even_when_labels_differ():
    train = pd.DataFrame(
        dict(wave=["A", "B", "G", "H"], source=["a", "h", "g", "h2"], partition="development")
    )
    people = pd.DataFrame(dict(wave=["H"], source=["h"]), index=[25])
    assert outside(train, people).index.tolist() == [0, 2]
    assert select_blocks(train).tolist() == ["other", "other", "continuous", "continuous"]
    with pytest.raises(ValueError):
        outside(train, people.reset_index(drop=True))


def test_candidate_fits_keep_the_development_choices_and_separate_files(tmp_path):
    for sex, k in ((1, 3), (2, 5)):
        base = record_path(tmp_path, "third", sex, 2)
        candidate = record_path(tmp_path, "third", sex, k)
        assert candidate != base
        with pytest.raises(ValueError):
            record_path(tmp_path, "third", sex, 8 - k)


def test_no_local_readings_keeps_mixture_and_individual_scores_independent():
    train = pd.DataFrame(dict(sex=1, exam_age=[20, 40, 60], partition="development"))
    donors = pd.DataFrame({7: [100.0, 120.0, 140.0], 9: [55.0, 65.0, 75.0]})
    laws = {(k, "ref"): Marginal.fit(donors[k].to_numpy()) for k in donors}
    model = Transfer(
        [7, 9],
        [7, 9],
        laws,
        {7: "ref", 9: "ref"},
        np.eye(2),
        np.zeros((60, 2)),
        np.ones((2, 2)),
        np.zeros(2),
    )
    mix = Mixture(
        np.array([0.5, 0.5]), np.array([[-1.0, -1.0], [1.0, 1.0]]), np.stack([np.eye(2)] * 2)
    )
    people = pd.DataFrame(
        dict(wave=["other"] * 3, source="ref", sex=1, exam_age=[50, 60, 70]), index=[5, 7, 9]
    )
    masked = pd.DataFrame({7: [np.nan, 100.0, 140.0], 9: [55.0, 65.0, 75.0]}, index=people.index)
    clock = {"terms": [{"metric": k, "x": [0.0, 200.0], "y": [0.0, 200.0]} for k in (7, 9)]}
    table = SimpleNamespace(years=np.arange(300), first_tick=0, ticks_per_score=1, slope=1)

    def predict(p, x):
        a, b, n, local = simulate(
            model,
            train,
            donors,
            p,
            x,
            x,
            clock,
            table,
            None,
            None,
            mix,
            None,
            tilt=False,
            use_local=False,
        )
        assert not len(local) and (n == 2048).all()
        return a[0, 0, 0], b[0, 0, 0]

    single = predict(people.iloc[:1], masked.iloc[:1])
    np.testing.assert_allclose(predict(people, masked), single)
    # A different personal age and arbitrary readings from peers must have no effect.
    masked.iloc[1:, :] = 999.0
    np.testing.assert_allclose(predict(people.assign(exam_age=30), masked), single)
    masked.iloc[0, 1] = 75.0
    assert predict(people, masked)[1] > single[1]


def test_new_lab_results_account_for_everyone_and_keep_common_groups():
    folder = Path(__file__).resolve().parents[1] / "studies/reconstruction/adjusted"
    joined = pd.read_csv(folder / "new-lab.csv")
    counts = pd.read_csv(folder / "new-lab-coverage.csv")
    splits = pd.read_csv(folder / "new-lab-splits.csv")
    for sample, expected in [("personal", 9942), ("paired", 4195)]:
        assert splits[splits["sample"] == sample].participants.sum() == expected
    for (sample, sex), block in counts.groupby(["sample", "sex"]):
        assert set(block.method) == {"outside", "local", "original"}
        parts = splits[(splits["sample"] == sample) & (splits.sex == sex)]
        assert block.eligible.eq(parts.participants.sum()).all()
        assert block.common.eq(parts.participants.sum() - parts.unscorable.sum()).all()
        np.testing.assert_allclose(block.predicted / block.measured, block.recovery)
    for _, part in joined.query("groups!='regrouped' and target=='fixed'").groupby(
        ["sample", "sex", "groups", "group"]
    ):
        assert part.people.nunique() == part.richer.nunique() == 1


def test_new_lab_component_comparison_preserves_cases_and_targets():
    folder = Path(__file__).resolve().parents[1] / "studies/reconstruction/adjusted"
    joined = pd.read_csv(folder / "new-lab-cv.csv")
    counts = pd.read_csv(folder / "new-lab-cv-coverage.csv")
    splits = pd.read_csv(folder / "new-lab-cv-splits.csv")
    original = pd.read_csv(folder / "new-lab-splits.csv")
    pd.testing.assert_frame_equal(splits[original.columns], original)
    for (sample, sex), block in counts.groupby(["sample", "sex"]):
        methods = block.set_index("method")
        assert methods.loc["outside", "components"] == 2
        assert methods.loc["outside_cv", "components"] == (3 if sex == "men" else 5)
        parts = splits[(splits["sample"] == sample) & (splits.sex == sex)]
        assert block.eligible.eq(parts.participants.sum()).all()
        assert methods.loc["outside_cv", "unscorable"] == parts.cv_unscorable.sum()
        assert methods.loc["outside", "unscorable"] == parts.unscorable.sum()
        assert block.no_predictors.eq(parts.no_partial_predictors.sum()).all()
        assert block.common.nunique() == block.measured.nunique() == 1
        assert (block.common <= block.eligible - block.unscorable).all()
        np.testing.assert_allclose(block.predicted / block.measured, block.recovery)
        rows = joined[(joined["sample"] == sample) & (joined.sex == sex)]
        all_people = rows.query("groups == 'original_all' and group == 'all' and target == 'fixed'")
        assert set(all_people.method) == set(block.method)
        assert all_people.people.eq(block.common.iloc[0]).all()
        assert all_people.no_predictors.eq(block.common_no_predictors.iloc[0]).all()
        for _, same in rows.query("groups != 'regrouped' and target == 'fixed'").groupby(
            ["groups", "group"]
        ):
            assert same.people.nunique() == same.richer.nunique() == 1
            assert same.loc[same.method == "outside", "mae_difference"].item() == 0
