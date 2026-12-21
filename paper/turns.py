"""The post-release shape investigation. All comparisons use the same input lists."""

from lwc.score import contribution

from .curve_checks import difference, examples, penalty_check, synthetic_rows
from .layout import GOLD, INK, LIGHT, SB, SLATE, TEAL, L, R, S
from .study import SIDES, dataset


def axis(ticks, start, end):
    def position(value):
        return start + (value - ticks[0]) * (end - start) / (ticks[-1] - ticks[0])

    return position


def contribution_graphs(doc, male, y):
    old = {v["metric"]: v for v in male["baseline"]["terms"]}
    new = {v["metric"]: v for v in male["formula"]["terms"]}
    doc.line(L, y, L + 21, y, TEAL, 2.4)
    doc.text(L + 27, y + 3, "Revised", SB, 8.5, INK)
    doc.line(L + 86, y, L + 107, y, GOLD, 1.8, [4, 2])
    doc.text(L + 113, y + 3, "Earlier fit", S, 8.5, INK)
    doc.text(
        R,
        y + 3,
        "Vertical axis    /    contribution to the mortality score",
        S,
        8.5,
        SLATE,
        "right",
    )
    for j, (label, x_ticks, y_ticks) in enumerate(
        [
            ("Systolic pressure   /   mmHg", range(80, 181, 20), [-0.04, 0, 0.10, 0.20]),
            ("Grip at 80 kg body mass   /   kgf", range(30, 81, 10), [-0.1, 0, 0.20, 0.40]),
        ]
    ):
        left = L + 34 + 268 * j
        right = left + 211
        top = y + 40
        bottom = top + 105

        x = axis(x_ticks, left, right)
        v = axis(y_ticks, bottom, top)

        doc.text(left - 34, y + 25, label, SB, 9.2, INK)
        for tick in y_ticks:
            doc.line(left, v(tick), right, v(tick), LIGHT if tick else SLATE, 0.55)
            doc.text(
                left - 5, v(tick) + 2.5, f"{tick:.2f}".replace("-", "−"), S, 7.7, SLATE, "right"
            )
        for tick in x_ticks:
            doc.line(x(tick), bottom, x(tick), bottom + 3, SLATE)
            doc.text(x(tick), bottom + 13, str(tick), S, 8, SLATE, "center")
        for terms, color, width, dash in [(new, TEAL, 2.6, None), (old, GOLD, 1.4, [4, 2])]:
            points = []
            for i in range(241):
                value = x_ticks[0] + (x_ticks[-1] - x_ticks[0]) * i / 240
                effect = (
                    contribution(terms[7], value)
                    if j == 0
                    else contribution(terms[53], value) + contribution(terms[6641], value / 80)
                )
                if not y_ticks[0] <= effect <= y_ticks[-1]:
                    raise ValueError("Check the displayed contribution range")
                points.append((x(value), v(effect)))
            doc.path(points, color, width, dash=dash)
    return y + 175


def curve_comparison(doc, s):
    male = s["men"]
    y = doc.begin(
        "Appendix    /    Post-release analysis",
        "Which curves actually changed?",
        f"In {s.reference['previous_release']} all 23 terms flattened at one end. "
        "One smoothing setting governed each sex’s entire panel. Could it have hidden a change in direction?",
    )
    y = doc.para(
        y,
        "We kept the selected tests and the limits on rewards at extreme values. In each of five "
        "development folds we varied one term’s penalty at a time, refitting the entire equation. "
        "Both members of a validation pair needed an observed value for that term. The other terms "
        "could include estimates.",
    )
    y = doc.para(
        y + 4,
        "We gave equal weight to three C-indices. One compared the low end with the middle, "
        "one compared two middle values and one compared the high end with the middle. The outer "
        "training knots defined the ends. We chose the smoothest fit within one paired standard "
        "error of the best, using variation across folds as a guide. We then refitted all terms together.",
    )
    y = doc.note(
        y + 3,
        "Penalties ranged from 10 to 0.001 in steps of ten. Men’s grip chose 0.1 and grip divided "
        "by weight chose 1. In women, red cell distribution width and periodontal attachment loss "
        "chose 1. The other 19 terms kept 10. Coefficients could change even at the same penalty.",
    )
    y = doc.kicker(y + 12, "Figure 8   /   Two measurements in the male equation")
    y = contribution_graphs(doc, male, y)
    y = doc.note(
        y,
        "The pressure curves nearly coincide. The right plot adds the grip term and grip divided by "
        "body mass. Each horizontal axis shows a subset of the measured range. Vertical scales differ.",
    )
    low, edge, grip, profile = examples(male)
    y = doc.heading(y + 11, "A flat score leaves an open question")
    y = doc.para(y, low + " " + edge)
    y = doc.para(y + 4, grip)
    y = doc.note(y + 4, profile)
    doc.text(
        L,
        y + 10,
        "Every setting and measured comparison",
        SB,
        8.7,
        TEAL,
        url=doc.source("docs/curves.md"),
    )
    doc.text(
        R, y + 10, "Model specification", SB, 8.7, TEAL, "right", url=doc.source("docs/model.md")
    )


