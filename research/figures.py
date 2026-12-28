"""Grip worked example. Render aggregate evidence, including the full monthly search."""

from pathlib import Path

import numpy as np
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter

from lwc.files import read_json
from paper.layout import GOLD, INK, LIGHT, PURPLE, SLATE, TEAL

from .example import age_trends
from .fit import marker
from .results import DATA

MUTED = "#577782"
BAND = "#cce8df"
HAZE = "#7aabb1"
AMBER = "#b25319"


def signed(v, d=1):
    return f"{v:+.{d}f}".replace("-", "−") if v else "0"


def picture(height, rows=1, cols=1, **kw):
    fig = Figure(figsize=(8.4, height), dpi=192, facecolor="white")
    FigureCanvasAgg(fig)
    axes = fig.subplots(rows, cols, **kw)
    for ax in np.atleast_1d(axes).flat:
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.tick_params(length=0, pad=6, colors=SLATE, labelsize=10)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color=LIGHT, linewidth=0.75)
        ax.xaxis.label.set_color(INK)
        ax.yaxis.label.set_color(INK)
    return fig, axes


def save(fig, path):
    fig.savefig(path, format="png", dpi=192, metadata={"Software": "Longevity World Clock"})
    fig.clear()


def title(ax, name):
    ax.set_title(name, fontsize=12, color=INK, loc="left", weight="bold", pad=13)


def note(ax, x, y, s, color=TEAL, *, dy=7, dx=0, align="center", **kw):
    ax.annotate(
        s,
        (x, y),
        xytext=(dx, dy),
        textcoords="offset points",
        ha=align,
        va="bottom" if dy >= 0 else "top",
        fontsize=10.2,
        color=color,
        weight="bold",
        **kw,
    )


def line_zero(ax):
    ax.axhline(0, color=SLATE, lw=0.9, zorder=0)


def raw(directory, r, g):
    fig, ax = picture(3.95)
    fig.subplots_adjust(left=0.068, right=0.973, top=0.815, bottom=0.18)
    title(ax, "Months from the grip test")
    rng = np.random.default_rng(513)
    z = np.array(g["figure"])
    for i, ink, name in ((0, HAZE, "Last seen alive"), (1, AMBER, "Death")):
        cloud = z[z[:, 0] == i]
        x, y = np.repeat(cloud[:, 1:3], cloud[:, 3], axis=0).T
        x = x + rng.uniform(-1.20, 1.20, len(x))
        y = y + rng.uniform(-1.95, 1.95, len(y))
        assert len(x) == (r["deaths"] if i else r["n"] - r["deaths"])
        ax.scatter(
            x,
            y,
            s=9 if not i else 13,
            color=ink,
            lw=0,
            alpha=0.48 if not i else 0.81,
            label=f"{name}  {len(x):,}",
        )
    ax.set(xlim=(10, 80), ylim=(0, 191), xticks=np.arange(10, 81, 10), yticks=np.arange(0, 181, 30))
    ax.set_xlabel("Grip strength (kgf)", labelpad=9, fontsize=11)
    ax.legend(
        frameon=False,
        ncols=2,
        loc="lower right",
        bbox_to_anchor=(1.018, 1.03),
        columnspacing=0.9,
        handlelength=1,
        handletextpad=0.45,
        fontsize=10,
        markerscale=2.4,
        labelcolor=SLATE,
    )
    save(fig, directory / "grip-records.png")


def age(directory, r, g):
    fig, axes = picture(3.55, cols=2)
    fig.subplots_adjust(left=0.057, right=0.978, top=0.816, bottom=0.21, wspace=0.25)
    ages = np.linspace(*r["age_span"], 400)
    curves = age_trends(r["model"], ages)
    for ax, curve, key, name, ticks, ylim in zip(
        axes,
        curves,
        ("grip", "months"),
        ("Average grip (kgf)", "Average months lived out of " + str(r["winning"]["month"])),
        (np.arange(30, 56, 5), np.arange(52, 59, 2)),
        ((28, 54), (51.5, 58.6)),
        strict=True,
    ):
        title(ax, name)
        color = TEAL if key == "grip" else PURPLE
        ax.plot(ages, curve, lw=2.6, color=color)
        for v in g["examples"]:
            a = v["age"]
            y = v[key]
            ax.vlines(a, ylim[0], y, color=MUTED, lw=0.9, ls=(0, (2, 3)))
            ax.plot(a, y, "o", mec="white", ms=9, mew=1.3, color=color)
            note(
                ax,
                a,
                y,
                f"{y:.2f}",
                color,
                dy=-9 if a == 40 else 9,
                dx=-6 if a == 40 else 4,
                align="right" if a == 40 else "left",
            )
        ax.set(xlim=(20, 80), ylim=ylim, xticks=np.arange(20, 81, 10), yticks=ticks)
        ax.set_xlabel("Age at the test (years)", labelpad=9, fontsize=11)
    save(fig, directory / "grip-age.png")


