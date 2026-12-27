"""One short-term repeatability test per quantity across all returning adults."""

import hashlib
import json

import numpy as np
from scipy.stats import false_discovery_control, t

from lwc.screen import FDR
from research.context import names
from research.results import SHARED

from . import grip, report
from .agreement import jackknife
from .curves import SCREEN, survivors
from .files import verify
from .first_pass import components, development, inference
from .pairs import repeated

EARLY, LATE = "early", "late"
BOTH = (EARLY, LATE)
GRIP = (grip.BEST, grip.SUM)


def time_check(c, deleted, days, targets):
    """Approximate a linear trend using one jackknife pseudo-value per person."""
    n = len(days)
    if np.ptp(days) == 0 or n < 4 or not np.isfinite(deleted).all():
        return None
    x = np.column_stack([np.ones(n), days - days.mean()])
    # Center at the observed agreement.
    y = c + (n - 1) * (deleted.mean() - deleted)
    inv = np.linalg.pinv(x)
    beta = inv @ y
    residual = y - x @ beta
    leverage = np.sum(x * inv.T, axis=1)
    if leverage.max() >= 1 - 1e-12:
        return None
    scaled = inv * (residual / (1 - leverage))
    covariance = scaled @ scaled.T

    def at(v):
        point = float(v @ beta)
        se = float(np.sqrt(v @ covariance @ v))
        if not se > 0:
            return {}
        delta = t.ppf(0.975, n - 2) * se
        return dict(estimate=point, lo=float(point - delta), hi=float(point + delta), se=se)

    slope = at(np.array([0, 7]))
    if slope:
        slope["p"] = float(2 * t.sf(abs(slope["estimate"] / slope["se"]), n - 2))
    return dict(
        week=slope,
        days={
            str(day): at(np.array([1, day - days.mean()]))
            for day in targets
            if days.min() <= day <= days.max()
        },
    )


def inventory(data=None):
    """Replay archived proposals with the exact population on which they were tested."""
    if data and data["screening"] == "screening-v2026-12-26.3":
        archived = report.read()
        if (archived["screening"], archived["screen_sha256"]) != (
            data["screening"],
            data["screen_sha256"],
        ):
            raise ValueError("Archived Step 13 input changed")
        rows = archived["rows"]
    else:
        if (
            data
            and data["screen_sha256"]
            != hashlib.sha256(SCREEN.read_text(encoding="utf8").encode()).hexdigest()
        ):
            raise ValueError("The Step 13 input changed")
        info = names()
        rows = [dict(metric=r["metric"], name=info[r["metric"]][0]) for r in survivors()]
    labels = {}
    for row in rows:
        k = row["metric"]
        labels[k] = dict(metric=k, key=SHARED.get(k, k), name=row["name"])
    return sorted(labels.values(), key=lambda r: r["name"].casefold())


def reference(days):
    """Choose one boundary from all return dates before checking any measurements."""
    dates = np.asarray(days)
    if not dates.size or not np.isfinite(dates).all() or (dates < 1).any() or (dates % 1).any():
        raise ValueError("Invalid dates")
    lower, split, upper = np.quantile(dates, [0.25, 0.50, 0.75])
    if split <= 0 or split >= dates.max():
        raise ValueError("No support for two return periods")
    return dict(
        n=len(dates),
        first=int(dates.min()),
        last=int(dates.max()),
        split=int(split),
        early=int((dates <= split).sum()),
        cuts=list(range(int(np.ceil(lower)), int(np.floor(upper)) + 1)),
        counts=np.bincount(dates.astype(int)).tolist(),
    )


def previous(a, b, age, sex):
    """Recreate the two earlier adjustments solely for the change table."""

    def point(x, y, ag, sx):
        for covariate in (None, sx):
            fit = components(x, y, ag, covariate)
            yield fit["agreement"][0] if fit is not None else np.nan

    estimates = list(point(a, b, age, sex))
    reps = np.array(
        [list(point(*(np.delete(x, i) for x in (a, b, age, sex)))) for i in range(len(a))]
    )
    results = {}
    for j, key in enumerate(("age_only", "age_sex")):
        c = estimates[j]
        if np.isfinite(c):
            results[key] = dict(
                agreement=float(c), **(inference(c, reps[:, j], greater=True) or {})
            )
    return results


