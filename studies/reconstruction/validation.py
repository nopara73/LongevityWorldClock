"""Step 20. Paired comparison of full fixed-curve scores on the original test partitions."""

from pathlib import Path

import numpy as np
import pandas as pd

from lwc.balance import AgeBalance
from lwc.combined import SIDES, grid, missing, standard
from lwc.combined_calibration import gradient_function, measured_calibration
from lwc.profiles.masked import GROUPS
from lwc.rank import compare, pairs
from lwc.reference_draws import conditional
from lwc.shapes import GRID, QUAD
from studies.reconstruction.checks import local, supported
from studies.reconstruction.frozen import instrument
from studies.reconstruction.inputs import bases, calculate, label, parents
from studies.reconstruction.stress import qualified


def measured(people, readings, keys, model):
    """Only comparisons with support for the exact underlying inputs."""
    out = pd.DataFrame(np.nan, index=people.index, columns=keys)
    for _, group in people.groupby(["wave", "source"]):
        wave, source, available, v = qualified(readings, group, keys)
        for k in supported(model, wave, source, available):
            leaves = bases(wave, k)
            use = v[k].notna() & v[list(leaves)].notna().all(axis=1)
            if k in (7, 8) and {7, 8} <= set(available):
                use &= ~(v[8] >= v[7])
            if k == 2719:
                use &= v[97] < 400
            if parents(wave, k) and use.any():
                expected = calculate(wave, k, {j: v.loc[use, j].to_numpy() for j in leaves})
                np.testing.assert_allclose(
                    v.loc[use, k], expected, rtol=0, atol=0.101 if k == 972 else 1.0e-6
                )
            out.loc[use[use].index, k] = v.loc[use, k]
    return out


def calibrate(development, values, r, sex):
    if not development.partition.eq("development").all() or not development.index.equals(
        values.index
    ):
        raise ValueError("Require aligned development records")
    if not values.columns.equals(r.columns) or not r.index.equals(r.columns):
        raise ValueError("Inconsistent term order")
    age = AgeBalance.fit(development.assign(weight=1.0))
    p = pairs(development, weighted=False, adjustment=age)
    fn = gradient_function()
    fits = []
    for k in values:
        y = np.interp(values[k].to_numpy(), *grid(k, sex))
        beta, n = measured_calibration(p, y, np.isfinite(y), fn)
        fits.append((beta, n))
    weights = pd.DataFrame(fits, index=values.columns, columns=["slope", "pairs"])
    weights["discount"] = 1 / r.pow(2).sum(axis=1)
    weights["coefficient"] = weights.slope * weights.discount / weights.discount.sum()
    return age, weights


def visibility(values, sex):
    """One nested order per person. Keep all methods sharing an input in one group."""
    keys = list(values)
    groups = [set(keys) & set(g) for g in GROUPS]
    groups = [g for g in groups if g] + [{k} for k in keys if not any(k in g for g in groups)]
    ix = np.array([next(i for i, g in enumerate(groups) if k in g) for k in keys])
    observed = values.notna().to_numpy()
    available = np.column_stack([observed[:, ix == i].any(1) for i in range(len(groups))])
    n = available.sum(1)
    rng = np.random.default_rng(441772 + sex)
    order = np.argsort(
        np.argsort(np.where(available, rng.random(available.shape), 2.0), axis=1), axis=1
    )
    yield 0, observed
    for quarter in [1, 2, 3]:
        hide = (quarter * n + 2) // 4
        yield quarter, observed & (order[:, ix] >= hide[:, None]) & (n[:, None] >= 4)


def published_terms(model, raw):
    """Contributions from the released equations on the same visible terms."""
    y = np.zeros_like(raw, dtype=float)
    z = np.zeros_like(y)
    terms = [dict(t, x=np.asarray(t["x"]), y=np.asarray(t["y"])) for t in model["terms"]]
    for j, t in enumerate(terms):
        values = raw[:, j]
        keep = np.isfinite(values)
        y[keep, j] = np.interp(values[keep], t["x"], t["y"])
        z[keep, j] = standard(t, values[keep])
    patterns, index = np.unique(np.isfinite(raw), axis=0, return_inverse=True)
    for i, visible in enumerate(patterns):
        rows = np.flatnonzero(index.ravel() == i)
        if not visible.any():
            y[rows] = np.nan
            continue
        unseen = np.flatnonzero(~visible)
        if unseen.size:
            b, _, sd = conditional(np.asarray(model["correlation"]), visible, unseen)
            mu = z[rows][:, visible] @ b
            for k, j in enumerate(unseen):
                y[rows, j] = missing(terms[j], mu[:, k, None] + sd[k] * GRID) @ QUAD
    return y


