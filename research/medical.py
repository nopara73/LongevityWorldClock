"""Step 13. Show what the data support and replay the recorded model review.

The comparisons describe the evidence. They do not vote on medical plausibility.
The judgment for each sex and biomarker is tied to its own selected curve.
"""

import hashlib
import json
from pathlib import Path

import numpy as np

from .implications import implications, shape
from .review import CHOICES, FREEZE, PASS, expand, on_curve, plan

VERDICTS = {"opposite": "Opposed", "aligned": "Supported in part", "silent": "No direction found"}
ICON = {"opposite": "❌", "aligned": "✅", "silent": "–"}
REGISTER = Path(__file__).with_name("judgments.jsonl")
REPEAT = REGISTER.with_name("repeat.jsonl")


def judgments(path=REGISTER):
    reviews = {}
    # Superseded protocols are provenance, never an answer bank.
    archive = REGISTER.parents[1] / "provenance"
    receipts = {
        json.loads(line)["receipt"]
        for file in archive.glob("superseded-step-13-*.jsonl")
        for line in file.read_text(encoding="utf8").splitlines()
    }
    used = set()
    for line in path.read_text(encoding="utf8").splitlines():
        row = json.loads(line)
        k = row["metric"]
        if k in used:
            raise ValueError(f"Duplicate review for biomarker {k}")
        if row["receipt"] in receipts:
            raise ValueError("Reused model response")
        receipts.add(row["receipt"])
        used.add(k)
        for s, individual in expand(row).items():
            reviews[k, s] = individual
    if len({x["batch"]["resolved_model"] or x["batch"]["model"] for x in reviews.values()}) != 1:
        raise ValueError("Require the same review model for all cases")
    return reviews


def agreement(primary, repeat):
    """Count each eligible sex-specific verdict once, including a change between silence and support."""
    if set(primary) != set(repeat):
        raise ValueError(f"Missing or extra repeat cases: {set(primary) ^ set(repeat)}")
    result = {}
    for label, s in (("overall", None), ("men", 1), ("women", 2)):
        compared = sorted(k for k in primary if s is None or k[1] == s)
        pairs = [(primary[k]["judgment"], repeat[k]["judgment"]) for k in compared]
        different = [list(k) for k, (a, b) in zip(compared, pairs, strict=True) if a != b]
        changed = [
            list(k) for k, (a, b) in zip(compared, pairs, strict=True) if (a in PASS) != (b in PASS)
        ]
        result[label] = dict(
            total=len(pairs),
            same_verdict=len(pairs) - len(different),
            same_decision=len(pairs) - len(changed),
            different=different,
            changed=changed,
            table={a: {b: pairs.count((a, b)) for b in CHOICES} for a in CHOICES},
        )
    return result


def check_batches(primary, repeat, lock):
    """Both independent runs must match the same frozen inputs and use different responses."""
    if set(primary) != set(repeat):
        raise ValueError(f"Missing or extra repeat cases: {set(primary) ^ set(repeat)}")
    receipts = set()
    for results in (primary, repeat):
        by_marker = {k: v["batch"] for (k, _), v in results.items()}
        if plan(by_marker.values()) != lock:
            raise ValueError("Wrong prompt set, policy or model")
        keys = {(k, c["sex"]) for k, r in by_marker.items() for c in r["cases"]}
        if keys != set(results):
            raise ValueError("Missing or extra verdicts in a response")
        for k, record in by_marker.items():
            if record["receipt"] in receipts:
                raise ValueError("Reused model response between passes")
            receipts.add(record["receipt"])
            for s, v in expand(record).items():
                if v != results[k, s]:
                    raise ValueError("Mismatched answer")
    for k, v in primary.items():
        if v["batch"].get("transport") != repeat[k]["batch"].get("transport") or any(
            v["batch"][f] != repeat[k]["batch"][f] for f in ("request_sha256", "cases", "input")
        ):
            raise ValueError("Repeat record has different prompts or context")


def batches():
    primary, repeat = judgments(), judgments(REPEAT)
    check_batches(primary, repeat, json.loads(FREEZE.read_text(encoding="utf8")))
    return primary, repeat


def signature(result):
    """Bind the judgment to the reviewed fit without hashing insignificant last digits."""
    m, w = result["model"], result["winning"]
    args = [
        result["metric"],
        result["sex"],
        w["month"],
        w["n"],
        w["deaths"],
        result["critical"],
        *m["cuts"],
        *m.get("coef", []),
        *np.ravel(m.get("covariance", [])),
        *m.get("age_knots", []),
        *m.get("age_marker", []),
    ]
    if "smooth" in m:
        fit = m["smooth"]
        args.extend(
            [
                fit["multiplier"],
                fit["penalty"],
                *fit["x"],
                *fit["y"],
                *fit["slope"],
                *fit["nodes"],
                *fit["pilot"],
                *np.ravel(fit["factor"]),
            ]
        )
    return hashlib.sha256(" ".join(format(v, ".8g") for v in args).encode()).hexdigest()


def support(case):
    """Which of the numerical comparisons in the evidence exclude zero?"""
    return tuple(int(lo > 0) - int(hi < 0) for _, _, _, lo, hi in case["comparisons"])


def evaluate(result, review):
    key = result["metric"], result["sex"]
    if not result["predicts"]:
        if review is not None:
            raise ValueError(f"Unexpected judgment for {key}")
        return dict(
            pass13=False,
            decision="No estimate at Step 12." if result["p"] is None else "Didn’t pass Step 12.",
        )
    if not review or (review["metric"], review["sex"]) != key:
        raise ValueError(f"Missing sex-specific review of {key}")
    model = result["model"]
    info = shape(model)
    evidence = implications(result, review["context"])
    expected = on_curve(result, review["context"])
    if any(review.get(k) != v for k, v in expected.items()):
        raise ValueError(f"Changed evidence for {key} requires fresh judgment")
    if expand(review["batch"]).get(key[1]) != review:
        raise ValueError(f"Changed response for {key}")
    # Recheck what the uncertainty bounds resolve, never alter the judgment.
    if "smooth" in model:
        variants = [
            dict(result, model=dict(model, sensitivity=c)) for c in model["smooth"]["multiplier_mc"]
        ]
    else:
        variants = [dict(result, critical=c) for c in result.get("critical_mc", [])]
    flags = [support(implications(variant, review["context"])) for variant in variants]
    return dict(
        **info,
        pass13=review["judgment"] in PASS,
        recommendation=review["source"]["doc"] if review["source"] else None,
        judgment=review["judgment"],
        decision=review["reason"],
        borderline=any(s != support(evidence) for s in flags),
    )
