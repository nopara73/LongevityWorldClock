"""Generate the screening supplement without calling the clock build."""

import argparse
import json
import os
import re
import subprocess
from datetime import UTC, datetime
from pathlib import Path

from lwc.files import ROOT, read_json, sha256, write_json
from paper.guide import guide
from paper.metadata import BASE, contributors, github, next_version, validate
from paper.steps import CHAPTERS
from paper.text import DIRECTION, screening_readme

from . import articles, browser, figures, guidelines, notes, paper
from .records import HTML, PDF, Evidence, probability, verdict
from .results import CATALOGUE, DATA, HERE, SHARED
from .review import QUESTION
from .verify import full_check

SCOPE = HERE / "scope.json"
STUDY = ("grip.json", "months.jsonl", "screening.json", "calibration.json", "audit.json")
ASSETS = ("records", "age", "fifths", "curve", "score", "months", "null")
APPENDICES = (
    "analysis-plan",
    "criteria",
    "sensitivity",
    "full-results",
    "cohorts",
    "eligibility",
    "reproduce",
    "fitting",
    "assays",
    "ranking",
    "risk-curves",
    "rechecks",
)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode("utf8")


def clock():
    return read_json(ROOT / "paper/release.json")


def check_catalogue(freeze, changes):
    """Allow audited additions and removals while keeping the last clock pinned."""
    from lwc.catalogue import replay

    sealed = read_json(DATA / "screening.json")["inputs"]
    inputs = {f.relative_to(ROOT).as_posix(): f for f in CATALOGUE}
    if changes - inputs.keys() or any(sha256(f) != sealed[name] for name, f in inputs.items()):
        raise ValueError(f"Clock or unsealed inputs changed: {sorted(changes)}")
    _, stages, counts = replay()
    if read_json(ROOT / "results/screen.json") != dict(**counts, ids=sorted(stages[-1])):
        raise ValueError("Catalogue and decision ledger disagree")
    original = json.loads(git("show", freeze + ":results/availability.json"))
    current = read_json(ROOT / "results/availability.json")
    rows = {r["metric"]: r for r in current}
    if len(rows) != len(current) or rows.keys() != stages[-1]:
        raise ValueError("Missing or duplicate enrollment decisions")
    old = {r["metric"]: r for r in original}
    for k in rows.keys() & old.keys():
        for side in rows[k]["by_sex"]:
            # Deaths in development were previously stored only in the screen.
            # The full check independently compares these with the fitted records.
            if old[k]["by_sex"] and "development_deaths" not in old[k]["by_sex"][0]:
                side.pop("development_deaths", None)
        if rows[k] != old[k]:
            raise ValueError(f"Recheck acquisition for existing measurement {k}")
    new = rows.keys() - old.keys()
    if new:
        # A new definition must have its own linkage record and an audited
        # analysis for every available sex. No-data entries stay in the register.
        from lwc.files import lines

        linkage = {r["metric"]: r for r in lines("linkage")}
        tests = {(r["metric"], r["sex"]): r for r in read_json(DATA / "screening.json")["tests"]}
        for k in new:
            if k not in linkage or {t["sex"] for t in rows[k]["by_sex"]} != {1, 2}:
                raise ValueError(f"Incomplete acquisition for {k}")
            for t in rows[k]["by_sex"]:
                test = tests.get((k, t["sex"]))
                if t["available"] != bool(test) or (
                    test
                    and (t["development"], t["development_deaths"]) != (test["n"], test["deaths"])
                ):
                    raise ValueError(f"Unverified development records for {k}")


