"""A worked example of the separate smoothing choices and their stability."""

from .charts import curve_tile
from .layout import L
from .screening import bottom
from .study import LABELS, SIDES, interval


def illustration(item):
    """Show the largest two-sided trough if present, otherwise the largest curve."""

    def size(j):
        shape = item["curves"]["shapes"][j]
        heights = item["formula"]["terms"][j]["heights"]
        return (shape.get("smaller_rise") or 0.0, max(heights) - min(heights))

    j = max(range(len(item["curves"]["shapes"])), key=size)
    term = item["formula"]["terms"][j]
    repeats = sum(bool(r["shapes"][j]["turns"]) for r in item["curves"]["stability"])
    selected = next(
        row["n"] for row in item["path"]["stability"] if row["metric"] == term["metric"]
    )
    return j, term, item["curves"]["shapes"][j]["turns"], repeats, selected


def curve_comparison(doc, s):
    y = doc.begin(
        "Step 20   /   Risk curves",
        "Bends, plateaus and uncertainty",
        "We refit each curve with the other biomarkers in the equation. Each contribution can decrease, flatten out or increase. Once it increases, it cannot turn back down.",
    )
    y = doc.para(
        y,
        "For each selected term we compared low readings with central ones, central readings with each other, and high readings with central ones. We required the term to be measured in both people. We used the outer knots as boundaries.",
    )
    y = doc.para(
        y + 6,
        "We tried five smoothing levels and weighted the three ranges equally. We favored smoother curves in close calls. Terms with fewer than two informative folds in any range kept the shared setting.",
    )
    rows = []
    for side in SIDES:
        data = s[side]["curves"]
        rows.append(
            [
                side.title(),
                len(data["ids"]),
                sum(a["chosen"] > 0 for a in data["settings"]),
                sum(bool(v["turns"]) for v in data["shapes"]),
                sum(any(v["flat"]) for v in data["shapes"]),
            ]
        )
    y = doc.table_title(y + 12, "Shape in the final equations")
    y = doc.table(
        y - 4,
        ["Sex", "Terms", "Less smoothing", "With a turn", "Flat at either end"],
        rows,
        [80, 75, 125, 110, 130],
        rh=19,
    )
    y = doc.figure(y + 19, "Contribution to the score in men (left) and women (right)")
    examples = []
    for i, side in enumerate(SIDES):
        j, term, turns, repeats, selected = illustration(s[side])
        curve_tile(doc, L + 270 * i, y + 14, 250, 128, term, side, j + 1, selected)
        loc = ", ".join(f"{v['at']:.3g}" for v in turns)
        label = "at " + loc + " " + LABELS[term["metric"]][2] if loc else "absent"
        examples.append(
            f"{side.title()} · Turn {label}. A turn appeared in {repeats} of five refits."
        )
    y = doc.note(
        y + 150,
        "We chose the trough with the largest rise on its shallower side. Dots mark knots. Fold counts above the plots show how often the term entered the selected panel.",
    )
    y = doc.para(y + 7, " ".join(examples))
    y = doc.para(
        y + 6,
        "A bend can shift across samples. One reading can affect several terms at once. These curves do not establish treatment targets.",
    )
    y = doc.table_title(
        y + 10, "Internal test with missing values estimated · same people for both fits"
    )
    rows = []
    for side in SIDES:
        a = s[side]["audit"]["all"]
        rows.append(
            [
                side.title(),
                *(f"{a['estimates'][k]['c']:.4f}" for k in ("shared", "small")),
                interval(a["deltas"]["shared"], "diff", 4),
            ]
        )
    y = doc.table(
        y - 4,
        ["Sex", "Shared C", "Separate C", "Difference (95% CI)"],
        rows,
        [73, 90, 102, 255],
        rh=18,
    )
    bottom(
        doc,
        y + 9,
        ("Evidence for every curve", doc.source("docs/curves.md")),
        ("Fitted curves", "#men"),
    )
