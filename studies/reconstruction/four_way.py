"""Evaluate alternative reconstructions on frozen masks. Export aggregates only."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from lwc.combined import SIDES, scale

from .age_bias import load_comparison, years
from .alternatives import comparison, prepare
from .consistency import inputs
from .gaps import contributions, observations, products
from .reveal import bands, margin

GROUPS = ("all", "lowest tenth", "35 to under 45", "highest tenth", "below 80")


def errors(x, reference, baseline, lo, hi, design=None):
    delta = reference - x
    dx = x - x.mean()
    b = dx @ (reference - reference.mean()) / (dx @ dx) if np.ptp(x) > 0 else np.nan
    result = dict(
        partial=x.mean(),
        richer=reference.mean(),
        shift=delta.mean(),
        mae=np.abs(delta).mean(),
        median_error=np.median(np.abs(delta)),
        rmse=np.sqrt(np.mean(delta**2)),
        slope=b,
        inside=np.mean((reference >= lo) & (reference <= hi)),
        width=(hi - lo).mean(),
    )
    if baseline is None:
        return result
    diff = np.abs(delta) - np.abs(reference - baseline)
    result.update(mae_difference=diff.mean(), improved=np.mean(diff < 0))
    if design is not None:
        d = margin(design, (diff - diff.mean()) / len(x))
        result.update(difference_low=diff.mean() - d, difference_high=diff.mean() + d)
    return result


def load(private, tag, sex, arms):
    data = {}
    for arm in arms:
        with np.load(private / f"four-{tag}-{sex}-{arm}.npz") as result:
            data[arm] = dict(result)
    valid = np.logical_and.reduce(
        [np.isfinite(x[field][:, 0]) for x in data.values() for field in ("partial", "restored")]
    )
    return data, valid


def choose(private):
    """Give men and women equal weight. Pick a challenger before opening the audit."""
    losses = []
    for sex in (1, 2):
        data, valid = load(private, "personal", sex, [1, 2, 3, 4])
        reference = data[1]["restored"][valid, 0]
        losses.append([np.abs(v["partial"][valid, 0] - reference).mean() for v in data.values()])
    means = np.mean(losses, axis=0)
    print("Equal-sex MAE", means)
    return 2 + int(np.argmin(means[1:]))


def results(database, private, sex, tag, arms):
    clock, model, _, _, p, _, restore, _ = inputs(database, private, sex, tag)
    side = SIDES[sex - 1]
    first, last, allowed = load_comparison(private, side, tag)
    data, valid = load(private, tag, sex, arms)
    if len(p) != len(valid) or not p.index.is_unique:
        raise ValueError("Wrong cohort")
    for stage, stored in [("partial", last), ("restored", first)]:
        ref = np.nanmean(years(scale(clock), stored["scores"][allowed]), axis=1)
        np.testing.assert_allclose(data[1][stage][:, 0], ref, rtol=1e-12, atol=1e-12)
    partial = data[1]["partial"][valid, 0]
    fixed = data[1]["restored"][valid, 0]
    actual = contributions(clock, observations(database / f"private-{sex}", p, model.keys))[valid]
    hidden = restore[model.keys].to_numpy()[valid]
    visible = np.isfinite(actual) & ~hidden
    wave = p.wave.to_numpy()[valid]
    design = (
        p.loc[valid, ["wave", "stratum", "psu"]].reset_index(drop=True)
        if tag == "personal"
        else None
    )
    table, coverage = [], []
    for arm, value in data.items():
        x, lo, hi, effective = value["partial"][valid].T
        restored = value["restored"][valid, 0]
        base = dict(sample=tag, sex=side, method=arm)
        # For this comparison only terms that really can be disclosed contribute.
        y = value["expected"][valid]
        measured, predicted = products(visible, hidden, actual, y, wave)[:, 0]
        gap = np.where(hidden, y - actual, 0.0).sum(axis=1)
        lab = value["lab"]
        coverage.append(
            dict(
                **base,
                original=int(first["total"]),
                eligible=len(allowed),
                prior_unscorable=(~allowed).sum(),
                participants=len(valid),
                partial_lost=(value["count"] == 0).sum(),
                richer_lost=(value["later"] == 0).sum(),
                lost_either=((value["count"] == 0) | (value["later"] == 0)).sum(),
                common=valid.sum(),
                mean_valid=value["count"][valid].mean(),
                median_effective=np.median(effective),
                p05_effective=np.quantile(effective, 0.05),
                min_effective=np.min(effective),
                local_laws=len(lab),
                local_only=(lab[:, 0] == 0).sum() if len(lab) else 0,
                actual=measured,
                estimated=predicted,
                recovery=predicted / measured,
                revealed_terms_mae=np.abs(gap).mean(),
                revealed_terms_rmse=np.sqrt(np.mean(gap**2)),
            )
        )
        fixed_groups = bands(partial)
        for group_rule, groups in [("fixed", fixed_groups), ("regrouped", bands(x))]:
            for group in GROUPS:
                keep = groups[group]
                for target, ref in [("fixed", fixed), ("own", restored)]:
                    metrics = errors(
                        x[keep],
                        ref[keep],
                        partial[keep] if target == "fixed" else None,
                        lo[keep],
                        hi[keep],
                        design if group == "all" and target == "fixed" else None,
                    )
                    table.append(
                        dict(
                            **base,
                            groups=group_rule,
                            target=target,
                            group=group,
                            people=keep.sum(),
                            shared=(fixed_groups[group] & keep).sum(),
                            **metrics,
                        )
                    )
    return table, coverage, p.index


def report(database, private, out):
    winner = choose(private)
    groups, checks = [], []
    for sex in (1, 2):
        g, c, main = results(database, private, sex, "personal", [1, 2, 3, 4])
        h, d, audit = results(database, private, sex, "paired", list(dict.fromkeys([1, winner, 3])))
        if len(main.intersection(audit)):
            raise ValueError("Overlapping evaluation groups")
        groups.extend(g + h)
        checks.extend(c + d)
    out.mkdir(exist_ok=True, parents=True)
    for file, rows in [("four-way", groups), ("four-coverage", checks)]:
        pd.DataFrame(rows).to_csv(out / f"{file}.csv", index=False, float_format="%.10g")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("private", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("stage", choices=["main", "audit", "extra", "report"])
    args = parser.parse_args()
    if args.stage == "main":
        for sex in (1, 2):
            prepare(args.database, args.private, sex)
            comparison(args.database, args.private, sex)
        print("Selected challenger", choose(args.private))
    elif args.stage == "audit":
        winner = choose(args.private)
        for sex in (1, 2):
            comparison(args.database, args.private, sex, winner)
    elif args.stage == "extra":
        if choose(args.private) != 3:
            for sex in (1, 2):
                comparison(args.database, args.private, sex, 3, extra=True)
    else:
        report(args.database, args.private, args.out)


if __name__ == "__main__":
    main()
