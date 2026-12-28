"""Assemble the two screens, their multiplicity families and duration evidence."""

from pathlib import Path

import numpy as np
from scipy.stats import binom, binomtest, false_discovery_control

from lwc.age import counts
from lwc.files import EVIDENCE, RESULTS, read_json, sha256, write_json
from lwc.screen import FDR, seen_rows

from .estimate import extend
from .intake import availability, baseline
from .medical import REGISTER, REPEAT, agreement, batches, evaluate
from .review import FREEZE
from .run import output_path, stamp
from .search import DRAWS, SEED

HERE = Path(__file__).resolve().parent
DATA = HERE / "results"
FIELDS = (
    "month",
    "n",
    "eligible",
    "lost",
    "deaths",
    "earlier",
    "stat",
    "partial",
    "line",
    "r2_age",
    "r2",
    "units",
    "event_psus",
)
SHARED = {6636: 31}

# Bind identities, aliases, independent estimates and their acquisition register
# to the screening release before updating the joint models.
CATALOGUE = (
    *(
        EVIDENCE / f"{key}.jsonl"
        for key in (
            "inventory",
            "quantification",
            "methods",
            "estimators",
            "other_names",
            "reconciliation",
            "decisions",
            "rationales",
            "routes",
            "recognition",
            "reviews",
            "linkage",
            "medicine",
        )
    ),
    RESULTS / "screen.json",
    RESULTS / "methods.json",
    RESULTS / "availability.json",
)


def ident(row):
    return row["metric"], row["sex"]


def bh(rows):
    """One test per distinct hypothesis and sex. Unresolved tests count conservatively."""
    for sex in (1, 2):
        fam = {r["metric"]: r for r in rows if r["sex"] == sex and r["metric"] not in SHARED}
        if not fam:
            continue
        # Simultaneous binomial bounds quantify simulation error only.
        values = [r["p"] if r["p"] is not None else 1.0 for r in fam.values()]
        limits = [
            (r["p"], r["p"])
            if r.get("exchange", {}).get("exact") and r["p"] is not None
            else binomtest(r["exceed"], r["draws"]).proportion_ci(
                confidence_level=1 - 0.05 / len(fam)
            )
            if r["p"] is not None
            else (1.0, 1.0)
            for r in fam.values()
        ]
        q = false_discovery_control(values, method="bh")
        mc = false_discovery_control(limits, axis=0, method="bh")
        for r, adj, ci in zip(fam.values(), q, mc, strict=True):
            r.update(q=float(adj), mc=ci.tolist(), predicts=bool(adj <= FDR))
        for r in rows:
            if r["sex"] == sex and r["metric"] in SHARED:
                original = fam[SHARED[r["metric"]]]
                r.update({key: original[key] for key in ["q", "mc", "predicts"]})


def summarize(rows):
    return {
        name: counts(rows, cond)
        for name, cond in [
            ("available", lambda r: True),
            ("answered", lambda r: r["p"] is not None),
            ("predictive", lambda r: r["predicts"]),
            ("consistent", lambda r: r["pass13"]),
        ]
    }


def assess(rows, reviews):
    bh(rows)
    passed = {ident(r) for r in rows if r["predicts"]}
    if passed != set(reviews):
        raise ValueError(f"Reconcile the Step 13 ledger for {sorted(passed ^ set(reviews))}")
    for r in rows:
        r.update(evaluate(r, reviews.get(ident(r))))
    return summarize(rows)


def fetch(path, mode, k, s):
    record = read_json(output_path(path, mode, k, s))
    assert (record["mode"], record["metric"], record["sex"]) == (mode, k, s)
    return record


def record(path, mode, k, s):
    r = fetch(path, mode, SHARED.get(k, k), s)
    study = {i: v for i, v in r.items() if i not in ("search", "mode", "raw_p")}
    extend(path, SHARED.get(k, k), s, study)
    from .rms import attach

    attach(path, SHARED.get(k, k), s, study)
    if study.get("maxima"):
        # Store the exact order statistics needed to audit ties and the
        # precision of the reference band. Retain all maxima for the example.
        samples = np.sort(study.pop("maxima"))
        before = study["draws"] - study["exceed"]
        study["bracket"] = [
            float(samples[before - 1]) if before else None,
            float(samples[before]) if before < len(samples) else None,
        ]
        if study["exchange"]["exact"]:
            study["critical_mc"] = [study["critical"]] * 2
        else:
            lo, hi = binom.interval(0.95, len(samples), 0.95)
            study["critical_mc"] = [
                float(np.sqrt(max(0.0, samples[int(i)])))
                for i in (max(lo - 1, 0), min(len(samples) - 1, hi))
            ]
        if (k, s) == (53, 1):
            study["maxima"] = samples.tolist()
    if k in SHARED:
        direct = fetch(path, mode, k, s)
        assert direct["n"] == r["n"] and direct["deaths"] == r["deaths"]
        study.update(metric=k, shared=SHARED[k])
    return study


