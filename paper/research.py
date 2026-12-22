"""One self-contained edition of the study for readers, with no participant records."""

import json
from collections import Counter
from pathlib import Path

from lwc.catalogue import indexed, lookup, replay
from lwc.files import ROOT, lines, read_json
from lwc.inputs import DERIVED, FIELDS, REPLACED, bill, ingredients
from lwc.trace import Ledger

from .exclusions import exclusions
from .explorer import payload
from .metadata import BASE, CALCULATOR, PDF, RESEARCH, download, validate
from .steps import FILTERS, TITLES, navigation
from .study import SIDES, dataset

DIR = Path(__file__).parent

# Short introductions to the actual lists. The longer argument is in the step pages.
ROUNDS = [
    (
        "Where should we look for biomarkers?",
        "Two DNA catalogues alone cover about {dna_scale} possible readings. We grouped large families in single rows so you can still find a test like grip strength.",
    ),
    (
        TITLES["filters"],
        "Blood pressure gives us at least two readings. Two names for the same result count once. A health rating stays subjective on a scale of 1 to 10, so we removed ratings and scores that require them.",
    ),
    (
        "Does the result already use age?",
        "The standard kidney filtration estimates use age along with a blood test. The laboratory can report creatinine and cystatin C concentrations without knowing anyone’s birthday. Both passed this step.",
    ),
    (
        "What does the test measure?",
        "We removed habits and measurements of intake or exposure, including substances measured in blood. We kept the effects on the body. Cigarettes smoked and blood cotinine go out. Lung function stays.",
    ),
    (
        "Can the result change?",
        "We excluded readings at least as hard for an adult to change as lipoprotein(a). Maintaining function, correcting a reading with glasses and waiting for time to pass are different from changing the underlying trait. A changing waist can change the waist-to-height ratio.",
    ),
    (
        "Can you get the exact reading?",
        "We compared the cost and availability of each reading with one visit for a blood count, a comprehensive metabolic panel and lipids. The offer had to supply the reading or all its ingredients. For instance, a dental visit doesn’t guarantee a chart with enough detail to calculate mean gum attachment loss.",
    ),
    (
        TITLES["recognition"],
        "A recommendation can name the measurement or the ability it tests. A timed run can qualify through aerobic fitness. Our choice of {documents} sources shaped this list. An unmatched entry means we recorded no match in those sources.",
    ),
    (
        "Has anyone studied this measurement?",
        "We looked for a systematic review or meta-analysis dedicated to the measurement. A separate pooled analysis within a broader review counts. Appearing in a list of outcomes is insufficient. We did not require a study of mortality here.",
    ),
    (
        "Do we have the right data?",
        "We need an age profile and people with this measurement followed for survival. The two sources may differ. For the mortality comparison we must know which follow-up belongs to each measurement. Each sex qualifies independently.",
    ),
    (
        "How does the typical reading change with age?",
        "We looked for a sustained rise or fall in the fitted median after any early development. We checked late reversals against earlier surveys with 15 years of follow-up. A flat or erratic curve or an unresolved reversal failed. This was a visual judgment.",
    ),
    (
        "Does the age trend run in the expected direction?",
        "A downward profile makes sense for a measure where higher is generally favorable. For a measure where lower is favorable, we expect a rise. We dropped uncertain directions and mismatches before testing the ranking.",
    ),
    (
        "Which readings predicted earlier death within an age group?",
        "We fixed the direction first. A measurement had to rank more than half the weighted pairs correctly and pass the multiple-testing check within sex. The youngest eligible age comes from the previous curves. Later deaths still count.",
    ),
]


def family_members(ledger, sources):
    """A separate search index for source labels, with shared reasons stored once."""
    rows = {}
    identifiers = {}
    explain = {}
    compressed = {}
    for key, item in ledger.archive.items():
        seed = item["seed"]
        family = item["family"]
        row = dict(
            **{k: v for k, v in seed.items() if k not in ("source", "extra")},
            urls=[sources[seed[k]]["url"] for k in ("source", "extra") if k in seed],
            group=family,
            stop=item["exit"],
            choices=item["definitions"],
        )
        if key in ledger.legacy:
            old = ledger.legacy[key]
            row["recovered"] = old.get("note") or old["reason"]
        for q in row["choices"]:
            if q["decision"] == "retain":
                m = q["metric"]
                identifiers[m] = key
                row["reasonIds"] = []
                for d in ledger.grouped_metric(m)["decisions"].values():
                    resolved = {k: v for k, v in d.items() if k != "metric"}
                    rid = compressed.setdefault(
                        json.dumps(resolved, sort_keys=True), len(compressed)
                    )
                    explain[rid] = resolved
                    row["reasonIds"].append(rid)
        rows[key] = row
    return dict(rows=rows, lookup=identifiers, reasons=explain)


