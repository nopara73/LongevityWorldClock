"""Rebuild the study into an isolated directory. Never overwrite the release files."""

import argparse
import math
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from .files import (
    DATA,
    EVIDENCE,
    RESULTS,
    ROOT,
    check,
    fetch,
    read_json,
    sha256,
    waveform_specs,
    write_json,
)


def difference(ref, other, location=""):
    """Return the first semantic difference, ignoring only numeric roundoff."""
    if isinstance(ref, dict) and isinstance(other, dict):
        if ref.keys() != other.keys():
            return f"{location} has different keys"
        for key in ref:
            diff = difference(ref[key], other[key], f"{location}/{key}")
            if diff:
                return diff
    elif isinstance(ref, list) and isinstance(other, list):
        if len(ref) != len(other):
            return f"{location} has a different length"
        for i, (a, b) in enumerate(zip(ref, other, strict=True)):
            diff = difference(a, b, f"{location}/{i}")
            if diff:
                return diff
    elif type(ref) is float and type(other) is float:
        if not math.isclose(ref, other, abs_tol=1e-7, rel_tol=1e-7):
            return f"{location}: {ref} vs {other}"
    elif type(ref) is not type(other) or ref != other:
        return f"{location}: {ref} vs {other}"
    return None


def comparable(file):
    """Check reference identity locally, then compare numerical results across platforms."""
    data = read_json(file)
    if file.name == "interpretation.json":
        if data.pop("years_lock", None) != sha256(file.with_name("years-lock.json")):
            raise ValueError("Subgroup checks do not belong to this reference")
    return data


def review(path, *, candidate=False):
    replica = path / "results"
    out = {}
    for file in sorted(RESULTS.glob("*.json")):
        target = replica / file.name
        if not target.exists():
            raise ValueError("Missing " + file.name)
        same = sha256(file) == sha256(target)
        problem = None
        if not same and file.name not in {"lock.json", "years-lock.json"}:
            problem = difference(comparable(file), comparable(target))
        out[file.name] = dict(exact=same, issue=problem)
    files = {i.name for i in replica.glob("*.json")}
    if candidate:
        for added in sorted(files - set(out)):
            out[added] = dict(exact=False, issue="New output")
    if not candidate and files != set(out):
        raise ValueError("Unexpected result files")
    write_json(path / "comparison.json", out)
    print(
        f"{sum(e['exact'] for e in out.values())} of {len(out)} output files match byte for byte."
    )
    for k, v in out.items():
        if v["issue"]:
            print(k, v["issue"])
    # The hash of a numerically equivalent file may differ. Each lock was
    # independently checked against the actual files in its own directory.
    return out


def candidate_inputs(prepared=None):
    """Allow a new ledger, never silent edits to the previous published fit."""
    from .catalogue import replay
    from .lock import verify_reference

    verify_reference()
    frozen = read_json(RESULTS / "lock.json")
    # Verify the complete prior locked result set under its own schema.
    # New and retired outputs are identified only in the isolated comparison.
    actual = {k: sha256(ROOT / k) for k in frozen if k.startswith("results/")}
    actual.update({p.relative_to(ROOT).as_posix(): sha256(p) for p in EVIDENCE.glob("*.json*")})

    for relative in ("research/results/screening.json", "studies/variation/step14.jsonl"):
        actual[relative] = sha256(ROOT / relative)

    def prior_result(data):
        return {k: v for k, v in data.items() if k.startswith("results/")}

    previous = prior_result(frozen)
    if prepared:
        for k, v in prepared["outputs"].items():
            previous["results/" + k] = v
    if prior_result(actual) != previous:
        raise ValueError("Results changed before development. Restore the last frozen fit.")
    replay()
    return {
        k: [frozen.get(k), actual.get(k)]
        for k in sorted(frozen.keys() | actual.keys())
        if frozen.get(k) != actual.get(k)
    }


def candidate_examples(dest):
    """Use the same fictional people across panels. Write only inside the replica."""
    fixed = read_json(ROOT / "examples" / "synthetic.json")
    for side in ("men", "women"):
        for family, prefix in (("primary", ""), ("common", "common-")):
            fields = read_json(dest / "results" / f"formula-{family}-{side}.json")["fields"]
            write_json(
                dest / "examples" / f"{prefix}{side}.json", {k: fixed[side][k] for k in fields}
            )


