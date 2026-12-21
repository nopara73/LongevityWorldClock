"""Read the fitted terms together, then stress test the estimation method."""

from .curve_checks import examples, penalty_check, synthetic_rows, waist_effects
from .layout import GOLD, INK, LIGHT, SB, SLATE, TEAL, L, R, S
from .study import LABELS, SIDES, dataset


def axis(ticks, start, end):
    def position(value):
        return start + (value - ticks[0]) * (end - start) / (ticks[-1] - ticks[0])

    return position


def waist_graphs(doc, male, y):
    for j, (title, color) in enumerate(
        [
            ("Waist term alone", SLATE),
            ("Waist plus waist / thigh at a 55 cm thigh", TEAL),
        ]
    ):
        x0 = L + 267 * j
        x = axis([70, 120], x0 + 30, x0 + 245)
        z = axis([-0.15, 0.45], y + 105, y + 18)
        doc.text(x0, y, title, SB, 9.3, color)
        for k in (-0.10, 0, 0.10, 0.20, 0.30, 0.40):
            doc.line(x(70), z(k), x(120), z(k), SLATE if k == 0 else LIGHT, 0.65)
            doc.text(
                x0 + 24,
                z(k) + 2.5,
                f"{k:+.1f}".replace("-", "−") if k else "0",
                S,
                7.7,
                SLATE,
                "right",
            )
        for k in range(70, 121, 10):
            if k in (90, 100):
                doc.line(x(k), z(0.45), x(k), z(-0.15), GOLD, 0.6, [2, 3])
                doc.text(x(k), z(-0.15) + 12, k, SB, 8.5, GOLD, "center")
            else:
                doc.text(x(k), z(-0.15) + 12, k, S, 8, SLATE, "center")
        doc.path([(x(k / 4), z(waist_effects(male, k / 4)[j])) for k in range(280, 481)], color, 2)
        for k in (90, 100):
            doc.dot(x(k), z(waist_effects(male, k)[j]), 3.3, GOLD)
    return y + 134


def curve_comparison(doc, s):
    waist, protein, change = examples(s)
    y = doc.begin(
        "Further results    /    Nonlinear effects",
        "Waist size enters the equation twice",
        "The men’s equation uses both waist circumference and the waist-to-thigh ratio. "
        "Reading just the first curve can reverse the conclusion about a 10 cm difference.",
    )
    y = doc.para(y, waist + " The dots below show the two comparisons.")
    y = doc.figure(y + 10, "Changing waist size in the men’s formula")
    y = waist_graphs(doc, s["men"], y + 4)
    y = doc.note(
        y,
        "Both plots show fitted contributions to the score on the same vertical scale. "
        "Waist in centimetres runs along the horizontal axis. A higher score means earlier predicted death "
        "among peers. The right curve changes with thigh size. Neither low point identifies an ideal waist.",
    )
    y = doc.heading(y + 10, "Which bends survive a change of sample?")
    n = sum(len(s[side]["formula"]["terms"]) for side in SIDES)
    rows = []
    for side in SIDES:
        info = s[side]["curves"]
        for j, (key, shape) in enumerate(zip(info["ids"], info["shapes"], strict=True)):
            if not shape["turns"]:
                continue
            refits = info["stability"]
            counts = [len(r["shapes"][j]["turns"]) for r in refits]
            label = {
                20: "Waist",
                85: "Fasting glucose",
                118: "Urine albumin / creatinine",
                123: "Serum albumin",
            }[key]
            pts = "   ".join(f"{pt['kind']} {pt['at']:.2f}" for pt in shape["turns"])
            rows.append(
                [
                    side.title(),
                    label,
                    LABELS[key][2],
                    pts,
                    f"{sum(bool(x) for x in counts)} / {len(refits)}",
                ]
            )
    y = doc.para(
        y,
        f"{len(rows)} of the {n} fitted terms changed direction. We left out each fifth of the development "
        "sample in turn and refitted the curves. The last column counts refits with at least one turn.",
    )
    y = doc.table_title(y + 9, "Where individual contributions change direction")
    y = doc.table(
        y - 5,
        ["Sex", "Term", "Unit", "Turning points", "Refits"],
        rows,
        [56, 143, 52, 214, 55],
        right={4},
        rh=18,
        fs=8.8,
        hs=8.2,
    )
    y = doc.note(
        y + 14,
        "The refits overlap. Glucose and the urine ratio each turned in just two. The small rises "
        "from each minimum to the closer endpoint in score were 0.0049 and 0.0002 score units, respectively.",
    )
    y = doc.para(y + 8, protein)
    y = doc.heading(y + 9, "Did extra flexibility help?")
    y = doc.para(y, change)
    doc.text(
        L,
        y + 8,
        "All terms and smoothing settings",
        SB,
        8.6,
        TEAL,
        url=doc.source("docs/curves.md"),
    )
    doc.jump(R, y + 8, "shape_controls", "Simulation study", "right")