def catalogue():
    ledger = Ledger()
    sources = indexed(lines("sources"), "ref")
    metrics = {}
    raw = {}
    matches = lookup("recognition")
    matched = lookup("linkage")
    directions = lookup("directions") | lookup("direction_updates")
    curve = lookup("phases")
    profiles = {(r["metric"], r["sex"]): r for r in dataset("profiles")}
    for key, candidate in (ledger.raw | ledger.families).items():
        entry = {k: v for k, v in candidate.items() if k not in ("source", "extra")}
        entry["urls"] = [
            sources[candidate[k]]["url"] for k in ("source", "extra") if k in candidate
        ]
        entry["choices"] = ledger.quant.get(key, [])
        if "backfill" in entry:
            for ref in entry["backfill"].get("target", []):
                metric = ledger.proposals[ref]["metric"]
                record = matches[metric]
                if metric not in ledger.stages[6]:
                    entry.setdefault("priorMatches", {})[ref] = record
                doc = record["doc"]
                url = ledger.docs[doc]["url"]
                if url not in entry["urls"]:
                    entry["urls"].append(url)
        if key in ledger.omitted:
            entry["old"] = ledger.omitted[key]
        if key in ledger.reviews:
            entry["recheck"] = ledger.reviews[key]
        raw[key] = entry
    for k, q in ledger.primary.items():
        step = next((i for i in range(1, 8) if k not in ledger.stages[i]), None)
        rec = {
            **q,
            "exit": step,
            "decisions": {
                i: v[k] for i, v in ledger.evidence.items() if k in v and (not step or i <= step)
            },
        }
        metrics[k] = rec
        if step:
            continue
        rec.update(link=matched[k], availability=ledger.data[k])
        record = ledger.metric(k)
        for sex, side in enumerate(SIDES, 1):
            d = record[side]
            if (k, sex) in profiles:
                d["profile"] = profiles[k, sex]
            if d["exit"] != 8:
                d["whyCurve"] = curve[k]["note"]
            if d["exit"] not in (8, 9):
                d["direction"] = directions[k]
            if d["exit"] == "joint":
                d["replace"] = REPLACED[k][0]
            rec[side] = d
        if all(record[side]["exit"] in (8, 9, 10, 11) for side in SIDES):
            rec["exit"] = max(record[side]["exit"] for side in SIDES)
    return dict(
        raw=raw,
        metrics=metrics,
        docs=ledger.docs,
        routes=ledger.routing,
        quotes=ledger.rules.quotes,
        visit=ledger.rules.price,
        grouped=family_members(ledger, sources),
        changes=read_json(ROOT / "provenance" / "screening-revision.json"),
        externals=read_json(ROOT / "evidence" / "external.json"),
    )


def check_counts(browse, study):
    """Reconcile the rendered paths against the independent research outputs."""
    _, stages, actual = replay()
    if study.screen != {**actual, "ids": sorted(stages[-1])}:
        raise ValueError("Reproduce the screen before publishing changed inventory decisions")
    measures = browse["metrics"]
    totals = study.screen["rounds"]
    families = {k: r["family"] for k, r in browse["raw"].items() if "family" in r}
    if (
        len(browse["raw"]) != study.screen["inventory_rows"]
        or len(families) != study.screen["family_rows"]
        or len(browse["raw"]) - len(families) != totals[0]
    ):
        raise ValueError("Missing starting entries or families")
    archive = browse["grouped"]
    if (
        len(archive["rows"]) != study.screen["grouped_names"]
        or len(archive["lookup"]) != study.screen["grouped_metrics"]
        or archive["rows"].keys() & browse["raw"].keys()
        or archive["lookup"].keys() & measures.keys()
    ):
        raise ValueError("Grouped imports have changed the active counts")
    for row in archive["rows"].values():
        if row["group"] not in families or not row["urls"]:
            raise ValueError("Grouped entry lost its family or sources")
        for q in row["choices"]:
            owner = archive["rows"][archive["lookup"][q["metric"]]]
            if not owner.get("reasonIds") or owner["stop"] != len(owner["reasonIds"]) + 2:
                raise ValueError("A grouped label lost its exclusion history")
    for k, f in families.items():
        if (
            browse["raw"][k]["choices"]
            or not set(f["examples"]) <= browse["raw"].keys() - families.keys()
        ):
            raise ValueError("A catalogue cannot substitute for an individual decision")
    entries = [c for r in browse["raw"].values() for c in r["choices"]]
    seen = {r["entry"] for r in entries}
    crosslinks = [r for r in browse["raw"].values() if "backfill" in r]
    if len(crosslinks) != study.screen["backfilled"] or any(
        r["choices"] or not r["urls"] or not set(refs) <= seen
        for r in crosslinks
        for refs in r["backfill"].values()
    ):
        raise ValueError("A later name is missing its source or screening history")
    if Counter(r["decision"] for r in entries) != study.screen["decisions"]:
        raise ValueError("Incomplete list of splits, mergers or ratings")
    for step, count in enumerate(totals[1:], 1):
        if step >= 2:
            for k in stages[step - 1]:
                record = measures[k]["decisions"].get(step)
                if not record or record["allow"] is not (k in stages[step]):
                    raise ValueError(f"Missing or inconsistent decision for {k} in Step {step + 1}")
        if sum((r["exit"] or 12) > step for r in measures.values()) != count:
            raise ValueError(f"Measurement count changed in Step {step + 1}")
    for i in range(8, 12):
        counts = study.phases["summary"][f"r{i}"] if i < 11 else study.screening["summary"]
        groups = [
            {k for k, r in measures.items() if side in r and r[side]["exit"] not in range(8, i + 1)}
            for side in SIDES
        ]
        a, b = groups
        if counts != dict(men=len(a), women=len(b), either=len(a | b), both=len(a & b)):
            raise ValueError(f"Sex-specific counts changed in Step {i + 1}")
        if sum((r["exit"] or 12) > i for r in measures.values()) != counts["either"]:
            raise ValueError(f"Combined counts changed in Step {i + 1}")
    for side in SIDES:
        fit = study[side]["formula"]
        kept = {
            r[side]["term"]: k for k, r in measures.items() if side in r and r[side]["exit"] is None
        }
        if [kept[i + 1] for i in range(len(kept))] != [t["metric"] for t in fit["terms"]]:
            raise ValueError("A term is missing from the reader's path")
        for row, t in zip(
            study[side]["path"]["development_path"], study[side]["audit"]["budgets"], strict=True
        ):
            if (
                row["budget"] != t["budget"]
                or bill(row["ids"]) != sorted(row["fields"])
                or len(row["fields"]) != t["n_fields"]
            ):
                raise ValueError("The panel budget no longer matches the underlying measurements")


