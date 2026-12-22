"""Replay the human evidence decisions. A missing judgement is never a positive vote."""

from collections import Counter

from .backfill import check
from .consumer import check_costs
from .files import RESULTS, lines, write_json
from .grouped import Grouped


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
GATES = ("age", "behavior", "change", "access", "recognition", "review")
CRITERIA = ("inventory", "definition", *GATES, "data", "trend", "direction", "mortality")


class Decisions:
    """Resolve explicit decisions against the original, citable workpapers."""

    def __init__(self, primary):
        self.primary = primary
        self.grouped = Grouped()
        self.votes = lookup("decisions")
        self.rules = indexed(lines("rationales"), "code")
        self.routes = indexed(lines("routes"), "route")
        self.quotes = indexed(lines("quotes"), "item")
        self.price = check_costs(self.routes, self.quotes)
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
        if not self.matches.keys() <= primary.keys() | self.grouped.metrics.keys() or any(
            rec["doc"] not in self.docs or not rec.get("target") or not rec.get("match")
            for rec in self.matches.values()
        ):
            raise ValueError("Untraceable recognition")
        for route in self.routes.values():
            if not route.get("definition") or type(route.get("allow")) is not bool:
                raise ValueError(f"Incomplete measurement route {route}")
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
        elif gate == "recognition" and code == "matched":
            if k in self.matches:
                return dict(self.matches[k], allow=True)
        elif gate == "recognition" and code == "prior_negative":
            reason = self.primary[k].get("unmatched")
            if reason:
                return dict(reason=reason, allow=False)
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
            family.get("stop_step") not in (None, *range(2, 9))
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
    if stages[-1] - lookup("linkage").keys():
        raise ValueError("Incomplete data audit")
    details = dict(
        **decisions.grouped.check(inventory, q, primary, GATES, decisions),
        raw=len(individuals),
        backfilled=sum("backfill" in row for row in inventory.values()),
        later_candidates=sum(row.get("origin") == "Later candidate" for row in inventory.values()),
        family_rows=len(families),
        inventory_rows=len(inventory),
        expanded=len(q),
        represented_seeds=len({r["raw"] for r in q}),
        decisions=dict(counts),
        documents=len(decisions.docs),
        criteria=list(CRITERIA[: len(stages)]),
        corrections=dict(Counter(r["kind"] for r in corrections.values())),
        rounds=[len(s) for s in stages],
    )
    return primary, stages, details, evidence


def replay():
    primary, stages, details, _ = assessment()
    return primary, stages, details


def main():
    _, stages, counts = replay()
    write_json(RESULTS / "screen.json", dict(**counts, ids=sorted(stages[-1])))
    print("Steps 1 to 8", *counts["rounds"])


if __name__ == "__main__":
    main()