def published(model, raw):
    return published_terms(model, raw).sum(1)


def experiments(people, x, values, model, sex, part=0, total=1):
    """Build personal scoring inputs without age, event status or follow-up."""
    keys = list(values)
    masks = list(visibility(values, sex))
    for (wave, src), pos in people.groupby(["wave", "source"]).indices.items():
        us = supported(model, wave, src, keys)
        ii = np.array([keys.index(k) for k in us], int)
        leaves = {k: bases(wave, k) for k in us}
        all_inputs = list(dict.fromkeys(b for k in us for b in leaves[k]))
        raw = local(wave, src, all_inputs, x, people.index[pos])
        values0 = values.iloc[pos].to_numpy()
        for depth, mask in masks:
            for j, i in enumerate(pos):
                if i % total != part or not mask[i].any():
                    continue
                seen = tuple(k for k, col in zip(us, ii, strict=True) if mask[i, col])
                lost = tuple(k for k, col in zip(us, ii, strict=True) if not mask[i, col])
                known = tuple(dict.fromkeys(b for k in seen for b in leaves[k]))
                if len(seen) != mask[i].sum():
                    raise ValueError("Unsupported term in comparison")
                if set(known) & {
                    b for k in lost if np.isfinite(values0[j, keys.index(k)]) for b in leaves[k]
                }:
                    raise ValueError("Mask leaks an ingredient")
                vals = raw.iloc[j].reindex(list(known)).to_numpy(float)
                if not np.isfinite(vals).all():
                    raise ValueError("Incomplete submission")
                yield depth, i, wave, src, known, vals, seen, lost


def expected(model, wave, src, known, vals, lost, curves):
    """Integrate each nonlinear term on the same profiles, preserving measured contributions."""
    missing_terms = [k for k in lost if k not in known]
    fields = (*known, *missing_terms)
    labels = pd.MultiIndex.from_tuples([label(wave, src, k) for k in fields])
    row = pd.Series(np.r_[vals, np.full(len(missing_terms), np.nan)], index=labels)
    ghosts = model.personal(row, wave=wave)
    y = {}
    for j, k in enumerate(fields):
        if k in lost:
            y[k] = ghosts.mass @ np.interp(ghosts.readings[:, j], *curves[k])
    return y


def predict(people, x, values, model, sex, part=0, total=1, progress=None):
    """Return observed and conditional curve means separately from unsupported cells."""
    from collections import Counter

    keys = list(values)
    loc = {k: j for j, k in enumerate(keys)}
    curves = {k: grid(k, sex) for k in keys}
    observed = np.column_stack([np.interp(values[k].to_numpy(), *curves[k]) for k in keys])
    out = np.full((4, *observed.shape), np.nan)
    errors = Counter()
    done = 0
    for depth, i, w, s, known, v, seen, lost in experiments(
        people, x, values, model, sex, part, total
    ):
        try:
            y = expected(model, w, s, known, v, lost, curves) if lost else {}
        except ValueError as exc:
            if not str(exc).startswith(
                (
                    "No feasible",
                    "Impossible reconstruction",
                    "No numerical support",
                    "No supported",
                    "Disconnected measurement",
                )
            ):
                raise
            errors[depth, w, str(exc)] += 1
            continue
        for k in seen:
            out[depth, i, loc[k]] = observed[i, loc[k]]
        for k, val in y.items():
            out[depth, i, loc[k]] = val
        done += 1
        if progress and done % 1000 == 0:
            progress(done, w, len(errors))
    return out, errors


def baselines(model, values, original, sex):
    if (
        not values.index.equals(original.index)
        or list(values) != list(original)
        or list(values) != [t["metric"] for t in model["terms"]]
    ):
        raise ValueError("Mismatched participants or panel")
    before = published(model, original.to_numpy())
    current = np.stack(
        [
            published(model, np.where(mask, values.to_numpy(), np.nan))
            for _, mask in visibility(values, sex)
        ]
    )
    return before, current


