"""Recompute Step 14 from the paired readings using a separate error calculation."""

import argparse
from math import fsum, sqrt
from pathlib import Path
from statistics import median, quantiles, stdev

import numpy as np
from scipy.special import stdtr

from . import grip, step14
from .check_pooled import retest_days
from .curves import survivors
from .files import verify
from .pairs import repeated


def reference(errors):
    """Compute the signed margin directly, without the paired test implementation."""
    n = len(errors)
    base, own = zip(*errors, strict=True)
    margin = [a / 2 - b for a, b in errors]
    statistic = fsum(margin) / (sqrt(n) * stdev(margin))
    return dict(
        n=n,
        population_mae=fsum(base) / n,
        personal_mae=fsum(own) / n,
        reduction=1 - fsum(own) / fsum(base),
        statistic=statistic,
        p=float(stdtr(n - 1, -statistic)),
    )


def check_fields(calculated, recorded):
    for key, value in calculated.items():
        np.testing.assert_allclose(value, recorded[key], rtol=2e-10, atol=1e-250, err_msg=key)


def check_grip(folder, rows):
    """Use published hand maxima where available and reconstruct the others."""
    young = grip.load(folder, "young").get_sheet_by_index(0).to_python(skip_empty_area=False)[4:]
    cancer = (
        grip.load(folder, "survivors").get_sheet_by_index(0).to_python(skip_empty_area=False)[1:]
    )
    hands = dict(
        young=[(max(r[1:4]), max(r[4:7]), max(r[11:14]), max(r[14:17])) for r in young],
        survivors=[(r[26], r[20], r[29], r[23]) for r in cancer],
    )
    result = {}
    for k, operation in [(53, max), (7191, min), (7074, sum)]:
        errors = []
        for key, records in hands.items():
            x = [round(operation(r[:2]), 2) for r in records]
            y = [round(operation(r[2:]), 2) for r in records]
            low, mid, high = quantiles(x, n=4, method="inclusive")
            width = high - low
            raw = [(abs(b - mid), abs(a - b)) for a, b in zip(x, y, strict=True)]
            check_fields(dict(median=mid, iqr=width, **reference(raw)), rows[k]["studies"][key])
            # Divide the errors here, independently of centering or scaling the visits.
            errors.extend((a / width, b / width) for a, b in raw)
        result[k] = reference(errors)
        check_fields(result[k], rows[k]["pooled"])
        check_fields(result[k], rows[k]["early"])
        if rows[k].get("late"):
            raise ValueError("Neither bilateral grip study covers the later period")
    return result


def correct(p, m):
    """Missing p-values have rank after the measured results and adjusted value one."""
    best = 1.0
    out = {}
    for j, k in reversed(list(enumerate(sorted(p, key=p.get), 1))):
        best = min(best, p[k] * m / j)
        out[k] = best
    return out


def check(path, external, *, cache=False):
    data = step14.load()
    rows = {r["metric"]: r for r in data["rows"]}
    ids = {r["metric"] for r in survivors()}
    if set(rows) != ids:
        raise ValueError("Inconsistent candidate list")
    inputs = {r["metric"]: r for r in data["auxiliary"]}
    required = {j for r in rows.values() for j in r.get("inputs", [])}
    if set(inputs) != required - ids:
        raise ValueError("Missing or duplicate input test")
    rows.update(inputs)
    verify(path)
    study = step14.development()
    initial = study.values
    if cache:
        from lwc.splits import sample

        people, cached, _ = sample()
        if set(people.index[people.wave.eq("III")]) != set(initial.index):
            raise ValueError("Development partitions differ")
        common = initial.columns.intersection(cached.columns)
        archived = cached.loc[initial.index, common]
        np.testing.assert_allclose(
            initial[common], archived, rtol=1e-11, atol=1e-12, equal_nan=True
        )
        initial.loc[:, common] = archived
        print(f"Verified {len(common)} first-visit columns against the development tables.")
    second, _ = repeated(path, study)
    dates = retest_days(path)
    split = median([dates[i] for i in second.index])
    if split != data["split"] or len(second) != data["returners"]:
        raise ValueError("Return dates changed")
    hand = check_grip(external, rows)
    p = {
        name: {k: v["p"] for k, v in hand.items()} if name != "late" else {}
        for name in ("pooled", "early", "late", "other_reference")
    }
    for k in sorted(rows.keys() - hand.keys()):
        if k not in initial or k not in second:
            continue
        ref = initial[k].dropna()
        pairs = dict(second[k].dropna().items())
        values = [(v, pairs[i], dates[i]) for i, v in ref.items() if i in pairs]
        if not values:
            continue
        mid = median(ref)
        other = median([v for i, v in ref.items() if i not in pairs])
        row = rows[k]
        check_fields(dict(reference_n=len(ref), median=mid, other_median=other), row)
        errors = {name: [] for name in p}
        for a, b, day in values:
            item = abs(b - mid), abs(b - a)
            errors["pooled"].append(item)
            errors["early" if day <= split else "late"].append(item)
            errors["other_reference"].append((abs(b - other), abs(b - a)))
        for name, vec in errors.items():
            fit = reference(vec)
            check_fields(fit, row[name])
            p[name][k] = fit["p"]
    for name, probs in p.items():
        q = {}
        for family in (ids, inputs):
            q.update(correct({k: probs[k] for k in family if k in probs}, len(family)))
        passed = {k for k, value in q.items() if value <= 0.05}
        for k, row in rows.items():
            if name == "other_reference" and k in hand:
                continue
            recorded = row if name == "pooled" else (row.get(name) or {})
            if k not in q:
                if recorded.get("q") is not None:
                    raise ValueError("Unmatched test")
            else:
                check_fields(dict(q=q[k]), recorded)
            excluded = set(row.get("inputs", [])) - passed
            eligible = k in passed and not excluded
            if name == "pooled" and (
                eligible != (row["decision"] == "retain")
                or excluded != set(row.get("blocked_by", []))
            ):
                raise ValueError("Disagreement with independent decision")
        if step14.selected(data, name) != {
            k for k in ids & passed if set(rows[k].get("inputs", [])) <= passed
        }:
            raise ValueError(f"Independent input check failed for {name}")
    print(
        f"Checked {len(p['pooled'])} pooled tests, {len(ids)} decisions, "
        f"{len(inputs)} extra inputs and all sensitivity tests."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nhanes", type=Path)
    parser.add_argument("grip", type=Path)
    parser.add_argument(
        "--cache", action="store_true", help="Also verify the prepared development tables"
    )
    args = parser.parse_args()
    check(args.nhanes, args.grip, cache=args.cache)