def pin():
    tag = clock()["version"]
    freeze = git("rev-list", "-n1", "refs/tags/" + tag).strip()
    frozen = [
        "results",
        "examples",
        "evidence",
        "paper/release.json",
        "paper/clocks.py",
        "docs/men.md",
        "docs/women.md",
    ]
    changes = git("diff", "--name-only", freeze, "--", *frozen) + git(
        "ls-files", "--others", "--exclude-standard", "--", *frozen
    )
    if changes:
        check_catalogue(freeze, set(changes.splitlines()))
    assert set(STUDY) == {p.name for p in DATA.iterdir()}
    return dict(
        clock=tag,
        commit=freeze,
        active_steps=list(range(1, 14)),
        through=13,
        clock_work="paused",
        clock_lock=sha256(ROOT / "results/lock.json"),
        clock_screen=sha256(ROOT / "results/screening.json"),
        research={name: sha256(DATA / name) for name in STUDY},
    )


def identity(live):
    day = datetime.now(UTC).date()
    sha = git("rev-parse", "HEAD").strip()
    tags = git("tag", "--list", "screening-v*").splitlines()
    people = clock()["authors"]
    if live:
        if not all(
            os.environ.get(key) == expected
            for key, expected in (
                ("GITHUB_ACTIONS", "true"),
                ("GITHUB_REPOSITORY", BASE.removeprefix("https://github.com/")),
                ("GITHUB_REF", "refs/heads/master"),
                ("GITHUB_SHA", sha),
            )
        ) or os.environ.get("GITHUB_EVENT_NAME") not in ("push", "workflow_dispatch"):
            raise ValueError("Only Actions on master can issue a version")
        people = contributors(
            github("contributors?per_page=100"), github(f"commits?sha={sha}&per_page=100")
        )
        tags.extend(r["tag_name"] for r in github("releases?per_page=100"))
    version = next_version(
        day, [t.removeprefix("screening-") for t in tags if t.startswith("screening-v")]
    )
    return validate(dict(version=version, date=day.isoformat(), source=sha, authors=people))


def notice(source, tag):
    title, rest = source.split("\n", 1)
    rest = re.sub(
        r"\]\((screen|direction)\.md(#[^)]*\)|\))", rf"]({BASE}/blob/{tag}/docs/\1.md\2", rest
    )
    note = (
        f"> This page describes the [{tag} clock]({BASE}/tree/{tag}). "
        "For the current screening through Step 13, see the [survival study](../research/README.md)."
    )
    return title + "\n\n" + note + "\n" + rest


