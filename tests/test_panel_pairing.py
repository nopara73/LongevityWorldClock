"""Tests of the isolated panel experiment. No participant files needed."""

from pathlib import Path

import numpy as np
import pandas as pd

from lwc.splits import partition
from studies.reconstruction.paired import donor_ranks, enforce, reorder
from studies.reconstruction.paired_check import compare, overlap
from studies.reconstruction.unified import Transfer, panels


def test_joint_rank_pairing_changes_dependence_only():
    a = np.tile(np.arange(1.0, 129), (3, 1))
    b = a[:, ::-1].copy() + 1
    template = pd.DataFrame({1239: a[0], 1253: a[0]})
    before = {1239: a, 1253: b, 118: 100 * a / b}
    out = reorder(template, np.arange(3), before, "III", [118, 1239])
    np.testing.assert_array_equal(out[1239], a)
    np.testing.assert_array_equal(out[1253], a + 1)
    np.testing.assert_allclose(out[118], 100 * a / (a + 1))
    assert overlap(a, b) == 0
    np.testing.assert_allclose(overlap(np.ones(100), np.ones(100)), 0.05)


def test_ordering_preserves_all_values_even_with_ties():
    g = np.random.default_rng(715)
    lower = g.integers(5, 70, size=(512, 128)).astype(float)
    upper = lower + g.integers(0, 3, size=lower.shape)
    order = g.permuted(lower, axis=1)
    enforce(order, upper, False)
    np.testing.assert_array_equal(np.sort(order, axis=1), np.sort(lower, axis=1))
    assert np.all(order <= upper)
    enforce(order, upper + 1, True)
    assert np.all(order < upper + 1)


def test_hidden_values_cannot_change_donor_templates_or_paired_forecasts():
    i = np.arange(1200)
    p = pd.DataFrame(
        dict(wave=np.where(i < 900, "A", "III"), sex=2, age=20 + i % 60, exam_age=20 + i % 60),
        index=[f"study-{j}" for j in i],
    )
    p["source"] = p["study"] = p.wave
    p["partition"] = partition(p)
    g = np.random.default_rng(918)
    v = pd.DataFrame(
        {
            9: g.normal(70, 10, len(i)),
            85: g.lognormal(4.6, 0.25, len(i)),
            87: g.normal(5.5, 0.6, len(i)),
            27: np.nan,
            884: np.nan,
        },
        index=p.index,
    )
    keys = [9, 85, 87]
    hide = panels(keys)["glucose"]
    train = p[p.wave.eq("A") & p.partition.eq("development")]
    test = p[p.wave.eq("III")]
    donors = v.loc[train.index]
    m = Transfer.fit(train, donors, keys)

    def profiles(data):
        return [
            row["profile_r"]
            for kind, row in compare(train, donors, m, test, data, keys, "glucose", hide)
            if kind == "pairs"
        ]

    actual = v.loc[test.index].copy()
    altered = actual.copy()
    altered[87] = g.normal(size=len(test))
    before = profiles(actual)
    assert len(before) == 3
    assert before == profiles(altered)
    split = donors.copy()
    split.loc[split.index[::2], 85] = np.nan
    split.loc[split.index[1::2], 87] = np.nan
    assert not donor_ranks(m, train, split, hide)


def test_published_comparison_preserves_the_whole_study_benchmark():
    root = Path(__file__).resolve().parents[1] / "studies/reconstruction"
    old = pd.read_csv(root / "transfer" / "correlations.csv")
    table = pd.read_csv(root / "pairing" / "pairs.csv")
    fields = ["sex", "study", "panel", "a", "b"]
    a = old.set_index(fields).sort_index()
    b = table.set_index(fields).sort_index()
    assert a.index.equals(b.index)
    assert a.individual.equals(b.individual)
    np.testing.assert_allclose(a.profile_r, b.original, atol=1e-7, equal_nan=True)
    assert a.observed.equals(b.observed)
    for col in ("paired", "residual"):
        assert b.original.isna().equals(b[col].isna())
        np.testing.assert_allclose(
            b.loc[b.donors == 0, col], b.loc[b.donors == 0, "original"], equal_nan=True
        )
    summary = (
        pd.read_csv(root / "pairing" / "summary.csv")
        .query("scope=='both_terms' and panel=='All'")
        .set_index("sex")
    )
    prior = (
        pd.read_csv(root / "transfer" / "summary.csv")
        .query("study=='All' and panel=='All'")
        .set_index("sex")
    )
    assert summary.pairs.equals(prior.pairs)
    np.testing.assert_allclose(summary.original, prior.correlation_error, atol=1e-7)
