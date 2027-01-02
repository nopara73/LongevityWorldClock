"""Typeset the mortality supplement with the clock paper's visual system."""

from PIL import Image
from pypdf import PdfReader

from paper.layout import INK, PALE, SB, SLATE, TB, TEAL, B, Document, H, L, R, S, T
from paper.text import DIRECTION

from .notes import ratio
from .records import interval, percent, probability, signed
from .review import DISPLAY_MODEL, QUESTION


class Report(Document):
    def text(self, x, y, txt, *args, **kwargs):
        if "contents" not in self.sections and y == 770 and x == L + 96:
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


def peers(doc, e, folder):
    man = e.rows[53, 1]
    w = man["winning"]
    t = w["month"]
    doc.begin(
        f"Step {getattr(e, 'mortality_step', 12)}   /   Follow-up",
        "Grip strength and survival in men",
    )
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
            (L, "Study dates", e.browse + "research/follow-up.md"),
            (210, "Study register", e.browse + "docs/surveys.md"),
            (396, "Worked example", e.browse + "docs/screen.md"),
        ]
    )


def adjusted(doc, e, folder):
    g = e.grip
    doc.begin(f"Step {getattr(e, 'mortality_step', 12)}   /   Age", "Comparing grips at 40 and 70")
    y = doc.para(
        109,
        "Older men tend to have weaker grips. We fitted age and grip together to estimate how much grip tells us beyond age. Compare two grips, 30 and 45 kilograms of force (kgf).",
    )
    y = doc.art(folder, "age", y, 463)
    rows = [
        [
            str(v["age"]),
            f"{v['weaker']:.1f} months",
            f"{v['stronger']:.1f} months",
            f"+{v['stronger'] - v['weaker']:.1f} months",
        ]
        for v in g["examples"]
    ]
    y = doc.table(
        y,
        ["Age", "Lived at 30 kgf", "Lived at 45 kgf", "Difference"],
        rows,
        [72, 150, 150, 148],
        rh=21,
    )
    y = doc.note(
        y + 15,
        "We assume the same grip difference predicts the same time difference at every age.",
    )
    y = doc.heading(y + 11, "What happened across the whole sample?")
    y = doc.para(
        y,
        "We sorted the men by grip and divided them into fifths. We removed the estimated age effect from each man’s time lived before comparing the averages.",
    )
    y = doc.art(folder, "fifths", y, 408)
    y = doc.note(
        y,
        f"Each fifth contained {min(v['n'] for v in g['groups'])} or {max(v['n'] for v in g['groups'])} men. The top three groups had similar results. We fitted the curve on the next page to individual readings.",
    )
    assert y <= 736, y


def single(doc, e, folder):
    g = e.grip
    man = e.rows[53, 1]
    w = man["winning"]
    m = man["model"]
    doc.begin(
        f"Step {getattr(e, 'mortality_step', 12)}   /   Curve", "Where the grip curve levels off"
    )
    y = doc.para(
        110,
        f"A straight line adds {10 * m['straight']:.2f} months for every extra 10 kgf. We let the curve bend at each of {m['smooth']['knots']:,} distinct readings. It can level off or peak once. We used five-fold cross-validation to choose how much to smooth it.",
    )
    y = doc.art(folder, "curve", y, 485)
    y = doc.table(
        y,
        ["Grip strength", f"Months vs. {g['reference']:g} kgf", "Approx. 95% interval"],
        [
            [
                f"{k} kgf",
                signed(v["delta"]),
                interval(v) if int(k) != g["reference"] else "Reference",
            ]
            for k, v in g["thresholds"].items()
        ],
        [211, 155, 154],
        rh=20,
    )
    y = doc.para(
        y + 20,
        f"Comparing a grip of 65 kgf with 55 kgf, the estimated difference was {g['tail']['delta']:.2f} months ({interval(g['tail'])}). The data are compatible with an almost flat curve at that end. They do not establish that very strong grip is harmful.",
    )
    y = doc.heading(y + 14, "How much variation did grip explain?")
    y = doc.para(
        y,
        f"Age alone explained {percent(w['r2_age'])}. Age and grip explained {percent(w['r2'])} together. Relative to the variation left after age, the curve explained {percent(w['partial'])} and the straight line {percent(w['line'])}.",
    )
    y = doc.note(
        y + 5,
        "The band shows uncertainty along the curve for the chosen follow-up and smoothing setting. These differences between men cannot tell us how training would affect survival.",
    )
    assert y <= 724, y
    doc.links(
        [
            (L, "Curve and uncertainty", e.url + "#test/53/men"),
            (235, "Regression methods", e.browse + "research/methods.md"),
            (412, "Medical evidence", e.browse + "research/medical.md"),
        ]
    )


