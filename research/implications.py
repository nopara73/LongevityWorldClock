"""13a. Translate a fitted association into same-age comparisons, without a medical verdict."""

import math
from functools import cache
from itertools import pairwise

import numpy as np

from .context import COUNTS, PROTOCOL, names, setting
from .curves import predictions
from .fit import limits, marker, spline


def contrast(model, critical, a, b):
    """Expected extra months at a relative to b, with simultaneous limits."""
    if "smooth" in model:
        mu, low, high = predictions(model["smooth"], a, b, model.get("sensitivity"))
        return dict(delta=float(mu), lo=float(low), hi=float(high))
    # Historical three-knot examples.
    ax = marker([a, b], model["knots"])
    q = ax[0] - ax[1]
    value = float(q @ model["coef"])
    spread = critical * math.sqrt(max(0, float(q @ model["covariance"] @ q)))
    return dict(delta=value, lo=value - spread, hi=value + spread)


def shape(model):
    """Describe the fitted survival curve over the published range."""
    if "smooth" in model:
        s = model["smooth"]
        if s["turn"] is not None:
            return dict(direction="tails", bend=s["turn"])
        d = s["y"][-1] - s["y"][0]
        return dict(direction="low" if d > 0 else "high" if d < 0 else "flat", bend=None)
    # Historical three-knot derivative is b0 + b1 times a weight in [0,1].
    left, middle, right = model["knots"]
    b, c = model["coef"]
    tol = max(abs(b), abs(c)) * np.finfo(float).eps * 64
    left_slope = 0.0 if abs(b) <= tol else b
    right_slope = 0.0 if abs(b + c) <= tol else b + c
    turn = None
    if left_slope * right_slope < 0:
        # g'(u) = u²/k for u ≤ k, 1 - (1-u)²/(1-k) for u ≥ k
        k = (middle - left) / (right - left)
        ratio = -b / c
        u = math.sqrt(k * ratio) if ratio <= k else 1 - math.sqrt((1 - k) * (1 - ratio))
        turn = left + (right - left) * u
        direction = "tails" if left_slope > 0 else "middle"
    elif left_slope == right_slope == 0:
        direction = "flat"
    else:
        direction = "low" if max(left_slope, right_slope) > 0 else "high"
    return dict(direction=direction, bend=turn)


def local_context(result, frame):
    """Summarize the observed scale near a reference age. No participant records leave here."""
    w = result["winning"]
    used = limits(frame)[1] >= w["month"]
    assert used.sum() == w["n"]
    years = frame.age[used]
    target = 60.0
    size = min(20, len(years))
    if not years.min() <= target <= years.max() or (abs(years - target) <= 5).sum() < size:
        target = float(np.clip(round(float(np.median(years))), years.min(), years.max()))
    dist = abs(years - target)
    radius = max(5, math.ceil(float(np.partition(dist, size - 1)[size - 1])))
    local = dist <= radius
    values = frame.value[used][local]
    # The shared curve is on the ratio scale even for relative fat mass.
    # The original RFM scale is restored in the examples, after age adjustment.
    lower, upper = np.quantile(values, [0.005, 0.995])
    return dict(
        age=float(f"{target:.6f}"),
        radius=radius,
        n=int(local.sum()),
        bounds=[float(f"{x:.10g}") for x in (lower, upper)],
        settings=setting(frame.wave[used], frame.clinical[used]),
    )


def expected(m, age):
    if not m["age_knots"][0] - 1e-6 <= age <= m["age_knots"][-1] + 1e-6:
        raise ValueError("Reference age outside fitted range")
    return float(np.r_[1.0, spline([age], m["age_knots"])[0]] @ m["age_marker"])


def reading(k, sex, value):
    if k == 6636:
        if value <= 0:
            raise ValueError("Invalid waist-to-height ratio")
        return 64 + 12 * (sex - 1) - 20 / value
    return value


def tidy(v, n=4):
    if abs(v) < 1e-10:
        return 0
    return float(f"{v:.{n}g}")


def interior_value(k, sex, x, y, anchor, cuts):
    """A round reading inside each limb, without any diagnosis or clinical threshold."""

    def display(a):
        return reading(k, sex, anchor + a)

    lo, hi = display(x), display(y)
    span = hi - lo
    # Center the example on the occupied part of the limb. A midpoint
    # between extreme values can be far outside anyone's ordinary range.
    inside = [display(v) for v in cuts[1:-1] if x < v < y]
    center = float(np.median(inside)) if inside else (lo + hi) * 0.5
    order = 10.0 ** math.floor(math.log10(span / 6))
    spacing = next(scale * order for scale in (1, 2, 5, 10) if scale * order >= span / 6)
    if k in COUNTS:
        spacing = max(1, spacing)
    candidate = round(center / spacing) * spacing
    if not lo < candidate < hi:
        candidate = round(center) if k in COUNTS else center
    if not lo < candidate < hi:
        candidate = round((lo + hi) / 2) if k in COUNTS else (lo + hi) / 2
        if not lo < candidate < hi:
            return None
    if k == 6636:
        candidate = 20 / (64 + 12 * (sex - 1) - candidate)
    point = candidate - anchor
    return float(point) if x < point < y else None


