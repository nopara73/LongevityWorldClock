"""Simultaneous panel checks using artificial measurements."""

from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from lwc.splits import partition
from studies.reconstruction.multiple import (
    METHODS,
    correlations,
    evaluate,
    masks,
    moments,
    verify_inventory,
)
from studies.reconstruction.transfer_check import joint_r
from studies.reconstruction.unified import Transfer, panels


@pytest.mark.parametrize("count", [2, 7, 12, 13])
def test_hide_every_cross_panel_pair_once(count):
    names = list(range(count))
    design = list(masks(names))
    assert sorted(p for g in design for p in combinations(g, 2)) == list(combinations(names, 2))
    if count >= 12:
        assert {sum(k in g for g in design) for k in names} == {4}


def test_joint_correlations_use_the_identical_people_and_applicable_profiles():
    gen = np.random.default_rng(817)
    values = {k: gen.normal(5, 2, (123, 128)) for k in range(6)}
    values[3][::2, 44:] = np.nan
    valid = gen.uniform(size=(123, 6)) > 0.15
    values[4][~valid[:, 4]] = np.nan
    total = sum(
        moments({k: v[ix] for k, v in values.items()}, valid[ix], list(values))
        for ix in np.array_split(np.arange(123), 4)
    )
    result = correlations(total)
    for i, j in combinations(values, 2):
        keep = valid[:, i] & valid[:, j]
        assert total[0, i, j] == keep.sum()
        assert result[i, j] == pytest.approx(joint_r(values[i][keep], values[j][keep]), abs=1e-12)


def test_two_panels_share_one_donor_and_hidden_results_never_train_it():
    gen = np.random.default_rng(4)
    i = np.arange(1500)
    p = pd.DataFrame(
        dict(wave=np.where(i < 1200, "A", "III"), sex=2, age=20 + i % 60, exam_age=20 + i % 60),
        index=[f"case-{j}" for j in i],
    )
    p["source"] = p["study"] = p.wave
    p["partition"] = partition(p)
    u = gen.normal(size=len(p))
    v = pd.DataFrame(
        {
            9: 70 + u,
            94: 55 - 6 * u,
            85: 100 + 5 * u,
            87: 5 + gen.normal(size=len(p)),
            27: np.nan,
            884: np.nan,
        },
        index=p.index,
    )
    keys = [9, 85, 87, 94]
    groups = panels(keys)
    tr = p.loc[p.wave.eq("A") & p.partition.eq("development")]
    test = p[p.wave.eq("III")]
    cases = v.loc[test.index].copy()
    cases.iloc[:10, cases.columns.get_loc(94)] = np.nan

    def compare(donors, hidden):
        model = Transfer.fit(tr, donors, keys)
        rows, _, stats = evaluate(
            model, tr, donors, test, hidden, keys, ("glucose", "lipids"), groups
        )
        assert stats["participants"] == len(test) - 10
        assert len(rows) == 3 and all(r["individual"] == len(test) - 10 for r in rows)
        return pd.DataFrame(rows), stats

    donors = v.loc[tr.index].copy()
    a, counts = compare(donors, cases)
    assert counts["donors"] == len(tr)
    assert a.loc[a.a.eq(85) & a.b.eq(94), "paired"].item() < -0.9
    changed = cases.copy()
    changed[85] = gen.normal(size=len(test))
    changed[87] = gen.normal(size=len(test))
    changed[94] *= 10
    b, _ = compare(donors, changed)
    pd.testing.assert_frame_equal(a[list(METHODS)], b[list(METHODS)])
    assert not a.actual.equals(b.actual)
    donors.loc[donors.index[1::2], 94] = np.nan
    donors.loc[donors.index[::2], 85] = np.nan
    c, counts = compare(donors, cases)
    assert counts["donors"] == 0
    np.testing.assert_array_equal(c.original, c.paired)
    np.testing.assert_array_equal(c.original, c.residual)

    # Independent inventory, without the third (visible) panel.
    rows = a.to_dict("records")
    verify_inventory(test, cases, [85, 87, 94], rows)
    with pytest.raises(ValueError, match="Incomplete"):
        verify_inventory(test, cases, [85, 87, 94], rows[:-1])


def test_no_silent_fallback_or_double_count_in_saved_comparison():
    folder = Path(__file__).resolve().parents[1] / "studies/reconstruction/simultaneous"
    pairs = pd.read_csv(folder / "pairs.csv")
    cross = pairs[pairs.kind.eq("across")].copy()
    cross[["a", "b"]] = np.sort(cross[["a", "b"]].to_numpy(), axis=1)
    assert not cross.duplicated(["sex", "study", "a", "b"]).any()
    assert pairs.observed.eq(pairs.individual + pairs.unsupported + pairs.age_only).all()
    assert pairs.loc[pairs.individual < 10, ["actual", *METHODS]].isna().all().all()
    for m in METHODS[1:]:
        fallback = pairs[pairs.donors.eq(0)]
        np.testing.assert_array_equal(fallback.original, fallback[m])
    table = pd.read_csv(folder / "summary.csv")
    for _, g in table.groupby(["sex", "kind", "scope"]):
        full = g.loc[g.subset == "all"].iloc[0]
        parts = g.loc[g.subset != "all"]
        for k in ("comparisons", "matched", "unestimable", "fallback", "fallback_matched"):
            assert full[k] == parts[k].sum()
        for m in METHODS:
            assert full[m] == pytest.approx(np.average(parts[m], weights=parts.matched), abs=1e-7)
