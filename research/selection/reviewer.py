"""Freeze every prompt first. New Codex readings are opt-in and separate from replay."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from research.codex_review import TRANSPORT, submitted
from research.review import LABELS, OPTIONS, compact, digest

from .corpus import ACTIVE, HERE, rows


def key(d):
    return d["metric"], d["sex"]


def intervals(d):
    if "unavailable" in d:
        return []
    a, b = d["measured"]
    x = np.array(d["x"][a:b])
    y = np.array(d["score"][a:b])
    # Report strict changes only. Repeated values, including a capacity plateau, are neutral.
    out = []
    for orientation in (1, -1):
        xx = x[::orientation]
        dy = np.diff(y[::orientation]) < 0
        flips = np.flatnonzero(np.diff(np.r_[False, dy, False]))
        for i, j in flips.reshape(-1, 2):
            out.append([float(xx[i]), float(xx[j])])
    return out


def cases(curves):
    for base in rows(HERE.parent / "judgments.jsonl"):
        k = base["metric"]
        cases = []
        for entry in base["cases"]:
            s = entry["sex"]
            d = curves[k, s]
            case = dict(
                sex=s,
                unit=entry["comparison_unit"],
                setting=", ".join(entry["context"]["settings"]),
                changes=intervals(d),
                fit=digest(d),
            )
            if "unavailable" in d:
                case["unavailable"] = True
            cases.append(case)
        yield dict(metric=k, heading=base["heading"], cases=cases)


def read(name):
    return json.loads((HERE / name).read_text("utf8"))


def write(name, data):
    (HERE / name).write_text(compact(data) + "\n", "utf8", newline="\n")


def packet(record, case):
    """Deduplicate identical passages and questions across sexes, without pooling scores."""
    kinds = read("kinds.json")
    paragraphs = {}
    proposals = {}
    mapping = {}
    groups = record["groups"]
    units = {r["unit"] for r in case["cases"]}
    assert len(units) == 1
    for s, d in groups.items():
        keys = []
        for f in d["facts"]:
            assert f["source"] in ACTIVE and f["url"].startswith(("http://", "https://"))
            paragraph = str(f["source"]) + " " + f["fact"]
            keys.append(paragraphs.setdefault(paragraph, str(len(paragraphs) + 1)))
        for j, r in enumerate(d["rules"]):
            assert 0 <= r["ref"] < len(keys)
            prop = dict(
                source_text=keys[r["ref"]],
                kind=kinds[r["kind"]],
                mode=r["mode"],
                bounds=[r["lo"], r["hi"]],
                scope=r["scope"],
            )
            code = next((key for key, v in proposals.items() if v["rule"] == prop), None)
            if code is None:
                code = f"r{len(proposals) + 1}"
                proposals[code] = dict(sex=[], rule=prop)
            proposals[code]["sex"].append(LABELS[int(s)].lower())
            mapping[int(s), j] = code
    body = dict(
        measurement=case["heading"],
        units=next(iter(units)),
        groups=[LABELS[int(s)].lower() for s in groups],
        passages={v: k for k, v in paragraphs.items()},
        proposals=proposals,
    )
    fields = {key: dict(type="string", enum=["yes", "no"]) for key in proposals}
    fields.update(reasons_for_no=dict(type="string"), missed=dict(type="string"))
    schema = dict(
        type="object", properties=fields, required=list(fields), additionalProperties=False
    )
    task = (HERE / "instructions.txt").read_text("utf8").rstrip() + "\n\n" + compact(body)
    return dict(
        **OPTIONS,
        input=task,
        text=dict(format=dict(type="json_schema", name="check", strict=True, schema=schema)),
    ), mapping


def ident(r):
    return f"{r['batch']}/{r['metric']}"


def requests(facts):
    idx = {c["metric"]: c for c in facts}
    records = rows(HERE / "passages.jsonl")
    assert len({ident(r) for r in records}) == len(records)
    for r in records:
        case = idx[r["metric"]]
        sexes = {str(c["sex"]) for c in case["cases"]}
        assert set(r["groups"]) <= sexes
        if r["batch"] == "base":
            assert set(r["groups"]) == sexes
        yield r, *packet(r, case)


def prepare(curves):
    facts = list(cases(curves))
    hashes = {ident(r): digest(req) for r, req, _ in requests(facts)}
    assert {f"base/{f['metric']}" for f in facts} == {i for i in hashes if i.startswith("base/")}
    plan = dict(
        rule="G",
        primary=1,
        repeat=2,
        model=OPTIONS,
        register=digest(read("archive.json")),
        passages=digest(rows(HERE / "passages.jsonl")),
        requests=hashes,
        cases=digest(facts),
    )
    return plan, facts


def freeze(curves):
    plan, facts = prepare(curves)
    for name, record in (("frozen.json", plan), ("cases.json", facts)):
        if (HERE / name).exists() and read(name) != record:
            raise ValueError("Archive the earlier selection before changing a frozen request.")
        write(name, record)


def check(r, request, rec, number):
    assert ident(rec) == ident(r) and rec["n"] == number and rec["model"] == OPTIONS["model"]
    if "transport" in rec:
        assert rec["transport"] == TRANSPORT and rec["resolved_model"] in (None, rec["model"])
    assert rec["hash"] == digest(request) and len(rec["receipt"]) == 64
    assert request["tools"] == [] and request["tool_choice"] == "none"
    answer = rec["answer"]
    kinds = request["text"]["format"]["schema"]["properties"]
    assert answer.keys() == kinds.keys()
    for code, rule in kinds.items():
        assert isinstance(answer[code], str)
        if "enum" in rule:
            assert answer[code] in rule["enum"]


def live(directory):
    """An exact cached request and receipt may be reused. Never accept a changed prompt."""
    directory.mkdir(exist_ok=True, parents=True)
    plan = read("frozen.json")
    facts = read("cases.json")
    jobs = list(requests(facts))
    assert plan["cases"] == digest(facts)
    assert plan["passages"] == digest(rows(HERE / "passages.jsonl"))
    assert plan["requests"] == {ident(r): digest(q) for r, q, _ in jobs}
    run_jobs(directory, jobs)


def run_jobs(directory, jobs, prefix=""):
    """Separate the input-only packets from the original curve review."""
    directory.mkdir(exist_ok=True, parents=True)
    receipts = set()
    methods = {}
    for n in (1, 2):
        batch = []
        for r, q, _ in jobs:
            file = directory / f"{n}-{digest(q)}.json"
            if not file.exists():
                orphan = n == 1 and (directory / f"2-{digest(q)}.json").exists()
                if orphan or (n == 2 and methods[ident(r)] != TRANSPORT):
                    raise ValueError("Restore both archived readings before running Codex.")
                result = submitted(q)
                assert (
                    result["status"] == "completed"
                    and not result.get("previous_response_id")
                    and not result.get("tools")
                )
                (msg,) = [x for x in result["output"] if x["type"] != "reasoning"]
                (content,) = msg["content"]
                assert msg["type"] == "message" and content["type"] == "output_text"
                rec = dict(
                    batch=r["batch"],
                    metric=r["metric"],
                    n=n,
                    hash=digest(q),
                    model=result["model"],
                    resolved_model=result["resolved_model"],
                    transport=result["transport"],
                    receipt=hashlib.sha256(result["id"].encode()).hexdigest(),
                    answer=json.loads(content["text"]),
                )
                check(r, q, rec, n)
                with file.open("x", encoding="utf8") as out:
                    out.write(compact(rec))
            rec = json.loads(file.read_text("utf8"))
            check(r, q, rec, n)
            if methods.setdefault(ident(r), rec.get("transport")) != rec.get("transport"):
                raise ValueError("The two readings used different review methods.")
            assert rec["receipt"] not in receipts
            receipts.add(rec["receipt"])
            batch.append(rec)
        write(f"{prefix}readings-{n}.json", batch)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cache", type=Path)
    live(ap.parse_args().cache)
