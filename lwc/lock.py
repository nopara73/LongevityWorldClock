"""Hash the fixed inputs, budgets and coefficients before evaluating holdouts.

The lock is an integrity check on a published fit. It cannot prove who has
previously seen the source surveys. Regenerate in a disposable reproduction.
"""

import argparse

from .files import EVIDENCE, RESULTS, ROOT, read_json, sha256, write_json


def inputs():
    output_names = [
        "coverage.json",
        "methods.json",
        "screen.json",
        "availability.json",
        "ecg.json",
        "eligibility.json",
        "age-adjustment.json",
        "screening.json",
        "selection.json",
        "controls.json",
        "tuning.json",
    ]
    for side in ("men", "women"):
        output_names.extend(
            f"{label}-{side}.json" for label in ("factors", "hidden", "formula-shared", "curvature")
        )
        for kind in ("primary", "common", "sensitivity"):
            output_names.append(f"path-{kind}-{side}.json")
            if kind != "sensitivity":
                output_names.append(f"formula-{kind}-{side}.json")
    files = sorted(EVIDENCE.glob("*.json*")) + [RESULTS / f for f in output_names]
    files += [
        ROOT / "research" / "results" / "screening.json",
        ROOT / "studies" / "variation" / "step14.jsonl",
    ]
    return {f.relative_to(ROOT).as_posix(): sha256(f) for f in files}


def verify():
    lock = read_json(RESULTS / "lock.json")
    if lock != inputs():
        raise ValueError("Inputs or formula changed. Rerun development and check its consequences.")


def reference_hashes():
    """Seal the later reference without modifying the original development lock."""
    names = (
        "lock.json",
        "formula-primary-men.json",
        "formula-primary-women.json",
        "years-men.json",
        "years-women.json",
        "years-shared-men.json",
        "years-shared-women.json",
        "reference.json",
    )
    return {name: sha256(RESULTS / name) for name in names}


def verify_reference():
    if read_json(RESULTS / "years-lock.json") != reference_hashes():
        raise ValueError("Reference or equation changed. Reproduce the age analysis.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--freeze", action="store_true", help="Explicitly record a new analysis boundary"
    )
    if p.parse_args().freeze:
        from .eligibility import verify as verify_panels

        verify_panels()
        write_json(RESULTS / "lock.json", inputs())
    verify()
    print("Frozen study inputs and fitted parameters verified.")
