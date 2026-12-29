"""Freeze every prompt first. Live calls are opt-in and never part of rendering or CI."""

import argparse
import hashlib
import json
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from research.review import LABELS, MODEL, OPTIONS, VERDICT, compact, digest, submitted

from .corpus import HERE, extra, rows

RULE = """Does any of our 100 sources recommend moving in the opposite direction?
Use only the listed directional passages. Judge each sex separately. The arrows are ALL strict improvements of the proposed uncertainty-adjusted score within measured values. Each interval improves continuously in the indicated direction. Outside the intervals there is no scored direction to judge. Consider the full interval, including near the best score. Do not discount the score based on unadjusted statistical significance.
Opposite: any applicable advice favors moving the other way on an overlapping interval. This overrides agreement elsewhere. Aligned: at least one applicable direction agrees and none opposes. Silent: no applicable direction, including when the score is flat or unavailable. For silent cite 0. Otherwise cite the applicable document number.
A stated desirable range points inward from outside its boundaries and is neutral inside. A one-sided target gives no direction once met. An explicit "as low as possible" applies throughout. A distinct optimum alone, diagnostic threshold, association, or advice merely to measure cannot contradict. Match units and protocol. Adult prevention goals apply to the adults they cover. Do not assume a diagnosis or treatment not established in the record. Use a proxy only for the state it measures. Do not use outside knowledge."""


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
        sources = base["sources"]
        # Keep registered primary passages, leaving the earlier judgments out.
        items = [sources["assessment"], *sources["additional"], *extra(k)]
        text = [RULE, base["heading"]]
        cs = []
        for entry in base["cases"]:
            s = entry["sex"]
            d = curves[k, s]
            changes = intervals(d)
            units = entry["comparison_unit"]
            setting = ", ".join(entry["context"]["settings"])
            cs.append(dict(sex=s, unit=units, setting=setting, changes=changes, fit=digest(d)))
            arms = " / ".join(f"{a:.7g} → {b:.7g}" for a, b in changes)
            text.append(
                f"{LABELS[s]}, {setting}, in {units}. Improving score: " + (arms or "none") + "."
            )
        for item in items:
            role = "Direction" if item["compare"] else "Context only"
            text.append(f"{role} #{item['doc']} ({item['locator']}). {item['text']}")
        if sources["scope"]:
            text.append(sources["scope"])
        yield dict(
            metric=k, heading=base["heading"], cases=cs, sources=items, input="\n\n".join(text)
        )


def payload(f):
    keys = [LABELS[c["sex"]].lower() for c in f["cases"]]
    schema = dict(
        type="object",
        properties={k: VERDICT for k in keys},
        required=keys,
        additionalProperties=False,
    )
    return dict(
        **OPTIONS,
        input=f["input"],
        text=dict(format=dict(type="json_schema", name="answer", strict=True, schema=schema)),
    )


def prepare(curves):
    facts = list(cases(curves))
    return dict(
        primary=1,
        repeat=2,
        passes=["aligned", "silent"],
        model=OPTIONS,
        question=RULE,
        requests={str(f["metric"]): digest(payload(f)) for f in facts},
        cases=digest(facts),
    ), facts


def read(name):
    return json.loads((HERE / name).read_text("utf8"))


def write(name, data):
    (HERE / name).write_text(compact(data) + "\n", "utf8", newline="\n")


def freeze(curves):
    plan, facts = prepare(curves)
    for name, record in (("frozen.json", plan), ("cases.json", facts)):
        if (HERE / name).exists() and read(name) != record:
            raise ValueError(
                "Inputs are frozen. Archive the earlier readings before changing them."
            )
        write(name, record)
    print("Frozen", len(facts), sum(len(f["cases"]) for f in facts), digest(plan), flush=True)


def check(f, rec, number):
    assert rec["metric"] == f["metric"] and rec["pass"] == number and rec["model"] == MODEL
    assert rec["request"] == digest(payload(f)) and len(rec["receipt"]) == 64
    assert set(rec["answers"]) == set(payload(f)["text"]["format"]["schema"]["required"])
    for ans in rec["answers"].values():
        assert set(ans) == {"verdict", "reason", "doc"} and ans["reason"].strip()
        assert ans["verdict"] in ("aligned", "opposite", "silent")
        if ans["verdict"] == "silent":
            assert ans["doc"] == 0
        else:
            assert any(d["compare"] and d["doc"] == ans["doc"] for d in f["sources"])


def live(directory, workers):
    directory.mkdir(exist_ok=True, parents=True)
    plan = read("frozen.json")
    facts = read("cases.json")
    assert plan["cases"] == digest(facts) and plan["requests"] == {
        str(f["metric"]): digest(payload(f)) for f in facts
    }

    def send(task):
        number, f = task
        request = payload(f)
        path = directory / f"{number}-{f['metric']}.json"
        if not path.exists():
            for j in range(4):
                try:
                    response = submitted(request)
                    break
                except (OSError, RuntimeError) as err:
                    if j >= 3 or ("HTTP 4" in str(err) and "429" not in str(err)):
                        raise
                    time.sleep(3 * (j + 1))
            assert (
                response["status"] == "completed"
                and not response.get("previous_response_id")
                and not response.get("tools")
            )
            outputs = [o for o in response["output"] if o["type"] != "reasoning"]
            assert len(outputs) == 1 and outputs[0]["type"] == "message"
            (msg,) = outputs[0]["content"]
            assert msg["type"] == "output_text"
            rec = {
                "pass": number,
                "metric": f["metric"],
                "model": response["model"],
                "request": digest(request),
                "receipt": hashlib.sha256(response["id"].encode("utf8")).hexdigest(),
                "answers": json.loads(msg["text"]),
            }
            with path.open("x", encoding="utf8") as file:
                file.write(compact(rec))
        rec = json.loads(path.read_text("utf8"))
        check(f, rec, number)
        return rec

    with ThreadPoolExecutor(max_workers=workers) as pool:
        for n in (1, 2):
            responses = []
            for rec in pool.map(send, [(n, f) for f in facts]):
                responses.append(rec)
                if len(responses) % 10 == 0:
                    print(n, len(responses), flush=True)
            write(f"readings-{n}.json", responses)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("cache", type=Path)
    parser.add_argument("--workers", default=5, type=int)
    args = parser.parse_args()
    live(args.cache, args.workers)
