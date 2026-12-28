"""13b. One stateless call per biomarker. Separate verdicts by sex. Publication and replay never call the API."""

import argparse
import hashlib
import json
import os
import time
from pathlib import Path

from .implications import implications
from .passages import passages
from .plain import description, heading, profile

MODEL = "gpt-6.3-astra"
DISPLAY_MODEL = {"gpt-6.3-astra": "GPT-6.3 Astra"}[MODEL]
EFFORT = "low"
# The two sex strata share a question, never a statistical decision.
LABELS = {1: "Men", 2: "Women"}
CHOICES = ("opposite", "aligned", "silent")
PASS = frozenset(("aligned", "silent"))
VERDICT = {
    "type": "object",
    "properties": {
        "verdict": {"type": "string", "enum": list(CHOICES)},
        "doc": {
            "type": "integer",
            "description": "Number of the applicable directional recommendation, or zero if silent.",
        },
        "reason": {
            "type": "string",
            "description": "One concise sentence naming the relevant direction or why the evidence is silent.",
        },
    },
    "required": ["verdict", "doc", "reason"],
    "additionalProperties": False,
}
OPTIONS = {
    "model": MODEL,
    "reasoning": {"effort": EFFORT},
    "tools": [],
    "tool_choice": "none",
    "store": False,
    "max_output_tokens": 2048,
}
QUESTION = "Does any of our 99 sources recommend moving in the opposite direction?"
RULE = """Use only the supplied extracts from that collection. Classify each sex separately. The summary of what to measure is context. Only a listed direction of change can supply a recommendation.
Opposite means at least one applicable recommendation points against a supported part of the curve. It takes precedence over agreement elsewhere. Aligned means a recommendation points the same way over at least one supported interval and none points against. Otherwise answer silent, including when no direction is listed. Cite zero for silent.
Check the numerical overlap, population and protocol. A prevention goal applies to adults it covers, even if not everyone has the same risk. Do not assume a specific diagnosis, treatment or test condition where required. Count a valid proxy only for the state it measures. A different optimum alone, a warning, an association or a diagnostic cutoff is insufficient. Ignore uncertain arms. Do not supply advice or use outside knowledge."""
POLICY = {
    "primary": "Use the first comparison. Exclude only an applicable opposing recommendation.",
    "repeat": "Fresh independent requests for agreement only. No tie-breaking or replacements.",
    "passes": sorted(PASS),
    "excludes": ["opposite"],
    "question": QUESTION,
    "model": MODEL,
    "effort": EFFORT,
}
FREEZE = Path(__file__).with_name("review-plan.json")


def compact(x):
    return json.dumps(x, ensure_ascii=False, allow_nan=False, separators=(",", ":"))


def on_curve(r, context):
    from .medical import signature

    g = implications(r, context)
    return dict(
        sex=r["sex"],
        # Comparisons use the study units. The prose may convert, for
        # example, a white cell count from thousands/µL to cells/µL.
        **({"comparison_unit": g["unit"]} if "smooth" in r["model"] else {}),
        fit=signature(r),
        context=context,
        profile=profile(r["metric"], g),
        changes=g["changes"],
    )


def source_text(claim, cases, sources):
    lines = [QUESTION, RULE, claim]
    for c in cases:
        arms = [
            " → ".join(f"{v:g}" for v in readings)
            for a in c["changes"]
            if a["resolved"] and not a["flat"]
            for readings in a.get("supported", [a["readings"]])
        ]
        ctx = c["context"]
        units = c.get("comparison_unit", "the units above")
        # Reconstruct earlier frozen prompts byte for byte during verified replay.
        reference = f"age {ctx['age']:g} illustration, " if "age" in ctx else ""
        lines.append(
            f"{LABELS[c['sex']]}, {reference}{', '.join(ctx['settings'])}. Supported comparisons toward longer survival in {units}: "
            + (" / ".join(arms) or "none")
            + "."
        )
    for item in [sources["assessment"], *sources["additional"]]:
        kind = "Direction to check" if item["compare"] else "Context"
        lines.append(f"{kind} #{item['doc']} ({item['locator']}). {item['text']}")
    if sources["scope"]:
        lines.append(sources["scope"])
    return "\n\n".join(lines)


def combine(k, cases):
    """One joint description, with separate output fields for eligible sexes only."""
    sexes = [c["sex"] for c in cases]
    if sexes not in ([1], [2], [1, 2]):
        raise ValueError("A review requires one entry per eligible sex, men first")
    if any(len(c["fit"]) != 64 for c in cases):
        raise ValueError("Missing fit")
    claim = description(k, cases)
    return dict(
        metric=k,
        heading=heading(k),
        cases=cases,
        description=claim,
        question=QUESTION,
        sources=passages(k),
        input=source_text(claim, cases, passages(k)),
    )