def run(
    offline=False,
    workers=2,
    exact=False,
    candidate=False,
    fresh=False,
    prepare=False,
    prepared=None,
):
    from research.verify import full_check
    from studies.variation import refresh

    from . import preparation, update
    from .lock import verify

    # The screen has a separate participant-level reproduction and two
    # recorded readings of the evidence. Validate it before reusing the result.
    if (
        prepare
        and (candidate or exact or prepared)
        or (prepared or fresh)
        and not (candidate or prepare)
    ):
        raise ValueError("Use --prepare separately, then --candidate with optional --prepared.")
    if exact and candidate:
        raise ValueError("Run exact verification separately after candidate review.")
    prior = update.previous() if (candidate or prepare) and not fresh else {}
    pre = preparation.load_prepared(prepared) if prepared else None
    if pre and not fresh:
        prior.update({k: pre[k] for k in ("preparation", "private", "availability")})
        prior.setdefault("outputs", {}).update(pre["outputs"])
    if not prepare:
        full_check()
        refresh.verify()
        if candidate:
            delta = candidate_inputs(pre)
        else:
            verify()
    measures, waves = preparation.cached(prior) if prior else (False, False)
    fetch(offline=offline, workers=workers, waveforms=not waves)
    work = Path(os.environ.get("LWC_RUNS", DATA.resolve() / "runs")).resolve()
    work.mkdir(exist_ok=True, parents=True)
    dest = Path(tempfile.mkdtemp(dir=work, prefix="study-"))
    if candidate:
        write_json(dest / "changed-inputs.json", delta)
        print("Revision for review in", dest, flush=True)
    elif prepare:
        print("Through data availability only in", dest, flush=True)
    else:
        print("Independent reproduction in", dest, flush=True)
    shutil.copytree(
        ROOT / "lwc", dest / "lwc", ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
    )
    shutil.copytree(EVIDENCE, dest / "evidence")
    shutil.copytree(ROOT / "provenance", dest / "provenance")
    (dest / "research" / "results").mkdir(parents=True)
    (dest / "results").mkdir()
    # Revalidate the two linked filters, including the ingredient tests, in
    # the isolated fit without copying participant data from other projects.
    for folder in ("research", "studies", "studies/variation"):
        (dest / folder).mkdir(parents=True, exist_ok=True)
        for path in (ROOT / folder).glob("*.py"):
            shutil.copyfile(path, dest / folder / path.name)
    for filename in (
        "results/screening.json",
        "research/results/screening.json",
        "research/release.json",
        "studies/variation/step14.jsonl",
        "studies/variation/retained-14.json",
        "studies/variation/repeat-inputs.json",
    ):
        shutil.copyfile(ROOT / filename, dest / filename)
    (dest / "examples").mkdir()
    for file in (ROOT / "examples").glob("*.json"):
        shutil.copyfile(file, dest / "examples" / file.name)
    store = dest / "data"
    raw = store / "raw"
    raw.mkdir(parents=True)
    # Never write through to a previous run or train in the publication directory.
    manifest = read_json(EVIDENCE / "files.json")
    if not waves:
        manifest.update(waveform_specs(DATA / "raw"))
    for file, spec in manifest.items():
        shutil.copyfile(DATA / "raw" / file, raw / file)
        check(raw / file, spec)
    if candidate or prepare:
        expected = {k: sha256(RESULTS / k) for k in preparation.SUMMARIES} if candidate else {}
        write_json(dest / "reused.json", dict(prior, measures=measures, expected=expected))
        preparation.copy_cache(dest, prior, measures, waves)
        for path in RESULTS.glob("*.json"):
            if prepare and path.name not in preparation.SUMMARIES:
                continue
            if path.name in prior.get("outputs", {}):
                shutil.copyfile(path, dest / "results" / path.name)
    env = dict(
        os.environ,
        PYTHONPATH=str(dest),
        LWC_DATA=str(store),
        PYTHONUTF8="1",
        OPENBLAS_NUM_THREADS="1",
        MKL_NUM_THREADS="1",
        OMP_NUM_THREADS="1",
        NUMEXPR_NUM_THREADS="1",
    )
    early = ["catalogue"]
    if not waves:
        early.append("waveform")
    if not measures:
        early.append("measure")
    early.append("preparation" if candidate or prepare else "age")
    downstream = (
        "eligibility",
        "train",
        "controls",
        "curvature",
        "lock",
        "audit",
        "participation",
        "reference",
        "interpretation",
        "age_checks",
    )
    if candidate:
        downstream = ("update",)
    if prepare:
        downstream = ()
    for step in [*early, *downstream]:
        args = [sys.executable, "-u", "-m", "lwc." + step]
        if step in ("waveform", "train", "controls", "curvature"):
            args.extend(("--workers", str(workers)))
        if step == "measure" and waves:
            args = [sys.executable, "-u", "-c", "from lwc.measure import prepare; prepare()"]
        if step == "update":
            args.extend(("--replica", str(workers)))
        if step == "lock":
            args.append("--freeze")
        label = "base catalogue before the source audit" if step == "catalogue" else step
        print("Running", label, flush=True)
        subprocess.run(args, env=env, cwd=dest, check=True)
    if prepare:
        print("Review the enrollment outputs in", dest / "prepared.json")
        return dest
    out = review(dest, candidate=candidate)
    if candidate:
        print("Candidate only. Check the study changes before promotion:", dest / "comparison.json")
        return dest
    if any(r["issue"] or (exact and not r["exact"]) for r in out.values()):
        raise SystemExit("Review the differences in " + str(dest / "comparison.json"))
    print("All checks passed. Comparison:", dest / "comparison.json")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument(
        "--candidate",
        action="store_true",
        help="Recompute affected calculations in isolation and compare with the prior release.",
    )
    parser.add_argument(
        "--prepare",
        action="store_true",
        help="Stop at data availability before updating the screen.",
    )
    parser.add_argument(
        "--prepared",
        type=Path,
        help="Reviewed --prepare replica. Set LWC_DATA to its data directory.",
    )
    parser.add_argument(
        "--fresh", action="store_true", help="Ignore prior receipts for an independent rerun."
    )
    parser.add_argument("--exact", action="store_true", help="Require byte identity")
    parser.add_argument("--workers", type=int, choices=range(1, 7), default=2)
    run(**vars(parser.parse_args()))
