"""Keep every later measurement name in the starting list, with its original route.

Use --write to append missing names. Existing raw IDs, parents and decisions stay put.
A new standalone test needs its own screening records before it can be referenced here.
"""

import argparse
import json
from collections import Counter, defaultdict

from .files import EVIDENCE, ROOT, lines
from .inputs import DIRECT, FIELDS
from .names import LABELS, RENAME, UNITS

# Inputs the equations use inside another measurement. The right-ear 1 kHz
# threshold is also represented in the screen under the general audiometry test.
COMPONENTS = {
    "qt": 691,
    "ecg_rate": 558,
    "urine_protein": 1571,
    "timed_uc": 1253,
    "timed_ml": 1588,
    "prior_grip": 53,
    # The elapsed intervals are protocol information. Keep them with
    # the two calculations that need them, never as mortality predictors.
    "grip_time": 6915,
    "timed_min": 6705,
    "height": 26,
    "mass": 19,
    "hip": 21,
    "other_grip": 7191,
    "fev6": 1599,
    "insulin": 951,
    "morning_albumin": 1275,
    "morning_creatinine": 1277,
    "urine_creatinine": 1253,
    "hear500": 1830,
    "hear1000": 1825,
    "hear2000": 1827,
    "hear4000": 1829,
}

KINDS = {
    "proposal": "Quantitative definition",
    "umbrella": "Umbrella term",
    "archive": "Earlier study name",
    "ingredient": "Measurement used in a calculation",
    "access": "Accessibility review",
    "protocol": "Study protocol",
    "input": "Formula input",
    "formula": "Equation label",
    "target": "Recommendation wording",
}


def spelling(name):
    # Deliberately preserve punctuation, qualifiers, Unicode subscripts and units.
    return " ".join(name.split()).casefold()


def mentions(proposals, archived=frozenset()):
    """Emit (role, name, unit, proposal IDs, optional source) in priority order."""
    primary = {q["metric"]: q for q in proposals if q["decision"] == "retain"}

    redirects = {k: g["keep"] for g in lines("methods") for k in g["alternatives"]}

    def linked(role, label, metrics, unit=None, source=None):
        metrics = list(dict.fromkeys(redirects.get(k, k) for k in metrics))
        if not metrics or any(k not in primary for k in metrics):
            raise ValueError(f"Screen the new measurement before linking {label}")
        return role, label, unit, [primary[k]["entry"] for k in metrics], source

    for q in proposals:
        yield "proposal", q["name"], q.get("unit"), [q["entry"]], None
    for row in lines("other_names"):
        yield linked(row["role"], row["name"], row["metrics"], row.get("unit"), row.get("source"))
    retired = {row["metric"]: row["metrics"] for row in lines("retired")}
    for ledger, role in (("access", "access"), ("linkage", "protocol")):
        for row in lines(ledger):
            k = row["metric"]
            if k not in archived:
                targets = retired.get(k, [redirects.get(k, k)])
                yield linked(role, row["measure"], targets, primary[targets[0]]["unit"])
    for k, name in RENAME.items():
        yield linked("protocol", name, [k], UNITS.get(k, primary[redirects.get(k, k)]["unit"]))
    fields = {field: [k] for k, field in DIRECT.items()}
    for field, k in COMPONENTS.items():
        fields.setdefault(field, []).append(k)
    if fields.keys() != FIELDS.keys():
        raise ValueError(f"Unmapped formula inputs: {fields.keys() ^ FIELDS.keys()}")
    for field, (name, unit, _) in FIELDS.items():
        yield linked("input", name, fields[field], unit)
    for k, (name, _, unit) in LABELS.items():
        yield linked("formula", name, [k], unit)
    # Recommendation captions describe uses, often spanning multiple tests.
    # Store previously catalogued names in other_names. A new test or distinct
    # protocol needs its own definition and decisions before Step 9 can cite it.


