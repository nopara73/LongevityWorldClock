"""Compare frozen releases and full sensitivity reruns without exporting any records."""

import argparse
import json
from collections import Counter
from pathlib import Path

from .age import counts
from .catalogue import CRITERIA, GATES, POSITION
from .compare_access import (
    ACCESS_ONLY,
    BEFORE,
    BEFORE_STATE,
    BEFORE_STATE_LOCK,
    CLINICAL_CONTROL,
    GUIDELINES97,
    GUIDELINES97_LOCK,
    SOURCE_CONTROL,
)
from .compare_access import run as paired
from .files import RESULTS, ROOT, read_json, sha256, write_json
from .inputs import bill
from .lock import verify, verify_reference
from .score import evaluate
from .years import Scale


def result_at(folder, stem):
    return read_json(folder / f"{stem}.json")


def observed_score(group):
    return dict(
        n=group["n"],
        deaths=group["deaths"],
        pairs=group["pairs"],
        c=group["estimates"].get("small"),
        retained=group.get("retained"),
    )


def cases(folder, side):
    """Identical inputs from the fixed, synthetic profile, even across panel sizes."""
    model = result_at(folder, "formula-primary-" + side)
    data = result_at(folder, "years-" + side)
    scale = Scale(data["first_tick"], data["ticks_per_score"], data["slope"], tuple(data["years"]))
    raw = read_json(ROOT / "examples" / "synthetic.json")[side]
    case = {k: raw[k] for k in model["fields"]}
    z = evaluate(model, case)
    return dict(readings=case, score=z["score"], years=scale(z["score"]), outside=z["extrapolated"])


def summary(folder):
    seal = result_at(folder, "years-lock")
    for key, digest in seal.items():
        if sha256(folder / key) != digest:
            raise ValueError("The calibration is for a different model")
    for key, digest in result_at(folder, "lock").items():
        if sha256(folder.parent / key) != digest:
            raise ValueError(f"Unexpected evidence or score {key}")
    screen = result_at(folder, "screen")
    decisions = result_at(folder, "screening")
    out = dict(
        lock=sha256(folder / "lock.json"),
        counts=screen["rounds"],
        raw=screen["raw"],
        family_rows=screen["family_rows"],
        reviewed=screen["ids"],
        linked=sum(q["linked"] for q in result_at(folder, "coverage")["waves"]),
        finalists={},
        age_inclusion=(folder / "phases.json").exists(),
    )
    if out["age_inclusion"]:
        q = result_at(folder, "phases")["summary"]
        out["sex"] = [q["r8"], q["r9"], q["r10"], decisions["summary"]]
    else:
        available = result_at(folder, "availability")
        out["with_linkage"] = sorted(
            r["metric"] for r in available if any(q["available"] for q in r["by_sex"])
        )
        out["sex"] = [
            counts(
                [r for t in available for r in t["by_sex"]],
                lambda r: r["available"],
            ),
            result_at(folder, "mortality")["summary"],
            decisions["summary"],
        ]
    for j, s in enumerate(("men", "women"), 1):
        out["finalists"][s] = sorted(
            e["metric"] for e in decisions["tests"] if e["pass"] and e["sex"] == j
        )
        path = result_at(folder, "path-primary-" + s)
        m = result_at(folder, "formula-primary-" + s)
        ev = result_at(folder, "audit-" + s)
        if m["fields"] != bill([term["metric"] for term in m["terms"]]):
            raise ValueError("Formula measurement definitions changed")
        d = dict(
            equation=seal[f"formula-primary-{s}.json"],
            scale=seal[f"years-{s}.json"],
            ids=[t["metric"] for t in m["terms"]],
            fields=m["fields"],
            example=cases(folder, s),
            training=path["thresholds"],
            development=path["oof"],
            full=path["full_oof"],
            whole=path["panels"]["full"]["fields"],
            pool=path["panels"]["full"]["ids"],
        )
        for split in ("audit", "later"):
            d[split] = {key: observed_score(ev[split][key]) for key in ("all", "measured")}
        out[s] = d
    return out


