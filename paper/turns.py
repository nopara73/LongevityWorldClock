"""Read the fitted terms together, then stress test the estimation method."""

from math import ceil, floor

from .curve_checks import examples, penalty_check, synthetic_rows, waist_effects
from .layout import GOLD, INK, LIGHT, SB, SLATE, TEAL, L, R, S
from .study import LABELS, SIDES, dataset


def axis(ticks, start, end):
    def position(value):
        return start + (value - ticks[0]) * (end - start) / (ticks[-1] - ticks[0])

    return position


def waist_graphs(doc, profile, y):
    """Show the change in a single term beside the net change on the same scale."""
    at = profile["example"]["waist"]
    grid = [at - 10 + v / 4 for v in range(161)]
    points = [(cm, waist_effects(profile, cm)) for cm in grid]
    values = [value for _, pair in points for value in pair] + [0]
    low, high = floor(10 * min(values)), ceil(10 * max(values))
    tick = max(1, ceil((high - low) / 7))
    high = low + tick * ceil((high - low) / tick)
    z = axis([low / 10, high / 10], y + 105, y + 18)
    for j, (title, color) in enumerate(
        [("Waist circumference alone", SLATE), ("All five terms that use waist", TEAL)]
    ):
        x0 = L + 267 * j
        x = axis([grid[0], grid[-1]], x0 + 30, x0 + 244)
        doc.text(x0, y, title, SB, 9.3, color)
        for p in range(low, high + 1, tick):
            pos = z(p / 10)
            doc.line(x(grid[0]), pos, x(grid[-1]), pos, SLATE if not p else LIGHT, 0.65)
            label = f"{p / 10:+.1f}".replace("-", "−") if p else "0"
            doc.text(x0 + 24, pos + 2.5, label, S, 7.7, SLATE, "right")
        for k in grid[::40]:
            chosen = k in (at, at + 10)
            if chosen:
                doc.line(x(k), y + 18, x(k), y + 105, GOLD, 0.6, [2, 3])
            doc.text(
                x(k),
                y + 117,
                f"{k:g}",
                SB if chosen else S,
                8.2,
                GOLD if chosen else SLATE,
                "center",
            )
        doc.path([(x(cm), z(pair[j])) for cm, pair in points], color, 2)
        for k in (at, at + 10):
            doc.dot(x(k), z(waist_effects(profile, k)[j]), 3.3, GOLD)
    return y + 132


def curve_comparison(doc, s):
    waist, _, change = examples(s)
    y = doc.begin(
        "Step 17   /   Risk curves",
        "Choosing how much a curve can bend",
        "A good fit near the middle of a distribution can hide poor rankings at either end. "
        "We held the selected inputs fixed and tried five degrees of smoothing for each curve.",
    )
    y = doc.para(
        y,
        "For each term we compared people with measured values at the low end against the "
        "middle, the middle against the middle and the high end against the middle. The outer "
        "knots marked the boundaries. We judged the entire score on each set of pairs.",
    )
    y = doc.para(y + 6, change)
    y = doc.heading(y + 12, "When one measurement enters several curves")
    y = doc.para(
        y,
        "A tape reading changes the waist term, the waist-to-height ratio, the weight-adjusted "
        "waist index, the conicity index and A Body Shape Index. The score adds all five.",
    )
    y = doc.para(y + 4, waist)
    y = doc.figure(y + 8, "Changing waist circumference in the women’s example")
    y = waist_graphs(doc, s["women"], y + 4)
    y = doc.note(
        y,
        "Waist circumference in cm along the bottom. Both graphs use the same score scale. All other readings stay fixed.",
    )
    n = sum(len(s[side]["formula"]["terms"]) for side in SIDES)
    turning = sum(bool(t["turns"]) for side in SIDES for t in s[side]["curves"]["shapes"])
    y = doc.heading(y + 8, "How often turning points reappeared")
    y = doc.para(
        y,
        f"{turning} of {n} terms changed direction. We repeated each fit five times, leaving "
        "out a fifth of the development group. A turn can reappear at a different value.",
    )
    rows = []
    for side in SIDES:
        info = s[side]["curves"]
        for key in [106, 20]:
            j = info["ids"].index(key)
            turns = info["shapes"][j]["turns"]
            points = ", ".join(f"{pt['kind']} {pt['at']:.2f}" for pt in turns) or "None"
            count = sum(bool(r["shapes"][j]["turns"]) for r in info["stability"])
            rows.append(
                [
                    side.title(),
                    LABELS[key][1],
                    LABELS[key][2],
                    points,
                    f"{count} / {len(info['stability'])}",
                ]
            )
    y = doc.table_title(
        y + 8, "Red cell distribution width and waist circumference in each equation"
    )
    y = doc.table(
        y - 5,
        ["Sex", "Reading", "Unit", "Full fit", "Refits with a turn"],
        rows,
        [61, 127, 62, 137, 133],
        right={4},
        rh=15.5,
        fs=8.85,
        hs=8.45,
    )
    doc.text(
        L,
        y + 19,
        "All terms and smoothing settings",
        SB,
        8.6,
        TEAL,
        url=doc.source("docs/curves.md"),
    )
    doc.jump(R, y + 19, "shape_controls", "Simulation study", "right")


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
        "Appendix   /   Simulations",
        "Recovering U and J shapes",
        "A fitted curve can predict survival yet miss a reversal. We generated survival times "
        "from three known curves to see which shapes the fitting procedure could recover.",
    )
    y = doc.para(
        y,
        "The U rose equally on either side of the minimum. The J rose four times as much on the "
        "right. The third curve declined to a plateau, so any subsequent rise was a false turn.",
    )
    y = doc.figure(y + 11, "Three known relationships used to generate artificial survival times")
    y = examples_graph(doc, y + 4)
    y = doc.note(
        y,
        "Horizontal axes show standard deviations from the mean. Vertical axes show contributions "
        "to the log event rate. For a modest signal we divided each effect by four.",
    )
    y = doc.para(
        y + 9,
        f"We repeated each experiment {sim['repeats']} times with {sim['n']:,} training records and "
        f"{sim['test_n']:,} new records each time. We first used one smoothing penalty, then let each "
        "curve choose its own. An arrow shows the result before and after this change.",
    )
    y = doc.table_title(
        y + 10, f"Recoveries and false turns in {sim['repeats']} runs, with mean test C"
    )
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
    y = doc.heading(y + 9, "The cost of allowing more curvature")
    strong = sim["scenarios"]["j_strong"]["summary"]
    m, w = (strong[side]["revised"] for side in SIDES)
    y = doc.para(
        y,
        f"With separate smoothing, the men’s settings recovered {m['j']} strong J curves and "
        f"produced {m['plateau_turns']} false turns. The women’s settings recovered {w['j']} "
        f"but produced {w['plateau_turns']} false turns. Mean test C differed by {abs(m['mean_c'] - w['mean_c']):.3f}.",
    )
    y = doc.para(y + 5, penalty_check(sim))
    y = doc.para(
        y + 4, "Concordance alone could not distinguish a genuine reversal from a fitted ripple."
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
