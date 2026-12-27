"""Freeze the aggregate output, verify the selection and render an offline reader."""

import argparse
import csv
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lwc.display import named_rows

from . import challenges, decisions, evidence
from .curves import HERE, SCREEN, survivors
from .decisions import SEX, repeat_gap

RESULTS = HERE / "results.jsonl"
SOURCES = evidence.SOURCES | challenges.SOURCES
FIELDS = ("game", "biological", "analytical")
NAMES = ("Short-term challenge", "Biological variation", "Technical error")


def refs(r, field):
    item = r[field]
    if not item:
        return []
    if field == "game":
        return sorted({a["source"] for a in item["scenarios"]})
    if item["source"] == "propagated":
        return sorted({a["source"] for a in item["inputs"].values()})
    return [item["source"]]


def gap(k, field):
    if field == "game":
        if k in (85, 847, 951, 6603, 6626, 7082, 7083, 966):
            return "No usable acute contrast under this fasting or glucose-challenge protocol."
        if k in (103, 104, 106, 973):
            return "The posture study did not establish a shift in this measure."
        if k in (118, 1239, 1275):
            return "The home and exam specimens differ in timing and collection protocol."
        if k in (7074, 6628, 6629, 7075, 7088, 7152, 7482, 7483, 6610, 129, 1226):
            return "No matched short-term contrast for the composite or all its inputs."
        return "No suitable short-term shift in the reviewed evidence."
    if k == 7483:
        return "CONUT is discrete. Threshold crossings require joint errors and rounding rules."
    if field == "biological":
        if k in (118, 1239):
            return "No matched biological component for spot specimens. First-morning estimates do not transfer."
        if k in (7, 8, 9, 7414):
            return "Repeat visits mix physiology with equipment, operator and visit conditions."
        if k in (53, 7074):
            return "Repeated efforts also include effort, learning and fatigue."
        if k in (545, 682, 690, 691, 692):
            return "No matching separation of physiology from lead placement and reading error."
        return "No separate biological estimate for this protocol or for every component."
    if k in (7, 8, 9, 7414):
        return "No isolated technical error for the survey's resting readings and averaging rule."
    if k in (81, 82, 83, 84, 1594, 6629):
        return "Effort and device effects are mixed. A repeatability limit is not an error SD."
    if k in (545, 692):
        return "No matched reading error for the corrected interval or circular axis."
    return "No usable technical estimate for this measurement."


def grade(r, field):
    if not r[field]:
        return "missing"
    if field == "game":
        return "scenario"
    if r[field]["source"] == "propagated":
        return "propagated"
    return "literature"


def read(path=RESULTS):
    meta, *rows = map(json.loads, path.read_text(encoding="utf8").splitlines())
    return {**meta, "rows": rows}


def check(report, live=False):
    rows = report["rows"]
    keys = {(r["metric"], r["sex"]) for r in rows}
    if len(keys) != len(rows) or {k[1] for k in keys} != {1, 2}:
        raise ValueError("Check sex-specific survivor IDs")
    if live:
        expected = {(r["metric"], r["sex"]): r["winning"] for r in survivors()}
        if set(expected) != keys:
            raise ValueError("Reconcile every retained measurement and sex")
        for r in rows:
            w = expected[r["metric"], r["sex"]]
            if any(r[f] != w[f] for f in ("n", "deaths", "month")):
                raise ValueError("Fit population changed")
    for r in rows:
        for f in FIELDS:
            if not r[f]:
                continue
            for key in refs(r, f):
                if key not in SOURCES:
                    raise ValueError(f"Missing reference {key}")
            if (r[f]["hazard"] is None) != (r["coefficients"] is None):
                raise ValueError("Mismatched hazard coverage")
            if not (0 <= r[f]["points"] <= 100):
                raise ValueError("Invalid percentile displacement")
        if r["paired"] and r["paired"]["choice"]["points"] > r["paired"]["repeat"]["points"] + 1e-7:
            raise ValueError("Invalid selection gain")
    json.dumps(report, allow_nan=False)


def precision(x):
    if isinstance(x, dict):
        return {k: precision(v) for k, v in x.items()}
    if isinstance(x, list):
        return [precision(i) for i in x]
    if isinstance(x, float):
        return round(x, 8) or 0.0
    return x


def compare(fine, coarse):
    """Maximum absolute differences in the primary and alternate numerical columns."""
    if fine["screening"] != coarse["screening"] or fine["nodes"] <= coarse["nodes"]:
        raise ValueError("Check comparison inputs")
    errors = {}
    for a, b in zip(fine["rows"], coarse["rows"], strict=True):
        if any(
            a[k] != b[k]
            for k in (
                "metric",
                "sex",
                "n",
                "deaths",
                "month",
                "coefficients",
                "paired",
                "game",
                "attempts",
                "collection",
            )
        ):
            raise ValueError("Only numerical integration can change")
        for field in ("biological", "analytical", "waist_only"):
            u, v = a[field], b[field]
            if not u and not v:
                continue
            for outcome in ("points", "hazard", "by_year"):
                if u[outcome] is None and v[outcome] is None:
                    continue
                d = abs(u[outcome] - v[outcome])
                key = f"{field}_{outcome}"
                if key not in errors or d > errors[key]["delta"]:
                    errors[key] = dict(delta=d, metric=a["metric"], sex=a["sex"])
    return dict(nodes=coarse["nodes"], largest=errors)


