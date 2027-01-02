"""One self-contained, aggregate-only review of every candidate by sex."""

import argparse
from pathlib import Path

import numpy as np

from lwc.display import NAMES
from lwc.inputs import FIELDS, compute
from research.review import compact
from research.rms import curve, domain

from . import guide
from .collect import tests, transform
from .conflicts import decide, review
from .corpus import HERE, rows
from .identities import active
from .input_review import NO_DIRECTION, capacity
from .parts import apply, weight_advice
from .reviewer import intervals, key, read

BASE = HERE.parents[1] / "output" / "selection"
GLUCOSE = {85, 958, 966}
DETAIL = {
    85: [2.2, 10],
    958: [2, 12],
    966: [2, 18],
    1125: [0.001, 8],
    106: [9, 19],
    53: [5, 75],
    7074: [10, 155],
    87: [3, 9],
}
WIDE = {
    85: [0, 45],
    958: [0, 55],
    966: [0, 55],
    1125: [0.001, 600],
    106: [0, 40],
    53: [0, 110],
    7074: [0, 220],
    87: [0, 22],
}
LABELS2 = {
    85: "Fasting glucose",
    958: "Random blood glucose",
    1125: "C-reactive protein (CRP)",
    53: "Maximum handgrip strength",
    106: "Red cell distribution width (RDW-CV)",
    93: "Calculated LDL cholesterol (Friedewald)",
    1226: "Total cholesterol / HDL cholesterol",
}


def curves():
    return {key(r): r for r in active(rows(HERE / "curves.jsonl"))}


def coords(d, t):
    k, s = key(d)
    if "unavailable" in d:
        return {"gap": d["unavailable"]}
    x = np.asarray(d["x"])
    old_model = t["model"]
    a, b = domain(old_model)
    # Sample the released cubic and the new polyline in the same units.
    if k == 6636:
        source = 20 / (64 + 12 * (s - 1) - x)
    else:
        source = x
    np.testing.assert_allclose(
        [a, b], source[np.array(d["measured"]) - [0, 1]], rtol=1e-5, atol=1e-8
    )
    prev = curve(old_model, extend=(min(a, source[0]), max(b, source[-1])))
    z = np.unique(np.r_[source, np.linspace(source[0], source[-1], 241), np.linspace(a, b, 601)])
    axis = transform(z, s) if k == 6636 else z
    if k == 1125:
        axis = z = np.unique(np.r_[z, np.geomspace(0.001, z[-1], 351)])
    old = prev.spline(z)
    best = prev.y[(prev.x >= a) & (prev.x <= b)].min()
    y = np.interp(axis, x, d["score"])
    adj = y - np.min(d["score"][d["measured"][0] : d["measured"][1]])
    baseline = old - best
    scale = 18.01559 if k in GLUCOSE else 1

    def packed(arr):
        return (np.array(arr) / scale).round(8).tolist()

    # Remove collinear vertices for display only. Preserve all original
    # fits in curves.jsonl. Never simplify the Step 13 inputs.
    x = axis / scale
    m = np.log10(np.maximum(0.0001, x)) if k == 1125 else x
    take = reduce(m, baseline) | reduce(m, adj)
    ind = sorted(take)
    limited = d["limits"]
    return dict(
        n=d["n"],
        flagged=d["excluded"],
        month=d["month"],
        capacity=d["capacity"],
        limit=packed(limited),
        best=packed(d["minimum"]),
        x=x[ind].round(9).tolist(),
        before=baseline[ind].round(7).tolist(),
        after=adj[ind].round(7).tolist(),
    )


def reduce(x, y):
    if np.ptp(y) < 1e-10:
        return {0, len(y) - 1}
    # Absolute error budget in months, well below the plot's resolution.
    ix = {0, len(y) - 1}
    todo = [(0, len(y) - 1)]
    while todo:
        i, j = todo.pop()
        if j - i <= 1:
            continue
        d = x[j] - x[i]
        if d == 0:
            continue
        gap = abs(y[i + 1 : j] - y[i] - (y[j] - y[i]) * (x[i + 1 : j] - x[i]) / d)
        n = int(np.argmax(gap))
        if gap[n] > 0.0005:
            v = i + n + 1
            ix.add(v)
            todo.extend(((i, v), (v, j)))
    return ix