def comparison(e):
    previous = json.loads(git("show", e.clock + ":research/release.json"))["tag"]

    def snapshot(name):
        return git("show", previous + ":" + name)

    prior = json.loads(snapshot("research/results/screening.json"))
    old = [json.loads(t) for t in snapshot("research/decisions-9-11.jsonl").splitlines()]
    additions = [json.loads(t) for t in snapshot("research/discoveries.jsonl").splitlines()]
    counts = json.loads(snapshot("results/screen.json"))["rounds"][:8]
    counts[0] += len(additions)
    for i in range(1, 8):
        counts[i] += sum(v["exit"] > i for item in additions for v in item["readings"])
    counts += [
        sum(t.get(step, {}).get("allow", False) for t in old) for step in ("step9", "step10")
    ]

    def records_at(name, key):
        return {r[key]: r for r in map(json.loads, snapshot(name).splitlines())}

    old_tests = {(r["metric"], r["sex"]): r for r in prior["tests"]}
    assert old_tests.keys() == e.rows.keys()
    changes = {"shifted": 0, "lost": 0, "added": 0, "total": 0}
    for key, earlier in old_tests.items():
        now = e.rows[key]
        assert all(now.get(f) == earlier.get(f) for f in ("n", "deaths", "seed", "delayed"))
        if key[0] in SHARED:
            continue
        changes["total"] += 1
        if now.get("winning") and earlier.get("winning"):
            changes["shifted"] += now["winning"]["month"] != earlier["winning"]["month"]
        elif now.get("winning"):
            changes["added"] += 1
        elif earlier.get("winning"):
            changes["lost"] += 1
        if now.get("model"):
            assert "age_marker" not in now["model"] and "diffusion" in now["model"]["rms"]
    prior_receipts = {
        r["receipt"]
        for file in ("judgments", "repeat")
        for r in records_at(f"research/{file}.jsonl", "metric").values()
    }
    plan = read_json(HERE / "review-plan.json")["requests"]
    revised = set()
    for file in ("judgments", "repeat"):
        earlier_reviews = records_at(f"research/{file}.jsonl", "metric")
        rows = [json.loads(t) for t in (HERE / f"{file}.jsonl").read_text("utf8").splitlines()]
        assert {r["metric"] for r in rows} == set(map(int, plan))
        for record in rows:
            k = record["metric"]
            old_record = earlier_reviews.get(k)
            if old_record and all(
                old_record[key] == record[key]
                for key in ("request_sha256", "input", "cases", "sources")
            ):
                assert old_record == record
            else:
                revised.add(k)
                assert record["receipt"] not in prior_receipts
    assert counts == [e.count(i)["either"] for i in range(1, 11)]
    rows = [
        f"# Screening changes from {previous} to {e.tag}",
        "",
        f"[Earlier comparisons]({BASE}/blob/{previous}/research/changes.md) · [Compare the releases]({BASE}/compare/{previous}...{e.tag})",
        "",
        "## Biomarkers retained",
        "",
        f"| Step | {previous} | {e.tag} |",
        "|---|---:|---:|",
    ]
    for i, n in enumerate(counts, 1):
        rows.append(f"| {i} · {CHAPTERS[i - 1][0]} | {n:,} | {e.count(i)['either']:,} |")
    for i, key in [(11, "available"), (12, "predictive"), (13, "consistent")]:
        for field, sex in [("men", "Men"), ("women", "Women"), ("either", "Either sex")]:
            rows.append(f"| {i} · {sex} | {prior[key][field]} | {e.count(i)[field]} |")
    rows.extend(
        [
            "",
            f"These columns compare editions. Step 11 supplied the same {len(old_tests)} sex-specific records with the same participants. Each sex counts the waist-to-height ratio and relative fat mass as a single test.",
            "",
            "Both editions allow at most one survival peak. We fitted the actual reading alongside age at every month and in every shuffle. The earlier fit used the distance from the expected reading at each age. This changes the test itself.",
            "",
            f"Across {changes['total']} separate tests, {changes['shifted']} moved to a different duration, {changes['lost']} lost all estimable months and {changes['added']} gained an estimable month. A change of duration can change which participants contribute to the fitted curve.",
            "",
            "We averaged the fitted loss over the same ages for every reading and allowed for uncertainty in the slope beyond the quantified range. [Scores and assay limits](rms.md) · [Calculation](methods.md#scoring-uncertain-estimates)",
            "",
            f"Of {len(plan)} [recommendation comparisons](medical.md), {len(plan) - len(revised)} had identical inputs and retained both independent readings. We requested two new readings for the other {len(revised)}. [Agreement](agreement.md) · [Prior primary readings]({BASE}/blob/{previous}/research/judgments.jsonl) · [Prior repeats]({BASE}/blob/{previous}/research/repeat.jsonl)",
            "",
        ]
    )
    rows.extend(
        [
            "## Changes in eligibility",
            "",
            "The arrows run from the first edition in the table to the second. The p-value accounts for searching months. The q-value also accounts for testing other biomarkers. A dash at Step 13 means the test stopped at Step 12.",
            "",
            "Step 13 compares the supported survival relationship within the quantified range with recommendations. An extrapolation or change in the loss score alone cannot cause a conflict.",
            "",
        ]
    )
    for sex, title in ((1, "Men"), (2, "Women")):
        changed = [
            k
            for k in e.order
            if (k, sex) in e.rows
            and any(
                e.rows[k, sex][flag] != old_tests[k, sex][flag] for flag in ("predicts", "pass13")
            )
        ]
        rows.extend([f"### {title}", ""])
        if not changed:
            rows.extend(["The same biomarkers passed both steps.", ""])
            continue
        rows.extend(
            [
                "| Biomarker | Months | Duration p | Adjusted q | Step 12 | Step 13 |",
                "|---|---:|---:|---:|---|---|",
            ]
        )
        for k in changed:
            before, after = old_tests[k, sex], e.rows[k, sex]

            def pair(display, records=(before, after)):
                a, b = (str(display(r)) for r in records)
                return a if a == b else f"{a} → {b}"

            curve = e.mark(k, sex=sex)
            status = pair(lambda r: verdict(r, 13))
            if after["predicts"]:
                status = f"[{status}]({e.url}#review/{k}/{title.lower()})"
            cells = [
                curve,
                pair(lambda r: (r["winning"] or {}).get("month", "—")),
                pair(lambda r: probability(r["p"])),
                pair(lambda r: probability(r["q"]) if r["p"] is not None else "—"),
                pair(lambda r: verdict(r, 12)),
                status,
            ]
            rows.append("| " + " | ".join(cells) + " |")
        rows.append("")
    return "\n".join(rows)


