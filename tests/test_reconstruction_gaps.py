from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from studies.reconstruction.gaps import products, replicate_indices


def test_compare_only_joint_observations_and_center_within_wave():
    # The two visible terms have different denominators for the same target.
    a = np.array([[0.0, 1, 3], [1, 0, 5], [2, 2, 8], [3, 1, 6], [2, 0, 4], [2, 2, 7]])
    wave = np.repeat(["I", "J"], 3)
    seen = np.tile([True, True, False], (6, 1))
    seen[0, 0] = False
    hidden = np.tile([False, False, True], (6, 1))
    hidden[4, 2] = False
    z = a**2
    estimate = a / 2
    estimate[wave == "J"] += 10
    expected = np.zeros((2, 2))
    for j in (0, 1):
        for w in ("I", "J"):
            use = (wave == w) & seen[:, j] & hidden[:, 2]
            x = a[use, j] - a[use, j].mean()
            raw = z[use, j] - z[use, j].mean()
            linear = raw * (raw @ x) / (raw @ raw) if raw.any() else np.zeros_like(x)
            for i, value in enumerate((a, estimate)):
                expected[i] += np.array([x, linear]) @ value[use, 2]
    np.testing.assert_allclose(products(seen, hidden, a, estimate, wave, z), expected)
    np.testing.assert_allclose(expected[0], 2 * expected[1])
    with pytest.raises(ValueError, match="Overlapping"):
        products(seen, seen, a, estimate, wave)


def test_sampling_units_are_replicated_as_blocks():
    design = pd.DataFrame(dict(wave=["I"] * 3 + ["J"] * 2, stratum=1, psu=[1, 2, 1, 1, 2]))
    (a, b), (c, d) = replicate_indices(design)
    assert sorted(a) == [0, 0, 2, 2, 3, 4] and sorted(b) == [1, 1, 3, 4]
    assert sorted(c) == [0, 1, 2, 3, 3] and sorted(d) == [0, 1, 2, 4, 4]


def test_all_attributions_reconcile_to_the_original_comparisons():
    folder = Path(__file__).resolve().parents[1] / "studies/reconstruction/adjusted"
    groups = pd.read_csv(folder / "score-gaps.csv")
    terms = pd.read_csv(folder / "attribution.csv")
    real = pd.read_csv(folder / "reveal.csv").query("sample == 'personal'")
    prior = real.set_index(["sex", "group"]).people
    np.testing.assert_allclose(groups.revealed + groups.remaining, groups.change, atol=1e-9)
    for row in groups.itertuples():
        assert prior[row.sex, row.group] == row.people
    for (sex, group), frame in terms.groupby(["sex", "group"]):
        row = groups[(groups.sex == sex) & (groups.group == group)].iloc[0]
        assert frame.slope.sum() == pytest.approx(row.excess_slope)
        assert frame.loc[frame.metric.notna(), "slope"].sum() == pytest.approx(row.revealed_slope)
