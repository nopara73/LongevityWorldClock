"""Hash the fixed inputs, budgets and coefficients before evaluating holdouts.

The lock is an integrity check on a published fit. It cannot prove who has
previously seen the source surveys. Regenerate in a disposable reproduction.
"""

import argparse

from .files import EVIDENCE, RESULTS, ROOT, read_json, sha256, write_json


def inputs():
    output_names = [
        "coverage.json",
        "screen.json",
        "availability.json",
        "profiles.json",
        "phases.json",
        "screening.json",
        "selection.json",
        "controls.json",
        "tuning.json",
    ]
    for side in ("men", "women"):
        output_names.extend([f"factors-{side}.json", f"hidden-{side}.json"])
        for kind in ("primary", "common", "sensitivity"):
            output_names.append(f"path-{kind}-{side}.json")
            if kind != "sensitivity":
                output_names.append(f"formula-{kind}-{side}.json")
    files = sorted(EVIDENCE.glob("*.json*")) + [RESULTS / f for f in output_names]
    return {f.relative_to(ROOT).as_posix(): sha256(f) for f in files}


def verify():
    lock = read_json(RESULTS / "lock.json")
    if lock != inputs():
        raise ValueError("Inputs or formula changed. Rerun development and check its consequences.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--freeze", action="store_true", help="Explicitly record a new analysis boundary"
    )
    if p.parse_args().freeze:
        write_json(RESULTS / "lock.json", inputs())
    verify()
    print("Frozen study inputs and fitted parameters verified.")
