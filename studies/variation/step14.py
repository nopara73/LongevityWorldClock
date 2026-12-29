"""Step 14. Eliminate unreliable measurements."""

import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.stats import false_discovery_control, t, ttest_rel

from lwc.backfill import COMPONENTS
from lwc.display import NAMES
from lwc.inputs import DIRECT, FIELDS, ingredients
from lwc.measure import III_MISSING, design_weight, measure, survey_height
from lwc.screen import FDR
from lwc.source import linked_wave
from lwc.splits import partition
from research.context import names

from . import grip
from .curves import HERE, SCREEN, survivors
from .decisions import repeat_gap

SNAPSHOT = HERE / "step14.jsonl"
TARGET = 0.0  # Equal mean absolute errors under the null.
OTHER_HAND = COMPONENTS["other_grip"]
HANDS = (grip.BEST, grip.SUM, OTHER_HAND)
# A backfill link may identify the related analyte or the parent formula.
# In the retest register reserve negative raw IDs for inputs with no separate
# matching metric. A spot sample cannot stand in for a timed collection.
PROTOCOL_INPUTS = {"timed_uc": -10069, "timed_min": -10071}
INPUT_IDS = {field: k for k, field in DIRECT.items()} | COMPONENTS | PROTOCOL_INPUTS
CHECKS = ("early", "late", "other_reference")
TITLE = "Eliminate unreliable measurements"


def candidates():
    """Use the Step 13 union. Each biomarker keeps its own scale and test."""
    info = names()
    keys = {r["metric"] for r in survivors()}
    return {
        k: (NAMES.get(k, info[k][0]), info[k][1])
        for k in sorted(keys, key=lambda k: info[k][0].casefold())
    }


def requirements(primary):
    """Use the base readings in the scoring equations, including protocol-specific fields."""
    inputs = {}
    extra = {}
    fields = {}
    for k in primary:
        if k in DIRECT:
            continue
        required = []
        for field in ingredients(k):
            key = INPUT_IDS[field]
            if fields.setdefault(key, field) != field or key == k:
                raise ValueError(f"Resolve distinct protocols for input {field}")
            if key in primary:
                if DIRECT.get(key) != field:
                    raise ValueError(f"Input {field} lacks a matching direct test")
            else:
                extra[key] = (NAMES.get(key, FIELDS[field][0]), FIELDS[field][1])
            required.append(key)
        inputs[k] = required
    return inputs, extra


def source():
    release = json.loads((SCREEN.parents[1] / "release.json").read_text(encoding="utf8"))
    return dict(
        screening=release["tag"],
        screen_sha256=hashlib.sha256(SCREEN.read_text(encoding="utf8").encode()).hexdigest(),
        grip_sha256={k: grip.FILES[k][-1] for k in grip.SHORT},
        target=TARGET,
        fdr=FDR,
    )


def development():
    """Use every eligible initial NHANES III measurement, including nonreturners."""
    primary = candidates()
    _, extra = requirements(primary)
    raw = linked_wave("III", 18, 79)
    expected = set(primary) | set(extra)
    people, values, _, _ = measure(raw, expected)
    # The survey reader uses these fields inside ratios. Expose the very same
    # readings for paired tests only, retaining first-visit eligibility and IDs.
    for key, x in (
        (INPUT_IDS["height"], survey_height(raw)),
        (INPUT_IDS["urine_creatinine"], raw.URP.where(raw.URP < III_MISSING["URP"])),
    ):
        if key in expected:
            x = x.where(design_weight(raw, "III", key).gt(0))
            x.index = "III-" + raw.index.astype(int).astype(str)
            values[key] = x.reindex(values.index)
    keep = partition(people).eq("development")
    # Sex is required to reconstruct some native quantities at the second exam.
    return SimpleNamespace(people=people.loc[keep, ["wave", "sex"]], values=values.loc[keep])