def render(e, original):
    pages = {
        "README.md": screening_readme(original("README.md"), clock(), e),
        **guide(clock(), e.early, screening=e),
        "research/recommendations.md": guidelines.table(e),
        "research/decisions-9-11.jsonl": guidelines.ledger(e),
        "research/discoveries.jsonl": guidelines.additions(e),
        "research/sources.md": guidelines.sources(e),
        "docs/screen.md": articles.screening(e),
        "docs/direction.md": articles.direction(e),
        "research/README.md": notes.overview(e),
        "research/grip.md": notes.monthly(e),
        "research/medical.md": notes.medical(e),
        "research/agreement.md": notes.agreement(e),
        "research/checks.md": notes.checks(e),
        "research/exchanges.md": notes.exchanges(e),
        "research/methods.md": notes.methods(e),
        "research/follow-up.md": notes.followup(e),
        "research/changes.md": comparison(e),
        **{"research/" + k: v for k, v in e.files().items()},
    }
    for slug in APPENDICES:
        path = f"docs/{slug}.md"
        if (ROOT / path).exists():
            pages[path] = notice(original(path), e.clock)
    return {
        name: "\n".join(x.rstrip() for x in value.strip().splitlines()) + "\n"
        if name.startswith("research/")
        else value
        for name, value in pages.items()
    }


def validate_links(contents, directory):
    for path, content in contents.items():
        if not path.endswith(".md") or (path.startswith("docs/") and path[5:-3] in APPENDICES):
            continue
        for target in re.findall(r"\]\(([^)\s]+)\)", content):
            if target.startswith("https://"):
                continue
            rel, _, anchor = target.partition("#")
            f = ROOT / path
            to = (f.parent / rel if rel else f).resolve()
            key = to.relative_to(ROOT.resolve()).as_posix()
            if key not in contents and not to.is_file() and not (directory / key).is_file():
                raise ValueError(f"{path} → {target}")
            if anchor and key.startswith("research/"):
                source = contents.get(key) or to.read_text("utf8")
                names = re.findall(r"^#+\s+(.+)$", source, re.M)
                assert anchor in {
                    re.sub(r"[^\w -]", "", s.lower()).replace(" ", "-") for s in names
                }, target


