"""Missing-data diagnostic only. No mortality data, model selection or refit of a clock."""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import softmax

from lwc.combined import SIDES, scale
from lwc.reference_map import AGES, ANCHOR_START, Distribution, Reference, scores_at
from studies.reconstruction.frozen import instrument

from .database import read_blocks
from .inputs import label
from .paired import AdjustedPairing
from .unified import AUX, NODES, Transfer, batches, panels
from .validation import published


def conceal(v, keys, seed):
    """Hide half the available panels, keeping at least one when possible."""
    groups = list(panels(keys).values())
    seen = np.column_stack([v[list(set(keys) & g)].notna().any(axis=1) for g in groups])
    n = seen.sum(axis=1)
    rng = np.random.default_rng(seed)
    order = np.argsort(np.argsort(np.where(seen, rng.random(seen.shape), 2), axis=1), axis=1)
    masked = v.copy()
    for j, group in enumerate(groups):
        masked.loc[order[:, j] < (n // 2), list(group.intersection(v))] = np.nan
    return masked, n


def possible_ages(model, training_ages, procedures, v, steps):
    """Midpoints of equal posterior masses. No submitted or plug-in age."""
    if set(procedures) != {"sex", "wave", "source"} or not v.index.equals(procedures.index):
        raise ValueError("Expected only sex, procedures and aligned personal readings")
    ages, freq = np.unique(training_ages, return_counts=True)
    prior = np.log(freq)
    points = (np.arange(steps) + 0.5) / steps
    result = np.empty((len(v), steps))
    for (w, s), pos in procedures.groupby(["wave", "source"]).indices.items():
        keys = [k for k in model.columns if k not in AUX and label(w, s, k) in model.laws]
        z = np.empty((len(pos), len(keys)))
        for j, k in enumerate(keys):
            z[:, j] = model.laws[label(w, s, k)].normal(v[k].to_numpy()[pos])
        patterns, codes = np.unique(np.isfinite(z), axis=0, return_inverse=True)
        for i, keep in enumerate(patterns):
            ix = np.flatnonzero(codes.ravel() == i)
            known = [k for k, ok in zip(keys, keep, strict=True) if ok]
            # Expand the squared Mahalanobis distance, omitting the constant
            # term for the person's own readings. The covariance is age invariant.
            mu, lower = model.latent([], known, None, ages)
            means = np.linalg.solve(lower, mu.T)
            offset = prior - 0.5 * np.sum(means**2, axis=0)
            beta = np.linalg.solve(lower.T, means)
            for start in range(0, len(ix), 256):
                block = ix[start : start + 256]
                cdf = softmax(z[block][:, keep] @ beta + offset, axis=1).cumsum(axis=1)
                cdf[:, -1] = 1
                for row, probabilities in zip(pos[block], cdf, strict=True):
                    result[row] = ages[probabilities.searchsorted(points)]
    return result


def fixed_scores(clock, values):
    """Apply the published curves and final coefficients. A missing term stays missing."""
    return sum(np.interp(values[t["metric"]], t["x"], t["y"]) for t in clock["terms"])


def stored_scores(folder, clock, n):
    base = np.full((n, NODES), np.nan)
    for ix, values in read_blocks(folder):
        base[ix] = fixed_scores(clock, values)
    return base


def reconstruct(model, train, donors, people, v, clock, positions=None):
    pair = AdjustedPairing(model, train, donors, people)
    if positions is not None:
        pair.positions = positions
    scores = np.full((len(people), NODES), np.nan)
    for ix, values, _ in batches(model, people, v, model.keys, pairing=pair):
        scores[ix] = fixed_scores(clock, values)
    return scores, pair.audit(people).method.to_numpy()


def personal(model, train, donors, procedures, v, clock, steps=16):
    """Integrate over age, pairing inside each conditional distribution."""
    v = v.copy()
    v[list(AUX)] = np.nan
    ages = possible_ages(model, train.exam_age, procedures, v, steps)
    repeat = np.repeat(np.arange(len(v)), steps)
    people = procedures.iloc[repeat].reset_index(drop=True)
    people["exam_age"] = ages.ravel()
    raw = v.iloc[repeat].reset_index(drop=True)
    # Rotate between age nodes, never between identities. The numerical result
    # for identical submissions cannot depend on a person's position in a batch.
    positions = np.tile(np.arange(steps), len(v))
    scores, methods = reconstruct(model, train, donors, people, raw, clock, positions)
    return scores.reshape(len(v), -1), methods.reshape(len(v), steps)


def scenarios(folder, sex, out, *, paired_audit=False):
    """Keep participant-level numerical comparisons private and separate from releases."""
    p = pd.read_parquet(folder / "people.parquet")
    v = pd.read_parquet(folder / "recorded.parquet")
    v.columns = [int(k) if k.isnumeric() else k for k in v]
    info = json.loads((folder / "layout.json").read_text("utf8"))
    clock = instrument(SIDES[sex - 1])
    keys = [t["metric"] for t in clock["terms"]]
    if (
        info["pairing"] != "adjusted_empirical"
        or keys != info["keys"]
        or not p.sex.eq(sex).all()
        or not v.index.equals(p.index)
    ):
        raise ValueError("Different reconstruction or equation")
    train = p.loc[p.partition.eq("development")]
    donors = v.loc[train.index]
    model = Transfer.fit(train, donors, keys)
    if paired_audit:
        chosen = pd.read_parquet(folder / "pairing.parquet").method.eq("adjusted")
        personal_check(
            model, train, donors, p, v, clock, sex, p.partition.eq("audit") & chosen, out, "paired"
        )
        return
    # Hold people out of reconstruction training. Reference and personal checks
    # use disjoint participants, including entire families in external cohorts.
    r = p.partition.isin(["audit", "reference"]) & p.age.isin(AGES)
    a = p.partition.eq("later")
    from .external import group_frame

    if not group_frame(p[a]).index.intersection(group_frame(p[r]).index).empty:
        raise ValueError("Overlapping checks")
    base = stored_scores(folder, clock, len(p))
    hidden, num = conceal(v[r], keys, 16407 + sex)
    after, method = reconstruct(
        model, train, donors, p[r], hidden, clock, p.index.argsort().argsort()[r]
    )
    # Controls with fewer than two measured panels should not have changed.
    np.testing.assert_equal(base[r][num < 2], after[num < 2])
    np.savez(
        out / f"reference-{sex}.npz",
        before=base[r],
        after=after,
        age=p.age[r].to_numpy(),
        panels=num,
        paired=method == "adjusted",
    )
    print(sex, "reference stored", len(after), flush=True)
    personal_check(model, train, donors, p, v, clock, sex, a, out, "personal")


def personal_check(model, train, donors, p, v, clock, sex, a, out, tag):
    keys = model.keys
    before = v[a]
    hidden, num = conceal(before, keys, 38580 + sex)
    enough = num >= 2
    procedures = p.loc[a, ["sex", "wave", "source"]].loc[enough]
    for name, raw in [("before", before), ("after", hidden)]:
        x = raw.loc[enough]
        scores, methods = personal(model, train, donors, procedures, x, clock)
        current = published(clock, x[keys].to_numpy())
        np.savez(
            out / f"{tag}-{name}-{sex}.npz",
            scores=scores,
            published=current,
            age=p.age[a].to_numpy()[enough],
            panels=num[enough],
            total=len(num),
            paired=(methods == "adjusted").any(axis=1),
        )
        print(sex, name, "personal stored", len(scores), flush=True)


def ticks(scale):
    return (scale.first_tick + np.arange(len(scale.years))) / scale.ticks_per_score


def years(scale, scores):
    """Vectorized copy of the frozen lookup and its linear upper ray."""
    x = ticks(scale)
    return np.interp(scores, x, scale.years) + np.maximum(scores - x[-1], 0) / scale.slope


def reference_change(scale, ages, before, after):
    """Difference of annual fractions, preserving people and the published tail slope."""
    matched = np.isfinite(before).any(axis=1) & np.isfinite(after).any(axis=1)
    grid = ticks(scale)
    changes = []
    for values in (before, after):
        rooms = {}
        for age in AGES:
            block = values[matched & (ages == age)]
            if not len(block):
                raise ValueError(f"Missing reference age {age}")
            keep = np.isfinite(block)
            # Each examination has equal total mass even if a conditional
            # formula like VLDL applies to only some of its possibilities.
            n = keep.sum(axis=1)
            rooms[age] = Distribution.fit(
                block[keep, None], np.repeat(1 / n, n), age >= ANCHOR_START
            )
        changes.append(Reference(rooms, scale.slope).evaluate(grid))
    return matched, changes[1] - changes[0]


def describe(side, name, base, estimate, chronological):
    diff = estimate - base
    cut = np.quantile(base, [0.1, 0.9])
    subsets = {
        "all": np.ones(len(base), bool),
        "lowest tenth": base <= cut[0],
        "highest tenth": base >= cut[1],
        "starting estimate below 80": base < 80,
        "starting estimate 80 or higher": base >= 80,
    }
    for lo in range(20, 80, 10):
        subsets[f"age {lo}-{lo + 9}"] = (chronological >= lo) & (chronological < lo + 10)
    for group, valid in subsets.items():
        d = diff[valid]
        if len(d) < 10:
            continue
        yield dict(
            sex=side,
            scenario=name,
            group=group,
            people=len(d),
            before=base[valid].mean(),
            after=estimate[valid].mean(),
            bias=d.mean(),
            mean_absolute=np.abs(d).mean(),
            median_absolute=np.median(np.abs(d)),
            p05=np.quantile(d, 0.05),
            p95=np.quantile(d, 0.95),
            sd_before=base[valid].std(),
            sd_after=estimate[valid].std(),
        )


def evaluate(folder, side, original):
    sex = SIDES.index(side) + 1
    clock = instrument(side)
    locked = scale(clock)
    with np.load(folder / f"reference-{sex}.npz") as r:
        used, shift = reference_change(locked, r["age"], r["before"], r["after"])
        # The paired and original databases have identical records in the
        # same order, verified separately by pairing_audit. Change pairing
        # alone, with no extra masking of the reference population.
        old = original / f"private-{sex}"
        p = pd.read_parquet(old / "people.parquet")
        eligible = p.partition.isin(["audit", "reference"]) & p.age.isin(AGES)
        np.testing.assert_equal(p.age[eligible].to_numpy(), r["age"])
        previous = stored_scores(old, clock, len(p))[eligible]
        np.testing.assert_equal(
            previous[~r["paired"] & (r["panels"] < 2)],
            r["before"][~r["paired"] & (r["panels"] < 2)],
        )
        _, pairing_change = reference_change(locked, r["age"], previous, r["before"])
        summary = dict(
            sex=side,
            reference=len(used),
            matched_reference=used.sum(),
            masked_reference=(used & (r["panels"] >= 2)).sum(),
        )
    anchors = np.arange(20, 101, 5)
    changes = pd.DataFrame(
        dict(
            sex=side,
            frozen_years=anchors,
            change=np.interp(scores_at(locked, anchors), ticks(locked), shift),
            pairing_alone=np.interp(scores_at(locked, anchors), ticks(locked), pairing_change),
        )
    )
    primary, counts = compare(folder, side, locked, shift, "personal", pairing_change)
    paired, check = compare(folder, side, locked, None, "paired")
    summary.update(counts)
    summary.update({"paired_" + key: val for key, val in check.items()})
    return pd.DataFrame(primary + paired), pd.DataFrame([summary]), changes


def load_comparison(folder, side, tag):
    """Use the same people in both directions of the masking experiment."""
    sex = SIDES.index(side) + 1
    first, last = [
        dict(np.load(folder / f"{tag}-{stage}-{sex}.npz")) for stage in ("before", "after")
    ]
    for k in ("panels", "age", "total"):
        np.testing.assert_array_equal(first[k], last[k])
    usable = np.logical_and.reduce(
        [
            np.isfinite(part["scores"]).any(axis=1) & np.isfinite(part["published"])
            for part in (first, last)
        ]
    )
    return first, last, usable


def compare(folder, side, locked, shift, tag, pairing_change=None):
    first, last, usable = load_comparison(folder, side, tag)
    summary = dict(
        total=int(first["total"]),
        eligible=len(usable),
        compared=usable.sum(),
        adjusted_before=first["paired"][usable].sum(),
        adjusted_after=last["paired"][usable].sum(),
    )
    raw, mask = first["scores"][usable], last["scores"][usable]
    age = first["age"][usable]
    actual = np.nanmean(years(locked, raw), axis=1)
    cloud = years(locked, mask)
    reduced = np.nanmean(cloud, axis=1)
    lower, upper = np.nanquantile(cloud, [0.05, 0.95], axis=1)
    summary.update(
        width=np.mean(upper - lower), inside=((actual >= lower) & (actual <= upper)).sum()
    )
    if shift is None:
        return list(describe(side, "paired_audit", actual, reduced, age)), summary
    # Split age integration nodes into interleaved halves as a numerical check.
    for k, values in [("before", raw), ("after", mask)]:
        blocks = years(locked, values).reshape(len(values), -1, NODES)
        parts = [np.nanmean(blocks[:, i::2], axis=(1, 2)) for i in range(2)]
        summary[f"half_grid_gap_{k}"] = np.nanmean(np.abs(parts[0] - parts[1]))
    shifts = [np.nanmean(np.interp(s, ticks(locked), shift), axis=1) for s in (raw, mask)]
    rows = []
    if pairing_change is not None:
        delta = np.nanmean(np.interp(raw, ticks(locked), pairing_change), axis=1)
        rows.extend(describe(side, "reference_pairing_only", actual, actual + delta, age))
    for name, base, estimate in [
        ("personal", actual, reduced),
        ("reference", actual, actual + shifts[0]),
        ("both", actual, reduced + shifts[1]),
        (
            "convert_mean",
            years(locked, np.nanmean(raw, axis=1)),
            years(locked, np.nanmean(mask, axis=1)),
        ),
        (
            "published",
            years(locked, first["published"][usable]),
            years(locked, last["published"][usable]),
        ),
    ]:
        rows.extend(describe(side, name, base, estimate, age))
    return rows, summary


def draw_shifts(table, path):
    """Compare age bands defined independently of the noisy initial estimate."""
    import matplotlib.pyplot as plt

    rows = table[table.scenario.eq("personal") & table.group.str.startswith("age ")]
    chart = rows.pivot(index="group", columns="sex", values="bias")
    x = np.arange(len(chart))
    ink = "#153047"
    fig, ax = plt.subplots(figsize=(9.2, 4.4))
    fig.subplots_adjust(left=0.09, right=0.98, top=0.73, bottom=0.17)
    fig.text(
        0.035,
        0.9,
        "What happens when half the panels are missing?",
        size=17,
        color=ink,
        weight="bold",
    )
    fig.text(0.035, 0.825, "Average change in biological age, in years", size=11, color=ink)
    for i, (sex, color) in enumerate(zip(SIDES, ["#205caa", "#b54721"], strict=True)):
        values = chart[sex].to_numpy()
        bars = ax.bar(x + (i - 0.5) * 0.33, values, width=0.31, label=sex.title(), color=color)
        ax.bar_label(
            bars,
            labels=[f"{v:+.1f}".replace("-", "−") for v in values],
            padding=3,
            fontsize=10,
            color=color,
            weight="bold",
        )
    ax.spines[:].set_visible(False)
    ax.set_xticks(x, [g[4:].replace("-", "–") for g in chart.index])
    ax.tick_params(length=0, colors=ink, pad=7)
    ax.set_xlabel("Age at examination", color=ink, labelpad=8)
    ax.margins(y=0.15, x=0.03)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#e5ecf0")
    ax.axhline(0, color="#597081", lw=1)
    ax.legend(
        frameon=False,
        loc="lower right",
        bbox_to_anchor=(1, 1.12),
        ncols=2,
        borderaxespad=0,
        labelcolor=ink,
    )
    fig.savefig(path, dpi=160, facecolor="white")
    plt.close(fig)


def report(folder, out, original):
    out.mkdir(exist_ok=True, parents=True)
    tables = [evaluate(folder, s, original) for s in SIDES]
    draw_shifts(pd.concat([t[0] for t in tables]), out / "age-shifts.png")
    for name, items in zip(
        ["years", "samples", "reference"], zip(*tables, strict=True), strict=True
    ):
        pd.concat(items).to_csv(
            out / f"{name}.csv", index=False, float_format="%.8g", lineterminator="\n"
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("original", type=Path)
    parser.add_argument("private", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    args.private.mkdir(exist_ok=False, parents=True)
    for sex in (1, 2):
        scenarios(args.database / f"private-{sex}", sex, args.private)
        scenarios(args.database / f"private-{sex}", sex, args.private, paired_audit=True)
    report(args.private, args.report, args.original)