def fifths(directory, r, g):
    fig, ax = picture(3.46)
    fig.subplots_adjust(left=0.067, right=0.98, top=0.827, bottom=0.212)
    title(ax, "Months lived above or below the average for age")
    months = np.asarray([row["months"] for row in g["groups"]])
    shade = [GOLD if n < 0 else TEAL for n in months]
    ax.bar(range(5), months, width=0.68, color=shade, zorder=2)
    line_zero(ax)
    for i, y in enumerate(months):
        note(ax, i, y, signed(y, 2), shade[i], dy=5 if y >= 0 else -4)
    ax.set(xlim=(-0.6, 4.6), ylim=(-2.03, 1.18), xticks=range(5), yticks=np.arange(-2, 2))
    ax.set_xticklabels(["Weakest", "2", "3", "4", "Strongest"])
    ax.set_xlabel("Grip relative to men of the same age, in fifths", labelpad=9, fontsize=11)
    save(fig, directory / "grip-fifths.png")


def fitted(r, x):
    from .curves import predictions

    model = r["model"]
    if "smooth" in model:
        return predictions(model["smooth"], x)
    z = marker(x, model["knots"])
    mu = z @ model["coef"]
    var = np.einsum("ij,ij->i", z @ model["covariance"], z)
    radius = r["critical"] * np.sqrt(np.maximum(0, var))
    return mu, mu - radius, mu + radius


def curve(directory, r, g):
    fig, ax = picture(4.05)
    fig.subplots_adjust(left=0.078, right=0.97, top=0.82, bottom=0.176)
    title(ax, "Difference in months lived")
    x = np.sort(np.r_[np.linspace(*g["limits"], 220), 0])
    mu, lo, hi = fitted(r, x)
    shade = ax.fill_between(x, lo, hi, color=BAND, alpha=0.94, label="Approx. 95% band")
    line_zero(ax)
    (y,) = ax.plot(
        x, x * r["model"]["straight"], lw=1.7, color=PURPLE, ls=(0, (5, 3)), label="Straight line"
    )
    (main,) = ax.plot(x, mu, lw=2.5, color=TEAL, label="Curve")
    ax.legend(
        handles=[y, main, shade],
        loc="lower right",
        bbox_to_anchor=(1.02, 1.03),
        frameon=False,
        ncols=3,
        labelcolor=SLATE,
        columnspacing=1.1,
        handlelength=1.8,
        fontsize=10,
    )
    for a, v in g["thresholds"].items():
        ax.plot(int(a), v["delta"], "o", ms=7.5, mec="white", mew=1, color=TEAL)
    ax.set(
        xticks=range(-20, 21, 5),
        xlim=(-24, 24),
        yticks=range(-8, 5, 2),
        ylim=(min(lo.min() - 0.3, -8.2), max(hi.max() + 0.3, 3.3)),
    )
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _p: signed(v, 0)))
    ax.set_xlabel("Grip above or below the age average (kgf)", labelpad=9, fontsize=11)
    save(fig, directory / "grip-curve.png")