def check_scope(e, contents, prior, directory=ROOT):
    now = contents["README.md"]
    start = "## Steps to reproduce"
    assert now.split(start)[0] == prior.split(start)[0]
    assert now.split("## Opportunities")[-1] == prior.split("## Opportunities")[-1]
    a, b = [[s for s in doc.splitlines() if re.match(r"^\d+\.\s", s)] for doc in [prior, now]]
    assert len(a) == len(b) == len(CHAPTERS)
    for step, (old, new) in enumerate(zip(a, b, strict=True), 1):
        if step > 13:
            assert old == new
        else:
            n = e.count(step)["either"]
            if step == 1:
                assert new.endswith(f"[{n:,}]({e.url}#inventory/individual) as relevant.")
                continue
            assert new.endswith(f"[{n:,} biomarkers]({e.url}#step-{step}/kept) remain.")
            if step < 12:
                assert "## Painful losses" in contents[f"docs/{CHAPTERS[step - 1][1]}.md"]
                continue
            lines = contents[f"research/retained-{step}.md"].splitlines()
            assert sum(line.startswith("| [") for line in lines) == n
    chapter = contents["docs/screen.md"]
    assert chapter.startswith(articles.OPENING + articles.PURPOSE + articles.PLAN)
    assert re.findall(r"^### (.*)$", chapter, flags=re.M) == [
        "How we test each biomarker",
        *articles.HEADINGS,
        "Calculated LDL cholesterol",
        "Painful losses",
    ]
    assert all(
        f"grip-{key}.png" in chapter
        and (directory / "research/figures" / f"grip-{key}.png").is_file()
        for key in ASSETS
    )
    assert not any(t in chapter for t in ("C-index", "paired margin", "sign flip"))
    assert "smooth" in chapter and "the same restricted test" in chapter
    assert chapter.count("#### Scoring uncertain estimates\n") == 1
    assert "### Scoring uncertain estimates" in contents["research/methods.md"]
    assert "## Assay resolution" in contents["research/rms.md"]
    assert (directory / "research/figures/rms.png").is_file()
    assert (directory / "research/figures/extensions.png").is_file()
    for key in ["screen", "direction"]:
        assert "### Painful losses" in contents[f"docs/{key}.md"]
    direct = contents["docs/direction.md"]
    assert direct.startswith("# " + CHAPTERS[12][0] + "\n")
    assert CHAPTERS[12][0] in chapter and CHAPTERS[12][0] in b[12]
    assert DIRECTION in b[12]
    assert "recognition.md#guidelines-and-recommendations" in direct.split("### Painful losses")[0]
    records = contents["research/medical.md"]
    for s, label in ((1, "Men"), (2, "Women")):
        assert records.count(f"**{label} · ") == len(e.set(12, s))
    for k in e.set(12):
        assert records.count(notes.review_card(e, k)) == 1
    assert notes.agreement_table(e) in contents["research/agreement.md"]
    assert notes.agreement_table(e) not in direct
    assert all(
        v["input"].startswith(QUESTION) and v["description"] in v["input"]
        for v in e.reviews.values()
    )
    check_inventory(e, contents)
    validate_links(contents, directory)


def check_inventory(e, contents):
    d = browser.directory(e)
    assert len(d["raw"]) == e.count(1)["either"]
    for index, record in (("metric", d["rows"]), ("entry", d["raw"])):
        keys = {a["k"] for a in record}
        targets = set(
            re.findall(re.escape(e.url) + rf"#{index}/(\d+)", "\n".join(contents.values()))
        )
        assert set(map(int, targets)) <= keys, (index, set(map(int, targets)) - keys)
    for n in range(2, 12):
        accepted = {
            r["k"]
            for r in d["rows"]
            if (n == 2 and all(v["i"] != 2 for v in r["steps"]))
            or any(v["ok"] and v["i"] == n for v in r["steps"])
        }
        assert len(accepted) == e.count(n)["either"]
    ledger = [json.loads(r) for r in contents["research/decisions-9-11.jsonl"].splitlines()]
    assert len({r["metric"] for r in ledger}) == len(ledger) == e.count(8)["either"]
    assert all(r["step9"]["locator"] and r["step9"]["note"] for r in ledger)
    assert {
        r["metric"]
        for r in ledger
        if any(g["available"] for g in r.get("step11", {}).get("by_sex", []))
    } == e.set(11)
    assert len(contents["research/discoveries.jsonl"].splitlines()) == len(guidelines.NEW) + 1
    for slug, section in (
        ("recognition", "Guidelines and recommendations"),
        ("surveys", "Databases"),
    ):
        chapter = contents[f"docs/{slug}.md"]
        assert (
            chapter.index("## Painful losses")
            < chapter.index("[Next →")
            < chapter.index("## " + section)
        )
    ids = [int(x) for x in re.findall(r"^\| (\d+) \|", contents["docs/recognition.md"], re.M)]
    assert sorted(ids) == sorted(guidelines.accessible.ACTIVE)
    assert not any(r["step9"]["doc"] in guidelines.accessible.EXCLUDED for r in ledger)
    assert (HERE / "open/README.md").read_text("utf8") == guidelines.archive.public_notes()


