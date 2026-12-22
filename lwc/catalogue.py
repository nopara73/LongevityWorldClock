"""Replay the human evidence decisions. A missing judgement is never a positive vote."""

from collections import Counter

from .backfill import check
from .files import RESULTS, lines, write_json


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


def replay():
    inventory = indexed(lines("inventory"), "raw")
    sources = indexed(lines("sources"), "ref")
    if any(i[k] not in sources for i in inventory.values() for k in ("source", "extra") if k in i):
        raise ValueError("Broken source pointer")
    families = {k: v["family"] for k, v in inventory.items() if "family" in v}
    individuals = inventory.keys() - families.keys()
    for key, family in families.items():
        if (
            family.get("terminal") not in (None, *range(1, 8))
            or "terminal" not in family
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
    stages.append(set(primary) - {i for i, v in corrections.items() if v["round"] == 1})
    recognition = lookup("recognition")
    documents = indexed(lines("documents"), "doc")
    if not set(recognition) <= primary.keys() or any(
        rec["doc"] not in documents for rec in recognition.values()
    ):
        raise ValueError("Untraceable recognition")
    stages.append(stages[-1] & recognition.keys())
    for name in ("age_exclusions", "behavior_exclusions"):
        rejected = lookup(name)
        stages.append(stages[-1] - rejected.keys())
    routes = indexed(lines("routes"), "route")
    for name in ("access", "reviews", "actionability"):
        evidence = lookup(name)
        missing = stages[-1] - evidence.keys()
        if missing:
            raise ValueError(f"Undecided {name}: {sorted(missing)}")
        if name == "access":
            if set(evidence) != stages[-1]:
                raise ValueError("The access audit must match Round 4 exactly")
            for i, e in evidence.items():
                route = routes.get(e["route"])
                if (
                    not route
                    or not route.get("definition")
                    or not isinstance(route.get("allow"), bool)
                    or e["allow"] is not route["allow"]
                ):
                    raise ValueError(f"Missing or inconsistent access route for {i}")
        if name == "reviews" and any(
            e["allow"] and not e.get("reference") for e in evidence.values()
        ):
            raise ValueError("Review lacks an identifier")
        stages.append({i for i in stages[-1] if evidence[i]["allow"]})
    if stages[-1] - lookup("linkage").keys():
        raise ValueError("Incomplete data audit")
    details = dict(
        raw=len(individuals),
        backfilled=sum("backfill" in row for row in inventory.values()),
        later_candidates=sum(row.get("origin") == "Later candidate" for row in inventory.values()),
        family_rows=len(families),
        inventory_rows=len(inventory),
        expanded=len(q),
        represented_seeds=len({r["raw"] for r in q}),
        decisions=dict(counts),
        documents=len(documents),
        rounds=[len(s) for s in stages],
    )
    return primary, stages, details


def main():
    _, stages, counts = replay()
    write_json(RESULTS / "screen.json", dict(**counts, ids=sorted(stages[-1])))
    print("Inventory and rounds 1 to 7", *counts["rounds"])


if __name__ == "__main__":
    main()