def whole_evidence(item, k, s, unit):
    first = item["first"]
    verdict = first["verdict"]
    rules = item["rules"]
    spans = first["spans"]
    explanation = {
        "silent": "We found no applicable recommendation to change this reading.",
        "unconfirmed": "The score goes against a proposed range or preference. No qualifying second finding backs it over the same change.",
        "aligned": "The score agrees with at least one recommendation and we found no qualifying conflict.",
        "unavailable": "The fitted curve was unstable. There is no direction to check.",
    }
    result = None
    if spans:
        a, b = spans[0]["interval"]
        if k in GLUCOSE:
            a /= 18.01559
            b /= 18.01559
        # Show a concrete counterexample within the population addressed by
        # weight-maintenance advice. The whole arm still determines the verdict.
        if k in {19, 20, 27}:
            low, high = {19: (58, 64), 20: (75, 80), 27: (20, 24)}[k]
            if a <= low and high <= b:
                a, b = low, high
        suffix = {
            "ratio": "",
            "%": "%",
            "1000 cells/µl": " thousand cells/µL",
            "10³/µl": " × 10³/µL",
        }.get(unit.lower(), " " + unit)
        result = f"The score improves from {a:.4g} to {b:.4g}{suffix}."
        if k == 19:
            result += " At 1.70 m, both weights are in the healthy BMI range."

        if len(spans[0]["uses"]) == 1:
            reason = result + " The recommendation points the other way."
        else:
            reason = result + " A preference and a second finding both oppose that change."
    else:
        reason = explanation[verdict]
    cited = list(dict.fromkeys(rules[i]["source"] for i in first["used"]))
    if (k, s) == (447, 1) and verdict == "opposite":
        result = "The score improves from 18–19 to 30–31 mm. Beachbody puts the higher reading in its “overfat” band for every male age group. Siim Land prefers less subcutaneous fat in men. The measurement sites are similar but may differ slightly."
        reason = result
    if (k, s) == (9, 2) and verdict == "opposite":
        reason += " The first reading accepted Land’s example of a low resting pulse with high heart rate variability. The repeat required evidence of high variability before applying that example."
    if (k, s) == (108, 1) and verdict == "opposite":
        reason += " Two proposed ranges on the page end at 6. It also reports higher mortality in the band starting at 6. This small overlap was enough under the rule."
    focus = spans[0]["uses"] if spans else first["used"][:1]
    links = []
    for i in dict.fromkeys([*focus, *first["used"], *range(len(rules))]):
        r = rules[i]
        links.append(
            {
                field: r[field]
                for field in ("kind", "source", "url", "locator", "fact", "scope", "accepted")
            }
            | dict(used=i in first["used"], focus=i in focus)
        )
    return dict(
        reason=reason,
        example=result,
        review=verdict,
        docs=cited,
        evidence=links,
        repeat=item["repeat"]["verdict"] if item["repeat"]["verdict"] != verdict else None,
    )


def labels(v):
    return {
        "fvc": "FVC",
        "fev1": "FEV₁",
        "ast": "AST",
        "alt": "ALT",
        "ggt": "GGT",
        "sbp": "systolic pressure",
        "dbp": "diastolic pressure",
    }.get(v, FIELDS[v][0])


def input_checks(item):
    checks = []
    for p in item["first"].get("parts", []):
        v = p["input"]
        proposals = item["part_rules"][v]
        phrases = []
        for r in p["reasons"]:
            reason = "Higher" if r["sign"] == 1 else "Lower"
            why = " + ".join(dict.fromkeys("#" + str(proposals[i]["source"]) for i in r["uses"]))
            phrases.append(f"{reason} · {why or 'loss of capacity'}")
        used = {i for r in p["reasons"] for i in r["uses"]}
        evidence = [
            {
                name: r[name]
                for name in ("kind", "source", "url", "locator", "fact", "scope", "accepted")
            }
            | dict(used=i in used, focus=False)
            for i, r in enumerate(proposals)
        ]
        checks.append(
            dict(
                field=v,
                name=labels(v),
                n=p["n"],
                conflicts=p["conflicts"],
                summary=" / ".join(dict.fromkeys(phrases))
                or NO_DIRECTION.get(v, "No conflict found"),
                evidence=evidence,
            )
        )
    return checks


