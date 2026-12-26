"""Freeze the pooled working proposal and publish aggregate-only local tables."""

import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np
from scipy.stats import t

from . import grip, pooled
from .curves import HERE, SCREEN
from .decisions import repeat_gap
from .report import write_csv

SNAPSHOT = HERE / "pooled.jsonl"
TITLE = "Keep measurements with short-term repeatability above 50%"
LABELS = {
    "keep": "Keep",
    "inconclusive": "Insufficient evidence",
    "missing": "No matched data",
    "open": "Grip open",
}
SOURCES = {
    "survivors": "Santos et al. · 3–7 days",
    "young": "Kozinc · 10–14 days",
    "judo": "Judo athletes · 7 days",
    "exercise": "Exercise controls · 4 weeks",
    "controls": "Usual activity controls · 12 weeks",
    "dominant": "Kosovo · exact days",
}


def load(path=SNAPSHOT):
    meta, *entries = map(json.loads, path.read_text(encoding="utf8").splitlines())
    evidence = {row["key"]: row["data"] for row in entries}
    if len(evidence) != len(entries):
        raise ValueError("Duplicate evidence")
    return dict(**meta, evidence=evidence)


def validate(data):
    if (
        data["screen_sha256"]
        != hashlib.sha256(SCREEN.read_text(encoding="utf8").encode()).hexdigest()
    ):
        raise ValueError("The Step 13 input changed")
    design = data["reference"]
    dates = np.repeat(np.arange(len(design["counts"])), design["counts"])
    if design != pooled.reference(dates):
        raise ValueError("Check the reference intervals")
    for k, row in data["evidence"].items():
        if not row:
            continue
        if k in pooled.GRIP:
            if set(row["studies"]) != set(grip.FILES) - {"dominant", "leg"}:
                raise ValueError("Incomplete grip checks")
            if row["late"] or row["all"] != row["early"]:
                raise ValueError("Check grip timing")
        else:
            early, late = (row[w] for w in pooled.BOTH)
            if (
                early["n"] + late["n"] != row["all"]["n"]
                or early["last_day"] > design["split"]
                or late["first_day"] <= design["split"]
                or late["last_day"] > design["last"]
            ):
                raise ValueError("Check time windows")
            if row["cuts"][str(design["split"])] != pooled.test(row):
                raise ValueError("Check split sensitivity")
        for w in ("all", "early", "late", "first14", "after14", "next14"):
            item = row.get(w, {})
            for scale in ("rank", "raw", "age_only", "age_sex", "sex_only"):
                fit = item.get(scale, {})
                if "p" not in fit:
                    continue
                c = fit["agreement"]
                if "stable" in fit:
                    np.testing.assert_allclose(c, fit["stable"] / (fit["stable"] + fit["within"]))
                df = fit.get("df", item["n"] - 1)
                z = (np.arctanh(c) - np.arctanh(0.5)) / fit["se_z"]
                np.testing.assert_allclose(fit["p"], t.sf(z, df), rtol=1e-9, atol=1e-15)
    return list(pooled.decisions(data))


def freeze(data, dest=SNAPSHOT):
    validate(data)
    meta = {k: v for k, v in data.items() if k != "evidence"}
    entries = [meta, *(dict(key=k, data=v) for k, v in sorted(data["evidence"].items()))]
    dest.write_text(
        "".join(json.dumps(row, allow_nan=False, separators=(",", ":")) + "\n" for row in entries),
        encoding="utf8",
    )


def reason(r):
    if r["decision"] == "open":
        return "Both hands were measured again within 14 days. No matching later retest."
    if r["decision"] == "missing":
        if r["key"] == 30:
            return "Published calf studies report ICCs. Neither supplies timed pairs for this rank test."
        return repeat_gap(r["metric"])
    if r["decision"] == "keep":
        return "Repeatability exceeded 50% in both periods after correction."
    below = [
        period for period in pooled.BOTH if r[period].get("rank", {}).get("agreement", 1) <= 0.5
    ]
    if len(below) == 2:
        return "Both estimates were at or below 50%."
    if below:
        return f"The {below[0]} estimate was at or below 50%."
    return "Evidence above 50% was insufficient after allowing for uncertainty and multiple tests."


def pct(c):
    return "—" if c is None else f"{100 * c:.1f}%"


def prob(q):
    return "—" if q is None else "<0.0001" if q < 0.0001 else f"{q:.4g}"


def num(r, w, scale="rank", key="agreement"):
    return r.get(w, {}).get(scale, {}).get(key)


def record(r):
    out = dict(
        metric=r["metric"],
        quantity=r["key"],
        name=r["name"],
        decision=r["decision"],
        evidence=reason(r),
        p=r["p"],
        q=r["q"]["primary"],
        study_minimum_days=r.get("early", {}).get("minimum_days"),
        study_maximum_days=r.get("early", {}).get("maximum_days"),
    )
    for w in ("all", *pooled.BOTH, "first14", "after14", "next14"):
        for k in ("n", "first_day", "median_days", "last_day"):
            out[w + "_" + k] = r.get(w, {}).get(k)
        for k in ("agreement", "lo", "hi", "p", "se_z", "stable", "within"):
            out[w + "_" + k] = num(r, w, key=k)
        if w in ("all", *pooled.BOTH):
            for scale in ("raw", "age_only", "age_sex", "sex_only"):
                for k in ("agreement", "p"):
                    out[f"{w}_{scale}_{k}"] = num(r, w, scale, k)
    for name, value in r["q"].items():
        if name != "primary":
            out["q_" + name] = value
    for period in pooled.BOTH:
        for name in ("agreement", "p"):
            out[f"{period}_native_rfm_{name}"] = (
                r.get("native_rfm", {}).get(period, {}).get(name) if r["metric"] == 6636 else None
            )
    weekly = (r.get("all", {}).get("trend") or {}).get("week", {})
    for k in ("estimate", "lo", "hi", "p"):
        out["weekly_" + k] = weekly.get(k)
    out["p_difference"] = pooled.change(r)
    for day in ("7", "14", "21", "28"):
        out[f"trend_estimate_day_{day}"] = (
            (r.get("all", {}).get("trend") or {}).get("days", {}).get(day, {}).get("estimate")
        )
    return out


