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
    points = np.unique(np.r_[np.linspace(*m["knots"][::2], 129), 0.0, m["smooth"]["x"]])
    curve = np.column_stack((points, *fitted(r, points)))
    z.update(
        w=w,
        knots=m["smooth"]["knots"],
        penalty=m["smooth"]["penalty"],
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
        supporting=e.reviews[k, s]["source"] if r["predicts"] else None,
        sources=e.reviews[k, s]["batch"]["sources"] if r["predicts"] else None,
        repeat_pass=e.repeat[k, s]["judgment"] != "opposite" if r["predicts"] else None,
        assessment=VERDICTS.get(r.get("judgment")),
        case=e.reviews[k, s]["description"] if r["predicts"] else None,
        repeat=VERDICTS[e.repeat[k, s]["judgment"]] if r["predicts"] else None,
        again=e.repeat[k, s]["reason"] if r["predicts"] else None,
        heading=e.name(k).replace("&#124;", "|") if r["predicts"] else None,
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


def directory(e):
    """Publish the decision at each gate without including any participant records."""
    from paper.metadata import reader
    from paper.steps import CHAPTERS

    c = e.early.catalogue
    rows = []
    raw = []
    for k, record in c["raw"].items():
        if "family" in record:
            continue
        choices = record["choices"]
        raw.append(
            dict(
                k=k,
                name=record["name"],
                original=record.get("sourceName"),
                category=record["domain"],
                later=record.get("origin") in ("Backfill", "Later candidate"),
                ids=sorted({r["metric"] for r in choices if "metric" in r}),
                sources=record["urls"],
                unmapped=not choices and "backfill" not in record,
                reason=record.get("resolution", {}).get("note", ""),
                discovery=record.get("discovery", ""),
                rating=any(r["decision"] == "rating" for r in choices),
                readings=[r["name"] for r in choices if r["decision"] == "rating"],
            )
        )
    for k, m in c["metrics"].items():
        steps = []
        for j, r in sorted(m["decisions"].items()):
            ok = r.get("allow", False)
            note = r.get("reason") or r.get("note") or ""
            url = r.get("reference") or r.get("source")
            label = ""
            uncertain = r.get("uncertain", False)
            if j == 7:
                rule = c["routes"][r["route"]]
                note = rule.get("definition", "")
                url = rule.get("reference")
                label = r["route"]
                uncertain = bool(rule.get("uncertain") or rule.get("borderline"))
                if rule.get("borderline"):
                    note += " " + rule["borderline"]
            if j == 8:
                doc = c["docs"].get(r["doc"])
                url = r.get("ref") or (doc and doc["url"])
                label = f"{r['match']} · {r['doc']} · {r['locator']}"
                note += " " + r.get("access", "")
                extra = r.get("basis")
                if isinstance(extra, str) and not extra.startswith("http"):
                    note += " " + extra
            if not isinstance(url, str) or not url.startswith("http"):
                url = None
            steps.append(
                dict(
                    i=j + 1,
                    basis=r.get("basis") if j == 8 else None,
                    ok=ok,
                    note=note.strip(),
                    url=url,
                    label=label,
                    uncertain=uncertain,
                )
            )
        rec = m["decisions"].get(8, {})
        if a := m.get("availability"):
            ok = any(s["available"] for s in a["by_sex"])
            label = " · ".join(
                f"{name} {s['total']:,}"
                for name, s in zip(("Men", "Women"), a["by_sex"], strict=True)
            )
            steps.append(
                dict(
                    i=11,
                    ok=ok,
                    note=a.get("note", ""),
                    label=label,
                    url=a.get("source"),
                    sex=[s["available"] for s in a["by_sex"]],
                )
            )
        rows.append(
            dict(
                k=k,
                name=m["name"],
                original=m.get("sourceName"),
                raw=m["raw"],
                unit=m.get("unit"),
                definition=m.get("definition"),
                doc=rec.get("doc"),
                proxy=rec.get("match") == "Established proxy",
                steps=steps,
            )
        )
    return dict(
        titles=CHAPTERS[:11],
        raw=raw,
        rows=rows,
        original=reader({"version": e.clock}, ""),
        totals=e.early.screen["rounds"],
    )


def build(e):
    entries = []
    for k in e.order:
        entries.append(
            dict(
                k=k,
                name=e.name(k).replace("&#124;", "|"),
                original=e.early.catalogue["metrics"][k].get("sourceName"),
                unit=e.unit(k),
                sides=[profile(e, k, s) for s in SEX],
            )
        )
    data = dict(
        markers=entries,
        directory=directory(e),
        question=QUESTION.splitlines()[0],
        agreement=e.agreement,
        counts={i: e.count(i) for i in (11, 12, 13)},
        clock=e.clock,
        version=e.tag,
        model=DISPLAY_MODEL,
        effort=EFFORT,
        source=e.browse,
        paper=e.paper,
    )
    text = json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":")).replace(
        "<", r"\u003c"
    )
    template = (HERE / "browser.html").read_text("utf8")
    if template.count("/*STUDY*/") != 1:
        raise ValueError("Invalid study template")
    return template.replace("/*DIRECTORY*/", (HERE / "directory.js").read_text("utf8")).replace(
        "/*STUDY*/", text
    )