def compare(first, second, median):
    """One person contributes one paired comparison against the fixed median."""
    x, y = np.asarray(first, float), np.asarray(second, float)
    if (
        x.ndim != 1
        or x.shape != y.shape
        or not np.isfinite([x, y]).all()
        or not np.isfinite(median)
    ):
        raise ValueError("Expected complete, matched readings and a finite reference median")
    if not len(x):
        return None
    baseline = np.abs(y - median)
    personal = np.abs(y - x)
    reference_error = float(baseline.mean())
    personal_error = float(personal.mean())
    margin = baseline - personal
    row = dict(
        n=len(x),
        population_mae=reference_error,
        personal_mae=personal_error,
        reduction=1 - personal_error / reference_error if reference_error else None,
        mean_margin=float(margin.mean()),
        sd_margin=None,
        statistic=None,
        p=None,
    )
    if not reference_error or len(x) < 2 or np.ptp(margin) == 0:
        return row
    # This is the one-sample t-test of the paired differences, written in paired form.
    result = ttest_rel(baseline, personal, alternative="greater")
    if not np.isfinite([result.statistic, result.pvalue]).all():
        raise ValueError("Invalid paired t-test")
    row.update(
        sd_margin=float(margin.std(ddof=1)),
        statistic=float(result.statistic),
        p=float(result.pvalue),
    )
    return row


def nhanes(initial, repeat, dates, split):
    """Join only after obtaining M. Timing and reference checks never remove a pair."""
    ref = initial.dropna()
    if not ref.index.is_unique or not repeat.index.is_unique or not dates.index.is_unique:
        raise ValueError("Expected at most one reading per person and visit")
    if not len(ref):
        return {}
    median = float(ref.median())
    row = dict(reference_n=len(ref), median=median)
    ids = ref.index.intersection(repeat.dropna().index)
    if not len(ids):
        return row
    a, b = ref.loc[ids].to_numpy(float), repeat.loc[ids].to_numpy(float)
    days = dates.reindex(ids).to_numpy(float)
    if not np.isfinite(days).all() or np.any(days <= 0) or np.any(days % 1):
        raise ValueError("Missing or invalid elapsed time")
    row.update(
        pooled=compare(a, b, median),
        minimum_days=int(days.min()),
        maximum_days=int(days.max()),
        median_days=float(np.median(days)),
    )
    for key, mask in (("early", days <= split), ("late", days > split)):
        row[key] = compare(a[mask], b[mask], median)
    other = ref.drop(index=ids)
    if len(other):
        row["other_median"] = float(other.median())
        row["other_reference"] = compare(a, b, row["other_median"])
    return row


def standardize(values):
    """Center and scale both visits using only the first visit in this study."""
    x = np.asarray(values, float)
    if x.ndim != 2 or x.shape[1] != 2 or not len(x) or not np.isfinite(x).all():
        raise ValueError("Expected a complete two-visit study")
    lower, median, upper = np.quantile(x[:, 0], [0.25, 0.5, 0.75], method="linear")
    iqr = float(upper - lower)
    if iqr <= 0:
        raise ValueError("First-visit IQR must be positive")
    stats = dict(median=float(median), iqr=iqr, **compare(*x.T, median))
    return (x - median) / iqr, stats


def bilateral(directory, split):
    hands = grip.matching_hands(directory)
    measures = {key: {**grip.bilateral(x), OTHER_HAND: x.min(axis=2)} for key, x in hands.items()}
    result = {}
    for k in HANDS:
        studies, groups = {}, []
        for study, (lo, hi) in grip.SHORT.items():
            values, block = standardize(measures[study][k])
            studies[study] = dict(minimum_days=lo, maximum_days=hi, **block)
            groups.append(values)
        pooled = compare(*np.vstack(groups).T, 0.0)
        row = dict(
            reference_n=pooled["n"],
            studies=studies,
            pooled=pooled,
            minimum_days=min(v[0] for v in grip.SHORT.values()),
            maximum_days=max(v[1] for v in grip.SHORT.values()),
        )
        # A reported range can support a diagnostic period only if it fits entirely.
        for key in ("early", "late"):
            eligible = [
                v
                for v, (lo, hi) in zip(groups, grip.SHORT.values(), strict=True)
                if (hi <= split if key == "early" else lo > split)
            ]
            row[key] = compare(*np.vstack(eligible).T, 0.0) if eligible else None
        result[k] = row
    return result


def adjusted(rows, period):
    """Each missing test contributes one to BH and remains untested in the report."""
    # Only the NHANES reference changes in the nonreturner sensitivity check.
    # Keep the grip tests in the correction so that its family stays fixed.
    p = []
    for r in rows:
        key = "pooled" if period == "other_reference" and "studies" in r else period
        p.append((r.get(key) or {}).get("p"))
    q = false_discovery_control([1.0 if x is None else x for x in p], method="bh")
    return [None if x is None else float(y) for x, y in zip(p, q, strict=True)]


