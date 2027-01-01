"""The diagnostic may change observations, never the clock or someone's age input."""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from lwc.combined import SIDES, scale, score
from lwc.reference_map import AGES
from studies.reconstruction import consistency
from studies.reconstruction.age_bias import (
    conceal,
    fixed_scores,
    possible_ages,
    reference_change,
    ticks,
    years,
)
from studies.reconstruction.consistency import DRAWS, STEPS, estimates, outer_indices, reveal_frames
from studies.reconstruction.frozen import instrument
from studies.reconstruction.profiles import Marginal
from studies.reconstruction.reveal import margin, summaries
from studies.reconstruction.unified import Transfer
from studies.reconstruction.validation import published


def test_simulated_reveal_preserves_real_values_and_natural_gaps():
    x = pd.DataFrame({9: [50, 70], 108: np.nan, 1022: np.nan, 53: np.nan})
    reveal = x.isna()
    reveal[53] = False
    v = np.full((2, 2, 4), np.nan)
    v[:, :, 1:3] = [[[5, 40], [8, 30]], [[4, 20], [7, 50]]]
    result = reveal_frames(x, reveal, v)
    assert result[9].tolist() == [50, 50, 70, 70]
    assert result[53].isna().all()
    np.testing.assert_array_equal(result[[108, 1022]], v[:, :, 1:3].reshape(-1, 2))
    v[0, 0, -1] = 40
    with pytest.raises(ValueError, match="disclosure"):
        reveal_frames(x, reveal, v)


