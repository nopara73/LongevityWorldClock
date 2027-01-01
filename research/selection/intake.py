"""Replay the inventory and the full scope of the additional Step 9 advice.

An overlay keeps the released edition reproducible. Its IDs share the master
catalogue namespace. No record can skip a filter by entering via a profile.
"""

import hashlib
from pathlib import Path

from paper.research import catalogue
from research import guidelines
from research.review import digest

from . import identities, rwapob
from .corpus import ACTIVE, ALSO, BEACHBODY, BHF, HERE, profiles, rows
from .inbody import estimates
from .reviewer import read


def additions(c):
    records = rows(HERE / "discoveries.jsonl")
    pages = {d["metric"]: d for d in profiles()}
    pages[7592] = dict(
        profile="Beachbody body-fat percentage from a single suprailiac skinfold",
        url=BEACHBODY,
        doc=102,
    )
    assert pages.keys() - c["metrics"].keys() == {d["metric"] for d in records}
    for r in records:
        k = r["metric"]
        raw = r["raw"]
        assert k not in c["metrics"] and raw not in c["raw"]
        page = pages[k]
        assert r["loss"] in (3, 4, 8, 9, 10)
        item = dict(metric=k, raw=raw, name=r["name"], definition=r["purpose"], decision="retain")
        c["raw"][raw] = dict(
            raw=raw,
            name=page["profile"],
            origin=f"Source {page.get('doc', 78)}",
            urls=[page["url"]],
            choices=[item],
            parents=r["inputs"],
        )
        gates = {}
        for step in range(3, r["loss"] + 1):
            allow = step < r["loss"]
            if step == 8:
                inaccessible = [
                    j
                    for j in r["inputs"]
                    if j != 26 and not c["metrics"][j]["decisions"][7]["allow"]
                ]
                assert allow == (not inaccessible)
            if step == 9:
                assert allow != page.get("diagnosis", False)
            reason = (
                r["reason"]
                if not allow
                else {
                    3: "No age input.",
                    4: "Current measurements only.",
                    5: "One examination suffices.",
                    6: "A calculated physiological state. Choosing a different effort or dose cannot set it.",
                    7: "One or more variable physiological inputs change the result.",
                    8: "Calculated from accessible measurements. Height, where required, is a tape reading.",
                    9: r["purpose"] + " The profile specifies a desired range.",
                }[step]
            )
            gates[step - 1] = dict(
                allow=allow, reason=reason, source=r.get("review") if step == 10 else page["url"]
            )
            if step == 9 and allow:
                gates[8]["doc"] = page.get("doc", 78)
        c["metrics"][k] = dict(**item, exit=r["loss"] - 1, decisions=gates)
    records.extend(estimates(c))
    lipids, aliases = rwapob.additions(c)
    return records + lipids, aliases


def intake(tests):
    c = catalogue()
    guidelines.discoveries(c)
    guidelines.assessments(c)
    identities.group(c)
    register(c)
    discovered, aliases = additions(c)
    current = {k for k, m in c["metrics"].items() if m["exit"] != 1}
    counts = [sum("family" not in r for r in c["raw"].values()), len(current)]
    states = []
    decisions = rows(HERE.parent / "decisions-9-11.jsonl")
    names = {d["metric"]: d for d in identities.active(decisions)}
    for j in range(2, 10):
        reached = {k for k, m in c["metrics"].items() if j in m["decisions"]}
        assert reached == current
        if j == 8:
            old = set(names)
            assert old == current - {r["metric"] for r in discovered}
            pages = {p["metric"] for p in profiles()}
            for k in sorted(old):
                d = names[k]
                page = ALSO.get(k, k)
                matches = [x["url"] for x in profiles() if x["metric"] == page]
                if page in {93, 94, 95, 96, 97, 1226}:
                    matches.append(BHF)
                # The instructions ask for the single suprailiac fold. Their age-specific
                # conversion does not validate another site or a different estimator.
                if k == 447:
                    matches.append(BEACHBODY)
                # The added recommendations all refer to already admitted
                # quantities or new calculations. Never promote a component.
                prior = d["step9"]["allow"]
                assert prior == c["metrics"][k]["decisions"][8]["allow"]
                assert not matches or prior
                assert not (k in pages and not matches)
                states.append(dict(metric=k, allow=prior, matched_pages=matches))
        current = {k for k in current if c["metrics"][k]["decisions"][j]["allow"]}
        counts.append(len(current))
    # A new protocol can reach the data search without joining the mortality tests.
    # Reconcile the entire Step 11 ledger, including both negative sex decisions.
    availability = {k: d["step11"] for k, d in names.items() if d.get("step10", {}).get("allow")}
    for d in discovered:
        k = d["metric"]
        m = c["metrics"][k]
        if 8 in m["decisions"]:
            rec = m["decisions"][8]
            assert not rec["allow"] or rec["doc"] in ACTIVE
        if "availability" in m:
            assert k not in availability
            availability[k] = m["availability"]
    assert current == availability.keys()
    for k, a in availability.items():
        assert a["metric"] == k and [v["sex"] for v in a["by_sex"]] == [1, 2]
        for v in a["by_sex"]:
            assert v["metric"] == k and v["available"] == (v["total"] > 0)
    linked = {(k, v["sex"]) for k, a in availability.items() for v in a["by_sex"] if v["available"]}
    assert linked == set(tests)
    entries = [dict(raw=c["raw"][d["raw"]], result=c["metrics"][d["metric"]]) for d in discovered]
    return dict(
        counts=counts,
        documents=digest(c["docs"]),
        active_sources=sorted(c["docs"]),
        basis=digest(decisions),
        merges=[
            dict(previous=k, raw=raw, entry=entry, metric=target, reason=reason)
            for k, (raw, entry, target, reason) in identities.MERGES.items()
        ],
        assessments=states,
        new=entries,
        aliases=aliases,
    )


def check_archive(folder):
    for f in read("archive.json")["files"]:
        assert hashlib.sha256((Path(folder) / f["name"]).read_bytes()).hexdigest() == f["sha256"]
        if "search" in f:
            assert (
                hashlib.sha256((Path(folder) / f["search"]).read_bytes()).hexdigest()
                == f["search_sha256"]
            )


def register(c):
    """Attach the same active source register for screening and the guide."""
    registry = read("archive.json")
    assert set(c["docs"]) == set(range(1, 101)) - {13}
    assert (
        registry["target_register"]
        == hashlib.sha256((HERE / "profiles.jsonl").read_text("utf8").encode()).hexdigest()
    )
    assert [u for f in registry["files"] for u in f["urls"]] == [x["url"] for x in profiles()] + [
        BHF,
        BEACHBODY,
    ]
    assert registry["retired"] == [13]
    assert registry["files"][-1]["doc"] == 102
    c["docs"][78]["profiles"] = [p["url"] for p in profiles()]
    c["docs"][101] = dict(
        doc=101,
        source="British Heart Foundation · Understanding your cholesterol levels",
        area="Cardiovascular",
        url=BHF,
    )
    c["docs"][102] = dict(
        doc=102,
        source="Beachbody · Personal Body Fat Tester, ACCINS1152 Rev. 11/30/15",
        area="Body composition",
        url=BEACHBODY,
    )
    assert c["docs"].keys() == ACTIVE
