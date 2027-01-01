"""Trace the differences between anticipated and observed panel contributions."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t as student

from lwc.combined import SIDES, scale
from studies.reconstruction.frozen import instrument

from .age_bias import fixed_scores, load_comparison, possible_ages, years
from .consistency import STEPS, inputs
from .inputs import bases, label
from .paired import AdjustedPairing
from .reveal import bands, sampling_units
from .unified import NODES, batches, panel_members


def observations(database, people, keys):
    values = pd.read_parquet(database / "recorded.parquet", columns=list(map(str, keys)))
    values.columns = keys
    return values.loc[people.index].to_numpy()


def contributions(clock, values):
    return np.column_stack(
        [np.interp(values[:, i], t["x"], t["y"]) for i, t in enumerate(clock["terms"])]
    )


def procedures(model, people, actual):
    """Flag terms with local scales for every ingredient. Save direct predictors separately."""
    matched = np.zeros_like(actual, dtype=bool)
    z = np.full_like(actual, np.nan)
    for (w, s), ix in people.groupby(["wave", "source"]).indices.items():
        for j, key in enumerate(model.keys):
            matched[ix, j] = all(label(w, s, k) in model.laws for k in bases("A", key))
            if key in model.columns and label(w, s, key) in model.laws:
                z[ix, j] = model.laws[label(w, s, key)].normal(actual[ix, j])
    return matched, z


def recover(database, private, sex):
    clock, model, train, donors, people, masked, restore, saved = inputs(database, private, sex)
    proc = people[["sex", "wave", "source"]]
    keys = model.keys
    actual = observations(database / f"private-{sex}", people, keys)
    hidden = restore[keys].to_numpy()
    cost = contributions(clock, actual)
    matched, z = procedures(model, people, actual)
    ages = possible_ages(model, train.exam_age, proc, masked, STEPS)
    # A separate research control conditions only the hidden readings on
    # examination age. Never pass it into a personal estimate.
    control = people.exam_age.to_numpy()
    n = len(people)
    total = np.zeros((n, len(keys), 5))
    valid = np.zeros(n, dtype=int)
    known = np.zeros_like(cost)
    have = np.zeros(n, dtype=int)
    for fixed in (True, False):
        steps = 1 if fixed else STEPS
        repeat = np.repeat(np.arange(n), steps)
        expanded = proc.iloc[repeat].reset_index(drop=True)
        expanded["exam_age"] = control if fixed else ages.ravel()
        raw = masked.iloc[repeat].reset_index(drop=True)
        pairing = AdjustedPairing(model, train, donors, expanded)
        pairing.positions = np.tile(np.arange(steps), n)
        for ix, profiles, _ in batches(model, expanded, raw, keys, pairing=pairing):
            row = ix // steps
            # Determine whether the entire joint draw is eligible, as in the
            # saved personal estimates. The control never converts scores to years.
            if fixed:
                good = np.logical_and.reduce([np.isfinite(profiles[k]) for k in keys])
            else:
                old = saved.reshape(-1, NODES)[ix]
                np.testing.assert_allclose(
                    fixed_scores(clock, profiles), old, rtol=1e-12, atol=1e-12
                )
                good = np.isfinite(old)
            np.add.at(have if fixed else valid, row, good.sum(axis=1))
            for j in np.flatnonzero(hidden[row].any(axis=0)):
                t = clock["terms"][j]
                x = profiles[t["metric"]]
                y = np.interp(x, t["x"], t["y"])
                if fixed:
                    np.add.at(known[:, j], row, np.where(good, y, 0).sum(axis=1))
                    continue
                baseline = cost[row, j, None]
                for moment, value in enumerate(
                    (x, x * x, y, y * y, (y < baseline) + 0.5 * (y == baseline))
                ):
                    np.add.at(total[:, j, moment], row, np.where(good, value, 0).sum(axis=1))
        print("Replayed", sex, fixed, n, flush=True)
    np.testing.assert_array_equal(valid, np.isfinite(saved).sum(axis=1))
    if (valid == 0).any():
        raise ValueError("No partial estimate")
    a = np.divide(known, have[:, None], out=np.full_like(known, np.nan), where=have[:, None] > 0)
    np.savez(
        private / f"sources-{sex}.npz",
        observed=actual,
        hidden=hidden,
        matched=matched,
        z=z,
        age_model=ages.mean(axis=1),
        age_known=a,
        age_valid=have,
        moments=total / valid[:, None, None],
        keys=keys,
    )


def products(visible, hidden, actual, predicted, wave, z=None):
    """Sum centered cross-products for each ordered pair within each wave.

    The same people must have the visible and hidden term measured. Center
    both contributions in that subset. The optional decomposition projects
    only the visible contribution on its own normalized input.
    """
    if (visible & hidden).any() or not np.isfinite(actual[visible | hidden]).all():
        raise ValueError("Overlapping masks or missing actual contribution")
    if not np.isfinite(predicted[hidden]).all():
        raise ValueError("An eligible comparison was lost")
    result = np.zeros((2, 2))
    for group in np.unique(wave):
        take = wave == group
        v = visible[take].astype(float)
        h = hidden[take].astype(float)
        x = np.where(visible[take], actual[take], 0.0)
        n = v.T @ h
        mean = (x.T @ h) / np.maximum(n, 1)
        if z is not None:
            raw = np.where(visible[take], z[take], 0.0)
            mu = (raw.T @ h) / np.maximum(n, 1)
            ss = (raw * raw).T @ h - mu * (raw.T @ h)
            cov = (raw * x).T @ h - mu * (x.T @ h)
            keep = (n > 1) & (ss > np.finfo(float).eps * 64 * n)
            slope = np.divide(cov, ss, out=np.zeros_like(ss), where=keep)
        for i, values in enumerate((actual, predicted)):
            y = np.where(hidden[take], values[take], 0.0)
            sums = v.T @ y
            result[i, 0] += (x.T @ y - mean * sums).sum()
            if z is not None:
                result[i, 1] += (slope * (raw.T @ y - mu * sums)).sum()
    return result


def replicate_indices(design):
    """Delete one sampling unit and duplicate its partner within a stratum."""
    all_rows = np.arange(len(design))
    for _, block in design.groupby(["wave", "stratum"]):
        a, b = block.groupby("psu").groups.values()
        rest = np.setdiff1d(all_rows, block.index)
        yield np.r_[rest, a, a], np.r_[rest, b, b]


def breakdown(terms, split):
    result = {"total": terms[:, 0]}
    if split:
        result.update(linear=terms[:, 1], remainder=terms[:, 0] - terms[:, 1])
    return result


def comparisons(visible, hidden, cost, predicted, wave, matched, z, control=None, design=None):
    for name, known, missing, target, raw in [
        ("all", visible, hidden, predicted, None),
        ("matched", visible & matched, hidden & matched, predicted, None),
        ("exam_age", visible & matched, hidden & matched, control, None),
        ("direct_predictors", visible & matched & np.isfinite(z), hidden & matched, predicted, z),
    ]:
        if target is None:
            continue
        scope = ["combined", *np.unique(wave)] if control is not None else ["combined"]
        for group in scope:
            take = np.ones(len(wave), bool) if group == "combined" else wave == group
            terms = products(
                known[take],
                missing[take],
                cost[take],
                target[take],
                wave[take],
                raw[take] if raw is not None else None,
            )
            components = breakdown(terms, raw is not None)
            widths = {}
            if design is not None and group == "combined":
                contrasts = []
                for indices in replicate_indices(design):
                    samples = []
                    for ix in indices:
                        pairs = products(
                            known[ix],
                            missing[ix],
                            cost[ix],
                            target[ix],
                            wave[ix],
                            raw[ix] if raw is not None else None,
                        )
                        samples.append(
                            [b / a for a, b in breakdown(pairs, raw is not None).values()]
                        )
                    contrasts.append((np.array(samples[0]) - samples[1]) / 2)
                widths = dict(
                    zip(
                        components,
                        student.ppf(0.975, len(contrasts)) * np.linalg.norm(contrasts, axis=0),
                        strict=True,
                    )
                )
            for part, (measured, expected) in components.items():
                ratio = expected / measured if measured else np.nan
                width = widths.get(part, np.nan)
                yield dict(
                    scope=name,
                    wave=group,
                    component=part,
                    people=int((known.any(axis=1) & missing.any(axis=1) & take).sum()),
                    measured_sum=measured,
                    expected_sum=expected,
                    ratio=ratio,
                    low=ratio - width,
                    high=ratio + width,
                )


def paired_check(database, private, sex):
    _, model, _, _, people, _, restore, _ = inputs(database, private, sex, "paired")
    clock = instrument(SIDES[sex - 1])
    raw = observations(database / f"private-{sex}", people, model.keys)
    measured = contributions(clock, raw)
    hidden = restore[model.keys].to_numpy()
    visible = np.isfinite(measured) & ~hidden
    matched, z = procedures(model, people, raw)
    with np.load(private / "paired" / f"synthetic-{sex}.npz") as cache:
        pos = [cache["fields"].tolist().index(str(k)) for k in model.keys]
        draws = cache["values"][:, :, pos]
    np.testing.assert_equal(np.isfinite(draws).all(axis=1), hidden)
    predicted = contributions(clock, draws.reshape(-1, len(model.keys))).reshape(draws.shape)
    return list(
        comparisons(
            visible, hidden, measured, predicted.mean(axis=1), people.wave.to_numpy(), matched, z
        )
    )


def loading(start, change):
    """Additive pieces of the slope of the score change on the partial score."""
    centered = start - start.mean()
    return (centered @ change) / (centered @ centered)


def offsets(mask, change, wave):
    """Error shared by all reveals of a particular measurement in the same wave."""
    if np.any(change[~mask] != 0):
        raise ValueError("Only hidden terms may contribute")
    result = np.zeros_like(change)
    for group in np.unique(wave):
        take = wave == group
        n = mask[take].sum(axis=0)
        result[take] = mask[take] * (change[take].sum(axis=0) / np.maximum(1, n))
    return result


def spread(m, q):
    return np.sqrt(max(0.0, q.mean() - m.mean() ** 2))


def summarize(database, private, sex):
    side = SIDES[sex - 1]
    clock = instrument(side)
    keys = [t["metric"] for t in clock["terms"]]
    names = [t["name"] for t in clock["terms"]]
    panels = panel_members(keys)
    first, last, usable = load_comparison(private, side, "personal")
    design = sampling_units(database / f"private-{sex}", sex, keys, first, usable)
    wave = design.wave.to_numpy()
    start, end = [a["scores"][usable] for a in (last, first)]
    partial = np.nanmean(years(scale(clock), start), axis=1)
    s = np.nanmean(start, axis=1)
    delta = np.nanmean(end, axis=1) - s
    with np.load(private / f"sources-{sex}.npz") as saved:
        np.testing.assert_array_equal(saved["keys"], keys)
        actual, hidden, matched, control, z = [
            saved[k] for k in ("observed", "hidden", "matched", "age_known", "z")
        ]
        mu, square, expected, square_score, rank = np.moveaxis(saved["moments"], 2, 0)
    measured = contributions(clock, actual)
    visible = np.isfinite(measured) & ~hidden
    direct = np.where(hidden, measured - expected, 0)
    rest = delta - direct.sum(axis=1)
    cov = list(comparisons(visible, hidden, measured, expected, wave, matched, z, control, design))
    curves, groups, partition = [], [], []
    for group, take in bands(partial).items():
        if group == "rounds to 40":
            continue
        if group in ("all", "below 80"):
            x = s[take]
            shifts = direct[take]
            shared = offsets(hidden[take], shifts, wave[take])
            given_age = np.where(hidden[take], measured[take] - control[take], 0.0)
            terms = loading(x, shifts)
            for j, k in enumerate(keys):
                partition.append(
                    dict(
                        group=group,
                        panel=panels[k],
                        metric=k,
                        name=names[j],
                        count=int(hidden[take, j].sum()),
                        slope=terms[j],
                    )
                )
            partition.append(
                dict(
                    group=group,
                    panel="remaining estimates",
                    metric="",
                    name="",
                    count=len(x),
                    slope=loading(x, rest[take]),
                )
            )
            np.testing.assert_allclose(
                terms.sum() + loading(x, rest[take]), loading(x, delta[take])
            )
        good = hidden[take] & matched[take]
        ratio = measured[take][good].sum() / expected[take][good].sum()
        row = dict(
            group=group,
            people=int(take.sum()),
            partial_score=s[take].mean(),
            change=delta[take].mean(),
            revealed=direct[take].sum(axis=1).mean(),
            remaining=rest[take].mean(),
            matched_terms=int(good.sum()),
            matched_cost_ratio=ratio,
        )
        if group in ("all", "below 80"):
            row.update(
                excess_slope=loading(x, delta[take]),
                revealed_slope=terms.sum(),
                exam_age_revealed_slope=loading(x, given_age.sum(axis=1)),
                wave_offsets_slope=loading(x, shared.sum(axis=1)),
                matched_revealed_slope=loading(x, (shifts * good).sum(axis=1)),
            )
        groups.append(row)
        for j, k in enumerate(keys):
            use = take & hidden[:, j] & matched[:, j]
            if not use.any():
                continue

            curves.append(
                dict(
                    group=group,
                    panel=panels[k],
                    metric=k,
                    name=names[j],
                    people=int(use.sum()),
                    measured_mean=actual[use, j].mean(),
                    expected_mean=mu[use, j].mean(),
                    measured_sd=actual[use, j].std(),
                    expected_sd=spread(mu[use, j], square[use, j]),
                    measured_cost=measured[use, j].mean(),
                    expected_cost=expected[use, j].mean(),
                    measured_cost_sd=measured[use, j].std(),
                    expected_cost_sd=spread(expected[use, j], square_score[use, j]),
                    mean_cost_percentile=100 * rank[use, j].mean(),
                )
            )
    return groups, partition, curves, cov


def report(database, private, out):
    tables = {name: [] for name in ("score-gaps", "attribution", "distributions", "dependence")}
    for sex, side in enumerate(SIDES, 1):
        for key, rows in zip(tables, summarize(database, private, sex), strict=True):
            if key == "dependence":
                rows = [dict(sample="personal", **r) for r in rows] + [
                    dict(sample="paired", **r) for r in paired_check(database, private, sex)
                ]
            tables[key].extend(dict(sex=side, **r) for r in rows)
    for name, records in tables.items():
        pd.DataFrame(records).to_csv(
            out / f"{name}.csv", index=False, float_format="%.9g", lineterminator="\n"
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("database", "private", "report"):
        parser.add_argument(key, type=Path)
    args = parser.parse_args()
    for sex in (1, 2):
        recover(args.database, args.private, sex)
    report(args.database, args.private, args.report)