def studies(data):
    def row(label, marker, source, block):
        result = block.get("rank", {})
        return dict(
            source=label,
            measure=marker,
            url=grip.FILES[source][1],
            n=block.get("n"),
            **{k: result.get(k) for k in ("agreement", "lo", "hi", "p")},
        )

    for k, name in ((grip.BEST, "Best"), (grip.SUM, "Combined")):
        record = data["evidence"][k]
        for key in ("survivors", "young", "judo", "exercise", "controls"):
            yield row(SOURCES[key], name, key, record["studies"][key])
    for key, item in data["dominant"].items():
        days = f"{item['first_day']}–{item['last_day']} days"
        yield row(f"Kosovo · {key} · {days}", "Dominant", "dominant", item)
    for side, item in data["leg"].items():
        yield row("Fixed point during treatment · 6 weeks", f"{side.title()} leg", "leg", item)


def markdown(data, rows):
    lines = [
        f"# {TITLE}\n",
        "**Earlier Step 14 · Pooled rank agreement**\n",
        "[Findings and method](keep.md) · [Step 13](../../research/retained-13.md)\n",
        f"One decision per measurement. {len(data['evidence'])} quantities underlie {len(rows)} names. Waist-to-height ratio and relative fat mass share a test. The two columns give the estimated repeatability and number of people in each period. The larger one-sided p-value enters the correction across quantities. A blank test cannot qualify.\n",
    ]
    split, last = (data["reference"][x] for x in ("split", "last"))
    for key in ("keep", "inconclusive", "open", "missing"):
        group = [r for r in rows if r["decision"] == key]
        lines += [f"## {LABELS[key]} ({len(group)})\n"]
        if key == "missing":
            lines += ["| Measurement | Gap |", "|---|---|"]
            lines.extend(f"| {r['name']} | {reason(r)} |" for r in group)
        else:
            lines += [
                f"| Measurement | Days 1–{split} | n | Days {split + 1}–{last} | n | p | q |",
                "|---|---:|---:|---:|---:|---:|---:|",
            ]
            for r in group:
                cells = [r["name"]]
                for w in pooled.BOTH:
                    cells += [pct(num(r, w)), str(r.get(w, {}).get("n", "—"))]
                cells += [prob(r["p"]), prob(r["q"]["primary"])]
                lines.append("| " + " | ".join(cells) + " |")
        lines.append("")
    return "\n".join(lines)


def portable_links(markdown):
    """Make repository references work when the local report is unpacked."""
    repo = "https://github.com/nopara73/LongevityWorldClock/blob/master/"
    text = markdown.replace("](../../", "](" + repo)
    for page in (
        "README.md",
        "pairs.py",
        "first-pass.md",
        "step-14.md",
        "first_pass.py",
        "files.py",
        "grip.py",
        "pooled.jsonl",
    ):
        text = text.replace("](" + page, "](" + repo + "studies/variation/" + page)
    return text


def render(data, folder):
    rows = validate(data)
    folder.mkdir(parents=True, exist_ok=True)
    write_csv(folder / "pooled.csv", (record(r) for r in rows))
    write_csv(folder / "grip-studies.csv", studies(data))
    pack = dict(
        reference=data["reference"],
        rows=[dict(**r, why=reason(r)) for r in rows],
        sources=list(studies(data)),
    )
    template = (HERE / "pooled.html").read_text(encoding="utf8")
    template = template.replace("__HEADLINE__", TITLE.replace("short-term", "short‑term"))
    html = template.replace("__TITLE__", TITLE).replace(
        "__DATA__",
        json.dumps(pack, allow_nan=False, ensure_ascii=False, separators=(",", ":")).replace(
            "<", "\\u003c"
        ),
    )
    (folder / "keep.html").write_text(html, encoding="utf8")
    with ZipFile(folder / "proposed-14.zip", "w", ZIP_DEFLATED) as z:
        for f in ("pooled.csv", "grip-studies.csv", "keep.html"):
            z.write(folder / f, f)
        z.writestr("keep.md", portable_links((HERE / "keep.md").read_text(encoding="utf8")))
        z.writestr("pooled-decisions.md", portable_links(markdown(data, rows)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", nargs=2, type=Path, metavar=("NHANES", "GRIP"))
    parser.add_argument("--out", type=Path, default=Path("output/variation"))
    args = parser.parse_args()
    if args.rebuild:
        data = pooled.build(*args.rebuild)
        freeze(data)
        (HERE / "pooled-decisions.md").write_text(markdown(data, validate(data)), encoding="utf8")
    render(load(), args.out)


if __name__ == "__main__":
    main()
