"""Held-out Step 20 checks with synthetic profiles."""

import numpy as np
import pandas as pd
import pytest

from lwc.combined import SIDES, observations, score
from paper.composition import example
from studies.reconstruction.frozen import instrument
from studies.reconstruction.joint import Profiles
from studies.reconstruction.validation import expected, published, visibility


@pytest.mark.parametrize("side", SIDES)
def test_held_out_comparator_is_the_published_equation(side):
    model = instrument(side)
    full = example(model)
    records = [
        full,
        {"grip": full["grip"]},
        {k: full[k] for k in ("urine_albumin", "urine_creatinine", "arm", "triceps", "a1c")},
        {k: full[k] for k in ("hct", "urine_albumin", "iron", "tibc")},
    ]
    raw = np.stack([observations(model, row) for row in records])
    actual = published(model, raw)
    np.testing.assert_allclose(
        actual, [score(model, row, draws=0)["score"] for row in records], atol=1.0e-12, rtol=0
    )


def test_masking_is_nested_and_keeps_shared_ingredients_together():
    frame = pd.DataFrame(np.ones((12, 9)), columns=[7, 8, 1239, 118, 53, 7074, 127, 128, 129])
    frame.iloc[-1, 0:2] = np.nan
    masks = [m for _, m in visibility(frame, 1)]
    assert masks[0][-1].sum() == 7
    for hidden, m in enumerate(masks):
        for group in ([0, 1], [2, 3], [4, 5], [6, 7, 8]):
            assert (m[:, group] == m[:, group[:1]]).all()
        assert (m[:-1, [0, 2, 4, 6]].sum(axis=1) == 4 - hidden).all()
        if hidden:
            assert not m[-1].any() and not (m & ~masks[hidden - 1]).any()


def test_partial_scores_integrate_after_applying_curves():
    class Joint:
        def personal(self, row, *, wave):
            assert wave == "A" and list(row.index.get_level_values(0)) == [1239, 118]
            assert row.iloc[0] == 6 and np.isnan(row.iloc[1])
            return Profiles(
                row.index,
                row.notna().to_numpy(),
                np.array([[6.0, 3.0], [6.0, 12.0]]),
                np.array([0.75, 0.25]),
            )

    # A nonlinear curve distinguishes averaging scores from scoring an averaged reading.
    curve = {118: ([3, 6, 12], [1, 0, 5])}
    result = expected(Joint(), "A", "A", (1239,), [6], (118,), curve)
    assert result[118] == 2.0


def test_validation_comparisons_use_the_whole_panel_and_identical_samples():
    import json

    from lwc.combined import HERE, SEL
    from lwc.files import sha256

    results = json.loads(
        (HERE.parent / "reconstruction/validation.json").read_text(encoding="utf8")
    )
    for result, side in zip(results, SIDES, strict=True):
        assert result["sex"] == side
        for name, digest in result["hashes"].items():
            base = SEL if name == "curves.jsonl" else HERE.parent / "reconstruction/baseline"
            assert digest == sha256(base / name)
        keys = [r["metric"] for r in result["terms"]]
        assert keys == [r["metric"] for r in instrument(side)["terms"]]
        assert all(r["pairs"] > 0 for r in result["terms"])
        for sample in result["tests"]:
            main = sample["comparison"]
            sub = sample["masking"]
            coverage = sample["coverage"]
            assert (
                main["n"] + coverage["infeasible"] + sample["sample"]["no_supported"]
                == sample["sample"]["n"]
            )
            assert (
                main["n"] * len(keys)
                == coverage["total"]
                == sum(coverage[x] for x in ("measured", "reconstructed", "unlinked"))
            )
            assert sub["n"] <= coverage["four_groups"] <= sample["sample"]["n"]
            assert sub["visible_terms"] == sorted(sub["visible_terms"], reverse=True)
            for run in [main, sub, sample["within_support"]]:
                assert 0 < run["pairs"] <= main["pairs"]
                for contrast, estimate in run["deltas"].items():
                    a, b = contrast.split("-")
                    assert estimate["diff"] == pytest.approx(
                        run["estimates"][a]["c"] - run["estimates"][b]["c"]
                    )
                    assert estimate["lo"] <= estimate["diff"] <= estimate["hi"]