def reconcile(inventory, proposals):
    """Rebuild cross-references while retaining existing order and public links."""
    individuals = [r for r in inventory if "family" not in r]
    seeds = {r["raw"]: r for r in individuals if "backfill" not in r}
    # Grouped imports keep their original public IDs. A citation to a grouped
    # row is not a discovery and must not put the row back into the numerator.
    group = lines("grouped")
    # The source audit adds six public IDs to the base inventory at publication.
    # Reserve them before allocating new backfilled names in the base ledger.
    reserved = {r["seed"]["raw"] for r in group} | set(range(10184, 10190))
    archived = {r["current"]["metric"] for r in group if "current" in r}
    original = {spelling(r["name"]) for r in seeds.values()}
    original.update(spelling(row["seed"]["name"]) for row in group)
    previous = {spelling(r["name"]): r for r in individuals if "backfill" in r}
    if len(previous) + len(seeds) != len(individuals):
        raise ValueError("Duplicate backfill or raw ID")
    by_id = {q["entry"]: q for q in proposals}
    next_id = max(reserved | {r["raw"] for r in individuals}) + 1
    found = {}
    for role, label, unit, entries, source in mentions(proposals, archived):
        key = spelling(label)
        if key in original:
            continue
        if key not in found:
            seed = seeds[by_id[entries[0]]["raw"]]
            if key in previous:
                raw = previous[key]["raw"]
            else:
                raw = next_id
                next_id += 1
            row = dict(
                raw=raw, name=label, domain=seed["domain"], kind=KINDS[role], origin="Backfill"
            )
            if unit:
                row["unit"] = unit
            if source:
                row["source"] = source
            elif role != "target":
                row.update({k: seed[k] for k in ("source", "extra") if k in seed})
            row["backfill"] = {}
            found[key] = row
        refs = found[key]["backfill"].setdefault(role, [])
        refs.extend(e for e in entries if e not in refs)
    lost = previous.keys() - found.keys()
    if lost:
        raise ValueError(f"Preserve retired names and their links in other_names: {sorted(lost)}")
    for row in found.values():
        if list(row["backfill"]) == ["target"]:
            # Avoid classifying an umbrella like 'body fat' by one arbitrary proxy.
            domains = Counter(seeds[by_id[e]["raw"]]["domain"] for e in row["backfill"]["target"])
            row["domain"] = (
                domains.most_common(1)[0][0] if len(domains) == 1 else "Multiple categories"
            )
    updated = [found[spelling(r["name"])] if "backfill" in r else r for r in inventory]
    updated.extend(row for key, row in found.items() if key not in previous)
    return updated


def reconcile_history(inventory, proposals):
    """Every former exclusion and every new protocol must have a current destination."""

    def prior(name):
        path = ROOT / "provenance" / f"{name}.jsonl"
        return {json.loads(line)["raw"] for line in path.read_text("utf8").splitlines()}

    def by_raw(name):
        records = lines(name)
        grouped = {r["raw"]: r for r in records}
        if len(grouped) != len(records):
            raise ValueError(f"Duplicate inventory history in {name}")
        return grouped

    raw = {r["raw"] for r in inventory if "family" not in r and "backfill" not in r}
    targets = defaultdict(set)
    for q in proposals:
        targets[q["raw"]].add(q.get("metric"))
    entries = {q["entry"] for q in proposals}
    current = {q["metric"] for q in proposals if q["decision"] == "retain"}
    decisions = by_raw("reconciliation")
    # Combined grip (1221) already had a definition in v2026-12-22.12.
    former = prior("initial-exclusions") & raw
    aside = {k for k, r in decisions.items() if r["review"] == "Recheck"}
    if (
        former != decisions.keys() | {1221}
        or targets.get(1221) != {7074}
        or aside != prior("rechecks") - {1221}
        or len(aside) != 67
        or raw != (decisions.keys() | targets.keys())
    ):
        raise ValueError("Unresolved historical review or new inventory entry")
    for k, r in decisions.items():
        ids = set(r.get("metrics", []))
        if not r["note"] or not ids <= current:
            raise ValueError(f"Untraceable historical decision for {k}")
        if r["resolution"] in {"Equivalent", "Split", "Screened"} and (
            not ids or targets[k] != ids
        ):
            raise ValueError(f"Historical name has no matching definition for {k}")
    for k, r in by_raw("rediscoveries").items():
        parents = {i for group in r["parents"].values() for i in group}
        if (
            not parents
            or not parents <= entries
            or not r["note"]
            or r.get("metric") not in targets.get(k, set())
        ):
            raise ValueError(f"New protocol missing its origin or definition for {k}")
    for r in lines("retired"):
        if r["metric"] in current or set(r["metrics"]) != targets.get(r["raw"]) or not r["metrics"]:
            raise ValueError(f"Retired definition has lost its replacement for {r['metric']}")


def check(inventory, proposals):
    reconcile_history(inventory, proposals)
    expected = reconcile(inventory, proposals)
    if expected != inventory:
        changed = [
            r["name"] for i, r in enumerate(expected) if i >= len(inventory) or r != inventory[i]
        ]
        raise ValueError(
            f"Inventory missing or stale: {changed[:4]}. Run python -m lwc.backfill --write"
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Save the reviewed names and links")
    write = parser.parse_args().write
    inventory = lines("inventory")
    proposals = lines("quantification")
    if write:
        result = reconcile(inventory, proposals)
        check(result, proposals)
        if result != inventory:
            path = EVIDENCE / "inventory.jsonl"
            path.write_text(
                "".join(
                    json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n"
                    for row in result
                ),
                encoding="utf8",
                newline="\n",
            )
            print(f"Added {len(result) - len(inventory)} inventory entries")
    check(lines("inventory"), proposals)
    print("All later names accounted for.")


if __name__ == "__main__":
    main()
