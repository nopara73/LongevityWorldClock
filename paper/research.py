"""One self-contained edition of the study for readers, with no participant records."""

import json
from collections import Counter
from pathlib import Path

from lwc.catalogue import POSITION, indexed, lookup
from lwc.files import ROOT, lines, read_json
from lwc.inputs import DERIVED, bill, ingredients
from lwc.trace import Ledger

from .exclusions import exclusions, repeatability_losses
from .explorer import payload
from .labels import FIELDS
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
        "Blood pressure gives us at least two readings. Resting pulse and an ECG estimate the same heart rate. They count once, even when the readings disagree. A health rating stays subjective on a scale of 1 to 10, so we removed ratings and scores that require them.",
    ),
    (
        "Does the result already use age?",
        "The standard kidney filtration estimates use age along with a blood test. The laboratory can report creatinine and cystatin C concentrations without knowing anyone’s birthday. Both passed this step.",
    ),
    (
        TITLES["personal-history"],
        "Two people with the same lung function can have very different smoking histories. Pack-years count how much someone has smoked. A breathing test measures the lungs today.",
    ),
    (
        TITLES["progression"],
        "A week of weighings can tell you what someone typically weighs or how much they gained. We kept the average and excluded the change from their own baseline. DunedinPACE estimates a rate from one blood sample, so it passed this step.",
    ),
    (
        TITLES["behavior"],
        "You can walk faster simply by deciding to. You cannot increase your maximum walking speed the same way. We excluded readings that a person could improve by choice alone, even if the change takes time. We kept tests of capacity and readings of involuntary exposures.",
    ),
    (
        "Can the result change?",
        "We excluded readings at least as hard for an adult to change as lipoprotein(a). Maintaining function, correcting a reading with glasses and waiting for time to pass are different from changing the underlying trait. A changing waist can change the waist-to-height ratio.",
    ),
    (
        "Can you get the exact reading?",
        "Can an ordinary person in most countries get the exact result about as easily as routine bloodwork? A standard report gives FEV₁ and FVC. The volume at six seconds is optional. We require an accessible source for every input to a calculation.",
    ),
    (
        TITLES["recognition"],
        "We looked in {documents} fixed sources for a recommendation to use this measurement in adults. A recommendation to assess aerobic fitness can cover a validated field test. A recommendation for two blood tests says nothing on its own about the ratio between them.",
    ),
    (
        "Has anyone studied this measurement?",
        "We looked for a systematic review or meta-analysis dedicated to the measurement. A separate pooled analysis within a broader review counts. Appearing in a list of outcomes is insufficient. We did not require a study of mortality here.",
    ),
    (
        "Do we have the right data?",
        "We need the measurement, age and sex at that visit, then a date or duration to death or last follow-up for the same person. We counted linked observations here even if too few people could be compared later.",
    ),
    (
        TITLES["screen"],
        "We compared months lived by people with different readings, accounting for age. We repeated the entire search with shuffled readings to see how often chance could produce as much evidence. We then adjusted for the number of biomarkers tested in each sex.",
    ),
    (
        TITLES["direction"],
        "We checked the supported parts of each survival curve against the same {documents} sources used in Step 9. We excluded a result only if a recommendation went the other way over the same range.",
    ),
    (
        TITLES["repeatability"],
        "A reading carries reproducible individual information if it helps predict the next result. We require evidence that the biomarker and each input beat the population median.",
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
    ledger = Ledger(ancestry=True)
    links = ROOT / "provenance" / "source-links.json"
    sources = indexed(lines("sources"), "ref")
    metrics = {}
    raw = {}
    matched = lookup("linkage")
    for key, candidate in (ledger.raw | ledger.families).items():
        entry = {k: v for k, v in candidate.items() if k not in ("source", "extra")}
        entry["urls"] = [
            sources[candidate[k]]["url"] for k in ("source", "extra") if k in candidate
        ]
        entry["choices"] = ledger.quant.get(key, [])
        if key in ledger.target_history:
            entry["previousTargets"] = ledger.target_history[key]
            entry["urls"] = list(
                dict.fromkeys(entry["urls"] + [row["url"] for row in entry["previousTargets"]])
            )
        if key in ledger.reconciled:
            entry["resolution"] = ledger.reconciled[key]
        if key in ledger.rediscovered:
            entry["rediscovery"] = ledger.rediscovered[key]
        if key in ledger.omitted:
            entry["old"] = ledger.omitted[key]
        if key in ledger.reviews:
            entry["recheck"] = ledger.reviews[key]
        raw[key] = entry
    for k, q in ledger.primary.items():
        step = next((i for i in range(1, len(ledger.stages)) if k not in ledger.stages[i]), None)
        rec = {
            **q,
            "exit": step,
            "decisions": {
                i: v[k] for i, v in ledger.evidence.items() if k in v and (not step or i <= step)
            },
        }
        if k in ledger.methods:
            rec["methods"] = ledger.methods[k]
        metrics[k] = rec
        if step:
            continue
        rec.update(link=matched[k], availability=ledger.data[k])
        # The discovery register feeds the screen. Avoid looking ahead to the
        # fitted panels when replaying the input list.
        for side, r in zip(SIDES, ledger.data[k]["by_sex"], strict=True):
            rec[side] = dict(exit=11 if r["available"] else 10)
        rec["exit"] = max(rec[side]["exit"] for side in SIDES)
    return dict(
        raw=raw,
        metrics=metrics,
        docs=ledger.docs,
        links=read_json(links) if links.exists() else {},
        routes=ledger.routing,
        retired=ledger.retired,
        methods=dataset("methods"),
        grouped=family_members(ledger, sources),
    )


def check_counts(browse, study):
    """Reconcile the rendered paths against the independent research outputs."""
    stages = [set(browse["raw"]), {k for k, m in browse["metrics"].items() if m["exit"] != 1}]
    for step in range(2, POSITION["data"]):
        decisions = {
            k: m["decisions"][step] for k, m in browse["metrics"].items() if step in m["decisions"]
        }
        if decisions.keys() != stages[-1]:
            raise ValueError(f"Missing decisions in Step {step + 1}")
        stages.append({k for k, v in decisions.items() if v["allow"]})
    if sorted(stages[-1]) != study.screen["ids"]:
        raise ValueError("Step 10 and linked data disagree")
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
    named = {r["metric"] for r in entries if r.get("metric") and r["decision"] != "alias"}
    kept = {r["metric"] for r in entries if r["decision"] == "retain"}
    if named != measures.keys() or not stages[1] <= kept:
        raise ValueError("Step 2 decisions do not trace to inventory entries")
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
        visible = {k for k, r in measures.items() if (r["exit"] or len(FILTERS)) > step}
        if visible != stages[step] or len(visible) != count:
            raise ValueError(f"Measurement list changed in Step {step + 1}")
    for i in range(POSITION["data"], len(FILTERS)):
        counts = study.sex_counts[f"r{i}"]
        groups = [
            {
                k
                for k, r in measures.items()
                if side in r and r[side]["exit"] not in range(POSITION["data"], i + 1)
            }
            for side in SIDES
        ]
        for sex, (side, group) in enumerate(zip(SIDES, groups, strict=True), 1):
            expected = study.eligible[side] if i == 13 else study.evidence.set(i + 1, sex)
            if group != expected:
                raise ValueError(
                    f"Wrong measurements in Step {i + 1} for {side}: {group ^ expected}"
                )
        a, b = groups
        if counts != dict(men=len(a), women=len(b), either=len(a | b), both=len(a & b)):
            raise ValueError(f"Sex-specific counts changed in Step {i + 1}")
        visible = {k for k, r in measures.items() if (r["exit"] or len(FILTERS)) > i}
        if visible != a | b:
            raise ValueError(f"Combined measurement list changed in Step {i + 1}")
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
                or not set(row["ids"]) <= study.eligible[side]
                or bill(row["ids"]) != sorted(row["fields"])
                or len(row["fields"]) != t["n_fields"]
            ):
                raise ValueError("The panel budget no longer matches the underlying measurements")