def early(folder):
    def lines(name):
        with (folder / "evidence" / (name + ".jsonl")).open(encoding="utf8") as f:
            return [json.loads(x) for x in f]

    votes = lines("decisions")
    gates = result_at(folder / "results", "screen")["criteria"][2:]
    if gates not in (
        list(GATES),
        [g for g in GATES if g not in ("personal_history", "progression")],
    ):
        raise ValueError("Unknown order of assessment")
    inv = lines("inventory")
    stage = [[x["raw"] for x in inv if "family" not in x]] + [
        sorted(r["metric"] for r in votes if gate in r) for gate in gates
    ]
    stage.append(result_at(folder / "results", "screen")["ids"])
    if list(map(len, stage)) != result_at(folder / "results", "screen")["rounds"]:
        raise ValueError("Earlier screening members do not match counts")
    return list(map(set, stage))


def aligned(stages):
    """Match criteria by identity. There is no prior count for either new step."""
    if len(stages) == POSITION["data"]:
        return stages
    if len(stages) != POSITION["data"] - 2:
        raise ValueError("Cannot align criteria")
    return [*stages[:3], None, None, *stages[3:]]


def differences(prior, current):
    """Compare matched criteria. A new test has no prior survivor list."""
    return [
        None if a is None else dict(added=sorted(b - a), removed=sorted(a - b))
        for a, b in zip(aligned(prior), current, strict=True)
    ]


def prior_dispositions(previous, current):
    """Trace each current history or progression exclusion to its former outcome."""
    before = aligned(early(previous))
    linked = {
        row["metric"]
        for row in result_at(previous / "results", "availability")
        if any(sex["available"] for sex in row["by_sex"])
    }
    tests = result_at(previous / "results", "screening")["tests"]
    if linked != {t["metric"] for t in tests}:
        raise ValueError("Prior mortality screen disagrees with linkage")
    before.extend(
        [
            linked,
            {t["metric"] for t in tests if t["predicts"]},
            {t["metric"] for t in tests if t["pass"]},
        ]
    )
    stopped = current[POSITION["age"]] - current[POSITION["progression"]]
    return {
        str(k): next(
            (
                CRITERIA[i]
                for i, group in enumerate(before)
                if i and group is not None and k not in group
            ),
            "finalist",
        )
        if k in before[1]
        else "new"
        for k in sorted(stopped)
    }


def compare(baseline, access, clinical, documents, guidelines97, previous):
    verify()
    verify_reference()
    table = {"current": summary(RESULTS)}
    for key, root, edition in [
        ("baseline", baseline, BEFORE),
        ("access", access, ACCESS_ONLY),
        ("guidelines97", guidelines97, GUIDELINES97),
        ("previous", previous, BEFORE_STATE),
        ("community", clinical, CLINICAL_CONTROL),
        ("documents", documents, SOURCE_CONTROL),
    ]:
        delta = paired(root)
        if delta["prior"] != edition:
            raise ValueError(f"Wrong comparison for {key}")
        record = summary(root / "results")
        table[key] = {**record, "edition": edition, "paired": delta}
    current = early(ROOT)
    table["changes"] = differences(early(baseline), current)
    table["from_previous"] = differences(early(previous), current)
    table["prior_dispositions"] = prior_dispositions(previous, current)
    if table["changes"][0]["removed"]:
        raise ValueError("Missing historical entries")
    # Backfill and historical exclusions have already been reconciled by the catalogue.
    d = Counter(r["resolution"] for r in read_rechecks(ROOT))
    table["rechecks"] = dict(sorted(d.items()))
    validate(table)
    return table


