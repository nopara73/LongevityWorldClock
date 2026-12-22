"""Keep every later measurement name in the starting list, with its original route.

Use --write to append missing names. Existing raw IDs, parents and decisions stay put.
A new standalone test needs its own screening records before it can be referenced here.
"""

import argparse
import json
from collections import Counter

from .files import EVIDENCE, lines
from .inputs import DIRECT, FIELDS
from .names import LABELS, RENAME, UNITS

# Inputs the equations use inside another measurement. The right-ear 1 kHz
# threshold is also represented in the screen under the general audiometry test.
COMPONENTS = {
    "height": 26,
    "mass": 19,
    "hip": 21,
    "arm": 28,
    "thigh": 29,
    "triceps": 474,
    "other_grip": 7191,
    "fev6": 1599,
    "hdl": 94,
    "insulin": 951,
    "urine_albumin": 1239,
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

    def linked(role, label, metrics, unit=None, source=None):
        if not metrics or any(k not in primary for k in metrics):
            raise ValueError(f"Screen the new measurement before linking {label}")
        return role, label, unit, [primary[k]["entry"] for k in metrics], source

    for q in proposals:
        yield "proposal", q["name"], q.get("unit"), [q["entry"]], None
    for row in lines("other_names"):
        yield linked(row["role"], row["name"], row["metrics"], row.get("unit"), row.get("source"))
    for ledger, role in (("access", "access"), ("linkage", "protocol")):
        for row in lines(ledger):
            k = row["metric"]
            if k not in archived:
                yield linked(role, row["measure"], [k], primary[k]["unit"])
    for k, name in RENAME.items():
        yield linked("protocol", name, [k], UNITS.get(k, primary[k]["unit"]))
    fields = {field: [k] for k, field in DIRECT.items()}
    for field, k in COMPONENTS.items():
        fields.setdefault(field, []).append(k)
    if fields.keys() != FIELDS.keys():
        raise ValueError(f"Unmapped formula inputs: {fields.keys() ^ FIELDS.keys()}")
    for field, (name, unit, _) in FIELDS.items():
        yield linked("input", name, fields[field], unit)
    for k, (name, _, unit) in LABELS.items():
        yield linked("formula", name, [k], unit)
    # A guideline can mention a general subject or a proxy. Its associations
    # are links to the review, never extra decisions on behalf of that subject.
    for row in lines("recognition"):
        if row["metric"] not in archived:
            yield linked("target", row["target"], [row["metric"]])


def reconcile(inventory, proposals):
    """Rebuild cross-references while retaining existing order and public links."""
    individuals = [r for r in inventory if "family" not in r]
    seeds = {r["raw"]: r for r in individuals if "backfill" not in r}
    # Grouped imports keep their original public IDs. A citation to a grouped
    # row is not a discovery and must not put the row back into the numerator.
    group = lines("grouped")
    reserved = {r["seed"]["raw"] for r in group}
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


def check(inventory, proposals):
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