def sample_stats(frame, group, values, raw, before, current, age):
    """Replay the old score, then compare both scores under the new evaluation rules."""
    import json

    from .frozen import HERE

    side = SIDES[int(frame.sex.iloc[0]) - 1]
    use = frame.partition.eq(group).to_numpy()
    f = frame.loc[use]
    recorded = json.loads((HERE / f"performance-{side}.json").read_text(encoding="utf8"))[group]
    reference = pairs(f, weighted=True)
    replay = reference.c(before[use])
    np.testing.assert_allclose(replay, recorded["estimates"]["score"]["c"], atol=1e-10, rtol=0)
    if len(reference.w) != recorded["pairs"] or len(f) != recorded["n"]:
        raise ValueError("Holdout changed")
    del reference
    unweighted = pairs(f, weighted=False, adjustment=age)
    return dict(
        partition=group,
        n=len(f),
        published_c=replay,
        equal_c=unweighted.c(before[use]),
        original=int(raw.loc[use].count().sum()),
        verified=int(values.loc[use].count().sum()),
        unavailable=int((raw.loc[use].notna() & values.loc[use].isna()).sum().sum()),
        gained=int((raw.loc[use].isna() & values.loc[use].notna()).sum().sum()),
        no_supported=int(np.isnan(current[0, use]).sum()),
    )


def ranking(frame, universe, age, use, scores, contrasts):
    return compare(
        frame.loc[use],
        universe,
        {k: v[use] for k, v in scores.items()},
        contrasts,
        weighted=False,
        adjustment=age,
    )


def summarize(frame, values, mean, weights, age, universe, raw_estimates, opts):
    """Paired tests. No personal ages are supplied until the scores are fixed."""
    before, current, receipts = opts
    sex = int(frame.sex.iloc[0])
    model = instrument(SIDES[sex - 1])
    prior = np.array([t["final_coefficient"] for t in model["terms"]])
    if not frame.index.equals(values.index) or list(weights.index) != list(values):
        raise ValueError("Scoring rows or terms are misaligned")
    known = np.isfinite(raw_estimates)
    # A procedure outside the development model supplies no individualized prediction.
    # Give its term a common development mean. Never convert or fill the reading itself.
    profiles = np.where(known, raw_estimates, mean)
    new = profiles @ weights.coefficient.to_numpy()
    fixed = profiles[0] @ prior
    # Separate the cost of restricting protocol support from the change in estimator.
    original_terms = published_terms(model, values.to_numpy())
    np.testing.assert_allclose(original_terms.sum(1), current[0], rtol=0, atol=1e-12)
    restricted = np.where(known[0], original_terms, mean * prior).sum(1)
    ok = known.any(axis=2) & np.isfinite(current)
    masks = [m for _, m in visibility(values, sex)]
    for depth, visible in enumerate(masks):
        assert not (visible & ~known[depth] & ok[depth, :, None]).any()
        if depth:
            assert not (visible & ~masks[depth - 1]).any()
    answer = []
    for row in receipts:
        part = frame.partition.eq(row["partition"]).to_numpy()
        use = part & ok[0]
        subset = part & ok.all(0)
        inputs = np.isfinite(values.to_numpy())
        coverage = dict(
            measured=int(inputs[use].sum()),
            reconstructed=int((known[0, use] & ~inputs[use]).sum()),
            unlinked=int((~known[0, use]).sum()),
            total=int(known[0, use].size),
            infeasible=int((part & ~ok[0] & np.isfinite(current[0])).sum()),
            four_groups=int((part & masks[-1].any(1)).sum()),
        )
        assert (
            coverage["measured"] + coverage["reconstructed"] + coverage["unlinked"]
            == coverage["total"]
        )
        scores = dict(
            new=new[0],
            published=current[0],
            prior_inputs=before,
            same_fallback=restricted,
            ghosts_only=fixed,
            age=frame.exam_age.to_numpy(),
        )
        main = ranking(
            frame,
            universe,
            age,
            use,
            scores,
            [
                ("new", "published"),
                ("new", "prior_inputs"),
                ("new", "ghosts_only"),
                ("new", "same_fallback"),
                ("ghosts_only", "same_fallback"),
                ("same_fallback", "published"),
                ("ghosts_only", "published"),
                ("published", "prior_inputs"),
            ],
        )
        # Constant contributions cancel in pairs with the same supported methods.
        _, link = np.unique(known[0, use], axis=0, return_inverse=True)
        link = link.ravel()
        within = compare(
            frame.loc[use],
            universe,
            {k: scores[k][use] for k in ("new", "published")},
            [("new", "published")],
            weighted=False,
            adjustment=age,
            condition=lambda p, link=link: link[p.earlier] == link[p.later],
        )
        tests = {}
        contrasts = []
        for i in range(4):
            tests[f"new{i}"] = new[i]
            tests[f"published{i}"] = current[i]
            contrasts.append((f"new{i}", f"published{i}"))
            if i:
                contrasts.extend([(f"new{i}", "new0"), (f"published{i}", "published0")])
        masking = ranking(frame, universe, age, subset, tests, contrasts)
        masking["visible_terms"] = [int(m[subset].sum()) for m in masks]
        answer.append(
            dict(
                sample=row,
                coverage=coverage,
                comparison=main,
                within_support=within,
                masking=masking,
            )
        )
    return answer