def illustration(k, s, c, changes, item, unit):
    """Synthetic examples only. Never supply them to the selection process."""
    v = changes["v"]
    a, b = changes["a"], changes["b"]
    fixed = changes["st"]
    start, end = [compute(k, {**fixed, v: t}, s) for t in (a, b)]
    assert any(i <= start < end <= j or i >= start > end >= j for i, j in intervals(c))
    rules = item["part_rules"][v]
    hits = decide([[a, b]], rules, 0)["spans"]
    sources = [r["uses"] for r in hits]
    if capacity(v) * (b - a) < 0:
        sources.insert(0, [])
    actual = next(p for p in item["first"]["parts"] if p["input"] == v)
    uses = next(
        u
        for u in sources
        if any((b - a) * r["sign"] > 0 and u == r["uses"] for r in actual["reasons"])
    )
    cited = [rules[i] for i in uses]
    context = ", ".join(f"{labels(name)} {t:g} {FIELDS[name][1]}" for name, t in fixed.items())
    if any(weight_advice(r) for r in cited):
        if v == "mass":
            assert all(18.5 <= t / (fixed["height"] / 100) ** 2 <= 24.9 for t in (a, b))
        elif v == "waist" and "mass" not in fixed:
            context += ", BMI 22"
    movement = "falls" if a > b else "rises"
    label = labels(v)
    label = label[0].upper() + label[1:]
    suffix = "" if unit in ("ratio", "index") else f" {unit}"
    text = f"{label} {movement} from {a:g} to {b:g} {FIELDS[v][1]}. The calculated value goes from {start:.4g} to {end:.4g}{suffix} and the score improves."
    if not uses:
        text = f"At a fixed FEV₁ of {fixed['fev1']:g} L, lowering FVC from {a:g} to {b:g} L raises the ratio from {start:.1%} to {end:.1%}. The score improves despite the loss of lung capacity."
        return text, cited
    return f"{text} Held fixed · {context}.", cited


def evidence(item, k, s, unit, c, example):
    first = item["first"]
    direct = first.get("whole", first)
    out = whole_evidence({**item, "first": direct}, k, s, unit)
    if "whole" not in first:
        return out
    out["checks"] = input_checks(item)
    out["whole"] = direct["verdict"]
    if first["verdict"] != direct["verdict"]:
        assert direct["verdict"] != "opposite" and first["verdict"] == "opposite"
        msg, cited = illustration(k, s, c, example, item, unit)
        for e in out["evidence"]:
            e["focus"] = False
        out["evidence"] = [
            {
                name: r[name]
                for name in ("kind", "source", "url", "locator", "fact", "scope", "accepted")
            }
            | dict(used=True, focus=True, ingredient=True)
            for r in cited
        ] + out["evidence"]
        out.update(
            reason=msg,
            example=msg,
            docs=list(dict.fromkeys(r["source"] for r in cited)),
            review=first["verdict"],
        )
    else:
        assert example is None
    out["repeat"] = (
        item["repeat"]["verdict"] if item["repeat"]["verdict"] != first["verdict"] else None
    )
    return out