def sample(a, b, days, sex, *, trend=False):
    """Pooled agreement. Sex is used only for a diagnostic holding the prior sex term fixed."""
    if not len(days):
        return {}
    result, deleted = jackknife(a, b, sex)
    summary = dict(
        n=len(days),
        first_day=int(min(days)),
        last_day=int(max(days)),
        median_days=float(np.median(days)),
        **result,
    )
    if trend and "p" in result.get("rank", {}):
        summary["trend"] = time_check(result["rank"]["agreement"], deleted, days, (7, 14, 21, 28))
    return summary


def measurements(values):
    """Preserve ties after arithmetic on the source measurements.

    In this edition adjacent unequal results are either within four binary
    precision steps or more than 67 million steps apart. Keep twelve
    significant digits, well beyond the precision of the original fields.
    """
    x = values.to_numpy(float)
    return np.array([float(f"{v:.12g}") for v in x])


def native_rfm(a, b, sex, days, split):
    """Check the sex-dependent label of the shared waist-to-height quantity."""
    # Same formula as lwc.measure.common, using the ratio as the source.
    values = 64 - 20 / np.array([a, b]) + 12 * (sex - 1)
    return {
        key: jackknife(*values[:, mask])[0]["rank"]
        for key, mask in ((EARLY, days <= split), (LATE, days > split))
    }


def nhanes(study, repeat, k, design, *, history=True):
    second, lags = repeat
    if k not in study.values or k not in second:
        return {}
    ix = study.values[k].dropna().index.intersection(second[k].dropna().index)
    if not len(ix):
        return {}
    people = study.people.loc[ix]
    if not ix.is_unique or not people.wave.eq("III").all() or not people.sex.isin([1, 2]).all():
        raise ValueError("Unexpected repeat sample")
    a = measurements(study.values.loc[ix, k])
    b = measurements(second.loc[ix, k])
    days = lags.loc[ix].to_numpy(float)
    sex = people.sex.to_numpy(float)
    if not np.isfinite(days).all() or days.min() < 1 or days.max() > design["last"]:
        raise ValueError("Inconsistent dates")
    split = design["split"]
    output = {}
    if k == SHARED[6636]:
        output["native_rfm"] = native_rfm(a, b, sex, days, split)
    for key, mask in (
        ("all", days > 0),
        (EARLY, days <= split),
        (LATE, days > split),
        ("first14", days <= 14),
        ("after14", days > 14),
        ("next14", (days > 14) & (days <= 28)),
    ):
        result = sample(a[mask], b[mask], days[mask], sex[mask], trend=key == "all")
        if history and key in ("all", *BOTH) and mask.sum() > 2:
            result.update(
                previous(a[mask], b[mask], people.exam_age.to_numpy(float)[mask], sex[mask])
            )
        output[key] = result
    output["cuts"] = {}
    for cut in design["cuts"]:
        if cut == split or cut == 14:
            fields = BOTH if cut == split else ("first14", "after14")
            probs = [output[j].get("rank", {}).get("p") for j in fields]
        else:
            probs = [
                jackknife(a[m], b[m])[0].get("rank", {}).get("p") for m in (days <= cut, days > cut)
            ]
        output["cuts"][str(cut)] = None if None in probs else max(probs)
    return output


def build(data, external, *, history=True):
    verify(data)
    study = development()
    repeat = repeated(data, study)
    design = reference(repeat[1].loc[repeat[0].index])
    hands, dominant = grip.analyze(external, design["split"], design["last"])
    evidence = {}
    for k in sorted({row["key"] for row in inventory()}):
        row = nhanes(study, repeat, k, design, history=history)
        if row and k in hands:
            raise ValueError("Reconcile new bilateral source")
        evidence[k] = hands.get(k, row)
        if len(evidence) % 20 == 0:
            print(len(evidence), "quantities checked", flush=True)
    return dict(
        screening=json.loads((SCREEN.parents[1] / "release.json").read_text(encoding="utf8"))[
            "tag"
        ],
        screen_sha256=hashlib.sha256(SCREEN.read_text(encoding="utf8").encode()).hexdigest(),
        reference=design,
        dominant=dominant,
        leg=grip.leg_check(external),
        evidence=evidence,
    )