def payload(entry):
    template = combine(entry["metric"], entry["cases"])
    if any(entry[key] != value for key, value in template.items()):
        raise ValueError("Altered case or question")
    keys = [LABELS[c["sex"]].lower() for c in template["cases"]]
    schema = {
        "type": "object",
        "properties": {key: VERDICT for key in keys},
        "required": keys,
        "additionalProperties": False,
    }
    return {
        **OPTIONS,
        "text": {
            "format": {"type": "json_schema", "name": "answer", "strict": True, "schema": schema}
        },
        "input": template["input"],
    }


def digest(request):
    return hashlib.sha256(compact(request).encode("utf8")).hexdigest()


def verify_record(v):
    if v["model"] != MODEL or v["effort"] != EFFORT or v["resolved_model"] != MODEL:
        raise ValueError("The review model or settings changed")
    request = payload(v)
    if v["request_sha256"] != digest(request):
        raise ValueError("Judgment input or request options changed")
    expected = request["text"]["format"]["schema"]["required"]
    if set(v["answers"]) != set(expected):
        raise ValueError("Missing or extra sex in model response")
    for response in v["answers"].values():
        if set(response) != {"verdict", "reason", "doc"} or response["verdict"] not in CHOICES:
            raise ValueError("Invalid verdict")
        if not isinstance(response["doc"], int):
            raise ValueError("Invalid source")
        reason = response["reason"]
        if not isinstance(reason, str) or not reason.strip() or "\n" in reason:
            raise ValueError("Missing explanation or unexpected format")
    if len(v["receipt"]) != 64:
        raise ValueError("Missing receipt")


def expand(v):
    """Recover individual decisions from the one immutable biomarker response."""
    verify_record(v)
    result = {}
    for case in v["cases"]:
        sex = case["sex"]
        opinion = v["answers"][LABELS[sex].lower()]
        eligible = [
            item
            for item in v["sources"]["additional"]
            if item["compare"] and item["doc"] == opinion["doc"]
        ]
        if opinion["verdict"] != "silent":
            if not eligible or not any(a["resolved"] and not a["flat"] for a in case["changes"]):
                raise ValueError(f"An applicable direction is required for {v['metric']}/{sex}")
        elif opinion["doc"]:
            raise ValueError("Silence cannot claim a direction")
        result[sex] = dict(
            source=eligible[0] if eligible else None,
            **case,
            metric=v["metric"],
            heading=v["heading"],
            input=v["input"],
            description=v["description"],
            question=v["question"],
            judgment=opinion["verdict"],
            reason=opinion["reason"],
            batch=v,
        )
    return result


def submitted(request):
    # Do not follow redirects or send credentials to another endpoint.
    import http.client

    conn = http.client.HTTPSConnection("api.openai.com", timeout=150)
    try:
        conn.request(
            "POST",
            "/v1/responses",
            body=compact(request).encode("utf8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": "Bearer " + os.environ["OPENAI_API_KEY"],
            },
        )
        response = conn.getresponse()
        body = json.loads(response.read())
        if response.status != 200:
            err = body.get("error", {})
            raise RuntimeError(
                f"HTTP {response.status}, {err.get('type')}, {err.get('code')}, field {err.get('param')}"
            )
        return body
    finally:
        conn.close()


def answer(facts, call=submitted):
    request = payload(facts)
    response = call(request)
    if (
        response.get("status") != "completed"
        or response.get("previous_response_id")
        or response.get("tools")
    ):
        raise ValueError("Isolated reviewer unavailable or incomplete response")
    outputs = [x for x in response["output"] if x["type"] != "reasoning"]
    if len(outputs) != 1 or outputs[0]["type"] != "message" or len(outputs[0]["content"]) != 1:
        raise ValueError("A tool or extra message occurred")
    output = outputs[0]["content"][0]
    if output["type"] != "output_text":
        raise ValueError("No model verdict")
    result = json.loads(output["text"])
    out = dict(
        **facts,
        model=MODEL,
        effort=EFFORT,
        resolved_model=response["model"],
        request_sha256=digest(request),
        receipt=hashlib.sha256(response["id"].encode("utf8")).hexdigest(),
        answers=result,
    )
    verify_record(out)
    return out


