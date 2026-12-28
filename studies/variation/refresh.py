"""Rebind Step 14 to new evidence without using the screening file as an analysis key."""

import json
from copy import deepcopy

from lwc.dependencies import definitions, digest, method, optional, runtime, table, write_atomic
from lwc.files import DATA, EVIDENCE, check, read_json, sha256

from . import files, grip, pairs
from . import step14 as step

RECEIPT = step.HERE / "repeat-inputs.json"
FIRST_VISIT = [
    *(
        stem + suffix
        for stem in ("III_lab", "III_exam", "lab2", "nh3ecg")
        for suffix in (".dat", ".sas")
    ),
    "NHANES_III_MORT_2019_PUBLIC.dat",
    "ssigf.xpt",
    "LDLcalc-lookup.rda",
]
STATS = ("development_n", "returners", "split", "early_n", "first_day", "last_day")


def plan(primary):
    """Sex assignment matters downstream. Only the union enters these pooled tests."""
    inputs, extra = step.requirements(primary)
    specs = definitions()
    parts = {v: k for k, v in step.INPUT_IDS.items()}
    catalog = read_json(EVIDENCE / "files.json")
    return {
        "readings": {
            str(k): digest([k, specs.get(k), unit, parts.get(k), inputs.get(k)])
            for k, (_, unit) in (primary | extra).items()
        },
        "primary": sorted(primary),
        "additional": sorted(extra),
        "visits": digest(
            [
                runtime(),
                {k: catalog[k]["sha256"] for k in FIRST_VISIT},
                {k: v for k, v in files.SHA256.items() if k.endswith((".dat", ".sas"))},
                method(
                    "lwc/source:fixed indexed xpt raw_iii mortality linked_wave",
                    "lwc/measure",
                    "lwc/assays",
                    "lwc/dentition",
                    "lwc/second",
                    "lwc/inputs:FI_BOUNDS conut lorentz report_troponin",
                    "lwc/splits:partition key LATER",
                    "studies/variation/pairs",
                    "studies/variation/step14:development",
                ),
            ]
        ),
        "paired": digest([runtime(), method("studies/variation/step14:compare nhanes")]),
        "hands": digest(
            [
                runtime(),
                list(grip.SHORT.items()),
                step.HANDS,
                step.source()["grip_sha256"],
                method(
                    "studies/variation/grip:matching_hands rows bilateral maxima load",
                    "studies/variation/step14:bilateral standardize compare",
                ),
            ]
        ),
        "selection": digest(
            [
                runtime(),
                step.TARGET,
                step.FDR,
                step.CHECKS,
                method(
                    "studies/variation/step14:classify adjusted outcome decision verdict requirements selected"
                ),
            ]
        ),
    }


def survey(folder):
    raw = read_json(EVIDENCE / "files.json")
    for name in FIRST_VISIT:
        check(DATA / "raw" / name, raw[name])
    files.verify(folder)
    study = step.development()
    second, dates = pairs.repeated(folder, study)
    lag = dates.loc[second.index]
    split = int(lag.median())
    info = dict(
        development_n=len(study.people),
        returners=len(lag),
        split=split,
        early_n=int((lag <= split).sum()),
        first_day=int(lag.min()),
        last_day=int(lag.max()),
    )
    return info, study.values, second, dates


def column_key(k, visits):
    """A protocol or raw-file change requires re-extraction, not necessarily retesting."""
    stats, first, second, dates = visits
    if k not in first:
        return digest(None)
    x = first[k].dropna()
    y = second[k].dropna() if k in second else x.iloc[:0]
    ix = x.index.intersection(y.index)
    return digest(
        [
            table(x.to_frame()),
            table(y.loc[ix].to_frame()),
            table(dates.loc[ix].to_frame()),
            stats["split"],
        ]
    )


def record(inputs, columns, snapshot, dest=RECEIPT):
    constituents = dict(plan=inputs, columns=columns, snapshot=sha256(snapshot))
    write_atomic(dest, dict(**constituents, check=digest(constituents)))


def checked(path):
    receipt = optional(path)
    if receipt.pop("check", None) != digest(receipt):
        return {}
    return receipt