def dataset():
    from .hazards import stored

    ts = tests()
    hr = stored()
    assert hr.keys() == {pair for pair, t in ts.items() if t["retested"]}
    cc = curves()
    result = read("results.json")
    info = {r["metric"]: r for r in rows(HERE.parent / "decisions-9-11.jsonl")}
    facts = {f["metric"]: f for f in read("cases.json")}
    audit = apply(review(list(facts.values())))
    idx = {r["metric"]: r for r in result["tests"]["rows"] + result["tests"]["auxiliary"]}
    old = set(map(tuple, result["changes"]["finalists"]["lost"]))
    examples = read("illustrations.json")
    examples["7080-2"] = dict(v="hdl", a=90, b=110, st=dict(tg=100))
    allrows = []
    for k in sorted({k for k, s in ts}):
        unit = info[k]["unit"]
        name = LABELS2.get(k, NAMES.get(k, idx[k]["name"] if k in idx else info[k]["name"]))
        if k in facts:
            unit = facts[k]["cases"][0]["unit"]
        if k in GLUCOSE:
            unit = "mmol/L"
        unit = unit.replace("uL", "µL").replace("beats/min", "bpm")
        row = dict(k=k, name=name, unit=unit, sexes=[], detail=DETAIL.get(k), wide=WIDE.get(k))
        for s in (1, 2):
            pair = k, s
            if pair not in ts:
                row["sexes"].append(dict(stage=11, gap="No linked data in this group."))
                continue
            t = ts[pair]
            item = idx[k]
            if not t["retested"]:
                row["sexes"].append(
                    dict(
                        stage=12,
                        gap=item["gap"],
                        reason=item["gap"],
                        blocked=[idx[u]["name"] for u in item["blocked_by"]],
                    )
                )
                continue
            a = coords(cc[pair], t) if pair in cc else dict(gap="No estimable follow-up window.")
            a.update(
                hr=hr[t.get("shared", k), s],
                stage=13,
                pairs=item["n"],
                parts=[idx[u]["name"] for u in item["inputs"]],
                prior=pair in old,
                q=t["q"] if t.get("p") is not None else None,
                reason="Insufficient evidence to test."
                if t.get("p") is None
                else "The association did not pass the multiple-testing correction.",
            )
            if t["predicts"]:
                a.update(
                    stage=14,
                    **evidence(audit[pair], k, s, unit, cc[pair], examples.pop(f"{k}-{s}", None)),
                )
                if [k, s] in result["steps"]["14"]["pairs"]:
                    a["stage"] = 15
            row["sexes"].append(a)
        if any("x" in a for a in row["sexes"]):
            blocks = [a for a in row["sexes"] if "x" in a]
            low = min(a["limit"][0] for a in blocks)
            h = max(a["limit"][1] for a in blocks)
            row["measured"] = [low, h]
            if row["wide"] is None:
                row["wide"] = [
                    min(a["x"][0] for a in blocks),
                    min(max(a["x"][-1] for a in blocks), max(h * 1.4, h)),
                ]
            if k == 1125:
                row["wide"][1] = max(row["wide"][1], h * 1.25)
        allrows.append(row)
    assert all(
        list(map(int, key.split("-"))) not in result["steps"]["13"]["pairs"] for key in examples
    )
    return dict(
        items=allrows,
        guide=guide.dataset(),
        kinds=read("kinds.json"),
        newly=result["changes"]["finalists"]["added"],
        counts=[v["count"] for v in result["steps"].values()],
        base=result["edition"],
    )


def render(folder=BASE, data=None):
    folder.mkdir(parents=True, exist_ok=True)
    template = (HERE / "atlas.html").read_text("utf8")
    js = '"use strict";\n' + "\n".join(
        (HERE / file).read_text("utf8") for file in ("hazard.js", "lookup.js", "atlas.js")
    )
    if data and len(data["guide"]["steps"]) == 15:
        template = (
            template.replace('#step-14/kept">Finalists', '#step-21/kept">Finalists')
            .replace("repeat(14,minmax", "repeat(16,minmax")
            .replace(
                "Step 14 · Finalists</option>",
                'Step 21 · Finalists</option><option value="spreadZero">Step 21 · Zero weight</option><option value="stable">Step 15 · Passed repeatability</option><option value="zero">Step 15 · Zero weight</option><option value="eligible">Step 14 · Eligible for fitting</option>',
            )
            .replace("Excluded by Step 14", "Excluded by Step 21")
        )
    data = compact(data if data is not None else dataset()).replace("<", r"\u003c")
    (folder / "index.html").write_text(
        template.replace("/* PLOTS */", js).replace("/* PAYLOAD */", data), "utf8", newline="\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--folder", type=Path, default=BASE)
    render(parser.parse_args().folder)