def adjust(p):
    """One family for all quantities. Keep missing tests in the denominator only."""
    if not p:
        return {}
    corrected = false_discovery_control([1.0 if x is None else x for x in p.values()], method="bh")
    return {k: (float(q) if p[k] is not None else None) for k, q in zip(p, corrected, strict=True)}


def test(row, windows=BOTH, scale="rank", *, exercise=False):
    """The intersection claim needs evidence in every specified time window."""
    records = [
        row.get(w, {})
        if not (exercise and w == LATE and "studies" in row)
        else row["studies"]["exercise"]
        for w in windows
    ]
    p = [r.get(scale, {}).get("p") for r in records]
    return None if None in p else max(p)


def change(row):
    """Two-sided, independent-window comparison, separate from the retention test."""
    a, b = (row.get(w, {}) for w in BOTH)
    if test(row) is None:
        return None
    va, vb = (r["rank"]["se_z"] ** 2 for r in (a, b))
    da, db = (r["rank"].get("df", r["n"] - 1) for r in (a, b))
    df = (va + vb) ** 2 / (va**2 / da + vb**2 / db)
    delta = np.arctanh(b["rank"]["agreement"]) - np.arctanh(a["rank"]["agreement"])
    return float(2 * t.sf(abs(delta) / np.sqrt(va + vb), df))


def precision(row):
    """Hypothetical equal point estimates with the observed period-specific errors."""
    if test(row) is None or test(row, ("all",)) is None:
        return None
    delta = np.arctanh(row["all"]["rank"]["agreement"]) - np.arctanh(0.5)
    return float(max(t.sf(delta / row[w]["rank"]["se_z"], row[w]["n"] - 1) for w in BOTH))


def compare(data):
    evidence = data["evidence"]
    if set(evidence) != {r["key"] for r in inventory(data)}:
        raise ValueError("Reconcile the list with Step 13")

    # Recalculate the entire family for each sensitivity analysis, even if the
    # number of estimable quantities differs. None can modify the primary test.
    def family(get):
        return adjust({k: get(v) for k, v in evidence.items()})

    results = dict(
        primary=family(test),
        mixed=family(lambda r: test(r, ("all",))),
        # Same eligible cohorts and correction denominator for all age comparisons.
        mixed_nhanes=family(lambda r: None if "studies" in r else test(r, ("all",))),
        two_weeks=family(lambda r: test(r, ("first14", "after14"))),
        four_weeks=family(lambda r: test(r, ("first14", "next14"))),
        exercise=family(lambda r: test(r, exercise=True)),
        difference=family(change),
        slope=family(lambda r: (r.get("all", {}).get("trend") or {}).get("week", {}).get("p")),
        precision=family(precision),
    )
    for scale in ("raw", "age_sex", "age_only", "sex_only"):
        results[scale] = family(lambda r, s=scale: test(r, scale=s))
        results["mixed_" + scale] = family(lambda r, s=scale: test(r, ("all",), s))
    for cut in data["reference"]["cuts"]:
        results[f"day_{cut}"] = family(lambda r, c=cut: r.get("cuts", {}).get(str(c)))
    return results


def kept(q):
    return q is not None and q <= FDR


def decision(key, row, q):
    if kept(q):
        if any(row[w]["rank"]["agreement"] <= 0.5 for w in BOTH):
            raise ValueError("Incorrect tail in eligibility test")
        return "keep"
    if key in GRIP and q is None:
        return "open"
    if not row or any(not row.get(w) for w in BOTH):
        return "missing"
    return "inconclusive"


def decisions(data):
    results = compare(data)
    for label in inventory(data):
        k = label["key"]
        row = data["evidence"][k]
        q = {name: values[k] for name, values in results.items()}
        yield dict(**label, **row, q=q, p=test(row), decision=decision(k, row, q["primary"]))