def archive(summary, raw):
    """One compact array per duration. Anatomically identical inputs share one search."""
    data = {field: [] for field in FIELDS}
    for v in raw:
        for k in data:
            a = v[k]
            data[k].append(round(a, 11) if isinstance(a, float) else a)
    return {"metric": summary["metric"], "sex": summary["sex"], **data}


def seal():
    sources = [
        *CATALOGUE,
        RESULTS / "screening.json",
        REGISTER,
        REPEAT,
        FREEZE,
        EVIDENCE / "documents.jsonl",
        HERE / "source-access.json",
        HERE / "guidelines.py",
        HERE / "accessible.py",
        EVIDENCE / "cohort_notes.json",
        EVIDENCE / "files.json",
        RESULTS / "coverage.json",
        *[
            HERE.parent / "lwc" / (v + ".py")
            for v in (
                "measure",
                "catalogue",
                "methods",
                "age",
                "assays",
                "inputs",
                "backfill",
                "clinical",
                "splits",
                "cohorts",
                "legacy",
                "second",
                "source",
                "screen",
            )
        ],
    ]
    return dict(
        inputs={p.relative_to(HERE.parent).as_posix(): sha256(p) for p in sources},
        code=stamp(),
        procedure={
            p.name: sha256(p)
            for p in [
                HERE / f"{k}.py"
                for k in (
                    "results",
                    "estimate",
                    "curves",
                    "smoothing",
                    "resolution",
                    "extrapolation",
                    "rms_fit",
                    "rms",
                    "bounded",
                    "medical",
                    "implications",
                    "context",
                    "plain",
                    "review",
                    "passages",
                    "calibrate",
                    "example",
                    "audit",
                )
            ]
        },
        draws=DRAWS,
        seed=SEED,
        threshold=FDR,
    )


def assemble(path, dest):
    import json

    if read_json(path / "inputs.json") != stamp():
        raise ValueError("Wrong source version")
    dest.mkdir(exist_ok=True, parents=True)
    # The published control and the current hypothesis register must agree.
    old = baseline()
    keys = [ident(t) for t in seen_rows(availability())]
    assert set(keys) == set(old) and len(keys) == len(old)
    reviews, repeat = batches()
    rows = [record(path, "primary", k, s) for k, s in keys]
    for r in rows:
        match = old[ident(r)]
        if r["n"] != match["n"] or r["deaths"] != match["deaths"]:
            raise ValueError(f"Development sample changed for {ident(r)}")
    table = assess(rows, reviews)
    print(table, flush=True)
    write_json(
        dest / "screening.json",
        dict(through=13, **seal(), **table, agreement=agreement(reviews, repeat), tests=rows),
    )
    with (dest / "months.jsonl").open("w", encoding="utf8", newline="\n") as fd:
        for r in rows:
            if "shared" in r:
                continue
            a = fetch(path, "primary", *ident(r))
            series = archive(r, a.get("search", []))
            fd.write(json.dumps(series, separators=(",", ":"), allow_nan=False) + "\n")


def months():
    import json

    out = {}
    with (DATA / "months.jsonl").open(encoding="utf8") as fd:
        for row in fd:
            item = json.loads(row)
            assert ident(item) not in out
            out[ident(item)] = [
                dict(zip(FIELDS, q, strict=True))
                for q in zip(*(item[k] for k in FIELDS), strict=True)
            ]
    return out


if __name__ == "__main__":
    import argparse

    cli = argparse.ArgumentParser()
    cli.add_argument("working", type=Path)
    cli.add_argument("--out", type=Path, required=True)
    p = cli.parse_args()
    assemble(p.working, p.out)
