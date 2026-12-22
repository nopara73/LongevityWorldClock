"""Rebuild the study into an isolated directory. Never overwrite the release files."""

import argparse
import math
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from .files import DATA, EVIDENCE, RESULTS, ROOT, fetch, read_json, sha256, write_json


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


def review(path):
    replica = path / "results"
    out = {}
    for file in sorted(RESULTS.glob("*.json")):
        target = replica / file.name
        if not target.exists():
            raise ValueError("Missing " + file.name)
        same = sha256(file) == sha256(target)
        problem = None
        if not same and file.name not in {"lock.json", "years-lock.json"}:
            problem = difference(read_json(file), read_json(target))
        out[file.name] = dict(exact=same, issue=problem)
    if {i.name for i in replica.glob("*.json")} != set(out):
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


def run(offline=False, workers=2, exact=False):
    from .lock import verify

    verify()
    fetch(offline=offline, workers=workers)
    work = DATA.resolve() / "runs"
    work.mkdir(exist_ok=True, parents=True)
    dest = Path(tempfile.mkdtemp(dir=work, prefix="study-"))
    print("Independent reproduction in", dest, flush=True)
    shutil.copytree(
        ROOT / "lwc", dest / "lwc", ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
    )
    shutil.copytree(EVIDENCE, dest / "evidence")
    (dest / "examples").mkdir()
    for side in ("men", "women"):
        file = ROOT / "examples" / f"{side}.json"
        shutil.copyfile(file, dest / "examples" / file.name)
    store = dest / "data"
    raw = store / "raw"
    raw.mkdir(parents=True)
    # Make private copies to avoid modifying existing local data or reusing caches.
    for file in read_json(EVIDENCE / "files.json"):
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
        "measure",
        "age",
        "phases",
        "screen",
        "train",
        "controls",
        "curvature",
        "lock",
        "audit",
        "participation",
        "supplement",
        "grip",
        "reference",
        "known_shapes",
    ):
        args = [sys.executable, "-u", "-m", "lwc." + step]
        if step in ("age", "train", "controls", "curvature", "known_shapes"):
            args.extend(("--workers", str(workers)))
        if step == "lock":
            args.append("--freeze")
        print("Running", step, flush=True)
        subprocess.run(args, env=env, cwd=dest, check=True)
    out = review(dest)
    if any(r["issue"] or (exact and not r["exact"]) for r in out.values()):
        raise SystemExit("Review the differences in " + str(dest / "comparison.json"))
    print("All checks passed. Comparison:", dest / "comparison.json")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--exact", action="store_true", help="Require byte identity")
    parser.add_argument("--workers", type=int, choices=range(1, 7), default=2)
    run(**vars(parser.parse_args()))
