"""Reader views of observed survival contrasts and decision scores."""

import numpy as np

from .context import COUNTS, names
from .curves import predictions
from .implications import expected
from .records import SEX
from .results import SHARED
from .rms import curve, domain, illustration, mean_se


def number(x):
    return f"{x:.5g}".replace("-", "−")


def span(a, b):
    return number(a) if a == b else f"{number(a)} to {number(b)}"


def zoom(x, best):
    a, b = x
    lo, hi = best
    margin = (b - a) / 10
    return max(lo - margin, a), min(hi + margin, b)


def view(m, age, limits):
    score = curve(m, age=age)
    best = score.minimum(limits)
    lo, hi = limits
    low, high = zoom(limits, best)
    x = np.unique(np.r_[np.linspace(lo, hi, 181), np.linspace(low, high, 101), best])
    loss, se = mean_se(m, x, age=age)
    raw = np.interp(x, score.x, score.raw)
    table = np.column_stack([x, score.at(x), raw, loss, se])
    if not np.isfinite(table).all():
        raise ValueError("Missing score")
    return dict(
        age=age,
        bounds=limits,
        best=best,
        focus=[low, high],
        moved=float(np.max(np.abs(score.y - score.raw))),
        rows=table.round(10).tolist(),
    )


def plots(m):
    r = m["rms"]
    bounds = illustration(m)
    if not bounds:
        return {"unavailable": r["summary"]["unavailable"]}
    age = r["illustration"]["age"]
    a = expected(m, age)
    lo, hi = bounds
    ref = float(np.clip(a, lo, hi))
    c = m["smooth"]
    xx = np.unique(
        np.r_[np.linspace(lo, hi, 181), ref, a + np.asarray(m["cuts"]), a + np.asarray(c["x"])]
    )
    xx = xx[(xx >= lo) & (xx <= hi)]
    base = np.clip(ref - a, c["x"][0], c["x"][-1])
    mu, lower, upper = predictions(c, xx - a, base)
    table = np.column_stack([xx, mu, lower, upper])
    if not np.isfinite(table).all():
        raise ValueError("Missing contrast")
    scores = [view(m, age, bounds)]
    if age != 40 and m["age_knots"][0] <= 40 <= m["age_knots"][-1]:
        aa, bb = domain(m, 40)
        if aa < bb:
            scores.append(view(m, 40, (aa, bb)))
    return dict(
        age=age,
        reference=ref,
        typical=a == ref,
        flags=r["assay"]["flagged"],
        minimum=r["assay"]["minimum"],
        curve=table.round(10).tolist(),
        scores=scores,
    )


def worked(e):
    """Evaluate a fixed, reproducible example independent of which markers pass."""
    m = e.rows[53, 1]["model"]
    c = curve(m, age=40)
    return c, mean_se(m, 45, age=40)


def low_examples(e):
    """Show how the bounded mean and uncertainty affect the low ends in the figure."""
    age = 40
    rdw = e.rows[106, 1]["model"]
    crp = e.rows[1125, 1]["model"]
    r = curve(rdw, age=age)
    c = curve(crp, age=age)
    first, last = r.minimum()
    floor = float(c.x[0])
    at = round(first, 2)
    t = rdw["rms"]["month"]
    y = t - float(mean_se(rdw, 11.2, age=age)[0])
    if not (11.2 < at < 12 and first == last and y > t and c.minimum() == [floor, floor]):
        raise ValueError("Review the low-end examples against the new fitted curves")
    lines = [
        "",
        "### Why the lowest score can move",
        "",
        f"At an RDW of 11.2%, the survival curve for men aged {age} predicts **{y:.1f} months lived out of {t}**. "
        "That is impossible. The regression can overshoot because it has no upper bound on time lived.",
        "",
        "For scoring, we keep only plausible losses, from zero to the length of follow-up. "
        "The standard error shows how uncertain the fitted mean is. A larger error can leave more room for loss even at a favorable reading.",
        "",
        "| Reading | Follow-up, months | Fitted months lived | Standard error, months | Bounded score |",
        "|---|---:|---:|---:|---:|",
    ]
    for m, fitted, label, unit, points in (
        (rdw, r, "RDW", "%", [11.2, at, 12]),
        (crp, c, "CRP", " mg/L", [floor, round(floor + 0.1, 2)]),
    ):
        duration = m["rms"]["month"]
        loss, se = mean_se(m, points, age=age)
        for x, value, error in zip(points, duration - loss, se, strict=True):
            lines.append(
                f"| {label} {x:.2f}{unit} | {duration} | {value:.2f} | {error:.2f} | {float(fitted.at(x)):.3f} |"
            )
    lines.extend(
        [
            "",
            f"The lowest RDW score occurs near **{at:.2f}%**. The CRP score reaches its minimum at **{floor:g} mg/L**, "
            "the lowest quantified reading. Neither comparison establishes that the minimum is healthier than nearby readings.",
        ]
    )
    return lines


