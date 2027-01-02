"""Generate the numerical appendices from the same objects as the working equations."""

import json
from html import escape
from types import SimpleNamespace

import numpy as np

from research.selection.guide import SITE
from research.selection.rwapob import estimate_groups

from . import routes
from .combined_chapters import inputs, table
from .labels import LABELS


def gallery(c):
    color = "#11776b" if c.side == "men" else "#694a89"
    h = 145 * ((len(c.direct) + 1) // 2)
    elements = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {h}" width="900" height="{h}" font-family="Arial,sans-serif" font-size="13" fill="#16334a">',
        f"<title>{c.sexes} · Weighted contributions over measured ranges</title>",
        '<rect width="100%" height="100%" fill="white"/>',
    ]
    for j, t in enumerate(c.direct):
        a, b = t["bounds"]
        k = t["metric"]
        grid = np.asarray(t["x"])
        x = np.unique(np.r_[a, grid[(grid >= a) & (grid <= b)], b])
        y = c.effect(k, x)
        top = y.max()
        u = 20 + 390 * (x - a) / (b - a)
        v = 112 - 54 * y / top
        dot = 20 + 390 * (c.x[list(c.terms_by_id).index(k)] - a) / (b - a)
        height = 112 - 54 * c.contribution(k, c.full) / top
        coords = " ".join(f"{xi:.2f},{yi:.2f}" for xi, yi in zip(u, v, strict=True))
        name = escape(LABELS[k][1])
        unit = escape(LABELS[k][2])
        elements.append(f"""<g transform="translate({450 * (j % 2)} {145 * (j // 2)})">
<text x="20" y="21" font-size="14" font-weight="bold">{j + 1}. {name}</text>
<text x="20" y="41">{unit}</text><text x="410" y="41" text-anchor="end">0 to {top:.5f}</text>
<path d="M20 112H410" stroke="#b1c3cd"/>
<polyline fill="none" stroke="{color}" stroke-width="2.3" points="{coords}"/>
<circle cx="{dot:.2f}" cy="{height:.2f}" r="4" stroke="white"/>
<text x="20" y="131">{a:.4g}</text><text x="410" y="131" text-anchor="end">{b:.4g}</text>
</g>""")
    return "\n".join(elements + ["</svg>", ""])


def appendices(s, data):
    out = {}
    cat = s.early.catalogue
    groups = {
        int(i): set(map(tuple, v["pairs"])) for i, v in s.selection["steps"].items() if int(i) >= 11
    }

    def qualified(step, sex):
        return {k for k, i in groups[step] if i == sex}

    groups[15] = set(map(tuple, s.step15["pairs"]))
    groups[21] = set(map(tuple, s.finalists["pairs"]))
    panel = {c.side: [t["metric"] for t in c.direct] for c in s.clocks}

    def link(route, label):
        kind, number = route.split("/")
        prefix = {"test": "m", "entry": "raw"}[kind]
        return f"[{label}]({SITE}#{prefix}{number})"

    out["docs/estimates.md"] = (
        routes.estimates(
            cat, link, SimpleNamespace(set=qualified, last=15), panel, extra=estimate_groups()
        )
        + "\n\n[Risk-weighted ApoB evidence](../research/selection/sources.md#risk-weighted-apob) · "
        "[InBody estimates by model](../research/selection/sources.md#inbody)\n"
    )
    evidence = []
    for i in sorted(data["items"], key=lambda i: cat["metrics"][i["k"]]["name"].casefold()):
        k = i["k"]
        rows = []
        for sex in (1, 2):
            stop = next(
                (step for step in (11, 12, 13, 14, 15, 21) if (k, sex) not in groups[step]), None
            )
            rows.append(f"Step {stop}" if stop else "In the equation")
        evidence.append([link(f"test/{k}", cat["metrics"][k]["name"]), *rows])
    assert {i["k"] for i in data["items"]} == {k for k, _ in groups[11]}
    out["docs/eligibility.md"] = (
        """# From linked records to the equations

Each row has mortality data for at least one sex. The table shows the first step each biomarker failed. Open its name for the evidence. A reading may also enter as an ingredient without having its own curve.

[11. Data](surveys.md) · [12. Repeatability](repeatability.md) · [13. Mortality](screen.md) · [14. Recommendations](direction.md) · [15. Clock repeatability](finalists.md) · [21. Influence](influence.md) · [Input list](measurements.md)

"""
        + table(["Biomarker", "Men", "Women"], evidence)
        + "\n"
    )
    profiles = [
        "# Two fictional people",
        "These are the calculator’s example profiles. Delete readings to try partial scoring. Each link opens the full arithmetic.",
    ]
    rows = []
    for c in s.clocks:
        out[f"docs/assets/{c.side}.svg"] = gallery(c)
        out[f"studies/scoring/example-{c.side}.json"] = json.dumps(c.values, indent=2) + "\n"
        profiles.extend(
            [
                f"## {c.sexes}",
                table(["Measurement", "Value", "Unit"], inputs(c)),
                f"[{c.full['score']:.6f} score · {c.full['years']:.1f} reference years]({c.side}.md)",
            ]
        )
        for p, r in enumerate(c.ref["worked"]):
            rows.append(
                [
                    c.sexes,
                    f"{r['score']:.5f}",
                    f"{c.ref['sensitivity']['50'][p]:.2f}",
                    f"{r['years']:.2f}",
                    f"{c.ref['sensitivity']['65'][p]:.2f}",
                ]
            )
    out["docs/examples.md"] = "\n\n".join(profiles) + "\n"
    out["docs/sensitivity.md"] = (
        """# How much does the projection affect reference years?

Above age 79, we have to project the reference distributions. We estimated the slope of the median score using ages 55–79. Starting five years earlier or ten years later changes the projection. The following scores are the 10th, 50th and 90th percentiles in each reference sample.

"""
        + table(["Panel", "Score", "From 50", "From 55", "From 65"], rows)
        + """

Each of the last three columns gives the same score in years. The projection matters most at high scores. A choice about the reference scale cannot affect how the mortality score ranks two people.

[Annual distributions](reference.md) · [Age adjustment in the mortality tests](full-results.md#checks-on-age-and-coverage) · [Conversion method](fitting.md#conversion-to-years)
"""
    )
    return out
