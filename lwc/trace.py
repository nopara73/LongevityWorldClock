"""Find the recorded disposition of an inventory entry or quantitative metric.

Examples:
    python -m lwc.trace "C-reactive"
    python -m lwc.trace --raw 1221
    python -m lwc.trace --metric 53
"""

import argparse
import json
import unicodedata
from collections import defaultdict

from .catalogue import GATES, Decisions, assessment, indexed
from .files import RESULTS, ROOT, lines, read_json
from .inputs import REPLACED


def normalized(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s).casefold() if c.isalnum())


def exclusions():
    # This is a recovered audit of the frozen inventory, not a new model input.
    with (ROOT / "provenance" / "initial-exclusions.jsonl").open(encoding="utf8") as f:
        return indexed((json.loads(v) for v in f), "raw")


def sex_record(k, phase, test, panel):
    if phase is None:
        return {"exit": 8, "reason": "No matched data"}
    for n in (8, 9, 10):
        if not phase["r" + str(n)]:
            return {"exit": n, "reason": phase["reason"], "phase": phase}
    result = {"phase": phase, "mortality": test}
    if not test["pass"]:
        return dict(**result, exit=11, reason="Failed oriented concordance or multiplicity check")
    if k in REPLACED:
        return dict(**result, exit="joint", reason=REPLACED[k][1])
    if k not in panel["full"]["ids"]:
        raise ValueError(f"Missing joint entry {k}")
    if k not in panel["small"]["ids"]:
        return dict(**result, exit="selection", reason="Available in the full panel only")
    return dict(**result, exit=None, term=panel["small"]["ids"].index(k) + 1)


