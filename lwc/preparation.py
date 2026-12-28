"""Reuse the private measurement tables only with matching source, protocol and output checks."""

import shutil

from . import age, catalogue, methods
from .dependencies import definitions, digest, method, runtime, table
from .files import (
    EVIDENCE,
    MUSIC,
    RESULTS,
    ROOT,
    clinical_exclusions,
    read_json,
    sha256,
    write_json,
)
from .names import RENAME, UNITS
from .source import CACHE, WAVES

RECEIPT = ROOT / "provenance" / "analysis-inputs.json"
PREPARED = (
    "people.parquet",
    "values.parquet",
    "weights.parquet",
    "landmarks.parquet",
    *(w + "-interviews18.parquet" for w in WAVES),
)
ECG = "music.parquet"
SUMMARIES = ("screen.json", "availability.json", "methods.json", "coverage.json", "ecg.json")
PROTOCOLS = (
    "lwc/source",
    "lwc/measure",
    "lwc/assays",
    "lwc/dentition",
    "lwc/second",
    "lwc/inputs:FI_BOUNDS conut lorentz report_troponin",
)


def sources():
    # NHANES raw file order can affect the names of columns shared by multiple files.
    return {name: v["sha256"] for name, v in read_json(EVIDENCE / "files.json").items()}


def specification():
    _, stages, _ = catalogue.replay()
    raw = sources()
    wave = {k: raw[k] for k in (MUSIC, "incart-SHA256SUMS.txt", "music-subject-info.csv")}
    ecg = digest([runtime(), wave, method("lwc/waveform", "lwc/pulse")])
    measures = digest(
        [
            list(raw.items()),
            ecg,
            sorted(stages[-1]),
            sorted(clinical_exclusions()),
            method(
                *PROTOCOLS,
                "lwc/legacy",
                "lwc/inpatient",
                "lwc/clinical",
                "lwc/music",
                "lwc/cohorts",
                "lwc/sleep",
                "lwc/methods:compare_methods same_scale differences",
                "lwc/splits:partition key LATER mortality_records",
                "lwc/rank",
                "lwc/incidence",
            ),
            list(methods.COMPARISONS),
            sorted(methods.CONTEXTS),
        ]
    )
    return dict(waveforms=ecg, measures=measures)


def matches(folder, checks, names):
    return all((folder / k).is_file() and sha256(folder / k) == checks.get(k) for k in names)


def cached(previous):
    """Missing private inputs are misses even when every public file looks current."""
    old = previous.get("preparation", {})
    specs = specification()
    out = previous.get("outputs", {})
    private = previous.get("private", {})
    waves = specs["waveforms"] == old.get("waveforms") and matches(RESULTS, out, ["ecg.json"])
    measures = (
        waves
        and specs["measures"] == old.get("measures")
        and matches(RESULTS, out, ["methods.json", "coverage.json"])
        and matches(CACHE, private, PREPARED)
    )
    return measures, waves and (measures or matches(CACHE, private, [ECG]))


def copy_cache(dest, prior, measures, waves):
    names = list(PREPARED) if measures else []
    if waves and matches(CACHE, prior["private"], [ECG]):
        names.append(ECG)
    folder = dest / "data" / "intermediate"
    folder.mkdir(parents=True, exist_ok=True)
    for k in names:
        shutil.copyfile(CACHE / k, folder / k)
    if not matches(folder, prior.get("private", {}), names):
        raise ValueError("Local tables changed during isolation")


def private_hashes(folder=CACHE):
    return {k: sha256(folder / k) for k in PREPARED + (ECG,) if (folder / k).is_file()}


def linkage_inputs(people, exams, labels, include, shared):
    """Only development deaths enter the count. A held-out outcome never enters this key."""
    split = labels.loc[include]
    measured = people.loc[include, ["sex"]].assign(
        wave=exams.loc[include, "wave"],
        split=split,
        death=exams.loc[include, "dead"].where(split.eq("development"), 0),
        shared=shared.loc[include],
    )
    return table(measured)


