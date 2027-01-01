"""Reveal the same missing panels twice, from the model and from the laboratory."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from lwc.combined import SIDES, scale
from studies.reconstruction.frozen import instrument

from .age_bias import (
    conceal,
    fixed_scores,
    load_comparison,
    personal,
    possible_ages,
    reconstruct,
    years,
)
from .paired import AdjustedPairing
from .reveal import bands, margin, sampling_units
from .unified import AUX, NODES, Transfer, batches, scope

STEPS = 16
REPEATS = 4
DRAWS = STEPS * REPEATS


def outer_indices(valid, rng):
    """Stratify each replicate over all applicable profiles for each person."""
    n = valid.sum(axis=1)
    if (n == 0).any():
        raise ValueError("No comparable profile")
    u = (np.arange(STEPS) + rng.random((len(n), REPEATS, STEPS))) / STEPS
    ranks = (u.reshape(len(n), DRAWS) * n[:, None]).astype(int)
    return np.asarray([np.flatnonzero(row)[j] for row, j in zip(valid, ranks, strict=True)])


def inputs(database, private, sex, tag="personal"):
    folder = database / f"private-{sex}"
    side = SIDES[sex - 1]
    clock = instrument(side)
    keys = [t["metric"] for t in clock["terms"]]
    p = pd.read_parquet(folder / "people.parquet")
    v = pd.read_parquet(folder / "recorded.parquet")
    v.columns = [int(k) if k.isnumeric() else k for k in v]
    if not p.index.equals(v.index) or not p.sex.eq(sex).all():
        raise ValueError("Misaligned reconstruction")
    train = p[p.partition.eq("development")]
    donors = v.loc[train.index]
    model = Transfer.fit(train, donors, keys)
    if tag == "personal":
        later = p[p.partition.eq("later")]
    elif tag == "paired":
        chosen = pd.read_parquet(folder / "pairing.parquet").method.eq("adjusted")
        later = p[p.partition.eq("audit") & chosen]
    else:
        raise ValueError(tag)
    masked, num = conceal(v.loc[later.index], keys, 38580 + sex)
    first, last, usable = load_comparison(private, side, tag)
    np.testing.assert_array_equal(num[num >= 2], first["panels"])
    people = later[num >= 2]
    np.testing.assert_array_equal(people.age, first["age"])
    people = people[usable]
    masked = masked.loc[people.index].copy()
    masked[list(AUX)] = np.nan
    fields = scope(keys)
    restore = v.loc[people.index, fields].notna() & masked[fields].isna()
    if not restore.any(axis=1).all():
        raise ValueError("Nothing to reveal")
    return (
        clock,
        model,
        train,
        donors,
        people,
        masked,
        restore,
        last["scores"][usable],
    )


def outer(database, private, sex, tag="personal"):
    clock, model, train, donors, people, masked, restore, saved = inputs(
        database, private, sex, tag
    )
    proc = people[["sex", "wave", "source"]]
    take = outer_indices(np.isfinite(saved), np.random.default_rng(829016 + sex))
    ages = possible_ages(model, train.exam_age, proc, masked, STEPS)
    repeat = np.repeat(np.arange(len(proc)), STEPS)
    expanded = proc.iloc[repeat].reset_index(drop=True)
    expanded["exam_age"] = ages.ravel()
    raw = masked.iloc[repeat].reset_index(drop=True)
    pairing = AdjustedPairing(model, train, donors, expanded)
    pairing.positions = np.tile(np.arange(STEPS), len(proc))
    lookup = saved.reshape(-1, NODES)
    fields = list(restore)
    requested = restore.to_numpy()
    values = np.full((len(proc), DRAWS, len(fields)), np.nan)
    covered = np.zeros(len(expanded), bool)
    print("Replaying", sex, len(proc), flush=True)
    for ix, profiles, _ in batches(model, expanded, raw, model.keys, pairing=pairing):
        np.testing.assert_allclose(
            fixed_scores(clock, profiles), lookup[ix], rtol=1e-12, atol=1e-12
        )
        covered[ix] = True
        person = ix // STEPS
        row, j = np.nonzero(take[person] // NODES == (ix % STEPS)[:, None])
        if not len(row):
            continue
        whom = person[row]
        node = take[whom, j] % NODES
        for k, key in enumerate(fields):
            sel = requested[whom, k]
            if sel.any():
                values[whom[sel], j[sel], k] = profiles[key][row[sel], node[sel]]
    if not covered.all() or not (np.isfinite(values) == requested[:, None, :]).all():
        raise ValueError("Gap or leakage in synthetic reveal")
    folder = private if tag == "personal" else private / tag
    folder.mkdir(exist_ok=True)
    np.savez(
        folder / f"synthetic-{sex}.npz",
        values=values,
        take=take,
        fields=np.array(fields, dtype=str),
        requested=requested,
    )
    print("Verified outer scores", sex, saved.size, flush=True)


def reveal_frames(masked, restore, synthetic):
    """Copy only revealed entries, preserving all other blanks and submitted values."""
    panel = masked.iloc[np.repeat(np.arange(len(masked)), synthetic.shape[1])].reset_index(
        drop=True
    )
    flat = synthetic.reshape(len(panel), -1)
    keep = np.repeat(restore.to_numpy(), synthetic.shape[1], axis=0)
    if not np.array_equal(keep, np.isfinite(flat)):
        raise ValueError("Wrong synthetic disclosure")
    cols = list(restore)
    original = panel[cols].to_numpy()
    if np.isfinite(original[keep]).any():
        raise ValueError("Would replace a submitted reading")
    panel[cols] = np.where(keep, flat, original)
    return panel


def predict(model, train, donors, proc, raw, clock, rng):
    """Unbiased integration over the same sixteen age blocks as personal()."""
    possible = possible_ages(model, train.exam_age, proc, raw, STEPS)
    index = rng.integers(STEPS, size=len(proc))
    people = proc.copy()
    people["exam_age"] = possible[np.arange(len(proc)), index]
    scores, _ = reconstruct(model, train, donors, people, raw, clock, positions=index)
    # Age blocks with more usable profiles have more mass. Accept a block
    # in proportion to that count. On rejection, integrate the full grid.
    probe = rng.integers(NODES, size=len(proc))
    keep = np.isfinite(scores[np.arange(len(proc)), probe])
    out = np.full(len(proc), np.nan)
    locked = scale(clock)
    out[keep] = np.nanmean(years(locked, scores[keep]), axis=1)
    redo = np.flatnonzero(~keep)
    for start in range(0, len(redo), 512):
        ix = redo[start : start + 512]
        full, _ = personal(model, train, donors, proc.iloc[ix], raw.iloc[ix], clock)
        blocks = full.reshape(len(ix), STEPS, NODES)
        np.testing.assert_allclose(
            blocks[np.arange(len(ix)), index[ix]], scores[ix], rtol=1e-12, atol=1e-12
        )
        valid = np.isfinite(full).any(axis=1)
        out[ix[valid]] = np.nanmean(years(locked, full[valid]), axis=1)
    return out, len(redo)


def inner(database, private, sex, tag="personal"):
    clock, model, train, donors, people, masked, restore, saved = inputs(
        database, private, sex, tag
    )
    if tag != "personal":
        private = private / tag
    proc = people[["sex", "wave", "source"]]
    with np.load(private / f"synthetic-{sex}.npz") as cache:
        np.testing.assert_array_equal(cache["fields"], np.asarray(list(restore), dtype=str))
        np.testing.assert_array_equal(cache["requested"], restore.to_numpy())
        np.testing.assert_array_equal(
            cache["take"], outer_indices(np.isfinite(saved), np.random.default_rng(829016 + sex))
        )
        values = cache["values"]
    for part in range(REPEATS):
        rng = np.random.default_rng(203035 + 100 * sex + part)
        outcome = np.empty((len(proc), STEPS))
        exact = 0
        for start in range(0, len(proc), 1024):
            sl = slice(start, start + 1024)
            group = proc.iloc[sl]
            repeat = np.repeat(np.arange(len(group)), STEPS)
            reveal = values[sl, part * STEPS : (part + 1) * STEPS]
            x = reveal_frames(masked.iloc[sl], restore.iloc[sl], reveal)
            meta = group.iloc[repeat].reset_index(drop=True)
            estimate, more = predict(model, train, donors, meta, x, clock, rng)
            outcome[sl] = estimate.reshape(len(group), STEPS)
            exact += more
            print("Rescored", sex, part, start + len(group), more, flush=True)
        np.savez(private / f"rescored-{sex}-{part}.npz", estimates=outcome, exact=exact)
        print("Finished", sex, part, np.isfinite(outcome).sum(), flush=True)


def estimates(partial, real, ghost, design=None):
    """Changes in the same group with real and simulated panels returned."""
    for name, take in bands(partial).items():
        x = partial[take]
        r = real[take] - x
        replicate = ghost[take] - x[:, None]
        g = replicate.mean(axis=1)
        remaining = r - g
        # Across-person independence of the stratified integrations permits
        # estimating simulation noise separately, including in small groups.
        simulation_var = replicate.var(axis=1, ddof=1) / replicate.shape[1]
        # Equivalent to multiplying shifts from distinct repeats. A noisy
        # integration alone should not count as a systematic individual shift.
        mean_square = np.mean(g**2 - simulation_var)
        row = dict(
            group=name,
            people=len(x),
            simulations=len(x) * ghost.shape[1] * STEPS,
            partial=x.mean(),
            simulated_change=g.mean(),
            numerical_se=np.sqrt(simulation_var.sum()) / len(x),
            real_change=r.mean(),
            real_minus_simulated=remaining.mean(),
            individual_mean_square=mean_square,
            individual_rms=np.sqrt(mean_square) if mean_square >= 0 else np.nan,
        )
        if design is not None and not name.endswith("tenth"):
            z = np.zeros(len(take))
            for label, a in (("simulated", g), ("difference", remaining)):
                z[take] = (a - a.mean()) / len(x)
                d = margin(design, z)
                row.update({label + "_low": a.mean() - d, label + "_high": a.mean() + d})
        if name in ("all", "below 80"):
            dx = x - x.mean()
            for label, a in (("simulated", g), ("real", r)):
                row[label + "_slope"] = 1 + dx @ a / (dx @ dx)
        yield row


def draw(table, path):
    """Compare reveals on the same scale and with the same people in both arms."""
    import matplotlib.pyplot as plt

    labels = ["<35", "35–45", "45–55", "55–65", "65–75", "75–85", "85+"]
    x = np.arange(len(labels))
    ink = "#153047"
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.9), sharey=True)
    fig.subplots_adjust(left=0.07, right=0.985, bottom=0.19, top=0.72, wspace=0.08)
    fig.text(
        0.035, 0.90, "How much does the age estimate change?", color=ink, size=17, weight="bold"
    )
    fig.text(
        0.035, 0.825, "Mean change in years after restoring the hidden panels", color=ink, size=11
    )
    for side, ax in zip(SIDES, axes, strict=True):
        rows = table[(table.sex == side) & (table["sample"] == "personal")]
        rows = rows[rows.group.str.contains("to under|below 35|85 or more")]
        ax.set_title(side.title(), color=ink, weight="bold", pad=9)
        ax.spines[:].set_visible(False)
        ax.set_xticks(x, labels)
        ax.tick_params(length=0, colors=ink, pad=6, labelsize=9)
        ax.set_axisbelow(True)
        ax.set_yticks([-4, 0, 4, 8, 12])
        ax.set_ylim(-5.2, 14.1)
        ax.set_xlim(-0.55, 6.6)
        ax.grid(axis="y", color="#e0e9f0")
        ax.axhline(0, color="#637d90", lw=1)
        for key, offset, title, color, marker in [
            ("simulated", -0.105, "Simulated readings", "#1464ae", "o"),
            ("real", 0.105, "Real readings", "#b54721", "D"),
        ]:
            y = rows[key + "_change"].to_numpy()
            err = np.vstack([y - rows[key + "_low"], rows[key + "_high"] - y])
            ax.errorbar(
                x + offset,
                y,
                yerr=err,
                fmt=marker,
                color=color,
                capsize=3,
                ms=5,
                elinewidth=1.6,
                label=title,
            )
        ax.set_xlabel("Partial estimate in years", color=ink, labelpad=10)
    axes[1].legend(
        loc="lower right",
        bbox_to_anchor=(1, 1.14),
        frameon=False,
        ncols=2,
        fontsize=10,
        labelcolor=ink,
        handletextpad=0.2,
        columnspacing=1.2,
    )
    fig.savefig(path, dpi=160, facecolor="white")
    plt.close(fig)


def report(database, private, out):
    rows = []
    for sex, side in enumerate(SIDES, 1):
        clock = instrument(side)
        keys = [term["metric"] for term in clock["terms"]]
        for tag in ("personal", "paired"):
            first, last, usable = load_comparison(private, side, tag)
            partial, real = [
                np.nanmean(years(scale(clock), a["scores"][usable]), axis=1) for a in (last, first)
            ]
            design = None
            folder = private
            if tag == "personal":
                design = sampling_units(database / f"private-{sex}", sex, keys, first, usable)
            else:
                folder = private / tag
            replicates = []
            for part in range(REPEATS):
                with np.load(folder / f"rescored-{sex}-{part}.npz") as saved:
                    a = saved["estimates"]
                    if a.shape != (len(partial), STEPS) or not np.isfinite(a).all():
                        raise ValueError("Unscorable synthetic submission")
                    replicates.append(a.mean(axis=1))
            ghost = np.column_stack(replicates)
            rows.extend(
                dict(sex=side, sample=tag, **r) for r in estimates(partial, real, ghost, design)
            )
    table = pd.DataFrame(rows)
    prior = pd.read_csv(out / "reveal.csv")
    columns = ["sex", "sample", "group"]
    pd.testing.assert_frame_equal(table[columns], prior[columns])
    for k in ("people", "partial", "real_change"):
        np.testing.assert_allclose(table[k], prior["change" if k == "real_change" else k])
    table["real_low"], table["real_high"] = prior.change_low, prior.change_high
    draw(table, out / "consistency.png")
    table.to_csv(out / "consistency.csv", index=False, float_format="%.8g", lineterminator="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("database", "private", "report"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    for sex in (1, 2):
        for tag in ("personal", "paired"):
            outer(args.database, args.private, sex, tag)
            inner(args.database, args.private, sex, tag)
    report(args.database, args.private, args.report)
