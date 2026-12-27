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

from .backfill import spelling
from .catalogue import GATES, POSITION, Decisions, assessment, indexed
from .files import RESULTS, ROOT, lines, read_json, sha256
from .inputs import REPLACED


def normalized(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s).casefold() if c.isalnum())


def exclusions():
    # This is a recovered audit of the frozen inventory, not a new model input.
    with (ROOT / "provenance" / "initial-exclusions.jsonl").open(encoding="utf8") as f:
        return indexed((json.loads(v) for v in f), "raw")


def former_targets():
    """Recover source captions without turning prior mentions into current endorsements."""

    def previous(stem, digest):
        path = ROOT / "provenance" / f"{stem}-v2026-12-22.12.jsonl"
        if sha256(path) != digest:
            raise ValueError(f"Earlier {stem} must match the released file")
        return map(json.loads, path.read_text(encoding="utf8").splitlines())

    docs = indexed(
        previous("documents", "e28e1a1f4cb5bb2e543b98aeae73506fe30c94e5625fdcfca51c2708ee0d7803"),
        "doc",
    )
    targets = defaultdict(list)
    for row in previous(
        "recognition", "c6e4c78220893b69e62e29bdee2d58a4e571553c93fb292418bb199a086bd028"
    ):
        if row.get("target") and row.get("doc"):
            source = docs[row["doc"]]
            targets[spelling(row["target"])].append(
                {
                    "metric": row["metric"],
                    "source": source["source"],
                    "url": row.get("ref") or source["url"],
                    "match": row["match"],
                }
            )
    return targets


def sex_record(k, available, test, rule, repeat, panel):
    # exit uses zero-based gate positions internally, like the reader arrays.
    if not available["available"]:
        if test:
            raise ValueError(f"Mortality result without linked data for {k}")
        return {"exit": POSITION["data"], "reason": "No matched data"}
    if not test:
        raise ValueError(f"Missing mortality assessment for {k}")
    result = {"mortality": test}
    if not test["predicts"]:
        from research.records import why_no_estimate

        reason = (
            why_no_estimate(test)
            if test["p"] is None
            else "Did not pass after correcting for the duration search and multiple biomarkers."
        )
        return dict(**result, exit=POSITION["mortality"], reason=reason)
    if not rule:
        raise ValueError(f"Missing direction review for {k}")
    result["evidence"] = rule
    if not test["pass13"]:
        return dict(**result, exit=POSITION["consistency"], reason=test["decision"])
    if not repeat or repeat["metric"] != k:
        raise ValueError(f"Missing repeatability assessment for {k}")
    if repeat["decision"] != "retain":
        from studies.variation.prediction_report import reason

        return dict(**result, exit=POSITION["consistency"] + 1, reason=reason(repeat))
    if test.get("separate"):
        reason = "No observed path connects this test to the joint panel."
        if available.get("individual_only") == available["total"]:
            reason = "All readings came from visits outside the joint examination."
        return dict(
            **result,
            exit="separate",
            reason=reason,
        )
    if k in REPLACED and REPLACED[k][0] in panel["full"]["ids"]:
        return dict(**result, exit="joint", reason=REPLACED[k][1])
    if k not in panel["full"]["ids"]:
        raise ValueError(f"Missing joint entry {k}")
    if k not in panel["small"]["ids"]:
        return dict(**result, exit="selection", reason="Available in the full panel only")
    return dict(**result, exit=None, term=panel["small"]["ids"].index(k) + 1)


