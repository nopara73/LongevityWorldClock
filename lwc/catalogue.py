"""Replay the human evidence decisions. A missing judgement is never a positive vote."""

import hashlib
import json
from collections import Counter

from .backfill import check
from .consumer import check_routes
from .files import EVIDENCE, RESULTS, lines, read_json, write_json
from .grouped import Grouped
from .methods import identity_map


def indexed(rows, key="metric"):
    result = {}
    for row in rows:
        k = row[key]
        if k in result:
            raise ValueError(f"Duplicate {key} {k}")
        result[k] = row
    return result


def lookup(name):
    return indexed(lines(name))


# Step n occupies position n - 1 in the sequence. The column order in a
# JSON object cannot advance a candidate. Only this order drives the replay.
GATES = (
    "age",
    "personal_history",
    "progression",
    "behavior",
    "change",
    "access",
    "recognition",
    "review",
)
CRITERIA = ("inventory", "definition", *GATES, "data", "mortality", "consistency")


# Positions in the public screening ledger. The human numbering starts at one.
POSITION = {gate: index for index, gate in enumerate(CRITERIA)}


# Freeze both the identity and the scope of each recommendation source. Formatting
# and line endings do not matter. Replacing a document requires a new audit.
DOCUMENTS_SHA256 = "1876f9bba1fc368c979aadb4f34832353744eab8ba9537453ad81825e862981b"
DOCUMENT_COUNT = 100
SET_ASIDE = range(86, DOCUMENT_COUNT + 1)
SOURCE_SPAN = f"{SET_ASIDE[0]}–{SET_ASIDE[-1]}"
SUPPORT = {
    "Direct recommendation",
    "Measurement variant",
    "Required component",
    "Established proxy",
}


def check_documents(docs):
    encoded = json.dumps(
        list(docs.values()), sort_keys=True, ensure_ascii=False, separators=(",", ":")
    )
    if (
        list(docs) != list(range(1, DOCUMENT_COUNT + 1))
        or hashlib.sha256(encoded.encode()).hexdigest() != DOCUMENTS_SHA256
    ):
        raise ValueError("The frozen recommendation documents or their editions changed")


def check_use(record, docs):
    if record.get("doc") not in docs or not all(
        str(record.get(field, "")).strip() for field in ("target", "locator", "note")
    ):
        raise ValueError(f"Missing adult-use evidence for {record['metric']}")
    if record.get("match") not in SUPPORT | {"No supported use"} or (
        record.get("allow") is not (record.get("match") in SUPPORT)
    ):
        raise ValueError(f"Contradictory use decision for {record['metric']}")
    if record["match"] == "Established proxy" and not record.get("basis"):
        raise ValueError(f"Missing proxy evidence for {record['metric']}")


class Decisions:
    """Resolve explicit decisions against the original, citable workpapers."""

    def __init__(self, primary):
        self.primary = primary
        self.grouped = Grouped()
        self.votes = lookup("decisions")
        self.rules = indexed(lines("rationales"), "code")
        self.routes = indexed(lines("routes"), "route")
        self.old_routes = indexed(lines("legacy_routes"), "route")
        self.docs = indexed(lines("documents"), "doc")
        self.matches = lookup("recognition")
        self.reviews = lookup("reviews")
        self.prior = {
            "age": lookup("age_exclusions"),
            "behavior": lookup("behavior_exclusions"),
            "change": lookup("actionability"),
            "access": lookup("access"),
        }
        check_documents(self.docs)
        for record in self.matches.values():
            check_use(record, self.docs)
        for record in self.prior["access"].values():
            if self.old_routes[record["route"]]["allow"] is not record["allow"]:
                raise ValueError(f"Contradictory archived route for {record['metric']}")
        for key, vote in self.votes.items():
            if set(vote) - {"metric", *GATES}:
                raise ValueError(f"Unknown filter for {key}")
        for code, r in self.rules.items():
            if (
                r.get("gate") not in GATES
                or type(r.get("allow")) is not bool
                or not r.get("reason")
            ):
                raise ValueError(f"Incomplete reason {code}")

    def resolve(self, k, gate, vote=None):
        code = (self.votes[k] if vote is None else vote)[gate]
        if gate == "access":
            route = self.routes.get(code)
            if route:
                return {"route": code, "allow": route["allow"]}
        elif gate == "review":
            r = self.reviews.get(k)
            if code == "reviewed" and r and r.get("note") and isinstance(r.get("allow"), bool):
                if r["allow"] and not r.get("reference"):
                    raise ValueError(f"Missing review reference for {k}")
                return r
        elif gate == "recognition":
            record = self.matches.get(k)
            if record and code == ("matched" if record["allow"] else "no_use"):
                return record
        elif gate in self.prior and code == f"prior_{gate}":
            record = self.prior[gate].get(k)
            if record and record.get("reason"):
                if gate == "change":
                    if type(record.get("allow")) is not bool:
                        raise ValueError(f"Missing modifiability verdict for {k}")
                    return record
                return dict(record, allow=False)
        elif code in self.rules and self.rules[code]["gate"] == gate:
            return self.rules[code]
        raise ValueError(f"Invalid {gate} decision for {k}: {code}")

    def apply(self, stages, evidence):
        if self.votes.keys() != stages[-1]:
            raise ValueError("Decision ledger does not match the defined measurements")
        for gate in GATES:
            current = stages[-1]
            entered = {k for k, v in self.votes.items() if gate in v}
            if entered != current:
                raise ValueError(
                    f"Missing or premature {gate} decisions: {sorted(current ^ entered)}"
                )
            source = {"recognition": self.matches, "review": self.reviews}.get(gate)
            if source is not None and set(source) != current:
                raise ValueError(f"Evidence and eligible measurements disagree at {gate}")
            rows = {k: self.resolve(k, gate) for k in sorted(current)}
            evidence[len(stages)] = rows
            stages.append({k for k, r in rows.items() if r["allow"]})


