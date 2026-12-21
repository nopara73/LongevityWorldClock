"""Vector artwork with axes in data units."""

from .layout import GOLD, INK, LIGHT, SB, SEX, SLATE, TEAL, WHITE, L, R, S
from .study import LABELS, SIDES, grid, signed, term_name, value


def blood_pressure_plot(doc, profiles, top):
    """One cuff, two age patterns. Each line uses development observations only."""
    for offset, (metric, label, ticks) in enumerate(
        (
            (7, "Systolic pressure", (100, 115, 130, 145)),
            (8, "Diastolic pressure", (60, 65, 70, 75, 80)),
        )
    ):
        start = L + offset * 271
        left, right = start + 30, start + 239
        bottom = top + 138
        doc.text(start, top, label, SB, 10.3, INK)
        doc.text(right, top, "mmHg", S, 8.6, SLATE, "right")

        def xx(age, x0=left, x1=right):
            return x0 + (x1 - x0) * (age - 20) / 59

        def yy(value, scale=ticks, base=bottom):
            return base - 112 * (value - scale[0]) / (scale[-1] - scale[0])

        for tick in ticks:
            doc.line(left, yy(tick), right, yy(tick), LIGHT)
            doc.text(left - 8, yy(tick) + 3, tick, S, 8, SLATE, "right")
        for age in (20, 30, 40, 50, 60, 70, 79):
            doc.text(xx(age), bottom + 14, age, S, 8, SLATE, "center")
        doc.text(
            (left + right) / 2, bottom + 30, "Age at examination (years)", S, 8.3, SLATE, "center"
        )
        for sex, side in enumerate(SIDES, 1):
            row = profiles[sex, metric]["reference"]
            line = [(xx(j + row["start"]), yy(val)) for j, val in enumerate(row["values"])]
            doc.path(line, SEX[side], 1.8, dash=[4, 2] if sex == 2 else None)
            if metric == 8:
                i = row["values"].index(max(row["values"]))
                a, b = line[i]
                doc.dot(a, b, 3.4, SEX[side], WHITE, 0.9)
                doc.text(
                    a,
                    b - 8 if sex == 1 else b + 14,
                    str(i + row["start"]),
                    SB,
                    8.25,
                    SEX[side],
                    "center",
                )
    return top + 186


def budget_plot(doc, study, top):
    """Show the choice on training folds separately from the held-out comparison."""
    bound = max(len(study[s]["path"]["curve"]) for s in SIDES)
    ticks = [1, *range(10, bound - 4, 10), bound]
    for j, side in enumerate(SIDES):
        record = study[side]
        path = record["path"]
        candidates = path["curve"]
        audit = record["audit"]["budgets"]
        selected = path["chosen_budget"]
        start = L + j * 271
        left, right = start + 33, start + 239
        doc.text(start, top, side.title(), SB, 10.8, SEX[side])
        doc.text(right, top, f"{selected} measurements selected", SB, 8.3, SEX[side], "right")

        def x(b, lo=left, hi=right):
            return lo + (b - 1) * (hi - lo) / (bound - 1)

        def y(c):
            return top + 168 - (c - 0.50) * 142 / 0.25

        for tick in (0.50, 0.55, 0.60, 0.65, 0.70, 0.75):
            doc.line(left, y(tick), right, y(tick), LIGHT if tick != 0.5 else SLATE)
            doc.text(left - 7, y(tick) + 2.8, f"{tick:.2f}", S, 8, SLATE, "right")
        for b in ticks:
            doc.text(x(b), top + 182, b, S, 8.2, SLATE, "center")
        target = 0.50 + 0.95 * (path["full_oof"] - 0.50)
        doc.line(left, y(target), right, y(target), GOLD, 0.9, [2, 2])
        doc.line(
            x(selected),
            y(0.50),
            x(selected),
            y(max(path["oof"], audit[selected - 1]["all"]["estimates"]["small"]["c"])),
            SEX[side],
            0.85,
            [2, 2],
        )
        for series, color, dash in (
            ([(r["budget"], r["c"]) for r in candidates], SEX[side], None),
            ([(r["budget"], r["all"]["estimates"]["small"]["c"]) for r in audit], SLATE, [4, 2]),
        ):
            if any(not 0.5 <= c <= 0.75 for _, c in series):
                raise ValueError("Update the budget plot range")
            doc.path(
                [(x(b), y(c)) for b, c in series], color, 1.75 if not dash else 1.15, dash=dash
            )
        doc.dot(x(selected), y(path["oof"]), 3.7, SEX[side], WHITE, 1.1)
        doc.text(
            (left + right) / 2,
            top + 199,
            "Maximum number of measurements",
            S,
            8.25,
            SLATE,
            "center",
        )
    return top + 219