def publish(out, meta, write=False):
    scope = read_json(SCOPE)
    if scope != pin():
        raise ValueError("The study no longer matches the screening lock")

    def original(name):
        return git("show", scope["commit"] + ":" + name)

    e = Evidence(meta, scope["clock"])
    pages = render(e, original)
    out.mkdir(exist_ok=True, parents=True)
    dest = ROOT if write else out / "preview"
    charts = dest / "research/figures"
    figures.render(charts, e.rows[53, 1], e.series(53, 1))
    figures.rms_examples(charts, e)
    for name, value in pages.items():
        p = dest / name
        p.parent.mkdir(parents=True, exist_ok=True)
        raw = value.encode("utf8")
        if not p.is_file() or p.read_bytes() != raw:
            p.write_bytes(raw)
    fields = sorted(
        [
            *pages,
            "research/release.json",
            "research/figures/rms.png",
            "research/figures/extensions.png",
            *(f"research/figures/grip-{v}.png" for v in ASSETS),
        ]
    )
    write_json(
        dest / "research/release.json", {**meta, "tag": e.tag, "clock": e.clock, "through": 13}
    )
    check_scope(e, pages, original("README.md"), dest)
    html = browser.build(e)
    assert html.count("/*STUDY*/") == 0
    (out / HTML).write_bytes(html.encode("utf8"))
    (out / "screen-reader.js").write_bytes(
        html.partition("<script>")[2].partition("</script>")[0].encode("utf8")
    )
    paper.make(e, charts, out / PDF)
    (out / "SHA256SUMS").write_bytes(
        "".join(f"{sha256(out / f)}  {f}\n" for f in (HTML, PDF)).encode("ascii")
    )
    (out / "files.txt").write_bytes(("\n".join(fields) + "\n").encode("utf8"))
    (out / "release.txt").write_text(e.tag, encoding="utf8")
    (out / "notes.md").write_text(
        f"[Read the supplement]({e.url}paper.pdf) · [Explore the curves]({e.url}) · [All changes]({e.browse}research/changes.md)\n\n"
        f"Step 12 retained {e.count(12)['men']} biomarkers in men and {e.count(12)['women']} in women. Step 13 retained {e.count(13)['men']} and {e.count(13)['women']}, respectively.\n\n"
        f"[Repeat judgments]({e.browse}research/agreement.md) agreed on {e.agreement['overall']['same_verdict']}/{len(e.reviews)} verdicts and {e.agreement['overall']['same_decision']}/{len(e.reviews)} selection decisions. Only the first run determined eligibility.\n\n"
        f"Results are pooled associations in the development sample. Study populations and missing follow-up may affect the findings. This release stops after Step 13. The [{e.clock} clock]({e.source}) remains unchanged.\n",
        encoding="utf8",
    )
    print(
        f"{len(fields)} source pages and figures, a PDF and an interactive study checked against {e.tag}."
    )


def main():
    p = argparse.ArgumentParser()
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--pin", action="store_true")
    group.add_argument("--preview", action="store_true")
    group.add_argument("--live", action="store_true")
    group.add_argument("--check", action="store_true")
    p.add_argument("--out", type=Path, default=ROOT / "output/screening")
    args = p.parse_args()
    if args.pin:
        full_check()
        write_json(SCOPE, pin())
        return
    if args.check:
        sc = read_json(SCOPE)
        if sc != pin():
            raise ValueError("Release mismatch")
        info = read_json(HERE / "release.json")
        e = Evidence(info, sc["clock"])

        def original(f):
            return git("show", sc["commit"] + ":" + f)

        content = render(e, original)
        check_scope(e, content, original("README.md"))
        for path, text in content.items():
            if (ROOT / path).read_bytes() != text.encode("utf8"):
                raise ValueError(path)
        return
    publish(args.out, identity(args.live), args.live)


if __name__ == "__main__":
    main()