def assessment():
    inventory = indexed(lines("inventory"), "raw")
    sources = indexed(lines("sources"), "ref")
    if any(i[k] not in sources for i in inventory.values() for k in ("source", "extra") if k in i):
        raise ValueError("Broken source pointer")
    families = {k: v["family"] for k, v in inventory.items() if "family" in v}
    individuals = inventory.keys() - families.keys()
    for key, family in families.items():
        if (
            family.get("stop_step") not in (None, *range(2, POSITION["data"] + 1))
            or "stop_step" not in family
            or not all(
                family.get(attr)
                for attr in ("catalogue", "count", "unit", "scope", "samples", "examples", "why")
            )
            or not set(family["examples"]) <= individuals
        ):
            raise ValueError(f"Incomplete family review {key}")
    q = lines("quantification")
    indexed(q, "entry")
    if any(i["raw"] not in individuals or "backfill" in inventory[i["raw"]] for i in q):
        raise ValueError("Unidentified seed")
    check(list(inventory.values()), q)
    stages = [individuals]
    primary = indexed(row for row in q if row["decision"] == "retain")
    redirects = identity_map(q)
    counts = Counter(row["decision"] for row in q)
    if any(row["decision"] == "alias" and row["metric"] not in primary for row in q):
        raise ValueError("Alias without primary")
    if any(not r.get("unit") for r in primary.values()):
        raise ValueError("Missing quantitative scale")
    corrections = lookup("adjudication")
    if not set(corrections) <= primary.keys():
        raise ValueError("Unknown adjudication")
    if any(
        row.get("step") != 2
        or not row.get("reason")
        or row.get("kind") not in {"rating", "procedure"}
        for row in corrections.values()
    ):
        raise ValueError("Unclear definition decision")
    stages.append(set(primary) - corrections.keys())
    evidence = {1: corrections}
    decisions = Decisions(primary)
    decisions.apply(stages, evidence)
    used = {v["route"] for v in evidence[POSITION["access"]].values()}
    for family in families.values():
        if route := family.get("batch", {}).get("access"):
            used.add(route)
    check_routes(decisions.routes, used)
    if stages[-1] != lookup("linkage").keys():
        raise ValueError("Incomplete data audit")
    details = dict(
        **decisions.grouped.check(inventory, q, primary, GATES, decisions),
        raw=len(individuals),
        backfilled=sum("backfill" in row for row in inventory.values()),
        later_candidates=sum(row.get("origin") == "Later candidate" for row in inventory.values()),
        family_rows=len(families),
        inventory_rows=len(inventory),
        expanded=len(q),
        grouped_methods=len(redirects),
        targets_with_methods=len(set(redirects.values())),
        represented_seeds=len({r["raw"] for r in q}),
        decisions=dict(counts),
        documents=len(decisions.docs),
        criteria=list(CRITERIA[: len(stages)]),
        corrections=dict(Counter(r["kind"] for r in corrections.values())),
        rounds=[len(s) for s in stages],
    )
    # An isolated, explicitly labelled secondary analysis. Never reinterpret a use
    # as a clinical rejection. Retain both the evidence and the full discovery list.
    marker = EVIDENCE / "sensitivity.json"
    if marker.exists():
        aside = read_json(marker)
        if aside == {"omit_clinical": True}:
            details["sensitivity"] = aside
            return primary, stages, details, evidence
        if aside != {"set_aside": list(SET_ASIDE)}:
            raise ValueError("Unknown sensitivity analysis")
        start = POSITION["recognition"]
        removed = {k for k in stages[start] if decisions.matches[k]["doc"] in aside["set_aside"]}
        for passed in stages[start:]:
            passed.difference_update(removed)
        details.update(
            sensitivity={**aside, "affected": sorted(removed)}, rounds=[len(s) for s in stages]
        )
    return primary, stages, details, evidence


def replay():
    primary, stages, details, _ = assessment()
    return primary, stages, details


def main():
    _, stages, counts = replay()
    write_json(RESULTS / "screen.json", dict(**counts, ids=sorted(stages[-1])))
    print(f"Steps 1 to {len(stages)}", *counts["rounds"])


if __name__ == "__main__":
    main()
