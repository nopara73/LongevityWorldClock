"""Typeset the mortality supplement with the clock paper's visual system."""

from PIL import Image
from pypdf import PdfReader

from paper.layout import INK, PALE, SB, SLATE, TB, TEAL, B, Document, H, L, R, S, T
from paper.text import DIRECTION

from .medical import VERDICTS
from .notes import ratio
from .records import SEX, interval, percent, probability, signed
from .review import DISPLAY_MODEL, QUESTION


class Report(Document):
    def text(self, x, y, txt, *args, **kwargs):
        if y == 770 and x == L + 96:
            x = L + 143
        super().text(x, y, txt, *args, **kwargs)

    def art(self, folder, name, y, w=B):
        asset = folder / f"grip-{name}.png"
        with Image.open(asset) as img:
            h = w * img.height / img.width
        if y + h > 740:
            raise ValueError(name)
        self.c.drawImage(str(asset), L + (B - w) / 2, H - y - h, w, h)
        return y + h + 14

    def links(self, items, y=729):
        self.line(L, y - 18, R, y - 18)
        for x, label, url in items:
            self.text(x, y, label, SB, 9, TEAL, url=url)


def make(e, folder, out):
    doc = Report(out, dict(e.info, version=e.tag), 6)
    doc.c.setTitle("Survival by biomarker · " + e.tag)
    doc.c.setSubject("Pooled mortality associations and model judgments")
    doc.c.setKeywords("mortality, grip strength, common follow-up, biomarker screening")
    g = e.grip
    man = e.rows[53, 1]
    w = man["winning"]
    t = w["month"]
    m = man["model"]
    n = e.count(11)
    a = e.count(12)
    b = e.count(13)
    usable = e.study["answered"]

    def path(name):
        return e.browse + "research/" + name + ".md"

    def article(slug):
        return e.browse + "docs/" + slug + ".md"

    doc.begin("Research supplement   /   Steps 12 and 13", "Survival by biomarker", display=False)
    doc.kicker(81, "Mortality associations and model judgments")
    doc.text(L, 133, "Survival by biomarker", TB, 43, limit=B)
    doc.text(
        L,
        159,
        ", ".join(e.info["authors"]) + "     /     " + e.info["date"],
        S,
        10.5,
        SLATE,
        limit=B,
    )
    y = doc.para(
        198,
        f"Of {n['either']} biomarkers with mortality follow-up, {a['either']} were associated with survival after accounting for age. A language model supported the implied direction of change for {b['either']} in at least one sex.",
        font=T,
        size=15.7,
        lead=20,
    )
    y = doc.heading(y + 19, "How the list narrowed")
    y = doc.table(
        y,
        ["Requirement", "Men", "Women", "Both", "Either"],
        [
            [label, str(d["men"]), str(d["women"]), str(d["both"]), str(d["either"])]
            for label, d in [
                ("11   Linked examinations and follow-up", n),
                ("12   Association with time lived", a),
                ("13   Medically defensible direction", b),
            ]
        ],
        [246, 66, 75, 66, 67],
        emphasis=(2,),
        rh=26,
    )
    y = doc.note(
        y + 17,
        "A measurement can qualify in one sex alone. The last column counts each biomarker once. We used development participants only.",
    )
    y = doc.heading(y + 21, "What the data can establish")
    y = doc.para(
        y,
        "We pooled records across studies and ran separate analyses for men and women. At each monthly cutoff we measured how many months each person lived. We fitted a curve to individual readings and tested whether the measurement explained variation in survival beyond age.",
    )
    y = doc.para(
        y + 7,
        f"We could estimate a test for {usable['men']} biomarkers in men and {usable['women']} in women. A missing estimate means there was too little information. It tells us nothing about whether the biomarker matters.",
    )
    y = doc.para(
        y + 7,
        "Study populations and follow-up differ. Either can affect a pooled association. The results describe the people used to fit each curve. They do not establish how well a clock predicts mortality in other people or what a treatment would do.",
    )
    doc.box(L, 613, B, 75, PALE)
    doc.text(L + 14, 635, "Where these results belong", SB, 10.5, INK)
    doc.para(
        655,
        f"This study ends at Step 13. The published equations, reference ages and calculator use the {e.clock} screening. The following pages work through grip strength in men.",
        x=L + 14,
        w=B - 28,
        font=S,
        size=9.5,
        lead=14,
    )
    assert y < 613
    doc.links(
        [
            (L, "Explore all biomarkers", e.url),
            (250, "Study records", path("decisions")),
            (417, "Published clock", e.source),
        ]
    )

    doc.begin("Step 12   /   Follow-up", "How long did the men live?")
    y = doc.para(
        110,
        f"We had grip readings for {man['n']:,} men. The orange dots mark the {man['deaths']:,} deaths. The other dots show how long we knew each man was alive. Some studies followed participants for much longer than others.",
    )
    y = doc.art(folder, "records", y, 500)
    y = doc.note(
        y,
        "One dot per man, spread around rounded group centers for privacy. The calculations use individual readings. The US survey recorded both hands. The Costa Rican study tested the dominant hand.",
    )
    y = doc.heading(y + 17, "Give everyone the same follow-up")
    y = doc.para(
        y,
        f"We tested each duration the data could support. Take {t} months, the duration that gave the strongest evidence. A man who died in month 24 contributes 24 months. A man who died in month 100 and one seen alive in month 100 each contribute {t}.",
    )
    y = doc.table(
        y + 4,
        ["From examination to analysis", "Men"],
        [
            ["Grip and follow-up recorded", f"{man['n']:,}"],
            ["Tested before follow-up began", f"−{man['delayed']:,}"],
            ["Study ended too soon to allow the full window", f"−{man['insufficient']:,}"],
            ["Last seen alive before the cutoff", f"−{man['lost']:,}"],
            [f"Included at {t} months", f"{w['n']:,}"],
        ],
        [419, 101],
        rh=19,
        emphasis=(4,),
    )
    y = doc.para(
        y + 17,
        f"We excluded {man['earlier_excluded']} known deaths among the men whose studies ended too soon. Keeping them would admit deaths from a group whose survivors had no chance to qualify.",
    )
    y = doc.note(
        y + 5,
        f"{w['earlier']} deaths shortened the time lived. The {w['deaths'] - w['earlier']} deaths recorded at exactly {t} months counted among the {w['deaths']} deaths by the cutoff but still received all {t} months.",
    )
    assert y <= 716, y
    doc.links(
        [
            (L, "Study dates", path("follow-up")),
            (210, "Study register", article("surveys")),
            (396, "Worked example", article("screen")),
        ]
    )

    doc.begin("Step 12   /   Age", "The same grip at 40 and 70")
    y = doc.para(
        109,
        "Grip and survival both change with age. For each man we subtracted the averages at his age, estimated with smooth curves. Here is what that means for two men who both squeeze with 45 kilograms of force (kgf) and live 56 months.",
    )
    y = doc.art(folder, "age", y, 463)
    rows = [
        [
            str(v["age"]),
            f"45 − {v['grip']:.2f} = {signed(45 - v['grip'])}",
            f"56 − {v['months']:.2f} = {signed(56 - v['months'])}",
        ]
        for v in g["examples"]
    ]
    y = doc.table(
        y,
        ["Age", "Grip minus average (kgf)", "Time minus average (months)"],
        rows,
        [88, 194, 238],
        rh=21,
    )
    y = doc.note(
        y + 15,
        "The two men are hypothetical. The age averages come from the men included at this cutoff.",
    )
    y = doc.heading(y + 11, "What happened across the whole sample?")
    y = doc.para(
        y,
        "We sorted the men by grip relative to their age and divided the list into fifths. The weakest fifth had the largest departure from the average time lived.",
    )
    y = doc.art(folder, "fifths", y, 408)
    y = doc.note(
        y,
        f"Each fifth contained {min(v['n'] for v in g['groups'])} or {max(v['n'] for v in g['groups'])} men. The two strongest groups had similar results. We fitted the curve on the next page to individual readings.",
    )
    assert y <= 736, y

    doc.begin("Step 12   /   Curve", "What another 10 kgf meant")
    y = doc.para(
        110,
        f"A straight line adds {10 * m['straight']:.2f} months for every 10 kgf. A natural cubic spline can flatten or turn once. We included the age terms in both regressions so curvature could not simply pick up the average age trend.",
    )
    y = doc.art(folder, "curve", y, 485)
    y = doc.table(
        y,
        ["Grip relative to age average", "Months vs. average grip", "Approx. 95% interval"],
        [
            [f"{signed(int(k), 0)} kgf", signed(v["delta"]), interval(v) if int(k) else "Reference"]
            for k, v in g["thresholds"].items()
        ],
        [211, 155, 154],
        rh=20,
    )
    y = doc.para(
        y + 20,
        f"From 10 to 20 kgf above average, the estimate changed by {g['tail']['delta']:.2f} months ({interval(g['tail'])}). The data are compatible with an almost flat curve at that end. They do not establish that very strong grip is harmful.",
    )
    y = doc.heading(y + 14, "How much variation did grip explain?")
    y = doc.para(
        y,
        f"Age alone explained {percent(w['r2_age'])}. Age and grip explained {percent(w['r2'])} together. Relative to the variation left after age, the curve explained {percent(w['partial'])} and the straight line {percent(w['line'])}.",
    )
    y = doc.note(
        y + 5,
        "The shaded band approximates uncertainty across positions and durations for this biomarker. These differences between men cannot tell us how training would affect survival.",
    )
    assert y <= 724, y
    doc.links(
        [
            (L, "Curve and uncertainty", e.url + "#test/53/men"),
            (235, "Regression methods", path("methods")),
            (412, "Medical evidence", path("medical")),
        ]
    )

    doc.begin("Step 12   /   Statistical evidence", f"Why {t} months stood out")
    v = {z["month"]: z for z in e.series(53, 1)}
    y = doc.para(
        108,
        f"We tried {man['tested']} durations, fitting the age and grip curves at each one. The test statistic measures how far the grip curve departs from a flat line relative to the uncertainty. It reached {v[t - 1]['stat']:.2f} at {t - 1} months and peaked at {w['stat']:.2f} at {t} months.",
    )
    y = doc.art(folder, "months", y, 394)
    y = doc.para(
        y,
        f"The two sharp drops in sample size occur when US survey waves run out of follow-up. After month {t} alone we lose {w['n'] - v[t + 1]['n']:,} men.",
    )
    y = doc.para(
        y + 5,
        f"Even random readings can look convincing if we try {man['tested']} durations. To see how often, we shuffled the age-adjusted grip readings. Sampling groups of the same size could trade readings across studies. We repeated the whole search each time and kept the largest statistic.",
    )
    y = doc.art(folder, "null", y, 399)
    y = doc.para(
        y,
        f"{man['exceed']} of {man['draws']:,} shuffles reached or exceeded the observed statistic. Counting the original search gives p = {probability(man['p'])}. After Benjamini–Hochberg correction for the {e.estimate[1]} tests in men, q = {probability(man['q'])}. Grip passed the 0.05 cutoff.",
    )
    assert y <= 713, y
    doc.links(
        [
            (L, "Every month", path("grip")),
            (217, "Simulation checks", path("checks")),
            (397, "Statistical methods", path("methods")),
        ]
    )

    doc.begin("Step 13   /   Medical judgment", "Which direction makes medical sense?")
    y = doc.para(
        109,
        f"At age {e.reviews[20, 1]['context']['age']:g}, the curve predicts longer survival for a man with a {e.reviews[20, 1]['profile']['point']} waist than for one with a 90 cm waist. Comparing two men cannot tell us what would happen if the second man gained weight.",
    )
    y = doc.para(y + 6, DIRECTION)
    y = doc.para(
        y + 6,
        f"We described each association to {DISPLAY_MODEL}. Here is what it saw for waist size.",
    )
    example = e.reviews[20, 1]
    y = doc.para(y + 9, example["description"], font=T, size=12.5, lead=15.5)
    y = doc.para(y + 6, QUESTION, font=SB, size=10.1, lead=13.6, color=TEAL)
    y += 5
    doc.line(L, y, R, y)
    col = (B - 22) / 2
    ends = []
    for s in (1, 2):
        r = e.reviews[20, s]
        key = r["judgment"]
        x = L + (s - 1) * (col + 22)
        color = {"yes": TEAL, "no": "#ad3526", "controversial": "#925100"}[key]
        cy = y + 15
        doc.dot(x + 6, cy, 5.5, color)
        if key == "yes":
            doc.path([(x + 3.2, cy), (x + 5.2, cy + 2.1), (x + 8.8, cy - 2.2)], "#ffffff", 1.25)
        elif key == "no":
            for z in (-1, 1):
                doc.line(x + 4, cy + z * 2, x + 8, cy - z * 2, "#ffffff", 1.25)
        else:
            doc.text(x + 6, cy + 3.3, "?", SB, 8, "#ffffff", "center")
        doc.text(x + 18, y + 19, f"{SEX[s]}   /   {VERDICTS[key]}", SB, 10.5, color)
        end = doc.para(y + 35, r["reason"], x=x, w=col, size=10.7, lead=13.7)
        ends.append(end)
    y = max(ends) + 16
    y = doc.heading(y, "How often did the model repeat itself?")
    y = doc.para(
        y,
        f"We froze the {a['either']} descriptions and the question before the first run. We asked twice with the same settings and a fresh context for each biomarker. Only Yes in the first run passed. No and Controversial both excluded the association.",
    )
    groups = []
    for name in ("overall", "men", "women"):
        r = e.agreement[name]
        groups.append(
            [
                name.title(),
                ratio(r["same_verdict"], r["total"]),
                ratio(r["same_decision"], r["total"]),
            ]
        )
    y = doc.table(
        y + 6,
        ["Group", "Same verdict", "Same selection decision"],
        groups,
        [116, 177, 227],
        emphasis=(0,),
        rh=21,
        fs=9.6,
    )
    overall = e.agreement["overall"]
    changed = len(overall["changed"])
    y = doc.para(
        y + 20,
        f"Both runs returned all {overall['total']} sex-specific answers. Using the second run would have changed {changed} selection decisions. We retained the first answers, including every disagreement.",
    )
    y = doc.note(
        y + 6,
        "The model judged the direction across the reported range. Its answers have no independent clinical validation. Reproducibility cannot establish that changing a biomarker would prolong life.",
    )
    assert y < 715, y
    doc.links(
        [
            (L, "All judgments", path("medical")),
            (211, "Every disagreement", path("agreement") + "#every-disagreement"),
            (417, "Waist curves", e.url + "#review/20/men"),
        ]
    )
    doc.end()
    pdf = PdfReader(out)
    assert len(pdf.pages) == len(pdf.outline) == 6
    assert pdf.metadata.author == ", ".join(e.info["authors"])
    assert max(doc.extents) < 742
    assert sum(len(p.get("/Annots", [])) for p in pdf.pages) >= 18
    for i, page in enumerate(pdf.pages):
        text = page.extract_text()
        assert e.tag in text and "�" not in text and f"{i + 1:02}   /   06" in text