def paired_plot(doc, study, top):
    x0 = L + 172
    x1 = R - 144

    def x(v):
        return x0 + (v + 0.04) / 0.08 * (x1 - x0)

    for v in [-0.04, -0.02, 0, 0.02, 0.04]:
        doc.line(x(v), top - 5, x(v), top + 137, SLATE if not v else LIGHT, 0.9 if not v else 0.55)
        doc.text(x(v), top + 149, signed(v, 2) if v else "0", S, 7.2, SLATE, "center")
    y = top + 5
    for side in SIDES:
        d = study[side]["audit"]["all"]
        for k, label in (
            ("full", "Full nonlinear panel"),
            ("plain", "Raw linear control"),
            ("linear", "Transformed linear control"),
        ):
            c = SEX[side]
            r = d["deltas"][k]
            doc.text(L, y + 3, side.title() if k == "full" else "", SB, 8.4, c)
            doc.text(L + 43, y + 3, label, S, 8.85)
            doc.line(x(r["lo"]), y, x(r["hi"]), y, c, 1.45)
            doc.dot(x(r["diff"]), y, 3.4, c, WHITE, 0.6)
            doc.text(
                R,
                y + 3,
                signed(r["diff"]) + "  (" + signed(r["lo"]) + ", " + signed(r["hi"]) + ")",
                S,
                8.25,
                c,
                "right",
            )
            y += 21
        if side == "men":
            doc.line(L, y - 7, R, y - 7, LIGHT)
            y += 8
    return top + 171


def dot_axis(doc, study, y, metric, side, label):
    r = next(z for z in study[side]["audit"]["one_test"] if z["metric"] == metric)
    block = r["performance"]["estimates"]
    a, b = block["small"]["c"], block["hidden"]["c"]
    doc.text(L, y + 3, label, S, 9.6, INK)
    doc.text(L + 148, y + 3, f"{r['n']:,}", S, 9.2, SLATE, "right")
    doc.text(L + 199, y + 3, f"{r['corr']:.2f}", S, 9.2, SLATE, "right")
    doc.text(L + 266, y + 3, f"{a:.3f}", S, 9.2, INK, "right")
    doc.text(L + 326, y + 3, f"{b:.3f}", S, 9.2, TEAL, "right")
    x = lambda v: L + 353 + (v - 0.4) / 0.4 * 160  # noqa: E731
    doc.line(x(0.4), y, x(0.8), y, LIGHT, 0.65)
    doc.line(x(0.5), y - 5, x(0.5), y + 5, SLATE, 0.6)
    doc.line(x(a), y, x(b), y, SLATE, 1.2)
    doc.dot(x(a), y, 3.15, INK)
    doc.dot(x(b), y, 2.7, WHITE, TEAL, 1.3)


def curve_tile(doc, x, y, w, h, term, side, index, freq):
    k = term["metric"]
    symbol = ("f" if side == "men" else "g") + str(index)
    color = SEX[side]
    doc.text(x, y, symbol, SB, 8.2, color)
    doc.text(x + 23, y, term_name(k), SB, 8.5, INK, limit=w - 23)
    doc.text(x, y + 13, ("log " if term["log"] else "") + LABELS[k][2], S, 7.65, SLATE)
    doc.text(x + w, y + 13, f"{freq}/5 folds", S, 7.55, SLATE, "right")
    vals = list(grid(term))
    a, b = vals[0][0], vals[-1][0]
    lo = min(v[2] for v in vals)
    hi = max(v[2] for v in vals)
    rng = max(0.00001, hi - lo)

    def xx(z):
        return x + 34 + (w - 43) * (z - a) / (b - a)

    def yy(alt):
        return y + 23 + (h - 47) * (hi - alt) / rng

    for v in (hi, lo):
        doc.text(x + 28, yy(v) + 2.5, signed(v), S, 7.05, SLATE, "right")
    doc.line(xx(a), yy(0), xx(b), yy(0), SLATE, 0.5, [2, 2])
    doc.path([(xx(z), yy(v)) for z, _, v in vals], color, 1.65)
    for z, v in zip(term["knots"], term["heights"], strict=True):
        doc.dot(xx(z), yy(v), 2.0, color, WHITE, 0.45)
    for z, u, _ in [vals[0], vals[len(vals) // 2], vals[-1]]:
        doc.text(xx(z), y + h - 10, value(u, 3), S, 7.55, SLATE, "center")
    doc.line(x, y + h - 3, x + w, y + h - 3, LIGHT, 0.6)