def implications(r, bounds):
    """Numerical evidence for the reader. Only the brief summary enters the request."""
    k, sex, m, critical = r["metric"], r["sex"], r["model"], r["critical"]
    w = r["winning"]
    label, unit = names()[k]
    age = bounds["age"]
    anchor = expected(m, age)
    low, high = bounds["bounds"]
    if "rms" in m:
        # The penalty describes uncertainty in a *decision score*. Compare only
        # the observed survival fit, within the quantifiable range at this age.
        from .rms import illustration

        if bounds != m["rms"]["illustration"]:
            raise ValueError(f"Reference interval mismatch for {k}/{sex}")
        interval = illustration(m)
        if interval is None:
            raise ValueError(f"No quantifiable comparison for {k}/{sex}")
        low, high = interval
    left, _, right = m["knots"]
    lo, hi = max(left, low - anchor), min(right, high - anchor)
    if lo >= hi or not 0 < bounds["n"] <= w["n"]:
        raise ValueError(f"No usable example interval for {k}/{sex}")
    geom = shape(m)
    turn = geom["bend"]
    interior = turn is not None and lo < turn < hi

    def raw(x):
        return tidy(reading(k, sex, anchor + x), 5)

    # Measurements span the empirical distribution and any change of direction.
    # Include both the average and a regular grid so large gaps between
    # quantiles do not hide how much the model changes in the tails.
    grid = [lo, hi, 0.0, *m["cuts"][1:-1], *np.linspace(lo, hi, 5)[1:-1]]
    if interior:
        grid.append(turn)
    points = [float(x) for x in grid if lo <= x <= hi]
    if k in COUNTS:
        points = [
            int(y) - anchor
            for y in range(math.ceil(anchor + lo - 1e-9), math.floor(anchor + hi + 1e-9) + 1)
        ]
    # Collapse only display duplicates. A continuous fitted turn for an
    # integer-valued test is reported separately from its attainable values.
    x = sorted({raw(v): v for v in points}.values())
    if len(x) < 2:
        raise ValueError(f"Too few distinct readings for {k}/{sex}")
    a, b = x[0], x[-1]
    pivot = min(x, key=lambda q: abs(q - turn)) if interior else None

    @cache
    def difference(u, v):
        d = contrast(m, critical, v, u)
        return [raw(u), raw(v), *(tidy(d[p]) for p in ("delta", "lo", "hi"))]

    # Describe net change. The constrained fit can contain plateaus.
    def verb(u, v):
        d = difference(u, v)[2]
        return "rises" if d > 0 else "falls" if d < 0 else "stays flat"

    if interior:
        direction = f"Fitted time {verb(lo, turn)} to {raw(turn)} {unit}, then {verb(turn, hi)}."
        if k in COUNTS:
            direction += " The fitted turn interpolates between integer scores."
    else:
        direction = f"Fitted time {verb(lo, hi)} across the illustrated range."
        if turn is not None:
            direction += " The fitted turn lies outside this age example."
    # Small changes and their uncertainty are shown without a made-up
    # cutoff for a plateau.
    if "smooth" not in m and geom["direction"] != "flat":
        direction += " No exactly flat interval."
    pairs = [(a, b)]
    segments = [(a, b)]
    if interior and a < pivot < b and difference(a, pivot)[2] * difference(pivot, b)[2] < 0:
        segments = [(a, pivot), (pivot, b)]
        pairs.extend(segments)
    changes = []
    for start, end in segments:
        whole = difference(start, end)
        mid = interior_value(k, sex, start, end, anchor, m["cuts"])
        points = [start, end]
        if mid is not None and raw(start) < raw(mid) < raw(end):
            points.insert(1, mid)
        pieces = list(pairwise(points))
        for pt, qt in pieces:
            if whole[2] * difference(pt, qt)[2] < 0:
                raise ValueError(f"An intermediate example hides a reversal for {k}/{sex}")
        pairs.extend(pieces)
        if whole[2] < 0:
            points.reverse()
        arm = dict(
            readings=[raw(v) for v in points],
            resolved=bool(whole[3] > 0 or whole[4] < 0),
            flat=whole[2] == 0,
        )
        if "smooth" in m:
            # An endpoint comparison does not establish a benefit on every
            # shorter interval. Pass only individually supported comparisons.
            intervals = dict.fromkeys([(points[0], points[-1]), *pairwise(points)])
            arm["supported"] = [[raw(u), raw(v)] for u, v in intervals if difference(u, v)[3] > 0]
            arm["resolved"] = bool(arm["supported"])
        changes.append(arm)
    if len(x) > 2:
        pairs.extend(pairwise(x))
    return {
        "biomarker": label,
        "sex": "Men" if sex == 1 else "Women",
        "unit": unit,
        "measurement": PROTOCOL[k],
        "setting": bounds["settings"],
        "reference_age_years": age,
        "follow_up_months": w["month"],
        "age_reference_reading": raw(0.0),
        "relationship": direction,
        "meaning": "Fitted examples at the reference age within the data range. An interval spanning zero leaves that comparison uncertain.",
        "columns": [
            "from",
            "to",
            "months at second minus first",
            "approximate 95% lower",
            "approximate 95% upper",
        ],
        "comparisons": [difference(u, v) for u, v in dict.fromkeys(pairs)],
        "changes": changes,
    }
