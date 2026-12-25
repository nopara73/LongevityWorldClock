"""Build an offline, aggregate-only reader for this screening study."""

import json

import numpy as np

from .figures import fitted
from .implications import implications
from .medical import ICON, VERDICTS
from .records import FLAGS, SEX, verdict, why_no_estimate
from .results import HERE
from .review import DISPLAY_MODEL, EFFORT, QUESTION


def profile(e, k, s):
    r = e.rows.get((k, s))
    if not r:
        return None
    w = r["winning"]
    z = dict(
        n=r["n"],
        deaths=r["deaths"],
        delayed=r["delayed"],
        ok=r["predicts"],
        passed=r["pass13"],
        borderline=r.get("borderline", False),
        states=[verdict(r, step) for step in FLAGS],
        reason=r["decision"],
        tested=r["tested"],
        unavailable=r["unavailable"],
    )
    if r["p"] is None:
        z["descriptive"] = w
        z["missing"] = why_no_estimate(r)
        return z
    m = r["model"]
    # All released values are aggregate statistics. The curve is centered
    # at the expected reading for age and spans the two outer knots.
    points = np.unique(np.r_[np.linspace(*m["knots"][::2], 129), 0.0, m["knots"]])
    curve = np.column_stack((points, *fitted(r, points)))
    z.update(
        w=w,
        q=r["q"],
        p=r["p"],
        mc=r["mc"],
        exchange=r["exchange"],
        critical_mc=r["critical_mc"],
        draws=r["draws"],
        exceed=r["exceed"],
        short=r["insufficient"],
        lost=r["lost"],
        critical=r["critical"],
        judgment=r.get("judgment"),
        assessment=VERDICTS.get(r.get("judgment")),
        case=e.reviews[k, s]["description"] if r["predicts"] else None,
        repeat=VERDICTS[e.repeat[k, s]["judgment"]] if r["predicts"] else None,
        again=e.repeat[k, s]["reason"] if r["predicts"] else None,
        heading=e.reviews[k, s]["heading"] if r["predicts"] else None,
        icon=ICON.get(r.get("judgment")),
        basis=implications(r, e.reviews[k, s]["context"]) if r["predicts"] else None,
        message=e.reviews[k, s]["input"] if r["predicts"] else None,
        curve=np.round(curve, 8).tolist(),
        months=[
            [
                x["month"],
                x["n"],
                x["deaths"],
                x["lost"],
                round(x["partial"] * 100, 5),
                round(x["stat"], 4),
                x["earlier"],
                round(x["line"] * 100, 5),
            ]
            for x in e.series(k, s)
        ],
    )
    return z


def build(e):
    entries = []
    for k in e.order:
        entries.append(
            dict(
                k=k,
                name=e.name(k).replace("&#124;", "|"),
                unit=e.unit(k),
                sides=[profile(e, k, s) for s in SEX],
            )
        )
    data = dict(
        markers=entries,
        question=QUESTION.splitlines()[0],
        agreement=e.agreement,
        counts={i: e.count(i) for i in (11, 12, 13)},
        clock=e.clock,
        version=e.tag,
        model=DISPLAY_MODEL,
        effort=EFFORT,
        source=e.browse,
        url=e.url,
    )
    text = json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":")).replace(
        "<", r"\u003c"
    )
    template = (HERE / "browser.html").read_text("utf8")
    if template.count("/*STUDY*/") != 1:
        raise ValueError("Invalid study template")
    return template.replace("/*STUDY*/", text)
