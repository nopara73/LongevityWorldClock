"""The reconstruction population consists of the enrolled development participants."""

import numpy as np
import pandas as pd
import pytest
from scipy.special import ndtri

from lwc.splits import partition
from studies.reconstruction.profiles import Reconstruction


def participants():
    i = np.arange(140)
    frame = pd.DataFrame(
        {"sex": 1, "age": 20 + i % 60, "wave": np.where(i % 2, "A", "B"), "weight": i + 1},
        index=[f"synthetic-{j}" for j in i],
    )
    measurements = pd.DataFrame(
        {53: 20.0 + (i * 13) % 23, 106: 12.0 + (i % 5) / 10},
        index=frame.index,
    )
    measurements[7074] = measurements[53] + 10 + (i * 17) % 10
    measurements.loc[i % 7 == 0, 106] = np.nan
    train = partition(frame).eq("development")
    return frame[train], measurements.loc[train, [53, 7074, 106]]


def test_equal_participant_mass_throughout_reconstruction():
    frame, values = participants()
    original = frame.copy()
    fitted = Reconstruction.fit(frame, values)
    pd.testing.assert_frame_equal(frame, original)
    changed = Reconstruction.fit(frame.assign(weight=10.0 ** (frame.age / 4)), values)
    unweighted = Reconstruction.fit(frame.drop(columns="weight"), values)
    for other in [changed, unweighted]:
        for field in ["means", "spread", "prediction", "coupling", "shared"]:
            np.testing.assert_array_equal(getattr(fitted, field), getattr(other, field))
    # The empirical distribution counts each finite observation once, including ties.
    x = np.sort(values[106].dropna().to_numpy())
    ranks = ndtri((np.arange(len(x)) + 0.5) / len(x))
    np.testing.assert_array_equal(fitted.marginals[-1].readings(ranks), x)
    assert fitted.shared[0, 2] == len(x)
    for force in [20.0, 38.0]:
        row = pd.Series({53: force, 7074: np.nan, 106: 12.2})
        profiles, mass = fitted.profiles(row, 45)
        assert len(profiles) > 0
        assert np.all(profiles[:, 0] == force) and np.all(profiles[:, 2] == 12.2)
        assert np.all((profiles[:, 1] >= force) & (profiles[:, 1] <= 2 * force))
        assert np.isclose(mass.sum(), 1) and np.all(mass == 1 / len(mass))
        np.testing.assert_array_equal(profiles, changed.profiles(row, 45)[0])
    complete = values.dropna().iloc[0]
    rows, mass = fitted.profiles(complete, 40)
    np.testing.assert_array_equal(rows[0], complete)
    np.testing.assert_array_equal(mass, [1.0])


def test_reconstruction_rejects_holdouts_and_duplicate_records():
    frame, values = participants()
    with pytest.raises(ValueError, match="development"):
        Reconstruction.fit(frame.assign(wave="J"), values)
    with pytest.raises(ValueError, match="uniquely"):
        Reconstruction.fit(pd.concat([frame, frame]), pd.concat([values, values]))