def include(path, *, complete=True):
    """Keep the full family. For early preparation require the same eligibility under both bounds."""
    from copy import deepcopy

    from lwc.files import read_json
    from lwc.screen import seen_rows

    from .intake import availability
    from .results import SHARED, bh, ident, record
    from .run import output_path, stamp

    if read_json(path / "inputs.json") != stamp():
        raise ValueError("Stale Step 12 input")
    rows = []
    missing = set()
    for item in seen_rows(availability()):
        k, s = ident(item)
        if all(output_path(path, "primary", j, s).is_file() for j in {k, SHARED.get(k, k)}):
            r = record(path, "primary", k, s)
        elif complete:
            raise ValueError(f"Step 12 is incomplete: {k}/{s}")
        else:
            r = dict(metric=k, sex=s, p=None)
            missing.add((k, s))
        rows.append(r)
    bh(rows)
    pending = {k for k, _ in missing}
    if missing:
        optimistic = deepcopy(rows)
        for v in optimistic:
            if ident(v) in missing:
                v.update(p=0.0, exchange=dict(exact=True))
        bh(optimistic)
        for row, best in zip(rows, optimistic, strict=True):
            if row["predicts"] != best["predicts"]:
                pending.add(row["metric"])
    return sorted([r for r in rows if r["predicts"] and r["metric"] not in pending], key=ident)


def prepare(work, dest, *, complete=True):
    """Make one input for a biomarker only when membership is settled for both sexes."""
    from .cohort import Study
    from .implications import local_context
    from .results import SHARED

    dest.mkdir(parents=True, exist_ok=True)
    data = None
    rows = include(work, complete=complete)
    new = 0
    grouped = {}
    for r in rows:
        grouped.setdefault(r["metric"], []).append(r)
    for k, members in grouped.items():
        f = dest / f"{k}.json"
        prior = json.loads(f.read_text("utf8")) if f.exists() else None
        contexts = {c["sex"]: c["context"] for c in prior["cases"]} if prior else {}
        cases = []
        for r in members:
            s = r["sex"]
            if s not in contexts:
                if data is None:
                    data = Study()
                contexts[s] = local_context(r, data.frame(SHARED.get(k, k), s))
            cases.append(on_curve(r, contexts[s]))
        entry = combine(k, cases)
        if prior:
            if prior != entry:
                raise ValueError(f"A case changed: {f.name}")
        else:
            f.write_text(compact(entry) + "\n", encoding="utf8", newline="\n")
            new += 1
    if {p.stem for p in dest.glob("*.json")} != {str(k) for k in grouped}:
        raise ValueError("Unrelated or stale prompts in this directory")
    print(
        f"{len(rows)} eligible curves in {len(grouped)} biomarkers, {new} new requests prepared. No requests sent."
    )


def plan(templates):
    """Bind both passes to the same inputs and settings before requesting any verdict."""
    items = {}
    for entry in templates:
        k = str(entry["metric"])
        if k in items:
            raise ValueError("Two requests for one biomarker")
        items[k] = digest(payload(entry))
    if not items:
        raise ValueError("No Step 13 requests")
    return {**POLICY, "requests": items}


def directory_plan(cases):
    return plan(json.loads(p.read_text("utf8")) for p in sorted(cases.glob("*.json")))


def freeze(cases, path):
    data = directory_plan(cases)
    with path.open("x", encoding="utf8", newline="\n") as stream:
        stream.write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print("Frozen", len(data["requests"]), "requests before the primary and repeat judgments.")


def replay_unchanged(cases, dest, path):
    """Reuse both independent readings only if the complete case is identical."""
    from .medical import batches

    locked = json.loads(path.read_text("utf8"))
    if directory_plan(cases) != locked:
        raise ValueError("Request set no longer matches frozen plan")
    if dest.exists():
        raise ValueError("Replay requires a fresh answer directory")
    prior = [{k: r["batch"] for (k, _), r in run.items()} for run in batches()]
    for key in ("primary", "repeat"):
        (dest / key).mkdir(parents=True)
    changed = []
    for f in sorted(cases.glob("*.json")):
        entry = json.loads(f.read_text("utf8"))
        k = entry["metric"]
        pair = [answers.get(k) for answers in prior]
        if any(
            record is None
            or record["request_sha256"] != locked["requests"][str(k)]
            or any(record.get(key) != val for key, val in entry.items())
            for record in pair
        ):
            changed.append(k)
            continue
        for key, record in zip(("primary", "repeat"), pair, strict=True):
            with (dest / key / f.name).open("x", encoding="utf8", newline="\n") as fd:
                fd.write(compact(record) + "\n")
    print("Identical cases replayed in both runs:", len(locked["requests"]) - len(changed))
    print("New primary and repeat readings needed:", sorted(changed))