def decision(fit, q):
    if q is None:
        return "untested"
    if fit["reduction"] <= TARGET:
        return "below"
    return "retain" if q <= FDR else "insufficient"


def outcome(row, period="pooled"):
    """A reading's own result, before checking the inputs of a composite."""
    if period == "pooled" or (period == "other_reference" and "studies" in row):
        return decision(row.get("pooled"), row["q"])
    fit = row.get(period) or {}
    return decision(fit, fit.get("q"))


def verdict(row, by_id, period="pooled"):
    own = outcome(row, period)
    failed = [k for k in row.get("inputs", []) if outcome(by_id[k], period) != "retain"]
    # Count a candidate only once. Its own failure takes precedence.
    return ("inputs" if own == "retain" and failed else own), failed


def selected(data, period="pooled"):
    by_id = {r["metric"]: r for r in [*data["rows"], *data["auxiliary"]]}
    return {r["metric"] for r in data["rows"] if verdict(r, by_id, period)[0] == "retain"}


def classify(rows, auxiliary=()):
    """Freeze the candidate tests. Correct the additional input-only tests separately."""
    for family in (rows, auxiliary):
        if not family:
            continue
        for row, q in zip(family, adjusted(family, "pooled"), strict=True):
            row["q"] = q
        for period in CHECKS:
            for row, q in zip(family, adjusted(family, period), strict=True):
                if row.get(period):
                    row[period]["q"] = q
    by_id = {r["metric"]: r for r in [*rows, *auxiliary] if "metric" in r}
    for row in [*rows, *auxiliary]:
        row["decision"], failed = verdict(row, by_id)
        if "inputs" in row:
            row["blocked_by"] = failed


def gap(k):
    if k == 6705:
        return "The repeat visit lacks a timed urine collection paired with serum creatinine."
    if k == INPUT_IDS["timed_uc"]:
        return "A spot urine concentration cannot establish repeatability in a timed collection."
    if k == INPUT_IDS["timed_ml"]:
        return "No repeat volume from a complete timed urine collection."
    if k == INPUT_IDS["timed_min"]:
        return "No repeat record of elapsed minutes for the timed collection."
    if k == 866:
        return "No repeat of the one-minute animal naming task in the linked sample."
    if k == COMPONENTS["ecg_rate"]:
        return "The repeat visit has no heart rate from the same ECG as the QT interval."
    if k == 967:
        return "The second exam has basophil percentages from selected manual smears. We need an automated absolute count."
    if k in {13, 6462, 6463, 6465, 6466, 7113}:
        return "No paired five-minute ECG recordings for the beat-to-beat intervals at rest."
    if k == 911:
        return "The NHANES examiner asked for five stands at the usual pace. The rapid test requires the fastest possible time."
    if k == 30:
        return "No paired measurements at the widest point of the calf. Fixed-site measurements and published correlations cannot supply these errors."
    if k in HANDS:
        return "No eligible bilateral follow-up."
    return repeat_gap(k)


def build(data, external):
    """Independent rebuild with no stored estimates."""
    from .refresh import compute

    return compute((data, external), {}, {})[0]


def validate_fit(fit):
    n = fit["n"]
    base, own = fit["population_mae"], fit["personal_mae"]
    if n < 1 or not np.isfinite([base, own]).all() or min(base, own) < 0:
        raise ValueError("Invalid paired errors")
    np.testing.assert_allclose(fit["mean_margin"], base - own, rtol=1e-10, atol=1e-13)
    if base:
        np.testing.assert_allclose(fit["reduction"], 1 - own / base, rtol=1e-12, atol=1e-14)
    elif fit["reduction"] is not None:
        raise ValueError("Zero prediction error cannot give a relative reduction")
    if fit["p"] is None:
        return
    stat = fit["mean_margin"] * np.sqrt(n) / fit["sd_margin"]
    np.testing.assert_allclose(fit["statistic"], stat, rtol=1e-10, atol=1e-13)
    np.testing.assert_allclose(fit["p"], t.sf(stat, n - 1), rtol=1e-9, atol=1e-300)