def verify():
    data = step.load()
    receipt = checked(RECEIPT)
    inputs = plan(step.candidates())
    if (
        receipt.get("snapshot") != sha256(step.SNAPSHOT)
        or receipt["plan"] != inputs
        or set(receipt["columns"]) != set(inputs["readings"])
        or not all(len(v) == 64 for v in receipt["columns"].values())
    ):
        raise ValueError("Repeatability evidence needs an update")
    return data


def prior(snapshot, receipt):
    previous = checked(receipt)
    if snapshot.is_file() and previous.get("snapshot") == sha256(snapshot):
        meta, *rows = map(json.loads, snapshot.read_text("utf8").splitlines())
        return previous, dict(**meta, rows=rows)
    return {}, {}


def changes(old, new):
    """Determine which prior paired tests may be carried over, before family correction."""
    return {
        int(k)
        for k, v in new["readings"].items()
        if old.get("readings", {}).get(k) != v
        or old.get("hands" if int(k) in step.HANDS else "paired")
        != new["hands" if int(k) in step.HANDS else "paired"]
    }


def compute(folders, cache, old):
    primary = step.candidates()
    inputs, extra = step.requirements(primary)
    keys = plan(primary)
    last = cache.get("plan", {})
    previous = {r["metric"]: r for r in old.get("rows", []) + old.get("auxiliary", [])}
    columns = cache.get("columns", {})
    readings = primary | extra
    changed = changes(last, keys)
    changed.update(k for k in readings if k not in previous or str(k) not in columns)
    visit = None
    if (
        last.get("visits") != keys["visits"]
        or changed - set(step.HANDS)
        or set(keys["readings"]) - columns.keys()
    ):
        if not folders:
            raise ValueError(
                "Supply NHANES and GRIP directories after --update to verify changed readings"
            )
        visit = survey(folders[0])
        stats = visit[0]
        columns_new = {str(k): column_key(k, visit) for k in readings}
        changed.update(k for k in readings if columns.get(str(k)) != columns_new[str(k)])
        columns = columns_new
    else:
        stats = {k: old[k] for k in STATS}
        columns = {str(k): columns[str(k)] for k in readings}
    split = stats["split"]
    if split != old.get("split"):
        changed.update(set(step.HANDS) & readings.keys())
    hands = {}
    if changed.intersection(step.HANDS):
        if not folders:
            raise ValueError("Supply both input directories to update grip tests")
        hands = step.bilateral(folders[1], split)
    rows, auxiliary = [], []
    for k, (name, unit) in readings.items():
        if k in changed:
            r = {"metric": k, "name": name, "unit": unit}
            if visit is not None:
                _, first, second, dates = visit
                if k in first:
                    r.update(
                        step.nhanes(
                            first[k], second[k] if k in second else first[k].iloc[:0], dates, split
                        )
                    )
            if k in hands:
                if "pooled" in r:
                    raise ValueError("Reconcile new bilateral evidence")
                r.update(hands[k])
        else:
            r = deepcopy(previous[k])
        r.update(name=name, unit="first-visit IQR" if k in step.HANDS else unit)
        if not r.get("pooled"):
            r["gap"] = step.gap(k)
        elif r["pooled"]["p"] is None:
            r["gap"] = "Insufficient variation or support for a paired test."
        if k in inputs:
            r["inputs"] = inputs[k]
        else:
            r.pop("inputs", None)
            r.pop("blocked_by", None)
        (rows if k in primary else auxiliary).append(r)
    if changed or any(last.get(k) != keys[k] for k in ("primary", "additional", "selection")):
        # Recompute the two BH families from the complete p-value vectors.
        step.classify(rows, auxiliary)
    current = dict(**step.source(), auxiliary=auxiliary, **stats, rows=rows)
    return current, keys, columns, changed


def update(folders=(), *, fresh=False):
    cache, old = ({}, {}) if fresh else prior(step.SNAPSHOT, RECEIPT)
    current, keys, columns, changed = compute(folders, cache, old)
    step.freeze(current)
    record(keys, columns, step.SNAPSHOT)
    print(f"Reused {len(columns) - len(changed)} paired results. Computed {sorted(changed)}.")
    return changed