def duration(doc, e, folder):
    man = e.rows[53, 1]
    w = man["winning"]
    t = w["month"]
    doc.begin(
        f"Step {getattr(e, 'mortality_step', 12)}   /   Statistical evidence",
        f"Why {t} months stood out",
    )
    v = {z["month"]: z for z in e.series(53, 1)}
    y = doc.para(
        108,
        f"We tested for a trend or a single survival peak at {man['tested']} durations. The statistic rose from {v[t - 1]['stat']:.2f} at {t - 1} months to {w['stat']:.2f} at {t} months. We fitted the detailed curve only at the winning month.",
    )
    y = doc.art(folder, "months", y, 394)
    y = doc.para(
        y,
        f"The two sharp drops in sample size occur when US survey waves run out of follow-up. After month {t} alone we lose {w['n'] - v[t + 1]['n']:,} men.",
    )
    y = doc.para(
        y + 5,
        "How high could the statistic get by chance? We shuffled readings among equal-sized sampling groups, preserving the age trend. We repeated the full search each time and kept the largest statistic.",
    )
    y = doc.art(folder, "null", y, 399)
    y = doc.para(
        y,
        f"{man['exceed']} of {man['draws']:,} shuffles reached or exceeded the observed statistic. Counting the original search gives p = {probability(man['p'])}. After Benjamini–Hochberg correction for the {e.estimate[1]} tests in men, q = {probability(man['q'])}. Grip passed the 0.05 cutoff.",
    )
    assert y <= 713, y
    doc.links(
        [
            (L, "Every month", e.browse + "research/grip.md"),
            (217, "Simulation checks", e.browse + "research/checks.md"),
            (397, "Statistical methods", e.browse + "research/methods.md"),
        ]
    )


def scoring(doc, e, folder):
    from .rms import mean_se
    from .rms_report import worked

    m = e.rows[53, 1]["model"]
    t = m["rms"]["month"]
    c, _ = worked(e)
    best = c.minimum()[0]
    doc.begin("Step 12   /   Uncertainty", "How uncertainty affects the score")
    y = doc.para(
        110,
        f"We estimate months lost out of {t}. For each grip strength, we predict time lived at the ages of all {e.rows[53, 1]['winning']['n']:,} men and average the results. That gives 45 kgf the same score at 40 and 70.",
    )
    y = doc.art(folder, "score", y + 4, 498)
    y = doc.note(
        y,
        "Left, average loss with one standard error on either side. Right, the score after accounting for that uncertainty. Lower scores indicate less estimated loss.",
    )
    y = doc.heading(y + 11, "A score for the possible losses")
    y = doc.para(
        y,
        f"We start with a bell curve centered at the estimated loss. Its width reflects how precisely we know that average. We keep only losses between 0 and {t} months and rescale their probabilities to sum to one.",
    )
    y = doc.para(
        y + 4,
        "We square each possible loss, average the squares using these probabilities and take the square root. This gives larger losses more weight. We fit the closest score curve that can fall and rise only once.",
    )
    rows = []
    for x in (45, best, 60):
        mu, se = mean_se(m, x)
        rows.append(
            [
                f"{x:.1f} kgf",
                f"{float(mu):.3f}".replace("-", "−"),
                f"{float(se):.3f}",
                f"{float(c.at(x)):.3f}",
            ]
        )
    y = doc.table(
        y + 9,
        ["Grip strength", "Fitted loss (mo)", "Standard error (mo)", "Loss score (mo)"],
        rows,
        [114, 130, 149, 127],
        rh=20,
    )
    y = doc.para(
        y + 16,
        f"The score is lowest near {best:.1f} kgf. That does not establish an ideal grip. Beyond the last quantified reading we add uncertainty about how the curve might bend. We leave extrapolations out of the reported minimum.",
    )
    assert y <= 714, y
    doc.links(
        [
            (L, "All scores and assay limits", e.browse + "research/rms.md"),
            (251, "Explore the curves", e.url + "#test/53/men"),
            (418, "Calculation", e.browse + "research/methods.md#scoring-uncertain-estimates"),
        ]
    )


def waist_example(e):
    """Check the guideline boundary directly, using the joint fit for each sex."""
    from .implications import contrast

    portions = []
    for sex in (1, 2):
        r = e.rows[31, sex]
        peak = r["model"]["smooth"]["turn"]
        if peak is None or not 0.5 < peak < r["model"]["knots"][-1]:
            raise ValueError("Revisit the waist comparison against the NICE threshold")
        gap = contrast(r["model"], r["critical"], peak, 0.5)
        review = e.reviews[31, sex]
        if sex == 1:
            assert gap["lo"] > 0 and review["judgment"] == "opposite"
            assert review["source"]["doc"] == 32
            explanation = "We excluded this association because it conflicted with the advice."
        else:
            assert gap["lo"] < 0 < gap["hi"] and review["judgment"] != "opposite"
            explanation = "The interval includes zero. We found no supported conflict and kept the association."
        portions.append(
            f"In {('men' if sex == 1 else 'women')}, predicted survival peaked near {peak:.2f}. "
            f"Compared with 0.50, the estimated difference over {r['winning']['month']} months "
            f"was {signed(gap['delta'])} months (95% interval {interval(gap)}). {explanation}"
        )
    return portions