def validate(data):
    rows = data["rows"]
    if any(data[key] != value for key, value in source().items()):
        raise ValueError("Reconcile sources and the test rule")
    expected = candidates()
    ids = [r["metric"] for r in rows]
    if sorted(ids) != sorted(expected):
        raise ValueError("Reconcile the Step 13 candidates")
    inputs, extra = requirements(expected)
    auxiliary = data["auxiliary"]
    if sorted(r["metric"] for r in auxiliary) != sorted(extra):
        raise ValueError("Reconcile all additional input tests")
    by_id = {r["metric"]: r for r in [*rows, *auxiliary]}
    for k, r in by_id.items():
        if r.get("inputs") != inputs.get(k):
            raise ValueError(f"Wrong inputs for {k}")
        name, unit = expected[k] if k in expected else extra[k]
        if r["name"] != name or r["unit"] != ("first-visit IQR" if k in HANDS else unit):
            raise ValueError("Measurement name or unit changed")
        if r["decision"] == "untested" and not r.get("gap"):
            raise ValueError("Missing explanation for an untested measurement")
        if not r.get("pooled"):
            continue
        n = r["pooled"]["n"]
        early, late = ((r.get(key) or {}).get("n", 0) for key in ("early", "late"))
        if k in HANDS:
            studies = r["studies"]
            if set(studies) != set(grip.SHORT) or n != sum(v["n"] for v in studies.values()):
                raise ValueError("Reconcile the grip sources")
            # A study spanning the split still contributes to the pooled decision.
            split = data["split"]
            if early != sum(
                v["n"] for v in studies.values() if v["maximum_days"] <= split
            ) or late != sum(v["n"] for v in studies.values() if v["minimum_days"] > split):
                raise ValueError("Reconcile the grip visit periods")
            for key in ("personal_mae", "population_mae"):
                v = sum(x["n"] * x[key] / x["iqr"] for x in studies.values()) / n
                np.testing.assert_allclose(r["pooled"][key], v)
        elif n != early + late:
            raise ValueError("Reconcile the visit periods")
        elif r["reference_n"] < n or not np.isfinite(r["median"]):
            raise ValueError("Invalid first-visit reference")
        for fit in [r.get(key) for key in ("pooled", *CHECKS)] + list(
            r.get("studies", {}).values()
        ):
            if fit:
                validate_fit(fit)
    for family in (rows, auxiliary):
        validate_correction(family)
    for k, row in by_id.items():
        label, blocked = verdict(row, by_id)
        if row["decision"] != label or row.get("blocked_by", []) != blocked:
            raise ValueError(f"Decision disagrees with pooled test or inputs for {k}")
    return rows


def validate_correction(rows):
    if not rows:
        return
    for period in ("pooled", *CHECKS):
        for row, q in zip(rows, adjusted(rows, period), strict=True):
            if period == "other_reference" and "studies" in row:
                continue
            fit = row.get(period) or {}
            actual = row["q"] if period == "pooled" else fit.get("q")
            if q is None or actual is None:
                if q != actual:
                    raise ValueError("Untested measurement assigned a result")
            else:
                np.testing.assert_allclose(actual, q, rtol=1e-9, atol=1e-300)


def load(path=SNAPSHOT):
    meta, *rows = map(json.loads, path.read_text(encoding="utf8").splitlines())
    data = dict(**meta, rows=rows)
    validate(data)
    return data


def freeze(data, path=SNAPSHOT):
    rows = validate(data)
    meta = {k: v for k, v in data.items() if k != "rows"}
    text = "".join(
        json.dumps(r, ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n"
        for r in [meta, *rows]
    )
    path.write_text(text, encoding="utf8", newline="\n")


def main():
    from . import prediction_report as report

    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument(
        "--update",
        nargs="*",
        type=Path,
        metavar="FOLDER",
        help="Reuse verified tests. Optionally supply NHANES and GRIP folders.",
    )
    action.add_argument(
        "--rebuild",
        nargs=2,
        type=Path,
        metavar=("NHANES", "GRIP"),
        help="Independent reproduction without reusing any previous measurements.",
    )
    parser.add_argument("--out", type=Path, default=Path("output/variation"))
    args = parser.parse_args()
    updating = args.rebuild or args.update is not None
    if updating:
        from .refresh import update

        if args.update and len(args.update) != 2:
            parser.error("--update expects no arguments or the NHANES and GRIP directories")
        update(args.rebuild or args.update, fresh=bool(args.rebuild))
    data = load()
    if updating:
        report.write_tables(data)
    report.render(data, args.out)
    print(report.counts(data["rows"]))


if __name__ == "__main__":
    main()
