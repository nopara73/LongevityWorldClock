"""Reader views of observed survival contrasts and decision scores."""

import numpy as np

from .context import COUNTS, names
from .curves import predictions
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


def view(m, limits):
    score = curve(m)
    best = score.minimum(limits)
    lo, hi = limits
    spread = m["cuts"][6] - m["cuts"][2]
    low, high = zoom(limits, best)
    if spread > 0:
        low, high = max(low, best[0] - spread), min(high, best[1] + spread)
    x = np.unique(np.r_[np.linspace(lo, hi, 181), np.linspace(low, high, 101), best])
    loss, se = mean_se(m, x)
    raw = np.interp(x, score.x, score.raw)
    table = np.column_stack([x, score.at(x), raw, loss, se])
    if not np.isfinite(table).all():
        raise ValueError("Missing score")
    return dict(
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
        return {"unavailable": "No comparison within the quantified central range."}
    a = m["smooth"]["reference"]
    lo, hi = bounds
    ref = float(np.clip(a, lo, hi))
    c = m["smooth"]
    xx = np.unique(np.r_[np.linspace(lo, hi, 181), ref, np.asarray(m["cuts"]), np.asarray(c["x"])])
    xx = xx[(xx >= lo) & (xx <= hi)]
    mu, lower, upper = predictions(c, xx, ref)
    table = np.column_stack([xx, mu, lower, upper])
    if not np.isfinite(table).all():
        raise ValueError("Missing contrast")
    return dict(
        reference=ref,
        typical=a == ref,
        flags=r["assay"]["flagged"],
        minimum=r["assay"]["minimum"],
        curve=table.round(10).tolist(),
        score=view(m, domain(m)),
    )


def worked(e):
    """Evaluate a fixed, reproducible example independent of which markers pass."""
    m = e.rows[53, 1]["model"]
    c = curve(m)
    return c, mean_se(m, 45)


def low_examples(e):
    """Illustrate uncertainty beyond the observed range without assigning targets."""
    lines = [
        "",
        "### What happens beyond the last measurement?",
        "",
        "Extending the last slope assumes the curve never bends again. We estimate how much the slope varies in the data. We use that estimate to add uncertainty with distance outside the measured range.",
        "",
        "These examples use men’s data. For each biomarker the first row is the lowest quantified value. The next rows are extrapolations. The final column includes the extra uncertainty and the restriction to one minimum.",
        "",
        "| Reading | Evidence | Months lost on the fitted line | Sampling error | Extra uncertainty | Score |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for k, label, unit, values in (
        (106, "RDW", "%", [10.0, 8.0, 1.0]),
        (1125, "CRP", " mg/L", [0.1, 0.001]),
    ):
        m = e.rows[k, 1]["model"]
        a, b = domain(m)
        x = np.array([a] + [v for v in values if v < a])
        c = curve(m, extend=(x.min(), b))
        loss, total = mean_se(m, x, extrapolate=True)
        extra = np.sqrt(m["rms"]["diffusion"]["tau2"] * (a - x) ** 3 / 3)
        sampling = np.sqrt(np.maximum(0, total**2 - extra**2))
        for i, v in enumerate(x):
            lines.append(
                f"| {label} {v:g}{unit} | {'Measured edge' if not i else 'Extrapolation'} | "
                f"{loss[i]:.3f} | {sampling[i]:.3f} | {extra[i]:.5g} | {c.at(v):.3f} |"
            )
    lines += [
        "",
        "The two errors are in months. We add their variances before scoring. A small extrapolation can still score well. The fitted line and its uncertainty both depend on assumptions outside the data. We exclude these extensions from the minima below and from the check against recommendations.",
        "",
        "![Measured and extrapolated loss scores for RDW, CRP and grip](figures/extensions.png)",
    ]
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
        f"After accounting for uncertainty, we removed extra turns in {moved} of the {len(cases)} scores (largest adjustment above one billionth of a month). The score can decline and rise once. Either side can be flat or absent.",
        "",
        "The minimum is the lowest score between the smallest and largest quantified readings. An **edge** marks one of those limits. Close scores need not represent distinguishable survival times. The units are months on a scoring scale, so scores for different follow-up durations cannot be compared directly.",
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
            "## Five examples",
            "",
            "Each panel shows a close-up. We average over the same people’s ages at every reading. The score of a given reading is the same at every age within each sex.",
            "",
            "![Scores for five biomarkers in men and women](figures/rms.png)",
            "",
            "A minimum can fall between two attainable readings. An asterisk marks a test scored in whole numbers. Relative fat mass is shown on the waist-to-height ratio scale used for fitting.",
            *low_examples(e),
        ]
    )
    boundary = [
        f"{e.mark(k, sex=s)} ({SEX[s].lower()})"
        for k, s, m in cases
        if m["rms"]["diffusion"].get("boundary")
    ]
    if boundary:
        lines.extend(
            [
                "",
                "The extrapolation model reached its [zero-noise limit](reproduce.md#recreate-the-loss-score) for "
                + ", ".join(boundary)
                + ". These extensions are especially uncertain. The limit says nothing about the accuracy of the laboratory test.",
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
            "| Measurement | Months | Quantified range | Unit | Minimum at | Score |",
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
            months = r["month"]
            q = r["summary"]
            if "unavailable" in q:
                lines.append(f"| {title} | {months} | No quantified interval | {unit} | — | — |")
            else:
                label = {
                    "low": " (lower edge)",
                    "high": " (upper edge)",
                    "interior": "",
                    "flat": " (flat)",
                }[q["kind"]]
                lines.append(
                    f"| {title} | {months} | {span(*q['bounds'])} | {unit} | {span(*q['best'])}{label} | {number(q['score'])} |"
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