def availability_keys():
    from .measure import landmarks
    from .splits import mortality_records, partition, sample

    primary, stages, _ = catalogue.replay()
    specs = definitions()
    people, x, w = sample("coverage")
    extra = landmarks()
    process = method("lwc/age:linkage", "lwc/clinical:single_exam", "lwc/splits:mortality_records")
    linked = mortality_records(people) & people.age.notna() & people.sex.isin([1, 2])
    labels = partition(people)
    from .clinical import single_exam

    keys = {}
    for k in sorted(stages[-1]):
        exams, values, weights = single_exam(people, x, w, k, extra)
        take = linked & values[k].notna() & weights[k].gt(0) if k in values else linked & False
        joint = linked & x[k].notna() & w[k].gt(0) if k in x else linked & False
        if k == 27 and "reported_bmi_only" in people:
            joint &= ~people.reported_bmi_only.eq(True)
        membership = linkage_inputs(people, exams, labels, take, joint)
        keys[str(k)] = digest([process, k, specs[k], membership])
    return keys, (people, x, w, primary, stages[-1], catalogue.lookup("linkage"), extra)


def update_linkage(prior):
    keys, (f, x, w, primary, ids, detail, extra) = availability_keys()
    path = RESULTS / "availability.json"
    old = prior.get("availability", {})
    reusable = {}
    if matches(RESULTS, prior.get("outputs", {}), [path.name]):
        for r in read_json(path):
            k = r["metric"]
            if k in ids and keys[str(k)] == old.get(str(k)):
                reusable[k] = dict(
                    r,
                    name=RENAME.get(k, primary[k]["name"]),
                    unit=UNITS.get(k, primary[k]["unit"]),
                    source=detail[k]["source"],
                    note=detail[k]["detail"],
                )
    missing = ids - reusable.keys()
    print(f"Linkage: reused {len(reusable)}, checking {len(missing)}", flush=True)
    fresh = age.linkage(f, x, w, primary, missing, detail, extra)
    write_json(path, sorted([*fresh, *reusable.values()], key=lambda r: r["metric"]))
    return keys


def record(keys):
    return dict(preparation=specification(), private=private_hashes(), availability=keys)


def load_prepared(folder):
    from .update import valid

    info = read_json(folder / "prepared.json")
    if (
        not valid(info)
        or set(info["outputs"]) != set(SUMMARIES)
        or info["preparation"] != specification()
    ):
        raise ValueError("Stale or incomplete preparation. Rerun --prepare.")
    if not matches(folder / "results", info["outputs"], SUMMARIES) or not matches(
        CACHE, info["private"], PREPARED
    ):
        raise ValueError(
            "Prepared inputs changed. Check LWC_DATA and recompute the affected steps."
        )
    return info


def run():
    from .update import signed

    # This file runs inside the isolated reproduction only.
    prior = read_json(ROOT / "reused.json")
    if prior.get("measures"):
        records = read_json(RESULTS / "methods.json")
        for row in records:
            row["label"] = methods.COMPARISONS[row["first"], row["second"]]
        write_json(RESULTS / "methods.json", records)
    keys = update_linkage(prior)
    summaries = {k: sha256(RESULTS / k) for k in SUMMARIES}
    if prior.get("expected") and any(summaries[k] != v for k, v in prior["expected"].items()):
        raise ValueError(
            "Enrollment changed. Run --prepare and check the screening before fitting."
        )
    projected = record(keys)
    # A replica using only the final tables may have no local waveform
    # intermediate. Preserve its verified identity for a later extraction.
    if (
        ECG not in projected["private"]
        and ECG in prior.get("private", {})
        and projected["preparation"]["waveforms"] == prior["preparation"]["waveforms"]
        and summaries["ecg.json"] == prior["outputs"]["ecg.json"]
    ):
        projected["private"][ECG] = prior["private"][ECG]
    write_json(ROOT / "prepared.json", signed(dict(projected, outputs=summaries)))
    from research.intake import baseline

    active = baseline()
    print(
        "Step 11 with active sources:",
        len({k for k, _ in active}),
        "biomarkers,",
        len(active),
        "sex-specific tests",
    )


if __name__ == "__main__":
    run()