def request_once(f, dest, locked):
    entry = json.loads(f.read_text("utf8"))
    if locked["requests"][str(entry["metric"])] != digest(payload(entry)):
        raise ValueError("Request changed after freeze")
    done = dest / f.name
    if done.exists():
        prev = json.loads(done.read_text("utf8"))
        verify_record(prev)
        if not all(prev[k] == v for k, v in entry.items()):
            raise ValueError(f"Review mismatch for {f.name}")
        return False
    # Exclusive reservation. Never quietly request a second opinion after an interrupted call.
    lock = done.with_suffix(".pending")
    with lock.open("x", encoding="utf8") as fd:
        fd.write(digest(payload(entry)))
    review = answer(entry)
    verify_record(review)
    with done.open("x", encoding="utf8", newline="\n") as fd:
        fd.write(compact(review) + "\n")
    lock.unlink()
    return True


def run_requests(cases, dest, run, path):
    locked = json.loads(path.read_text("utf8"))
    if directory_plan(cases) != locked:
        raise ValueError("Request set no longer matches frozen plan")
    if run == "repeat" and not all(
        (dest / "primary" / f"{k}.json").exists() for k in locked["requests"]
    ):
        raise ValueError("Finish the primary pass before the repeat")
    dest = dest / run
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError("The independent reviewer is unavailable")
    dest.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    n = 0
    # A small I/O pool. Contexts, reservations and response files are per biomarker.
    from concurrent.futures import ThreadPoolExecutor

    files = sorted(cases.glob("*.json"), key=lambda f: int(f.stem))

    def one(f):
        return request_once(f, dest, locked)

    with ThreadPoolExecutor(max_workers=2) as pool:
        for f, complete in zip(files, pool.map(one, files), strict=True):
            if complete:
                n += 1
                print(n, f.name, f"{time.monotonic() - start:.1f}s", flush=True)
    print(n, "new model answers.")


def collect(work, dest, out):
    from .medical import evaluate, judgments
    from .results import ident

    expected = include(work)
    groups = {}
    by_key = {}
    for f in dest.glob("*.json"):
        row = json.loads(f.read_text("utf8"))
        k = row["metric"]
        if k in groups or f.name != f"{k}.json":
            raise ValueError("Repeated or mislabeled review")
        groups[k] = row
        for sex, verdict in expand(row).items():
            by_key[k, sex] = verdict
    if set(by_key) != {ident(r) for r in expected}:
        raise ValueError("Reviews do not match Step 12 passes")
    for r in expected:
        evaluate(r, by_key[ident(r)])
    out.write_text(
        "".join(compact(groups[k]) + "\n" for k in sorted(groups)), encoding="utf8", newline="\n"
    )
    print(len(judgments(out)), "judgments from", len(groups), "isolated calls archived.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(required=True, dest="task")
    p = sub.add_parser("prepare")
    p.add_argument("work", type=Path)
    p.add_argument("cases", type=Path)
    p.add_argument(
        "--settled-only",
        action="store_true",
        help="Prepare only memberships fixed under both bounds while Step 12 finishes",
    )
    p = sub.add_parser("freeze")
    p.add_argument("cases", type=Path)
    p.add_argument("--plan", type=Path, default=FREEZE)
    p = sub.add_parser("replay", help="Carry over both readings of strictly identical cases")
    p.add_argument("cases", type=Path)
    p.add_argument("dest", type=Path)
    p.add_argument("--plan", type=Path, required=True)
    p = sub.add_parser("ask", help="Use the configured account for paid API requests")
    p.add_argument("cases", type=Path)
    p.add_argument("dest", type=Path)
    p.add_argument("--plan", type=Path, default=FREEZE)
    p.add_argument("--run", choices=["primary", "repeat"], required=True)
    p = sub.add_parser("collect")
    p.add_argument("work", type=Path)
    p.add_argument("dest", type=Path)
    p.add_argument("out", type=Path)
    args = cli.parse_args()
    if args.task == "prepare":
        prepare(args.work, args.cases, complete=not args.settled_only)
    elif args.task == "freeze":
        freeze(args.cases, args.plan)
    elif args.task == "replay":
        replay_unchanged(args.cases, args.dest, args.plan)
    elif args.task == "ask":
        run_requests(args.cases, args.dest, args.run, args.plan)
    else:
        collect(args.work, args.dest, args.out)