def shape_controls(doc, s):
    y = doc.begin(
        "Appendix    /    Paired checks",
        "Did the rankings improve?",
        "No clear improvement emerged in the surveys. Simulations with known curves let us "
        "check which changes in direction the two methods can detect.",
    )
    y = doc.kicker(y + 2, "Table 15   /   Revised minus earlier C on the same pairs")
    rows = []
    for side in SIDES:
        for split, label in [("audit", "Internal"), ("later", "Later")]:
            for key, suffix in [("all", ""), ("tail_pairs", ", outer")]:
                a = s[side][split][key]
                rows.append(
                    [
                        side.title(),
                        label + suffix,
                        f"{a['pairs']:,}",
                        f"{a['estimates']['shared']['c']:.4f}",
                        f"{a['estimates']['small']['c']:.4f}",
                        difference(a["deltas"]["shared"]),
                    ]
                )
    y = doc.table(
        y - 4,
        ["Sex", "Sample", "Pairs", "Earlier", "Revised", "Change (95% CI)"],
        rows,
        [57, 104, 60, 55, 55, 189],
        fs=8.85,
        rh=17,
        right={2, 3, 4, 5},
    )
    y = doc.note(
        y + 14,
        "Other measurements can be estimated. Outer pairs have at least one observed reading "
        "beyond an outer knot. Per-term checks require both people to have that test. "
        "The earlier results motivated the revision, so neither holdout supplies independent confirmation.",
    )
    direct = s["women"]["audit"]["measured"]
    m, w = (s[k]["reference"]["release_change"]["all"] for k in SIDES)
    y = doc.para(
        y + 7,
        f"Among {direct['n']} fully measured women, the paired change in C was "
        f"{difference(direct['deltas']['shared'])} (95% CI). No man had all inputs. Rebuilding the "
        f"age reference for each equation changed readings by a median absolute "
        f"{m['median_absolute_change']:.2f} years in men and {w['median_absolute_change']:.2f} in women "
        "at ages 18–79, with equal weight per age.",
    )
    sim = dataset("known-shapes")
    y = doc.heading(y + 11, "A check with known answers")
    y = doc.para(
        y,
        f"Each of {sim['repeats']} simulations per signal level used {sim['n']:,} training and "
        f"{sim['test_n']:,} new test records. Three independent inputs followed a U, a J with four "
        "times the rise on its right and a decline ending in a plateau. Both settings use the same "
        "complete records. Their labels identify penalties only.",
    )
    y = doc.kicker(y + 9, "Table 16   /   Synthetic data, shared → revised")
    y = doc.table(
        y - 4,
        ["Signal", "Settings", "U found", "J found", "False turns", "Mean test C"],
        list(synthetic_rows(sim, "j")),
        [70, 78, 75, 75, 88, 134],
        right={2, 3, 4, 5},
        rh=18,
        fs=8.95,
    )
    y = doc.note(
        y + 15,
        "Recovery requires the fitted contribution at the true bottom to be lower than at points "
        "one population standard deviation on either side. False turns count any reversal in a "
        "declining curve that should level off. This test does not require a precisely located plateau.",
    )
    y = doc.para(
        y + 6,
        "The modest setting divides log-rate effects by four. " + penalty_check(sim),
    )
    doc.text(
        L,
        y + 9,
        "Simulation model and all results",
        SB,
        8.7,
        TEAL,
        url=doc.source("docs/curves.md"),
    )
    doc.text(
        R, y + 9, "Simulation code", SB, 8.7, TEAL, "right", url=doc.source("lwc/known_shapes.py")
    )