def receipts(sex, train_n, weights, r, counts, errors, tests):
    import json

    from lwc.combined import SEL
    from lwc.files import sha256

    from .frozen import HERE

    assert (weights.slope >= 0).all() and (weights.pairs > 0).all()
    assert np.allclose(weights.discount, 1 / r.pow(2).sum(1))
    unsupported = np.argwhere(np.triu(counts.to_numpy() == 0, 1))
    return dict(
        sex=SIDES[sex - 1],
        hashes={
            p.name: sha256(p)
            for p in [
                SEL / "curves.jsonl",
                HERE / "results.json",
                HERE / "weights.json",
                HERE / f"{SIDES[sex - 1]}.json",
            ]
        },
        training=int(train_n),
        terms=json.loads(
            weights.rename_axis("metric")
            .reset_index()
            .to_json(orient="records", double_precision=15)
        ),
        missing_pairs=[
            [int(r.index[i]), int(r.index[j]), float(r.iloc[i, j])] for i, j in unsupported
        ],
        failures=[
            dict(quarter=int(q), wave=w, reason=e, n=int(n))
            for (q, w, e), n in sorted(errors.items())
        ],
        tests=tests,
    )


def run(store, extras, sex):
    """Reproduce a sex-specific comparison, returning aggregate evidence only."""
    from lwc.combined_study import sample, source
    from lwc.measure import load

    from .cohort import files, fit
    from .overlap import from_records

    people, readings, panels = files(store, extras)
    keys = panels[sex - 1]
    model = fit(people, readings, keys, sex)
    eligible = people.loc[people.sex.eq(sex) & people.partition.ne("reference")]
    dev = eligible.partition.eq("development")
    r, n = from_records(eligible.loc[dev], readings, keys)
    values = measured(eligible, readings, keys, model)
    flags = values.loc[dev].notna().to_numpy(dtype=np.int64)
    np.testing.assert_array_equal(flags.T @ flags, n)
    linked = source()[0]
    ids = values.loc[dev].dropna(how="all").index.intersection(linked.index)
    training = linked.loc[ids].assign(partition=eligible.loc[ids, "partition"])
    age, weights = calibrate(training, values.loc[ids], r, sex)
    mean = np.array([np.interp(values.loc[dev, k].dropna(), *grid(k, sex)).mean() for k in keys])
    f, raw, part = sample(sex)
    if not eligible.loc[f.index].partition.eq(part).all():
        raise ValueError("Partition drift")
    test = f.loc[part != "development"].copy()
    test["partition"] = eligible.loc[test.index, "partition"]
    if len(ids.intersection(test.index)):
        raise ValueError("Training overlap")
    observed = values.loc[test.index]
    original = raw.loc[test.index]
    universe = load()[0]
    old, current = baselines(instrument(SIDES[sex - 1]), observed, original, sex)
    samples = [
        sample_stats(test, name, observed, original, old, current, age)
        for name in ("audit", "later")
    ]
    scores, errors = predict(eligible.loc[test.index], readings, observed, model, sex)
    tests = summarize(test, observed, mean, weights, age, universe, scores, (old, current, samples))
    return receipts(sex, len(ids), weights, r, n, errors, tests)


if __name__ == "__main__":
    import argparse
    import json

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("store", type=Path)
    parser.add_argument("extras", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = [run(args.store, args.extras, s) for s in (1, 2)]
    args.output.write_text(
        json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf8", newline="\n"
    )