def make(e, folder, out):
    doc = Report(out, dict(e.info, version=e.tag), 7)
    doc.c.setTitle("Survival by biomarker · " + e.tag)
    doc.c.setSubject("Pooled mortality associations and guideline conflicts")
    doc.c.setKeywords("mortality, grip strength, common follow-up, biomarker screening")
    n = e.count(11)
    a = e.count(12)
    b = e.count(13)
    usable = e.study["answered"]

    def path(name):
        return e.browse + "research/" + name + ".md"

    def article(slug):
        return e.browse + "docs/" + slug + ".md"

    doc.begin("Screening   /   Steps 1–13", "Survival by biomarker", display=False)
    doc.kicker(81, "Mortality associations and recommendations")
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
        f"Of {n['either']} biomarkers with mortality follow-up, {a['either']} were associated with survival after accounting for age. For {b['either']}, we found no conflicting recommendation in at least one sex.",
        font=T,
        size=15.7,
        lead=20,
    )
    y = doc.heading(y + 12, "How the list narrowed")
    y = (
        doc.para(
            y,
            f"Of {e.count(1)['either']:,} inventory entries, {e.count(8)['either']} measurements met the definition and practical requirements. We found a recommended use for {e.count(9)['either']} and a dedicated review for {e.count(10)['either']}.",
        )
        + 6
    )
    y = doc.table(
        y,
        ["Requirement", "Men", "Women", "Both", "Either"],
        [
            [label, str(d["men"]), str(d["women"]), str(d["both"]), str(d["either"])]
            for label, d in [
                ("11   Linked examinations and follow-up", n),
                ("12   Association with time lived", a),
                ("13   No opposing recommendation", b),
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
    y = doc.heading(y + 12, "What the data can establish")
    y = doc.para(
        y,
        "We pooled individual records by sex. At each monthly cutoff we tested how much of the variation in time lived a biomarker could explain after accounting for age.",
    )
    y = doc.para(
        y + 7,
        f"We could estimate a test for {usable['men']} biomarkers in men and {usable['women']} in women. A missing estimate means there was too little information. It tells us nothing about whether the biomarker matters.",
    )
    y = doc.para(
        y + 7,
        "Population differences and incomplete follow-up can affect these estimates. They cannot tell us what treatment would do or how well a clock would perform in other people.",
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

    peers(doc, e, folder)
    adjusted(doc, e, folder)
    single(doc, e, folder)
    duration(doc, e, folder)
    scoring(doc, e, folder)

    doc.begin("Step 13   /   Recommendations", "When the evidence points both ways")
    y = doc.para(109, QUESTION, font=SB, size=11.5, color=TEAL)
    y = doc.para(
        y + 3,
        "NICE advises keeping waist circumference below half of height. At 180 cm tall, that means a waist below 90 cm. We compared that advice with the relationship between waist-to-height ratio and survival after adjusting for age.",
    )
    for text in waist_example(e):
        y = doc.para(y + 6, text)
    y = doc.heading(y + 14, "How we read the recommendations")
    y = doc.para(
        y,
        DIRECTION
        + " Advice to measure a biomarker says nothing by itself about which way to change it. A difference in the precise optimum also falls short of a conflict.",
    )
    y = doc.para(
        y + 6,
        f"We compared {a['either']} sets of curves with relevant passages. {DISPLAY_MODEL} read each set twice in separate sessions with identical inputs. We used the first reading to decide which associations to retain.",
    )
    y = doc.heading(y + 14, "Agreement between readings")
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
    opposed = sum(r["judgment"] == "opposite" for r in e.reviews.values())
    aligned = sum(r["judgment"] == "aligned" for r in e.reviews.values())
    y = doc.para(
        y + 18,
        f"Of {overall['total']} associations, {opposed} conflicted with a recommendation and {aligned} had a recommendation in the same direction for at least part of the curve. We kept the latter and those with no applicable advice.",
    )
    silent = sum(r["judgment"] == "silent" for r in e.reviews.values())
    y = doc.note(
        y + 6,
        f"We found no applicable direction for {silent} associations. We used only accessible passages from {len(e.early.catalogue['docs'])} sources. Both readings used the same extracts and could miss the same advice.",
    )
    assert y < 715, y
    doc.links(
        [
            (L, "All judgments", path("medical")),
            (211, "Compare readings", path("agreement")),
            (417, "Source coverage", path("sources")),
        ]
    )
    doc.end()
    pdf = PdfReader(out)
    assert len(pdf.pages) == len(pdf.outline) == 7
    assert pdf.metadata.author == ", ".join(e.info["authors"])
    assert max(doc.extents) < 742
    assert sum(len(p.get("/Annots", [])) for p in pdf.pages) >= 18
    for i, page in enumerate(pdf.pages):
        text = page.extract_text()
        assert e.tag in text and "�" not in text and f"{i + 1:02}   /   07" in text