def validate(table, *, archived=False):
    """Guard the labels, measurement counts and denominators in release comparisons."""
    from math import isclose

    from .catalogue import SET_ASIDE, lookup
    from .compare_access import ACCESS_LOCK, BEFORE_LOCK
    from .reproduce import difference

    now = table["current"]
    if archived:
        path = ROOT / "provenance" / "edition-comparison.json"
        if sha256(path) != "a23c849471761b8b06837e54a0ccd82ca0e9c61884a2f12868e763bef9f97390":
            raise ValueError("Archived v2026-12-25.5 comparison changed")
        reference = read_json(path)["current"]
    else:
        reference = summary(RESULTS)
    discrepancy = difference(now, reference)
    if discrepancy:
        raise ValueError(f"Regenerate the comparison for this release: {discrepancy}")
    old = table["baseline"]
    if old["lock"] != BEFORE_LOCK or table["access"]["lock"] != ACCESS_LOCK:
        raise ValueError("Historical editions changed")
    if table["guidelines97"]["lock"] != GUIDELINES97_LOCK:
        raise ValueError("Wrong comparison with the 97-source edition")
    if table["previous"]["lock"] != BEFORE_STATE_LOCK:
        raise ValueError("Previous edition changed")
    stages = early(ROOT)
    uses = lookup("recognition")
    if archived:
        # Replay former aliases without changing the original inventory rows.
        aliases = read_json(ROOT / "provenance/estimator-aliases.json")["former_aliases"]
        separated = {r["metric"] for r in aliases if r["decision"] == "retain"}
        if not separated <= stages[1]:
            raise ValueError("Unrecognized estimate in the alias history")
        for step in stages[1:]:
            step.difference_update(separated)
        # Reverse each narrowing only for the historical comparison.
        access = read_json(ROOT / "provenance/access-screen.json")
        rows = {r["metric"]: r for r in access["prior_ledger"]}
        if not rows.keys() <= stages[POSITION["change"]] - stages[POSITION["access"]]:
            raise ValueError("Archived output review no longer matches the access ledger")
        stages[POSITION["access"]].update(rows)
        stages[POSITION["recognition"]].update(k for k, row in rows.items() if "review" in row)
        stages[-1].update(r["metric"] for r in access["availability"])
        uses.update((r["metric"], r) for r in access["recognition"])

        snapshot = read_json(ROOT / "provenance/sleep-screen.json")
        original = {r["metric"]: r for r in snapshot["prior_ledger"]}
        if not original.keys() <= stages[POSITION["progression"]] - stages[POSITION["behavior"]]:
            raise ValueError("Sleep revision no longer matches the Step 6 ledger")
        for gate in ("behavior", "change", "access", "recognition"):
            i = POSITION[gate]
            stages[i].update(k for k, row in original.items() if CRITERIA[i + 1] in row)
        stages[-1].update(r["metric"] for r in snapshot["availability"])
        uses.update((r["metric"], r) for r in snapshot["recognition"])
        if list(map(len, stages)) != now["counts"] or sorted(stages[-1]) != now["reviewed"]:
            raise ValueError("Archived screening disagrees with the original sleep records")
    for key, source in [("changes", "baseline"), ("from_previous", "previous")]:
        for step, (d, kept, n) in enumerate(
            zip(table[key], stages, aligned(table[source]["counts"]), strict=True), 1
        ):
            if n is None and d is None:
                continue
            if n is None or d is None:
                raise ValueError(f"Unmatched criterion at Step {step}")
            added, removed = set(d["added"]), set(d["removed"])
            if (
                len(kept) - len(added) + len(removed) != n
                or not added <= kept
                or removed & kept
                or sorted(added) != d["added"]
                or sorted(removed) != d["removed"]
            ):
                raise ValueError(f"Edition change at Step {step} conflicts with the actual lists")
    if table["rechecks"] != dict(Counter(r["resolution"] for r in read_rechecks(ROOT))):
        raise ValueError("Historical rechecks changed")
    stopped = stages[POSITION["age"]] - stages[POSITION["progression"]]
    outcomes = {int(k): value for k, value in table["prior_dispositions"].items()}
    prior = table["previous"]
    if (
        outcomes.keys() != stopped
        or not set(outcomes.values()) <= {"new", "finalist", *CRITERIA[POSITION["behavior"] :]}
        or {k for k, v in outcomes.items() if v == "new"}
        != stopped & set(table["from_previous"][1]["added"])
        or {k for k, v in outcomes.items() if v in ("mortality", "consistency", "finalist")}
        != stopped & set(prior["with_linkage"])
        or {k for k, v in outcomes.items() if v == "finalist"}
        != stopped & set().union(*prior["finalists"].values())
    ):
        raise ValueError("Reconcile history and progression against the preceding edition")
    rec = POSITION["recognition"]
    set_aside = {k for k in stages[rec] if uses[k]["doc"] in SET_ASIDE}
    if (
        table["community"]["counts"] != now["counts"]
        or table["community"]["reviewed"] != now["reviewed"]
        or table["documents"]["counts"]
        != now["counts"][:rec] + [len(group - set_aside) for group in stages[rec:]]
        or table["documents"]["reviewed"] != sorted(stages[-1] - set_aside)
    ):
        raise ValueError("Sensitivity runs changed unrelated screening decisions")

    for alt in (now, table["documents"], table["community"]):
        linked = alt["with_linkage"]
        if (
            len(linked) != alt["sex"][0]["either"]
            or sorted(set(linked)) != linked
            or not set(linked) <= set(alt["reviewed"]) & set(now["with_linkage"])
            or not set(alt["finalists"]["men"] + alt["finalists"]["women"]) <= set(linked)
        ):
            raise ValueError("Check linked records and survivor lists")
    if (
        table["documents"]["linked"] != now["linked"]
        or table["community"]["linked"] >= now["linked"]
    ):
        raise ValueError("Check which cohorts contributed participants")
    profiles = read_json(ROOT / "examples" / "synthetic.json")
    for key, label in (
        ("baseline", BEFORE),
        ("access", ACCESS_ONLY),
        ("guidelines97", GUIDELINES97),
        ("previous", BEFORE_STATE),
        ("community", CLINICAL_CONTROL),
        ("documents", SOURCE_CONTROL),
    ):
        other = table[key]
        delta = other["paired"]
        if (
            other["edition"] != label
            or delta["prior"] != label
            or delta["prior_lock"] != other["lock"]
            or delta["current_lock"] != now["lock"]
            or now["lock"] == other["lock"]
        ):
            raise ValueError(f"Inconsistent edition for {key}")
        men, women = map(set, (other["finalists"]["men"], other["finalists"]["women"]))
        if other["sex"][-1] != dict(
            men=len(men), women=len(women), both=len(men & women), either=len(men | women)
        ):
            raise ValueError(f"Finalist counts do not match in {key}")
        for side in ("men", "women"):
            fit = other[side]
            if fit["example"]["readings"] != {k: profiles[side][k] for k in fit["fields"]} or fit[
                "fields"
            ] != bill(fit["ids"]):
                raise ValueError(f"Different measurements in {key} example for {side}")
            for part in ("audit", "later"):
                block = delta[side][part]
                shared = block["all"]
                c = {k: v["c"] for k, v in shared["estimates"].items()}
                d = shared["deltas"]["current-prior"]
                if not (
                    isclose(c["current"] - c["prior"], d["diff"], abs_tol=1e-10)
                    and d["lo"] <= d["diff"] <= d["hi"]
                ):
                    raise ValueError(f"Inconsistent paired difference in {key}, {side}, {part}")
                for arm, record in (("prior", other), ("current", now)):
                    full = record[side][part]["all"]
                    if (
                        shared["n"] + block[arm + "_excluded"] != full["n"]
                        or shared["pairs"] > full["pairs"]
                        or shared["deaths"] > full["deaths"]
                        or block["both_measured"]["n"] > record[side][part]["measured"]["n"]
                    ):
                        raise ValueError(f"Invalid overlap in {key}, {side}, {part}")
                    if shared["n"] == full["n"] and (
                        shared["pairs"] != full["pairs"]
                        or not isclose(c[arm], full["c"]["c"], abs_tol=1e-9)
                    ):
                        raise ValueError("Paired and standalone C disagree for the same people")


def read_rechecks(root):
    with (root / "evidence" / "reconciliation.jsonl").open(encoding="utf-8") as f:
        return [r for r in map(json.loads, f) if r["review"] == "Recheck"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("baseline", "access", "clinical", "documents", "guidelines97", "previous"):
        parser.add_argument(key, type=Path)
    parser.add_argument(
        "--output", type=Path, default=ROOT / "provenance" / "edition-comparison.json"
    )
    args = vars(parser.parse_args())
    target = args.pop("output")
    write_json(target, compare(**args))