def freeze(report, coarse, path=RESULTS):
    check(report, live=True)
    table = precision(report["rows"])
    meta = dict(
        screening=report["screening"],
        nodes=report["nodes"],
        screen_sha256=hashlib.sha256(SCREEN.read_text(encoding="utf8").encode()).hexdigest(),
        convergence=precision(compare(report, coarse)),
    )
    path.write_text(
        "".join(
            json.dumps(line, ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n"
            for line in [meta, *table]
        ),
        encoding="utf8",
        newline="\n",
    )


def counts(rows):
    def count(f):
        n = sum(bool(r[f]) for r in rows)
        hr = sum(bool(r[f]) and r[f]["hazard"] is not None for r in rows)
        derived = sum(grade(r, f) == "propagated" for r in rows)
        return dict(points=n, hazard=hr, derived=derived)

    result = {f: count(f) for f in FIELDS}
    return dict(
        **result,
        total=len(rows),
        metrics=len({r["metric"] for r in rows}),
        cells=sum(v["points"] + v["hazard"] for v in result.values()),
        full=sum(all(r[f] and r[f]["hazard"] is not None for f in FIELDS) for r in rows),
        paired=sum(bool(r["paired"]) for r in rows),
    )


def values(r):
    rec = dict(id=r["metric"], sex=SEX[r["sex"]], measurement=r["name"], unit=r["unit"])
    rec["comparison_unit"] = "ratio" if r["metric"] == 6636 else r["unit"]
    for f in FIELDS:
        data = r[f] or {}
        rec[f + "_pp"] = data.get("points")
        rec[f + "_hazard_pct"] = data.get("hazard")
    p = r["paired"] or {}
    for f in ("repeat", "choice"):
        item = p.get(f, {})
        rec[f + "_pp"] = item.get("points")
        rec[f + "_hazard_pct"] = item.get("hazard")
    rec.update(
        fit_n=r["n"],
        deaths=r["deaths"],
        months=r["month"],
        cox=r["cox"],
        same_year_n=r["by_year_n"],
    )
    for f in FIELDS:
        data = r[f] or {}
        rec[f + "_grade"] = grade(r, f)
        rec[f + "_inputs"] = " | ".join(refs(r, f))
        rec[f + "_gap"] = gap(r["metric"], f) if not data else ""
        for field in ("by_year", "opposite", "clipped"):
            rec[f + "_" + field] = data.get(field)
        if f == "game":
            rec["game_selected_pct"] = data.get("improves")
            rec["game_scenarios"] = len(data.get("scenarios", []))
        else:
            rec[f + "_scale"] = data.get("unit")
            rec[f + "_size"] = data.get("magnitude", data.get("median_sd"))
            for case in ("min_sd", "max_sd"):
                for value in ("points", "hazard"):
                    rec[f + "_" + case + "_" + value] = data.get(case, {}).get(value)
    for key in (
        "n",
        "all_pairs",
        "days",
        "age",
        "population",
        "reference_age",
        "same",
        "median_raw",
        "median_points",
        "p90_points",
        "by_year",
        "by_year_choice",
        "by_year_n",
    ):
        rec["repeat_" + key] = p.get(key)
    rec["repeat_opposite_pct"] = p.get("repeat", {}).get("opposite")
    rec["choice_selected_pct"] = p.get("choice", {}).get("improves")
    rec["choice_opposite_pct"] = p.get("choice", {}).get("opposite")
    rec["repeat_gap"] = repeat_gap(r["metric"]) if not p else ""
    for f in ("attempts", "collection", "waist_only"):
        for item in ("points", "hazard", "n", "kg", "by_year"):
            if (
                (f == "waist_only" and item in ("n", "kg"))
                or (item == "kg" and f != "attempts")
                or (f == "attempts" and item == "by_year")
            ):
                continue
            rec[f + "_" + item] = (r[f] or {}).get(item)
    return rec


def scenarios(rows):
    for r in rows:
        for item in (r["game"] or {}).get("scenarios", []):
            yield dict(
                id=r["metric"],
                sex=SEX[r["sex"]],
                measurement=r["name"],
                **item,
                url=SOURCES[item["source"]][1],
            )


def write_csv(path, rows):
    records = list(rows)
    with path.open("w", encoding="utf-8-sig", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=records[0])
        writer.writeheader()
        writer.writerows(records)


def summary_table(report):
    rows = named_rows(report["rows"])
    out = [
        "# Six estimates for every retained measurement",
        "",
        "Each line is a measurement that passed Step 13 for the indicated sex. Ranks are in percentile points. Hazard is an apparent relative difference in percent. See the [methods and evidence limits](README.md) before interpreting the numbers.",
        "",
        "A dash marks missing evidence. An asterisk marks estimates propagated from component errors under zero correlation. Zero can mean that none of the tested changes was favorable. The last two columns show movement between actual visits.",
        "",
        "| Measurement | Sex | Challenge pp | Hazard % | Biology pp | Hazard % | Technical pp | Hazard % | Repeat pp | Hazard % |",
        "|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|",
    ]
    for r in sorted(rows, key=lambda x: (x["name"].casefold(), x["sex"])):
        cols = [r["name"], SEX[r["sex"]]]
        for key in (*FIELDS, "repeat"):
            v = (r["paired"] or {}).get("repeat") if key == "repeat" else r[key]
            for outcome in ("points", "hazard"):
                if not v or v[outcome] is None:
                    cols.append("—")
                else:
                    value = v[outcome]
                    formatted = (
                        "<0.01"
                        if 0 < value < 0.005
                        else "−<0.01"
                        if -0.005 < value < 0
                        else f"{value:.2f}"
                    )
                    cols.append(formatted + (r"\*" if v.get("source") == "propagated" else ""))
        out.append("| " + " | ".join(cols) + " |")
    return "\n".join(out) + "\n"


def render(report, folder, step=None):
    check(report)
    step = step or read(decisions.SNAPSHOT)
    decisions.validate(step, report)
    folder.mkdir(exist_ok=True, parents=True)
    rows = named_rows(report["rows"])
    step = dict(step, rows=named_rows(step["rows"]))
    matching = decisions.keys(step["rows"])
    limits = {s: decisions.boundaries(step["rows"], s) for s in decisions.TESTS}
    write_csv(folder / "first-pass.csv", map(decisions.record, step["rows"]))
    write_csv(folder / "values.csv", map(values, rows))
    write_csv(folder / "scenarios.csv", scenarios(rows))
    write_csv(
        folder / "sources.csv",
        (dict(code=k, evidence=s[0], url=s[1]) for k, s in sorted(SOURCES.items())),
    )
    payload = dict(report, rows=rows, sources=SOURCES, counts=counts(rows))
    payload["step"] = {key: value for key, value in step.items() if key != "rows"}
    payload["step"]["summary"] = {
        name: dict(rows=len(part), counts=decisions.counts(part))
        for name, part in decisions.groups(step["rows"]).items()
    }
    for r in rows:
        decision = matching[r["metric"], r["sex"]]
        r["step"] = dict(
            decision,
            reason=decisions.reason(decision),
            limits={
                s: table.get((decision["key"], decision["sex"])) for s, table in limits.items()
            },
            reversal=decisions.reversal(decision),
        )
        r["gaps"] = {f: gap(r["metric"], f) for f in FIELDS if not r[f]}
        if not r["paired"]:
            r["gaps"]["repeat"] = repeat_gap(r["metric"])
    html = (HERE / "reader.html").read_text(encoding="utf8")
    data = json.dumps(payload, ensure_ascii=False, allow_nan=False, separators=(",", ":")).replace(
        "<", r"\u003c"
    )
    script = (HERE / "reader.js").read_text(encoding="utf8")
    html = html.replace("@@DATA@@", data).replace("@@SCRIPT@@", script)
    for name, view in [("index.html", "six"), ("first-pass.html", "step14")]:
        (folder / name).write_text(html.replace("@@VIEW@@", view), encoding="utf8")
    with ZipFile(folder / "variation.zip", "w", compression=ZIP_DEFLATED) as z:
        for file in (
            "first-pass.html",
            "index.html",
            "first-pass.csv",
            "values.csv",
            "scenarios.csv",
            "sources.csv",
        ):
            z.write(folder / file, file)
    return payload["counts"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--freeze", type=Path, help="Unrounded analysis output for the new snapshot"
    )
    parser.add_argument("--compare", type=Path, help="Lower-order integration for the same run")
    parser.add_argument("--step", type=Path, help="Unrounded Step 14 analysis")
    parser.add_argument("--audit", type=Path, help="Independent Step 14 check")
    parser.add_argument("--output", type=Path, default=Path("output/variation"))
    args = parser.parse_args()
    if bool(args.freeze) != bool(args.compare):
        parser.error("Freeze and compare together")
    if bool(args.step) != bool(args.audit):
        parser.error("Supply the Step 14 results with their check")
    if args.freeze:
        freeze(*(json.loads(p.read_text(encoding="utf8")) for p in [args.freeze, args.compare]))
        (HERE / "table.md").write_text(summary_table(read()), encoding="utf8")
    if args.step:
        decisions.freeze(
            json.loads(args.step.read_text(encoding="utf8")),
            json.loads(args.audit.read_text(encoding="utf8")),
            read(),
        )
        step = read(decisions.SNAPSHOT)
        (HERE / "first-pass-decisions.md").write_text(decisions.table(step), encoding="utf8")
        (HERE / "first-pass.md").write_text(decisions.summary(step), encoding="utf8")
    print(render(read(), args.output))


if __name__ == "__main__":
    main()
