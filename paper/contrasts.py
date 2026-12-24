"""Compare complete reruns, allowing different samples only between rows."""

from lwc.catalogue import SET_ASIDE, SOURCE_SPAN

from .layout import SB, TEAL, L, R
from .study import SIDES, fixed, interval


def refits(doc, s):
    runs = s.editions
    now = runs["current"]
    skip = sum(src["clinical"] for src in s.cohorts)
    doc_change = now["counts"][8] - runs["documents"]["counts"][8]
    y = doc.begin(
        "Appendix   /   Sensitivity to sources",
        "How source selection affects the equations",
        "A reading that predicts death among hospitalized patients may be less useful in the "
        "general population. We checked how much those studies influenced each equation.",
    )
    y = doc.para(
        y,
        f"Leaving out the {skip} patient cohorts removed {now['linked'] - runs['community']['linked']:,} examination records. "
        "We repeated Steps 11–21 and compared predictions on people from the remaining studies.",
    )
    y = doc.para(
        y + 5,
        "We also checked how the choice of guidelines affected selection. Setting aside "
        f"recommendations from {len(SET_ASIDE)} sources (documents {SOURCE_SPAN}) removed {doc_change} measurements at Step 9. We used all the "
        "cohorts and repeated the remaining steps without seeking substitute recommendations.",
    )
    alternatives = [
        ("community", "No patient cohorts"),
        ("documents", f"Omit sources {SOURCE_SPAN}"),
    ]
    y = doc.table_title(y + 11, "Selection and clock ages for the same two fictional profiles")
    rows = []
    for key, title in [*alternatives, ("current", "This study")]:
        r = runs[key]
        rows.append(
            [title, str(r["sex"][-1]["either"])]
            + [str(len(r[side]["fields"])) for side in SIDES]
            + [f"{r[side]['example']['years']:.1f} y" for side in SIDES]
        )
    y = doc.table(
        y - 3,
        ["Analysis", "Eligible", "Men · inputs", "Women · inputs", "Man", "Woman"],
        rows,
        [142, 69, 78, 94, 67, 70],
        rh=18.5,
        fs=8.9,
        hs=8.25,
        emphasis=[2],
    )
    y = doc.note(
        y + 13,
        "Eligible counts measurements that passed the last filter for either sex. The examples hold the "
        "readings fixed across equations, supplying extra measurements as needed. A change in the "
        "equation or its reference population can change the answer.",
    )
    y = doc.heading(y + 10, "Paired comparisons in both test samples")
    y = doc.para(
        y,
        "Each row compares the two equations on the same people and pairs, allowing estimates "
        "of missing tests. A positive difference favors this study. The people can differ across rows.",
    )
    rows = []
    for group, period in (("audit", "Internal"), ("later", "Later")):
        for k, label in alternatives:
            for side in SIDES:
                r = runs[k]["paired"][side][group]["all"]
                e = r["estimates"]
                delta = r["deltas"]["current-prior"]
                rows.append(
                    [
                        period,
                        label,
                        side.title(),
                        f"{r['n']:,}",
                        f"{r['pairs']:,}",
                        fixed(e["prior"]["c"], 4),
                        fixed(e["current"]["c"], 4),
                        interval(delta, "diff", 4),
                    ]
                )
    y = doc.table_title(y + 9, "Concordance on the overlap with each alternative")
    y = doc.table(
        y - 3,
        [
            "Test",
            "Alternative",
            "Sex",
            "People",
            "Pairs",
            "Alt. C",
            "Study C",
            "Difference (95% CI)",
        ],
        rows,
        [46, 101, 44, 49, 46, 46, 48, 140],
        right=[3, 4, 5, 6, 7],
        rh=16.8,
        hs=8.1,
        fs=8.25,
    )
    y = doc.note(
        y + 11,
        "The intervals treat the equations as fixed. They omit variation in panel selection "
        "and have no adjustment for these eight comparisons. The later surveys contain few deaths.",
    )
    y = doc.para(y + 6, conclusion(runs), size=11.3, lead=14.3)
    if y > 713:
        raise ValueError("Paired comparisons need more room")
    doc.text(L, 731, "Profiles and measurements", SB, 8.8, TEAL, url=doc.source("docs/examples.md"))
    doc.text(
        R,
        731,
        "Inputs and results with measured readings",
        SB,
        8.8,
        TEAL,
        "right",
        url=doc.source("docs/sensitivity.md"),
    )


def conclusion(runs):
    """Read paired intervals from both samples, including unfavorable findings."""
    lines = []
    for period, label in (("audit", "the internal test"), ("later", "later surveys")):
        findings = []
        for key, name in (
            ("community", "patient cohorts"),
            ("documents", f"sources {SOURCE_SPAN}"),
        ):
            for side in SIDES:
                row = runs[key]["paired"][side][period]["all"]
                d = row["deltas"]["current-prior"]
                if d["lo"] <= 0 <= d["hi"]:
                    continue
                verb = "raised" if d["hi"] < 0 else "lowered"
                findings.append(
                    f"In {label}, omitting {name} {verb} C in {side} by {abs(d['diff']):.4f}. "
                    f"{row['earlier_deaths']:,} deaths determined the order of those pairs."
                )
        lines.extend(
            findings or [f"In {label}, all four intervals for the differences included zero."]
        )
    return " ".join(lines)