def test_draws_preserve_joint_rows_and_ignore_inapplicable_profiles():
    valid = np.zeros((2, STEPS * 2), bool)
    valid[0, ::2] = True
    valid[1, 3] = True
    idx = outer_indices(valid, np.random.default_rng(3))
    np.testing.assert_array_equal(idx[0], np.tile(np.arange(0, STEPS * 2, 2), DRAWS // STEPS))
    assert (idx[1] == 3).all()
    with pytest.raises(ValueError, match="comparable"):
        outer_indices(~np.ones_like(valid), np.random.default_rng(4))


def test_opposite_individual_shifts_do_not_cancel_in_consistency_check():
    partial = np.array([39.0, 41.0])
    real = partial - 1
    ghosts = partial[:, None] + np.array([[2.0, 2.0], [-2.0, -2.0]])
    row = next(estimates(partial, real, ghosts))
    assert row["simulated_change"] == 0
    assert row["individual_rms"] == 2
    assert row["real_minus_simulated"] == -1
    ghosts[0] = [38.0, 40.0]
    # The two independent shifts multiply to -1 for one person, 4 for the other.
    assert next(estimates(partial, real, ghosts))["individual_mean_square"] == 1.5


def test_partial_age_blocks_integrate_to_the_full_grid(monkeypatch):
    # Exhaustively enumerate the probes on a small grid. The high-score
    # block has just one usable profile, the other three have four each.
    n = 4
    monkeypatch.setattr(consistency, "STEPS", n)
    monkeypatch.setattr(consistency, "NODES", n)
    clock = instrument("women")
    locked = scale(clock)
    grid = np.repeat(np.linspace(*ticks(locked)[[0, -1]], n)[:, None], n, axis=1)
    grid[-1, 1:] = np.nan
    probes = iter([np.repeat(np.arange(n), n), np.tile(np.arange(n), n)])

    class Enumerate:
        def integers(self, high, size):
            assert high == n and size == n**2
            return next(probes)

    def block(*args, positions):
        return grid[positions], None

    def full(model, train, donors, proc, raw, clock):
        return np.tile(grid.ravel(), (len(proc), 1)), None

    monkeypatch.setattr(consistency, "reconstruct", block)
    monkeypatch.setattr(consistency, "personal", full)
    monkeypatch.setattr(consistency, "possible_ages", lambda *args: np.zeros((n * n, n)))
    proc = pd.DataFrame(dict(exam_age=np.zeros(n * n)))
    scores, exact = consistency.predict(None, proc, None, proc, proc, clock, Enumerate())
    assert exact == n - 1
    assert np.mean(scores) == pytest.approx(np.nanmean(years(locked, grid)))


def test_reveal_selects_by_partial_result_and_keeps_extreme_reveals():
    partial = np.array([39.5, 40.5, 44.9, 45, 80])
    restored = np.array([50, 32, 85, 40, 39])
    rows = {r["group"]: r for r in summaries(partial, restored)}
    assert rows["rounds to 40"]["change"] == 10.5
    assert rows["35 to under 45"]["people"] == 3
    assert rows["35 to under 45"]["restored"] == pytest.approx((50 + 32 + 85) / 3)
    assert rows["below 80"]["slope"] == pytest.approx(np.polyfit(partial[:4], restored[:4], 1)[0])


def test_reveal_uncertainty_keeps_both_psus_even_when_one_has_no_member_in_band():
    design = pd.DataFrame(dict(wave=["I", "I", "J", "J"], stratum=[1] * 4, psu=[1, 2, 1, 2]))
    x = np.array([39.0, 60.0, 41.0, 70.0])
    estimates = {r["group"]: r for r in summaries(x, x + [2, 0, -2, 0], design)}
    row = estimates["35 to under 45"]
    # One selected person per wave, opposite changes. Two independent contrasts.
    assert row["change"] == 0
    assert row["change_high"] == pytest.approx(4.30265273 * np.sqrt(2))
    with pytest.raises(ValueError, match="paired sampling units"):
        margin(design.iloc[:3], np.zeros(3))


@pytest.mark.parametrize("side", SIDES)
def test_unchanged_calculator_and_projection(side):
    clock = instrument(side)
    raw = np.array([t["x"][len(t["x"]) // 2] for t in clock["terms"]])
    values = {t["metric"]: np.array([x]) for t, x in zip(clock["terms"], raw, strict=True)}
    np.testing.assert_allclose(fixed_scores(clock, values), published(clock, raw[None, :]))
    readings = {"grip": 34.0, "a1c": 5.3}
    partial = np.full_like(raw, np.nan)
    for j, t in enumerate(clock["terms"]):
        if t["inputs"] == ["grip"]:
            partial[j] = 34
        if t["inputs"] == ["a1c"]:
            partial[j] = 5.3
    exact = score(clock, readings, draws=0)
    np.testing.assert_allclose(published(clock, partial[None, :]), exact["score"])
    table = scale(clock)
    x = ticks(table)
    s = np.r_[x[0] - 0.02, x[::200] + 0.0001, x[-1] + 0.06]
    np.testing.assert_allclose(years(table, s), [table(float(k)) for k in s], atol=1e-10)


def test_reference_mass_and_direction():
    table = scale(instrument("men"))
    # At every age one person is below the probe and one is above. One
    # missing draw must not give the second person twice as much weight.
    age = np.repeat(AGES, 2)
    before = np.tile([[0.1, np.nan], [0.3, 0.3]], (len(AGES), 1))
    same = before.copy()
    same[::2, 1] = 0.1
    _, delta = reference_change(table, age, before, same)
    np.testing.assert_allclose(delta, 0, atol=1e-10)
    same[age == 50] = 0.3
    _, delta = reference_change(table, age, before, same)
    assert np.interp(0.2, ticks(table), delta) == pytest.approx(-0.5)


def test_age_integration_uses_likelihood_and_empirical_mass_only():
    p = pd.DataFrame(dict(sex=[1, 1, 1], wave="A", source="A"))
    law = Marginal.fit(np.arange(1.0, 101.0))
    from studies.reconstruction.inputs import label

    model = Transfer(
        [9],
        [9],
        {label("A", "A", 9): law},
        {},
        np.eye(1),
        np.linspace(-1, 1, 60)[:, None],
        np.ones((1, 1)),
        np.zeros(1),
    )
    v = pd.DataFrame({9: [np.nan, 1.0, 100.0]})
    prior = np.array([20, 20, 20, 79])
    ages = possible_ages(model, prior, p, v, 100)
    assert (ages[0] == 20).sum() == 75
    assert ages[1].mean() < ages[0].mean() < ages[2].mean()
    with pytest.raises(ValueError, match="only sex"):
        possible_ages(model, prior, p.assign(exam_age=45), v, 100)


def test_joint_ingredients_hidden_even_when_only_one_term_is_usable():
    v = pd.DataFrame(np.ones((60, 7)), columns=[118, 1239, 1253, 28, 474, 6628, 27])
    masked, n = conceal(v, [118, 6628], 456)
    assert (n == 2).all()
    assert masked[118].isna().equals(masked[1239].isna())
    assert masked[118].isna().equals(masked[1253].isna())
    assert masked[6628].isna().equals(masked[27].isna())
    assert masked[6628].isna().equals(masked[28].isna())
    assert masked[6628].isna().equals(masked[474].isna())
    assert masked[6628].isna().equals(masked[118].notna())


def test_public_diagnostics_reconcile_to_the_database():
    folder = Path(__file__).resolve().parents[1] / "studies/reconstruction/adjusted"
    people = pd.read_csv(folder / "people.csv")
    evidence = pd.read_csv(folder / "support.csv")
    routes = pd.read_csv(folder / "routes.csv")
    samples = pd.read_csv(folder / "samples.csv").set_index("sex")
    labels = ["sex", "sample", "group"]
    real = pd.read_csv(folder / "reveal.csv").set_index(labels)
    simulated = pd.read_csv(folder / "consistency.csv").set_index(labels)
    pd.testing.assert_index_equal(real.index, simulated.index)
    assert simulated.people.equals(real.people)
    assert simulated.simulations.eq(DRAWS * real.people).all()
    np.testing.assert_allclose(simulated.real_change, real.change)
    np.testing.assert_allclose(
        simulated.real_minus_simulated, real.change - simulated.simulated_change, atol=1e-6
    )
    years = pd.read_csv(folder / "years.csv")
    results = pd.read_csv(folder / "summary.csv").query("study=='All' and panel=='All'")
    assert people.people.eq(people.adjusted + people.unnecessary + people.fallback).all()
    assert evidence.people.eq(
        evidence.drop(columns=["sex", "partition", "people"]).sum(axis=1)
    ).all()
    for field in ("people", "adjusted", "unnecessary"):
        assert people.groupby("sex")[field].sum().equals(evidence.groupby("sex")[field].sum())
    assert routes.groupby("sex").markers.sum().equals(results.set_index("sex").actual)
    assert samples.total.equals(evidence.query("partition=='later'").set_index("sex").people)
    assert samples.paired_total.equals(
        evidence.query("partition=='audit'").set_index("sex").adjusted
    )
    for row in years.query("group=='all'").itertuples():
        size = "paired_compared" if row.scenario == "paired_audit" else "compared"
        assert row.people == samples.loc[row.sex, size]
        assert row.after - row.before == pytest.approx(row.bias, abs=1e-5)
        assert abs(row.bias) <= row.mean_absolute