def examples_graph(doc, y):
    """Draw the actual log-rate terms in the strong simulation, with a common scale."""
    for j, (title, func, color) in enumerate(
        [
            ("U   /   equal rises", lambda x: 0.75 * x * x, TEAL),
            ("J   /   unequal rises", lambda x: (0.15 if x < -0.7 else 0.6) * (x + 0.7) ** 2, GOLD),
            ("Decline to a plateau", lambda x: 1.3 * max(0.3 - x, 0), INK),
        ]
    ):
        x0 = L + 180 * j
        x = axis([-2, 2], x0 + 16, x0 + 154)
        z = axis([0, 4.5], y + 88, y + 15)
        doc.text(x0, y, title, SB, 9, color)
        for tick in (0, 2, 4):
            doc.text(x0 + 10, z(tick) + 2.5, tick, S, 7.8, SLATE, "right")
            doc.line(x(-2), z(tick), x(2), z(tick), LIGHT)
        doc.path([(x(i / 50), z(func(i / 50))) for i in range(-100, 101)], color, 2)
        for tick in (-2, -1, 0, 1, 2):
            doc.text(x(tick), z(0) + 12, str(tick).replace("-", "−"), S, 7.8, SLATE, "center")
    return y + 119


def shape_controls(doc, s):
    sim = dataset("known-shapes")
    y = doc.begin(
        "Further results    /    Simulations",
        "Sensitivity to U- and J-shaped effects",
        "When we generated a strong J-shaped effect, the men’s settings recovered it in 26 of 40 "
        "experiments and the women’s in 27. With a true plateau, the same method could create a bend.",
    )
    y = doc.para(
        y,
        "One test made risk rise equally on either side of its minimum. A second gave it four times "
        "as much rise on the right. A third leveled off. A reliable method should find the first "
        "two bends without inventing a reversal in the third.",
    )
    y = doc.figure(y + 11, "Three known relationships used to generate artificial survival times")
    y = examples_graph(doc, y + 4)
    y = doc.note(
        y,
        "Horizontal axes show standard deviations from the mean. Vertical axes show contributions "
        "to the log event rate. The weaker simulation divides each effect by four. These curves are "
        "inputs to the experiment, with no observed NHANES outcomes.",
    )
    y = doc.para(
        y + 9,
        f"We repeated each experiment {sim['repeats']} times with {sim['n']:,} training records and "
        f"{sim['test_n']:,} new records each time. We first used one smoothing penalty, then let each "
        "curve choose its own. An arrow shows the result before and after this change.",
    )
    y = doc.table_title(y + 10, "Recoveries and false turns in 40 runs, then mean test C")
    y = doc.table(
        y - 4,
        ["Signal", "Settings", "U found", "J found", "False turns", "Mean test C"],
        list(synthetic_rows(sim, "j")),
        [70, 78, 75, 75, 88, 134],
        right={2, 3, 4, 5},
        rh=19,
        fs=8.95,
    )
    y = doc.note(
        y + 13,
        "A recovery means the true minimum scored lower than two points one standard "
        "deviation to either side. We counted any reversal on a true plateau, however small. "
        "Men and women designate tuning settings applied to the same data.",
    )
    y = doc.heading(y + 9, "Removing the curvature penalty")
    y = doc.para(
        y,
        penalty_check(sim) + " A tiny ripple can count as a false turn. The test checks the "
        "direction of the fitted line as well as how often it ranks deaths correctly.",
    )
    y = doc.para(
        y + 4,
        "A small change in C can hide a large difference in shape. That is why a flat end of a fitted "
        "curve is weak evidence that the underlying risk really stops changing.",
    )
    doc.text(
        L,
        y + 8,
        "Simulation model and all results",
        SB,
        8.7,
        TEAL,
        url=doc.source("docs/curves.md"),
    )
    doc.text(
        R, y + 8, "Simulation code", SB, 8.7, TEAL, "right", url=doc.source("lwc/known_shapes.py")
    )