class Ledger:
    def __init__(self, *, ancestry=False):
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
        self.reconciled = indexed(lines("reconciliation"), "raw")
        self.rediscovered = indexed(lines("rediscoveries"), "raw")
        self.retired = indexed(lines("retired"))
        self.methods = indexed(lines("methods"), "keep")
        for parent, group in self.methods.items():
            for method in group["former"]:
                self.retired[method["metric"]] = {
                    **method,
                    "name": self.proposals[method["entry"]]["name"],
                    "metrics": [parent],
                    "policy": group["policy"],
                }
        self.target_history = {}
        archive = former_targets()
        for k in sorted(self.backfilled):
            record = self.raw[k]
            if "target" not in record["backfill"]:
                continue
            target = {self.proposals[e]["metric"] for e in record["backfill"]["target"]}
            matches = []
            for past in archive[spelling(record["name"])]:
                old = past["metric"]
                current = sorted(
                    target.intersection(self.retired.get(old, {"metrics": [old]})["metrics"])
                )
                if not current and old not in self.grouped.metrics:
                    raise ValueError(f"Unresolved historical measurement {old} under entry {k}")
                matches.append({**past, "current": current})
            if target != {m for row in matches for m in row["current"]}:
                raise ValueError(f"Incomplete historical caption {k}")
            self.target_history[k] = matches
        self.restored = {
            k: [q.get("metric") for q in self.quant[k]]
            for k in self.omitted.keys() & self.quant.keys()
        }
        if (
            self.reconciled.keys() | {1221} != self.omitted.keys()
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
        self.current = None
        if not ancestry:
            from research.records import released

            current = released()
            self.current = current.early.catalogue
            self.screen = current.early.screen
            self.data = indexed(current.early.availability)
            self.tests = current.rows
            self.panels = {
                side: read_json(RESULTS / f"path-primary-{side}.json")["panels"]
                for side in ("men", "women")
            }
            self.docs = self.current["docs"]
            self.routing = self.current["routes"]
            self.primary = self.current["metrics"]
            for k, record in self.current["raw"].items():
                if k in self.families:
                    continue
                if k in self.raw:
                    # Keep the complete source record and distinguish an omitted
                    # proposal from an entry whose choices happen to be empty.
                    self.raw[k] = {
                        **self.raw[k],
                        **{a: record[a] for a in ("name", "sourceName", "unit") if a in record},
                    }
                    if k not in self.quant and not record["choices"]:
                        continue
                else:
                    self.raw[k] = {a: v for a, v in record.items() if a not in ("choices", "urls")}
                self.quant[k] = record["choices"]
                for q in record["choices"]:
                    self.proposals[q["entry"]] = q
                if "backfill" in record:
                    self.backfilled.add(k)
            # Rebuild the live walk through the filters, preserving the source
            # ledger above as the ancestry of the release.
            self.stages = [set(self.raw), {k for k, m in self.primary.items() if m["exit"] != 1}]
            self.evidence = {}
            for step in range(2, POSITION["data"]):
                votes = {
                    k: m["decisions"][step]
                    for k, m in self.primary.items()
                    if step in m["decisions"]
                }
                if votes.keys() != self.stages[-1]:
                    raise ValueError(f"Missing decision at Step {step + 1}")
                self.evidence[step] = votes
                self.stages.append({k for k, v in votes.items() if v["allow"]})
            if self.stages[-1] != self.data.keys():
                raise ValueError("Incorrect Step 11 entry list")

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
        if last == POSITION["access"] + 1:
            result["access"] = self.routing[entry["current"]["access"]]
        return result

    def metric(self, k):
        if k in self.grouped.metrics:
            return self.grouped_metric(k)
        if k in self.retired:
            item = self.retired[k]
            return {
                **item,
                "exit": "merged",
                "equivalents": [self.metric(j) for j in item["metrics"]],
            }
        if not self.current:
            raise ValueError("Use the current ledger to trace a measurement")
        info = self.primary[k]
        out = {**info, "decisions": {j + 1: v for j, v in info["decisions"].items()}}
        for gate in ("recognition", "access", "review"):
            rule = info["decisions"].get(POSITION[gate])
            if rule is None:
                continue
            if gate == "access":
                out[gate] = self.routing[rule["route"]]
            elif gate == "recognition" and rule.get("doc"):
                out[gate] = {**rule, "document": self.docs[rule["doc"]]}
            else:
                out[gate] = rule
        if info["exit"] in info["decisions"]:
            out["decision"] = info["decisions"][info["exit"]]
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
                    detail = (
                        self.metric(q["metric"]) if q.get("metric") is not None else {"exit": 1}
                    )
                    linked.append(
                        dict(role=role, entry=ref, parent=q["raw"], label=q["name"], result=detail)
                    )
            if k in self.target_history:
                entry["historical_matches"] = self.target_history[k]
            return dict(**entry, linked=linked)
        if k in self.rediscovered:
            entry["rediscovery"] = self.rediscovered[k]
        if k in self.omitted:
            entry.update(
                history=self.omitted[k], recheck=self.reviews.get(k), review=self.reconciled.get(k)
            )
            if k not in self.quant:
                return dict(**entry, exit=1)
        if not self.quant[k] and entry.get("resolution"):
            return {**entry, "exit": 1}
        data = []
        for q in self.quant[k]:
            detail = self.metric(q["metric"]) if q.get("metric") is not None else {"exit": 1}
            data.append(
                {
                    "entry": q["entry"],
                    "mapping": q["decision"],
                    "method": q.get("method"),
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
            labels = [r, *self.quant.get(k, [])]
            if any(
                key in normalized(v.get(field, ""))
                for v in labels
                for field in ("name", "sourceName")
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
        if (
            args.metric not in ledger.primary
            and args.metric not in ledger.grouped.metrics
            and args.metric not in ledger.retired
        ):
            p.error("Unknown metric ID")
        result = [ledger.metric(args.metric)]
    else:
        if not normalized(args.phrase):
            p.error("Please include letters or numbers")
        result = list(ledger.search(args.phrase))
    print(json.dumps(public_record(result), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