def search(directory, r, series):
    fig, (ax, base) = picture(5.15, rows=2, sharex=True, gridspec_kw={"height_ratios": [2, 1]})
    fig.subplots_adjust(left=0.093, right=0.975, top=0.898, bottom=0.15, hspace=0.5)
    title(ax, "Strength of evidence (test statistic)")
    title(base, "Men with a known outcome")
    winning = r["winning"]
    x = np.array([v["month"] for v in series])
    y = np.array([v["stat"] for v in series])
    n = np.array([v["n"] for v in series])
    ax.plot(x, y, lw=2.08, color=TEAL)
    base.fill_between(x, n, step="post", color="#dcebec")
    base.step(x, n, where="post", lw=2, color=MUTED)
    for at in [winning["month"], 81]:
        i = np.flatnonzero(x == at)[0]
        ink = TEAL if at == winning["month"] else GOLD
        for a, vals in ((ax, y), (base, n)):
            a.vlines(at, 0, vals[i], color=ink, ls=(0, (2, 2)), lw=1)
            a.plot(at, vals[i], "o", mec="white", ms=8, mew=1, color=ink)
        note(
            ax,
            at,
            y[i],
            f"{at} months",
            ink,
            dy=7,
            align="left" if ink == GOLD else "right",
            dx=-4 if ink == GOLD else 4,
        )
        note(base, at, n[i], f"{n[i]:,}", ink, align="right", dx=-4, dy=-4)
    ax.set(ylim=(0, 53), yticks=range(0, 51, 10))
    base.set(ylim=(0, 5050), yticks=[0, 2000, 4000], xticks=np.arange(0, 181, 12), xlim=(0, 190))
    base.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:,.0f}"))
    base.set_xlabel("Common follow-up (months)", labelpad=9, fontsize=11)
    save(fig, directory / "grip-months.png")


def chance(directory, r, g):
    fig, ax = picture(3.55)
    fig.subplots_adjust(left=0.084, right=0.97, top=0.825, bottom=0.235)
    title(ax, f"Strongest result from each of {r['draws']:,} shuffles")
    maxima = np.array(r["maxima"])
    q = r["winning"]["stat"]
    x = np.arange(0, max(q, r["largest"]) + 2, 1)
    counts = np.histogram(maxima, x)[0]
    assert counts.sum() == r["draws"]
    ax.bar(x[:-1] + 0.5, counts, width=0.92, color=HAZE, linewidth=0)
    ax.axvline(q, color=TEAL, lw=2.35)
    ax.axvline(r["max95"], color=SLATE, ls=(0, (2, 2)), lw=1.25)
    height = counts.max()
    note(ax, q, height * 0.94, f"Observed   {q:.2f}", TEAL, align="right", dx=-5)
    note(ax, r["max95"], height * 0.55, f"95% below {r['max95']:.2f}", SLATE, align="left", dx=5)
    tail = maxima[maxima >= q]
    ax.scatter(
        tail, np.ones(len(tail)) * height * 0.03, color=GOLD, s=30, edgecolors="white", zorder=5
    )
    note(ax, (q + x[-1]) / 2, height * 0.17, f"{len(tail)} as high\nor higher", GOLD, dy=0)
    ax.set(xlim=(0, x[-1] + 1), ylim=(0, height * 1.12), xticks=np.arange(0, x[-1] + 1, 5))
    ax.set_xlabel("Largest test statistic across all follow-up durations", labelpad=9, fontsize=11)
    save(fig, directory / "grip-null.png")


def render(directory, r, series):
    example = read_json(DATA / "grip.json")
    folder = Path(directory)
    folder.mkdir(exist_ok=True, parents=True)
    for func in [raw, age, fifths, curve, chance]:
        func(folder, r, example)
    search(folder, r, series)


def grip_scores(directory, e):
    from .rms import curve as score_at

    m = e.rows[53, 1]["model"]
    c = score_at(m, age=40)
    fig, axes = picture(2.75, 1, 2)
    fig.subplots_adjust(left=0.07, right=0.974, top=0.785, bottom=0.225, wspace=0.26)
    ax, bx = axes
    x = c.x
    ax.axhline(0, lw=1, color=SLATE)
    ax.fill_between(x, c.loss - c.se, c.loss + c.se, color=BAND)
    ax.plot(x, c.loss, color=TEAL, lw=2.2)
    title(ax, "Fitted loss (months)")
    title(bx, "Loss score (months)")
    bx.plot(x, c.y, color=PURPLE, lw=2.2)
    point = c.minimum()[0]
    bx.scatter([point], [c.at(point)], s=36, color=PURPLE, zorder=5, edgecolor="white")
    bx.annotate(
        f"{point:.1f} kgf",
        xy=(point, c.at(point)),
        xytext=(54, 0.27),
        size=10,
        color=PURPLE,
        arrowprops=dict(color=PURPLE, arrowstyle="-", lw=0.9),
    )
    region = (x >= 39.9) & (x <= 70.1)
    ax.set_ylim(min((c.loss - c.se)[region]) - 0.1, max((c.loss + c.se)[region]) + 0.12)
    bx.set_ylim(0, max(c.y[region]) * 1.08)
    for axis in (ax, bx):
        axis.set_xlim(40, 70)
        axis.set_xticks(np.arange(40, 71, 5))
        axis.set_xlabel("Grip at age 40 (kgf)", fontsize=10)
    save(fig, directory / "grip-score.png")