def for_readers(info, study):
    validate(info)
    cat = catalogue()
    check_counts(cat, study)
    cited = {
        review["reference"]
        for m in cat["metrics"].values()
        if (review := m["decisions"].get(7)) and review.get("reference")
    }
    if cited != study.review_titles.keys():
        raise ValueError("The Step 8 bibliography and cited papers differ")
    calculators = payload(study)
    models = {}
    for side in SIDES:
        rec = study[side]
        models[side] = {
            **{
                k: rec[k]
                for k in (
                    "path",
                    "curves",
                    "audit",
                    "later",
                    "factors",
                    "reference",
                    "params",
                    "hidden",
                )
            },
            "example": calculators[side],
            "hide": dataset("hidden-" + side),
            "tests": {r["metric"]: r for r in study.supplement["shapes"] if r["sex"] == rec["sex"]},
            "alternative": rec["common"],
            "sensitivity": dataset("path-sensitivity-" + side),
        }
    keys = set().union(*(m["path"]["panels"]["full"]["ids"] for m in models.values()))
    files = read_json(ROOT / "evidence" / "files.json")
    links = ROOT / "provenance" / "source-links.json"
    return dict(
        **cat,
        models=models,
        chapters=navigation(),
        exclusions=exclusions(cat),
        filters=FILTERS,
        rounds=[
            (label, body.format(dna_scale=study.dna_scale, documents=study.screen["documents"]))
            for label, body in ROUNDS
        ],
        version=info["version"],
        repo=BASE,
        latest=CALCULATOR,
        paper=download(info, PDF),
        offline=download(info, RESEARCH),
        counts=study.screen,
        bySex={**study.phases["summary"], "r11": study.screening["summary"]},
        coverage=dataset("coverage"),
        participation=study.participation,
        trainingMix=study.training_mix,
        cohorts=study.cohorts,
        files={k: r["url"] for k, r in files.items()},
        formula={
            k: dict(fields=ingredients(k), calc=DERIVED[k][1] if k in DERIVED else None)
            for k in sorted(keys)
        },
        fields=FIELDS,
        previous=study.comparison,
        revision=study.revision,
        exposures=study.exposures,
        history=study.history,
        newReviews=study.new_reviews,
        bibliography=study.review_titles,
        tuning=study.tuning,
        controls=dataset("controls"),
        experiments={
            k: dict(label=v["label"], variant=v["variant"], summary=v["summary"])
            for k, v in dataset("known-shapes")["scenarios"].items()
        },
        sedimentation=study.supplement["sedimentation"],
        links=read_json(links) if links.exists() else {},
    )


def render(out, info, study):
    path = out / RESEARCH
    data = json.dumps(
        for_readers(info, study), ensure_ascii=False, allow_nan=False, separators=(",", ":")
    )
    data = data.replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
    body = (DIR / "reader.html").read_text(encoding="utf8")
    for key in ("reader.css", "compute.js", "browse.js", "models.js", "reader.js"):
        body = body.replace(f"@@{key}@@", (DIR / key).read_text(encoding="utf8"))
    body = body.replace("@@version@@", info["version"]).replace("@@data@@", data)
    if "@@" in body:
        raise ValueError("Missing section in reader")
    path.write_text(body, encoding="utf8", newline="\n")
    return path