def repeat_record(row):
    return dict(
        name=row["name"],
        unit=row["unit"],
        decision=row["decision"],
        inputs=row.get("inputs", []),
        blocked_by=row.get("blocked_by", []),
        gap=row.get("gap"),
        q=row["q"],
        **{
            field: row.get("pooled", {}).get(field)
            for field in ("n", "population_mae", "personal_mae", "reduction", "p")
        },
    )


def for_readers(info, study):
    from research.browser import profile

    validate(info)
    cat = study.catalogue
    check_counts(cat, study)
    cited = {
        review["reference"]
        for m in cat["metrics"].values()
        if (review := m["decisions"].get(POSITION["review"])) and review.get("reference")
    }
    if cited != study.review_titles.keys():
        raise ValueError("The Step 10 bibliography and cited papers differ")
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
            "alternative": rec["common"],
            "sensitivity": dataset("path-sensitivity-" + side),
        }
    keys = set().union(*(m["path"]["panels"]["full"]["ids"] for m in models.values()))
    files = read_json(ROOT / "evidence" / "files.json")
    return dict(
        **cat,
        models=models,
        chapters=navigation(),
        repeats={k: repeat_record(r) for k, r in study.retest.items()},
        extraReadings={r["metric"]: repeat_record(r) for r in study.repeats["auxiliary"]},
        repeatCounts=study.repeat_counts,
        exclusions=exclusions(cat, through=11)
        | study.highlights
        | {"repeatability": repeatability_losses(study.retest)},
        filters=FILTERS,
        positions={**POSITION, "repeatability": len(FILTERS) - 1},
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
        screening=study.evidence.url,
        survival={
            s: {
                k: dict(profile(study.evidence, k, i), unit=study.evidence.unit(k))
                for k in sorted(study.evidence.set(11, i))
            }
            for i, s in enumerate(SIDES, 1)
        },
        bySex=study.sex_counts,
        ecg=study.ecg,
        ageChecks=study.age_checks,
        coverage=dataset("coverage"),
        pregnancy=study.limits["pregnancy"]["total"],
        participation=study.participation,
        trainingMix=study.training_mix,
        cohorts=study.cohorts,
        files={k: r["url"] for k, r in files.items()},
        formula={
            k: dict(fields=ingredients(k), calc=DERIVED[k][1] if k in DERIVED else None)
            for k in sorted(keys)
        },
        fields=FIELDS,
        exposures=study.exposures,
        incidental=study.incidental,
        newReviews=study.new_reviews,
        bibliography=study.review_titles,
        tuning=study.tuning,
        controls=dataset("controls"),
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
