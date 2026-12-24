"""Rebuild the study into an isolated directory. Never overwrite the release files."""

import argparse
import math
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from .catalogue import SET_ASIDE, SOURCE_SPAN
from .files import (
    DATA,
    EVIDENCE,
    RESULTS,
    ROOT,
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


def review(path, *, candidate=False, sensitivity=False):
    replica = path / "results"
    out = {}
    for file in sorted(RESULTS.glob("*.json")):
        target = replica / file.name
        if not target.exists():
            if sensitivity and file.name in {
                "known-shapes.json",
                "turn-checks.json",
                "interpretation.json",
            }:
                continue
            if candidate and file.name in {"profiles.json", "phases.json"}:
                out[file.name] = dict(exact=False, issue="Retired age-trajectory analysis")
                continue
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


def candidate_inputs():
    """Allow a new ledger, never silent edits to the previous published fit."""
    from .catalogue import replay
    from .lock import verify_reference

    verify_reference()
    frozen = read_json(RESULTS / "lock.json")
    # Verify the complete prior locked result set under its own schema.
    # New and retired outputs are identified only in the isolated comparison.
    actual = {k: sha256(ROOT / k) for k in frozen if k.startswith("results/")}
    actual.update({p.relative_to(ROOT).as_posix(): sha256(p) for p in EVIDENCE.glob("*.json*")})

    def prior_result(data):
        return {k: v for k, v in data.items() if k.startswith("results/")}

    if prior_result(actual) != prior_result(frozen):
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
        fields = read_json(dest / "results" / f"formula-primary-{side}.json")["fields"]
        write_json(dest / "examples" / f"{side}.json", {k: fixed[side][k] for k in fields})


def run(
    offline=False,
    workers=2,
    exact=False,
    candidate=False,
    without_additions=False,
    without_clinical=False,
):
    from .lock import verify

    sensitivity = without_additions or without_clinical
    if without_additions and without_clinical:
        raise ValueError("Change only one study condition in each sensitivity analysis")
    if sensitivity and not candidate:
        raise ValueError("The source sensitivity is an isolated --candidate, never a release fit.")
    if candidate:
        if exact:
            raise ValueError("Run exact verification separately after candidate review.")
        delta = candidate_inputs()
    else:
        verify()
    fetch(offline=offline, workers=workers)
    work = Path(os.environ.get("LWC_RUNS", DATA.resolve() / "runs")).resolve()
    work.mkdir(exist_ok=True, parents=True)
    dest = Path(tempfile.mkdtemp(dir=work, prefix="study-"))
    if candidate:
        write_json(dest / "changed-inputs.json", delta)
        print("Revision for review in", dest, flush=True)
    else:
        print("Independent reproduction in", dest, flush=True)
    shutil.copytree(
        ROOT / "lwc", dest / "lwc", ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
    )
    shutil.copytree(EVIDENCE, dest / "evidence")
    shutil.copytree(ROOT / "provenance", dest / "provenance")
    if without_additions:
        # Set aside one pre-specified group of recorded uses
        # for this additional fit, clearly marked in both its inputs and its lock.
        write_json(dest / "evidence" / "sensitivity.json", {"set_aside": list(SET_ASIDE)})
    if without_clinical:
        write_json(dest / "evidence" / "sensitivity.json", {"omit_clinical": True})
    (dest / "examples").mkdir()
    for side in ("men", "women"):
        file = ROOT / "examples" / f"{side}.json"
        shutil.copyfile(file, dest / "examples" / file.name)
    store = dest / "data"
    raw = store / "raw"
    raw.mkdir(parents=True)
    # Make private copies to avoid modifying existing local data or reusing caches.
    for file in [*read_json(EVIDENCE / "files.json"), *waveform_specs(DATA / "raw")]:
        shutil.copyfile(DATA / "raw" / file, raw / file)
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
    for step in (
        "catalogue",
        "waveform",
        "measure",
        "age",
        "screen",
        "medical",
        "train",
        "controls",
        "curvature",
        "lock",
        "audit",
        "participation",
        "robustness",
        "supplement",
        "grip",
        "reference",
        "interpretation",
        "known_shapes",
        "turn_checks",
    ):
        # Sensitivities refit both clocks, including validation and the year
        # conversion. Descriptive and synthetic checks use the primary fit.
        if sensitivity and step in ("interpretation", "known_shapes", "turn_checks"):
            continue
        args = [sys.executable, "-u", "-m", "lwc." + step]
        if step in (
            "waveform",
            "screen",
            "train",
            "controls",
            "curvature",
            "known_shapes",
            "turn_checks",
        ):
            args.extend(("--workers", str(workers)))
        if step == "reference" and candidate:
            candidate_examples(dest)
        if step == "lock":
            args.append("--freeze")
        print("Running", step, flush=True)
        subprocess.run(args, env=env, cwd=dest, check=True)
    out = review(dest, candidate=candidate, sensitivity=sensitivity)
    if candidate:
        if sensitivity:
            print("Sensitivity analysis only. Never promote this fit.", dest)
            return
        print("Candidate only. Check the study changes before promotion:", dest / "comparison.json")
        return
    if any(r["issue"] or (exact and not r["exact"]) for r in out.values()):
        raise SystemExit("Review the differences in " + str(dest / "comparison.json"))
    print("All checks passed. Comparison:", dest / "comparison.json")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument(
        "--candidate",
        action="store_true",
        help="Refit in isolation after an evidence revision. Review all differences.",
    )
    parser.add_argument(
        "--without-additions",
        action="store_true",
        help=f"With --candidate only, remove the recorded uses from documents {SOURCE_SPAN}.",
    )
    parser.add_argument(
        "--without-clinical",
        action="store_true",
        help="With --candidate only, rebuild without the patient cohorts from Step 11 onward.",
    )
    parser.add_argument("--exact", action="store_true", help="Require byte identity")
    parser.add_argument("--workers", type=int, choices=range(1, 7), default=2)
    run(**vars(parser.parse_args()))
