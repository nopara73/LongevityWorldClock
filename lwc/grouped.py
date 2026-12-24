"""Keep bulk imports traceable without counting archived rows as independent candidates."""

from collections import Counter, defaultdict

from .files import lines


class Grouped:
    def __init__(self):
        self.entries = {}
        self.definitions = {}
        self.metrics = {}
        self.votes = {}
        self.members = defaultdict(list)
        for row in lines("grouped"):
            key = row["seed"]["raw"]
            if key in self.entries:
                raise ValueError(f"Multiple groups for entry {key}")
            self.entries[key] = row
            self.members[row["family"]].append(key)
            for q in row["definitions"]:
                if q["raw"] != key or q["entry"] in self.definitions:
                    raise ValueError(f"Conflicting grouped proposal for {key}")
                self.definitions[q["entry"]] = q
                if q["decision"] == "retain":
                    m = q["metric"]
                    if m in self.metrics or row["current"]["metric"] != m:
                        raise ValueError(f"Conflicting grouped measurement {m}")
                    self.metrics[m] = key
                    self.votes[m] = row["current"]

    def check(self, inventory, proposals, primary, gates, decisions):
        if (
            inventory.keys() & self.entries.keys()
            or primary.keys() & self.metrics.keys()
            or {r["entry"] for r in proposals} & self.definitions.keys()
        ):
            raise ValueError("A grouped member was counted twice")
        if {
            k for k, v in inventory.items() if "batch" in v.get("family", {})
        } != self.members.keys():
            raise ValueError("Orphaned group or empty batch")
        access_step = gates.index("access") + 3
        individual = {k for k, v in inventory.items() if "family" not in v}
        exceptions = set()
        for key, ids in self.members.items():
            review = inventory[key]["family"]
            b = review["batch"]
            steps = Counter(self.entries[k]["exit"] for k in ids)
            if (
                not b["reason"]
                or not b["basis"]
                or b["counts"] != {str(i): n for i, n in steps.items()}
            ):
                raise ValueError(f"Incomplete group review for {key}")
            if b["step"] != (next(iter(steps)) if len(steps) == 1 else None):
                raise ValueError(f"Incorrect shared disposition for {key}")
            keep = set(b["keep"])
            if len(keep) != len(b["keep"]) or keep - individual or keep & exceptions:
                raise ValueError(f"Overlapping or untraceable exceptions in {key}")
            exceptions.update(keep)
            for raw in ids:
                row = self.entries[raw]
                stop = row["exit"]
                if not 2 <= stop <= access_step:
                    raise ValueError(f"Reopen individually for evidence screening: {raw}")
                if not row["definitions"] and stop != 2:
                    raise ValueError(f"Missing grouped definition for {raw}")
                for q in row["definitions"]:
                    if q["decision"] == "alias":
                        if (
                            self.metrics.get(q["metric"]) not in ids
                            or self.entries[self.metrics[q["metric"]]]["exit"] != stop
                        ):
                            raise ValueError(f"Orphaned group alias {raw}")
                    elif q["decision"] == "retain":
                        m = q["metric"]
                        vote = self.votes[m]
                        if set(vote) != {"metric", *gates[: stop - 2]}:
                            raise ValueError(f"Missing or premature decision for grouped row {raw}")
                        for n, gate in enumerate(gates[: stop - 2], start=3):
                            if decisions.resolve(m, gate, vote)["allow"] is not (n < stop):
                                raise ValueError(f"Inconsistent group exit at {raw}, {gate}")
                        if stop == access_step and vote["access"] != b["access"]:
                            raise ValueError(f"Wrong shared protocol for {raw}")
                    elif stop != 2:
                        raise ValueError(f"No quantitative definition for {raw}")
        return dict(
            grouped_names=len(self.entries),
            grouped_metrics=len(self.metrics),
            groups_with_archive=len(self.members),
        )