def table(e):
    cases = [
        (k, s, e.rows[k, s]["model"])
        for k in e.order
        for s in SEX
        if e.rows.get((k, s), {}).get("model")
    ]
    missing = len(e.rows) - len(cases)
    moved = sum(m["rms"]["summary"].get("movement", 0) > 1e-9 for _, _, m in cases)
    shared = sum(k in SHARED for k, _, _ in cases)
    lines = [
        "# How uncertainty changes the score",
        "",
        "The survival curve estimates an average. To score a reading, we also account for how precisely we know that average. A low score can reflect a small estimated loss, a precise estimate or both.",
        "",
        f"Open a measurement to explore the two curves separately. The tables cover {len(cases)} sex-specific results, including {shared} relative fat mass entries that share a fit with waist-to-height ratio. For the other {missing}, we had [no estimable duration](decisions.md). Passing the mortality test was never a condition for drawing a curve.",
        "",
        f"After accounting for uncertainty, we removed extra turns in {moved} of the {len(cases)} scores at the reference ages below (largest adjustment above one billionth of a month). The score can decline and rise once. Either side can be flat or absent.",
        "",
        "The minimum is the lowest score in the displayed range. An **edge** means the data stop there. Close scores need not represent distinguishable survival times. The units are months on a scoring scale, so scores for different follow-up durations cannot be compared directly.",
        "",
        "[Calculation](methods.md#scoring-uncertain-estimates) · [Men](#men) · [Women](#women) · [Assay resolution](#assay-resolution) · [Step 12](../docs/screen.md)",
        "",
        "## What happens at the low end?",
        "",
        "These counts include all ages in each fitted sample. We took the first percentile of the quantified readings and counted everyone at or below it, including ties. Deaths are those recorded by the selected month. The counts describe the data at the boundary. They do not compare people of the same age.",
        "",
        "| Measurement | Sex | Months | Quantified | Lowest 1% through | People | Deaths |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for k, s, m in cases:
        r = m["rms"]
        if r["low_end"]:
            p = r["low_end"]["1"]
            lines.append(
                f"| {e.mark(k, sex=s)} | {SEX[s]} | {r['month']} | {r['quantified']:,} | {number(p['value'])} {e.unit(k)} | {p['n']:,} | {p['deaths']:,} |"
            )
    lines.extend(
        [
            "",
            "## Five examples at age 40",
            "",
            "These curves use the fitted range of deviations from the age average, bounded by quantified readings across the sample. The figures below the graph use a narrower, local range around the age shown in each row. The reference age matters because the same reading can be unusual at one age and typical at another.",
            "",
            "![Scores for five biomarkers in men and women at age 40](figures/rms.png)",
            "",
            "A minimum can fall between two attainable readings. An asterisk marks a test scored in whole numbers. Relative fat mass is shown on the waist-to-height ratio scale used for fitting.",
            *low_examples(e),
        ]
    )
    flags = [
        "",
        "## Assay resolution",
        "",
        "Laboratories sometimes assign the same number to everyone below the detection limit. For example, NHANES III recorded C-reactive protein below 3 mg/L as 2.1 mg/L. We kept these records in the association test. They cannot establish a precise minimum below the limit.",
        "",
        "For numerical examples we require a range supported by quantified readings. Where laboratories differ, another assay may distinguish readings within that range. Possible codes include pronounced clusters near an assay floor. These are precautions, not confirmed lab substitutions. A computed measure can have more than one flagged ingredient. The counts below can therefore overlap.",
        "",
        "| Measurement | Sex | Input | Study | Recorded value | Records | Basis |",
        "|---|---|---|---|---:|---:|---|",
    ]
    for side, sex in SEX.items():
        lines += [
            "",
            f"## {sex}",
            "",
            "| Measurement | Age | Range shown | Unit | Minimum at | Score |",
            "|---|---:|---|---|---|---:|",
        ]
        for k, s, m in cases:
            if s != side:
                continue
            r = m["rms"]
            title = e.mark(k, sex=s)
            if k in COUNTS:
                title += "\\*"
            unit = e.unit(k)
            age = r["illustration"]["age"]
            q = r["summary"]
            if "unavailable" in q:
                lines.append(f"| {title} | {age:g} | No quantified interval | {unit} | — | — |")
            else:
                label = {
                    "low": " (lower edge)",
                    "high": " (upper edge)",
                    "interior": "",
                    "flat": " (flat)",
                }[q["kind"]]
                lines.append(
                    f"| {title} | {age:g} | {span(*q['bounds'])} | {unit} | {span(*q['best'])}{label} | {number(q['score'])} |"
                )
            for entry in r["assay"]["groups"]:
                ingredient = entry["input"]
                name, u = (
                    names()[ingredient]
                    if isinstance(ingredient, int)
                    else (str(ingredient), "mg/dL")
                )
                status = "Possible" if entry["possible"] else "Documented"
                survey = "CRELES 2005 (HSJD)" if entry.get("laboratory") else entry["wave"]
                flags.append(
                    f"| {title} | {sex} | {name} | {survey} | {number(entry['code'])} {u} | {entry['count']:,} | [{status}]({entry['source']}) |"
                )
    return "\n".join(lines + flags) + "\n"
