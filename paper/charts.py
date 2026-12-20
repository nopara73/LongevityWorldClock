"""Vector artwork with axes in data units."""

from lwc.score import contribution

from .layout import GOLD, INK, LIGHT, SB, SEX, SLATE, TEAL, WHITE, L, R, S
from .study import LABELS, SIDES, grid, signed, term_name, to_raw, value


def budget_plot(doc, study, top):
    left = L + 35
    bottom = top + 127
    span = R - left - 6
    bound = max(len(study[s]["path"]["curve"]) for s in SIDES)

    def x(b):
        return left + (b - 1) * span / (bound - 1)

    def y(c):
        return bottom - (c - 0.5) / 0.25 * (bottom - top)

    for v in [0.5, 0.55, 0.60, 0.65, 0.70, 0.75]:
        yy = y(v)
        doc.line(left, yy, x(bound), yy, LIGHT if v != 0.5 else SLATE)
        doc.text(left - 10, yy + 2.5, f"{v:.2f}", S, 8.25, SLATE, "right")
    for b in (1, 5, 10, 15, 20, 25, 30, 35, 40, 45):
        doc.text(x(b), bottom + 14, b, S, 8.3, SLATE, "center")
    for side in SIDES:
        data = study[side]
        rows = data["audit"]["budgets"]
        path = [(x(v["budget"]), y(v["all"]["estimates"]["small"]["c"])) for v in rows]
        col = SEX[side]
        doc.path(path, col, 1.8)
        k = data["path"]["chosen_budget"]
        a, b = path[k - 1]
        doc.line(a, b, a, bottom, col, 0.7, [2, 3])
        doc.dot(a, b, 4.1, col, WHITE, 1.15)
        doc.text(
            a + 6, b + 12 if side == "women" else b - 8, f"{side.title()}  /  {k}", SB, 8.65, col
        )
    doc.text(
        (left + R) / 2, bottom + 31, "Budget in distinct measurements", S, 8.7, SLATE, "center"
    )
    return bottom + 50


def paired_plot(doc, study, top):
    x0 = L + 172
    x1 = R - 144

    def x(v):
        return x0 + (v + 0.03) / 0.065 * (x1 - x0)

    for v in [-0.03, -0.02, -0.01, 0, 0.01, 0.02, 0.03]:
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


def profile(doc, study, x, y, w, k, side, profile):
    term = next(t for t in study[side]["formula"]["terms"] if t["metric"] == k)
    v = profile["reference"]
    grid_age = list(range(v["start"], v["end"] + 1))
    bands = v["bands"]
    a, b = grid_age[0], grid_age[-1]
    mn = min(v["values"] + [row[4] for row in bands])
    mx = max(v["values"] + [row[4] for row in bands])
    col = SEX[side]
    doc.text(x, y, "AGE PROFILE", SB, 7.7, SLATE)
    doc.text(x, y + 17, "Median albumin, g/dL", SB, 10.2)

    def xx(u):
        return x + 33 + (w - 45) * (u - a) / (b - a)

    def yy(h):
        return y + 34 + 82 * (mx - h) / (mx - mn)

    for t in [mx, (mx + mn) * 0.5, mn]:
        doc.line(xx(a), yy(t), xx(b), yy(t), LIGHT)
        doc.text(x + 25, yy(t) + 2.5, f"{t:.2f}", S, 8, SLATE, "right")
    for t in [20, 40, 60, b]:
        if t >= a:
            doc.text(xx(t), y + 131, t, S, 8, SLATE, "center")
    doc.text(x + w / 2 + 12, y + 145, "Baseline age (years)", S, 8, SLATE, "center")
    doc.path([(xx(t), yy(q)) for t, q in zip(grid_age, v["values"], strict=True)], col, 1.7)
    for low, high, _, _, mid, _ in bands:
        doc.dot(xx((low + high) / 2), yy(mid), 2.9, WHITE, col, 1.1)
    x += w + 32
    doc.text(x, y, "MORTALITY SCORE", SB, 7.7, SLATE)
    doc.text(x, y + 17, "Fitted contribution of albumin", SB, 10.2)
    low = max(3.0, term["support"][0])
    high = min(5.6, term["support"][1])
    vs = [(low + (high - low) * j / 160) for j in range(161)]
    pts = [(v, contribution(term, v)) for v in vs]
    a, b = low, high
    mn = min(p[1] for p in pts)
    mx = max(p[1] for p in pts)
    for t in [0, 0.15, 0.30]:
        if t >= mn and t <= mx + 0.01:
            doc.line(xx(a), yy(t), xx(b), yy(t), LIGHT)
            doc.text(x + 25, yy(t) + 2.5, f"{t:.2f}", S, 8, SLATE, "right")
    doc.path([(xx(t), yy(v)) for t, v in pts], GOLD, 1.7)
    for z, v in zip(term["knots"], term["heights"], strict=True):
        doc.dot(xx(to_raw(term, z)), yy(v), 2.6, GOLD, WHITE, 0.5)
    for t in [3, 3.5, 4, 4.5, 5, 5.5]:
        doc.text(xx(t), y + 131, f"{t:g}", S, 8, SLATE, "center")
    doc.text(x + w / 2 + 12, y + 145, "Albumin (g/dL)", S, 8, SLATE, "center")