def rms_examples(directory, e):
    """Close-ups at the same reference age, always marking the supported range."""
    from .records import SEX
    from .rms import curve as score_at

    grip_scores(directory, e)
    markers = [
        (106, "Red cell distribution width", "%", 10.9, 13.4),
        (1125, "C-reactive protein", "mg/L", 0, 5),
        (87, "HbA1c", "%", 3.6, 6.2),
        (109, "Serum creatinine", "mg/dL", 0.3, 1.5),
        (53, "Maximum grip", "kgf", 10, 75),
    ]
    fig, axes = picture(13.6, 5, 2)
    fig.subplots_adjust(left=0.09, right=0.96, top=0.87, bottom=0.058, hspace=0.74, wspace=0.32)
    fig.text(0.043, 0.97, "Loss scores at age 40", fontsize=18, weight="bold", color=INK)
    fig.text(
        0.043,
        0.945,
        "Lower scores indicate less time lost after allowing for uncertainty.",
        fontsize=11,
        color=SLATE,
    )
    for col, (s, sex) in enumerate(SEX.items()):
        color = TEAL if s == 1 else PURPLE
        fig.text([0.09, 0.585][col], 0.906, sex.upper(), color=color, fontsize=11, weight="bold")
        for i, (k, label, unit, lo, hi) in enumerate(markers):
            ax = axes[i, col]
            m = e.rows[k, s]["model"]
            c = score_at(m, age=40)
            a, b = c.minimum()
            left, right = c.x[[0, -1]]
            assert max(lo, left) <= a <= min(hi, right)
            x = np.unique(np.r_[np.linspace(max(lo, left), min(hi, right), 360), a, b])
            z = c.at(x)
            outer = a == left or b == right
            ax.set_xlim(lo, hi)
            ax.margins(y=0.13)
            if np.min(z) < 0.12 * (np.max(z) - np.min(z)):
                ax.set_ylim(bottom=-0.045 * np.max(z), top=1.10 * np.max(z))
            if left > lo:
                ax.axvspan(lo, left, color="#eff2f4", zorder=-1)
            if right < hi:
                ax.axvspan(right, hi, color="#eff2f4", zorder=-1)
            ax.plot(x, z, lw=2.2, color=color)
            val = float(c.at(a))
            ax.scatter(
                [a],
                [val],
                s=48,
                color=color,
                marker="D" if outer else "o",
                zorder=5,
                edgecolors="white",
                linewidths=1,
            )
            ax.tick_params(axis="both", labelsize=9)
            ax.text(
                0,
                1.115,
                label + " (" + unit + ")",
                color=INK,
                fontsize=10.6,
                weight="bold",
                transform=ax.transAxes,
            )
            ax.text(
                0,
                1.012,
                ("Lower edge" if outer else "Minimum")
                + f"  {a:.2f}"
                + ("" if unit == "%" else " ")
                + unit,
                color=color,
                fontsize=9.5,
                transform=ax.transAxes,
            )
            ax.locator_params(axis="y", nbins=4)
            ax.locator_params(axis="x", nbins=5)
            assert ax.get_ylim()[0] <= min(z) and ax.get_ylim()[1] >= max(z)
    fig.text(
        0.045,
        0.013,
        "Vertical axes show scores in months. Gray areas lie outside the fitted or quantified range.",
        fontsize=10,
        color=SLATE,
    )
    save(fig, directory / "rms.png")