class Ledger:
    def __init__(self):
        self.primary, self.stages, _, self.evidence = assessment()
        inventory = indexed(lines("inventory"), "raw")
        self.raw = {k: v for k, v in inventory.items() if "family" not in v}
        self.families = {k: v for k, v in inventory.items() if "family" in v}
        # The archive keeps its own namespace. A historical link still resolves,
        # while the live screening denominators count individual decisions only.
        self.rules = Decisions(self.primary)
        self.grouped = self.rules.grouped
        self.archive = self.grouped.entries
        recovered = exclusions()
        self.omitted = {k: v for k, v in recovered.items() if k in self.raw}
        self.legacy = {k: v for k, v in recovered.items() if k in self.archive}
        if len(self.omitted) + len(self.legacy) != len(recovered):
            raise ValueError("An original exclusion lost its inventory record")
        with (ROOT / "provenance" / "rechecks.jsonl").open(encoding="utf8") as stream:
            self.reviews = indexed((json.loads(r) for r in stream), "raw")
        if not self.reviews.keys() <= self.omitted.keys():
            raise ValueError("Unmatched audit review")
        self.quant = defaultdict(list)
        self.proposals = indexed(lines("quantification"), "entry")
        for row in self.proposals.values():
            self.quant[row["raw"]].append(row)
        self.backfilled = {k for k, r in self.raw.items() if "backfill" in r}
        self.named = defaultdict(list)
        for k in sorted(self.backfilled):
            for role, entries in self.raw[k]["backfill"].items():
                for entry in entries:
                    self.named[entry].append({"raw": k, "role": role})
        # Retain historical exclusions even when a later measurement correction is accepted.
        self.restored = {1221: 7074}
        if any(
            k not in self.reviews or not any(q.get("metric") == m for q in self.quant[k])
            for k, m in self.restored.items()
        ):
            raise ValueError("Untraceable inventory correction")
        if (
            (self.omitted.keys() & self.quant.keys()) != self.restored.keys()
            or self.raw.keys() != self.omitted.keys() | self.quant.keys() | self.backfilled
        ):
            raise ValueError("Unaccounted inventory entry")
        for k, v in self.omitted.items():
            if self.raw[k]["name"] != v["label"]:
                raise ValueError("Recovered label mismatch")
        self.docs = indexed(lines("documents"), "doc")
        self.routing = self.rules.routes
        self.prior_routes = self.rules.old_routes
        self.data = indexed(read_json(RESULTS / "availability.json"))
        self.phase = {
            (r["metric"], r["sex"]): r for r in read_json(RESULTS / "phases.json")["rows"]
        }
        self.tests = {
            (r["metric"], r["sex"]): r for r in read_json(RESULTS / "screening.json")["tests"]
        }
        self.panels = {
            s: read_json(RESULTS / f"path-primary-{s}.json")["panels"] for s in ("men", "women")
        }

    def grouped_metric(self, k):
        key = self.grouped.metrics[k]
        entry = self.archive[key]
        info = next(q for q in entry["definitions"] if q["decision"] == "retain")
        last = entry["exit"]
        result = {
            "metric": k,
            "raw": key,
            "name": info["name"],
            "unit": info["unit"],
            "grouped_in": entry["family"],
            "exit": last - 1,
            "decisions": {
                i: self.rules.resolve(k, gate, entry["current"])
                for i, gate in enumerate(GATES[: last - 2], 3)
            },
        }
        if last == 6:
            result["access"] = self.routing[entry["current"]["access"]]
        return result

    def metric(self, k):
        if k in self.grouped.metrics:
            return self.grouped_metric(k)
        info = self.primary[k]
        out = {"metric": k, "name": info["name"], "unit": info["unit"]}
        for r in range(1, 8):
            source = self.evidence[r].get(k)
            if source:
                out.setdefault("decisions", {})[r + 1] = source
            if r == 6 and source and source["allow"]:
                out["recognition"] = {**source, "document": self.docs[source["doc"]]}
            if r == 5 and source:
                out["access"] = self.routing[source["route"]]
            if r == 7 and source:
                out["review"] = source
            if k not in self.stages[r]:
                return dict(
                    **out,
                    exit=r,
                    decision=source,
                )
        out["availability"] = self.data[k]
        for sex, side in enumerate(("men", "women"), 1):
            out[side] = sex_record(
                k, self.phase.get((k, sex)), self.tests.get((k, sex)), self.panels[side]
            )
        return out

    def entry(self, k):
        if k in self.archive:
            record = self.archive[k]
            result = dict(**record["seed"], grouped_in=record["family"], exit=record["exit"] - 1)
            if k in self.legacy:
                result.update(history=self.legacy[k])
            result["outputs"] = [
                dict(label=q["name"], mapping=q["decision"], result=self.metric(q["metric"]))
                for q in record["definitions"]
            ]
            return result
        if k in self.families:
            item = self.families[k]
            return dict(
                **item,
                shared_exclusion=item["family"]["stop_step"],
                archived_names=self.grouped.members.get(k, []),
            )
        entry = dict(**self.raw[k])
        if k in self.backfilled:
            # Link to the specific proposal, not all siblings of the same parent.
            # The result belongs to that proposal, never to a guideline heading.
            linked = []
            for role, refs in entry["backfill"].items():
                for ref in refs:
                    q = self.proposals[ref]
                    detail = self.metric(q["metric"]) if "metric" in q else {"exit": 1}
                    linked.append(
                        dict(role=role, entry=ref, parent=q["raw"], label=q["name"], result=detail)
                    )
            return dict(**entry, linked=linked)
        if k in self.omitted:
            entry.update(history=self.omitted[k], recheck=self.reviews.get(k))
            if k not in self.quant:
                return dict(**entry, exit=1)
        data = []
        for q in self.quant[k]:
            detail = self.metric(q["metric"]) if "metric" in q else {"exit": 1}
            data.append(
                {
                    "entry": q["entry"],
                    "mapping": q["decision"],
                    "inventory_names": self.named[q["entry"]],
                    "label": q["name"],
                    "result": detail,
                }
            )
        return dict(**entry, outputs=data)

    def search(self, phrase):
        key = normalized(phrase)
        if not key:
            raise ValueError("Use part of a measurement name")
        for k, r in self.families.items():
            if key in normalized(
                " ".join((r["name"], r["family"]["samples"], r["family"]["scope"]))
            ):
                yield self.entry(k)
        for k, r in self.archive.items():
            if any(key in normalized(v["name"]) for v in [r["seed"], *r["definitions"]]):
                yield self.entry(k)
        for k, r in self.raw.items():
            if key in normalized(r["name"]) or any(
                key in normalized(j["name"]) for j in self.quant.get(k, [])
            ):
                yield self.entry(k)


def public_record(value):
    """Use the same step numbers in terminal output as in the reader."""
    if isinstance(value, list):
        return [public_record(row) for row in value]
    if isinstance(value, dict):
        return {
            key: item + 1 if key == "exit" and type(item) is int else public_record(item)
            for key, item in value.items()
        }
    return value


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("phrase", nargs="?")
    p.add_argument("--metric", type=int)
    p.add_argument("--raw", type=int)
    args = p.parse_args()
    if sum(v is not None for v in vars(args).values()) != 1:
        p.error("Use a name, --raw or --metric")
    ledger = Ledger()
    if args.raw is not None:
        if args.raw not in ledger.raw | ledger.families | ledger.archive:
            p.error("Unknown raw inventory ID")
        result = [ledger.entry(args.raw)]
    elif args.metric is not None:
        if args.metric not in ledger.primary and args.metric not in ledger.grouped.metrics:
            p.error("Unknown metric ID")
        result = [ledger.metric(args.metric)]
    else:
        if not normalized(args.phrase):
            p.error("Please include letters or numbers")
        result = list(ledger.search(args.phrase))
    print(json.dumps(public_record(result), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
