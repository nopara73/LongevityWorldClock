"""Exercise the files a reader receives, separately from the training code."""

import hashlib
import json
import math
import random
import re
import shutil
import subprocess
from collections import Counter
from datetime import date
from types import MappingProxyType

import numpy as np
import pytest
from pypdf import PdfReader
from scipy.interpolate import CubicSpline

from lwc.files import ROOT, sha256
from lwc.inputs import compute, lorentz
from lwc.score import evaluate
from paper import build, clocks, manuscript, metadata, text
from paper.steps import GROUPS, STEPS
from paper.study import LABELS, SIDES, Study, grid, interval
from paper.turns import illustration

INFO = dict(
    source="a" * 40, authors=["One-user", "Another"], date="2026-12-20", version="v2026-12-20.3"
)


@pytest.fixture(scope="module")
def study():
    return Study()


@pytest.fixture(scope="module")
def pages(study):
    """Build the default edition once. Tests with different metadata build their own."""
    return MappingProxyType(build.pages(INFO, study))


@pytest.fixture(scope="module")
def artifacts(tmp_path_factory, study, pages):
    out = tmp_path_factory.mktemp("paper")
    build.build(out, INFO, study, generated=pages)
    return out


def test_calver():
    launch = date(2026, 12, 20)
    assert metadata.next_version(launch, []) == "v2026-12-20.3"
    tags = ["v2026-12-20.11", "v2026-12-20.9", "v2026-12-20.90-x", "v2026-12-19.99"]
    assert metadata.next_version(launch, tags) == "v2026-12-20.12"
    assert metadata.next_version(date(2026, 12, 21), tags) == "v2026-12-21.1"
    assert metadata.next_version(date(2026, 12, 21), [*tags, "v2026-12-21.1"]) == "v2026-12-21.2"
    for bad in (
        {"version": "0.2.0"},
        {"date": "2026-12-12"},
        {"authors": ["a", "A"]},
        {"authors": ["a\nb"]},
        {"source": "master"},
    ):
        with pytest.raises(ValueError):
            metadata.validate({**INFO, **bad})


def test_byline_covers_recent_commits_without_bots(monkeypatch):
    users = [{"type": "User", "login": "One-user"}, {"type": "Bot", "login": "github-actions[bot]"}]
    commits = [
        {"author": None},
        {"author": {"type": "User", "login": "one-USER"}},
        {"author": {"type": "User", "login": "Another"}},
    ]
    assert metadata.contributors(users, commits) == INFO["authors"]
    with pytest.raises(ValueError):
        metadata.contributors(users[1:], [])
    with pytest.raises(ValueError):
        metadata.contributors([dict(type="User", login="An<invalid>")], [])
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    with pytest.raises(ValueError):
        build.identify(release=True)


def test_readme_contract(study, pages):
    readme = pages["README.md"]
    blocks = readme.strip().split("\n\n")
    assert blocks[:3] == [
        "# Longevity World Clock (LWC)",
        "Status: Seeking Feedback · [Download Paper (PDF, v2026-12-20.3)]("
        "https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-20.3/Longevity-World-Clock.pdf)"
        " · [Open Calculator](https://nopara73.github.io/LongevityWorldClock/)"
        f" · [Interactive Guide]({metadata.reader(INFO)})",
        "## Abstract",
    ]
    split_at = blocks.index("## Steps to reproduce")
    assert 1 <= len(blocks[3 : split_at - 4]) <= 3
    assert blocks[3 : split_at - 4] == list(text.ABSTRACT)
    formulas = blocks[split_at - 4 : split_at]
    for i, side in enumerate(SIDES):
        h, eq = formulas[2 * i : 2 * i + 2]
        f = study[side]["formula"]
        assert h == f"## [{side.title()} · {len(f['fields'])} inputs](docs/{side}.md)"
        assert eq == text.equation(side, f) and eq in pages[f"docs/{side}.md"]
        assert eq.startswith("```math\n") and eq.endswith("\n```")
        # A score and an unrelated age equation could satisfy two substring
        # checks. Require the complete sum to be the argument of the year map.
        lhs, rhs = eq.split("=")
        assert rf"\mathrm{{LWC}}_{{\mathrm{{{side}}}}}" in lhs
        assert r"\substack{\text{Biological age}\\\text{in years}}" in lhs
        start = (
            r"18 + \int_{18}^{\infty} "
            rf"\widehat{{F}}_{{\mathrm{{{side}}},a}}\!\left("
        )
        end = r"\right)\,\mathrm{d}a"
        rhs = rhs.removesuffix("\n```").strip()
        assert rhs.startswith(start) and rhs.endswith(end)
        body = rhs[len(start) : -len(end)].strip()
        assert body.startswith(r"\begin{aligned}") and body.endswith(r"\end{aligned}")
        terms = body.removeprefix(r"\begin{aligned}").removesuffix(r"\end{aligned}")
        prefix = "f" if side == "men" else "g"
        order = ("🩺", "⌚", "📏", "🗜️", "💨", "🩸", "🧪")
        expected = []
        for j, term in enumerate(f["terms"], 1):
            metric = term["metric"]
            tools = text.equipment_icons(metric)
            icons = "".join(rf"\text{{{icon}}}\enspace" for icon in tools)
            row = rf"&{prefix}_{{{j}}}({icons}\text{{{LABELS[metric][0]}}})"
            expected.append((max(map(order.index, tools)), j, row))
        assert [row.strip() for row in terms.split(r"\\")] == [
            ("{}+{}" if pos else "") + row for pos, (_, _, row) in enumerate(sorted(expected))
        ]
        assert not {"age", "birth", "dob"} & set(f["fields"])
    end = blocks.index("## Opportunities for individualization")
    tail = blocks[split_at + 1 : end]
    assert (
        "\n\n".join(blocks[end:])
        == """\
## Opportunities for individualization

Three steps in particular lend themselves to personalization.

- **[Step 8 — Accessibility](docs/access.md).** If you already get an annual DEXA scan, you have little reason to exclude it.
- **[Step 9 — Recommendations](docs/recognition.md).** You may be familiar with guidelines and recommendations we overlooked.
- **[Step 11 — Databases](docs/surveys.md).** If you have access to better data, you might be able to identify better targets.

Just point your clanker at this repository, tell it what you’d change and let it get to work."""
    )
    for i in (8, 9, 11):
        path = f"docs/{STEPS[i - 1][1]}.md"
        assert f"]({path})" in blocks[end + 2]
        assert pages[path].startswith("# " + STEPS[i - 1][0])
    assert tail[-3] == "### How do we build the clock?"
    assert tail[-2] == "Both clocks require every biomarker and every input to pass Step 14."
    tail = tail[:-2] + tail[-1:]
    assert tail[::2] == [f"### {label}" for label in GROUPS.values()]
    assert [int(group.split(".", 1)[0]) for group in tail[1::2]] == [1, 3, 9, 11, 15]
    steps = [line for group in tail[1::2] for line in group.splitlines()]
    assert len(steps) == len(set(page for title, page in STEPS)) == 22
    assert len(tail) == 10 and all(("<br>" in row) == (i < 14) for i, row in enumerate(steps))
    for step, line in enumerate(steps[:13], 1):
        if "<br>" in line:
            view = "inventory/individual" if step == 1 else f"step-{step}/kept"
            suffix = "" if step == 1 else " biomarkers"
            count = f"[{study.survivors[step - 1]:,}{suffix}]"
            assert count + f"({metadata.reader(INFO, view)})" in line
    steps[0], description = steps[0].split("<br>")
    assert description == (
        f"We consider ~{study.dna_scale} possible ways a human being can be described. "
        f"Of these, we identify [{study.screen['raw']:,}]"
        f"({metadata.reader(INFO, 'inventory/individual')}) as relevant."
    )
    steps[1], definitions = steps[1].split("<br>")
    assert definitions == (
        "We eliminate duplicates, remove subjective assessments and replace qualitative "
        "concepts with measurable quantities wherever possible. "
        f"[{study.survivors[1]:,} biomarkers]({metadata.reader(INFO, 'step-2/kept')}) remain."
    )
    assert steps[1] == "2. [Decide what qualifies as a biomarker](docs/filters.md)"
    steps[2], age = steps[2].split("<br>")
    assert age == (
        "Most second-generation aging clocks we reviewed use chronological age as an input. "
        "If we’re trying to measure how old you are biologically, telling the clock how old you "
        "are chronologically gives it part of the answer. We therefore exclude age-dependent "
        f"biomarkers. [{study.survivors[2]:,} biomarkers]({metadata.reader(INFO, 'step-3/kept')}) remain."
    )
    for n, title, slug, sentence in [
        (
            4,
            "personal history",
            "personal-history",
            "We want to know what shape you’re in, regardless of how you got there.",
        ),
        (
            5,
            "progression",
            "progression",
            "We want to know what shape you’re in, regardless of whether you’re getting better or worse.",
        ),
    ]:
        steps[n - 1], copy = steps[n - 1].split("<br>")
        assert steps[n - 1] == f"{n}. [Eliminate measurements of {title}](docs/{slug}.md)"
        assert (
            copy
            == f"{sentence} [{study.survivors[n - 1]:,} biomarkers]({metadata.reader(INFO, f'step-{n}/kept')}) remain."
        )
    steps[5], behavior = steps[5].split("<br>")
    assert steps[5] == "6. [Eliminate measurements of volition](docs/behavior.md)"
    assert behavior == (
        "You can walk faster simply by deciding to. You cannot increase your maximum walking "
        "speed the same way. We exclude measurements that can be improved by an act of will alone. "
        f"[{study.survivors[5]:,} biomarkers]({metadata.reader(INFO, 'step-6/kept')}) remain."
    )
    steps[6], modifiability = steps[6].split("<br>")
    assert modifiability == (
        "We want targets we can actually do something about. "
        f"[{study.survivors[6]:,} biomarkers]({metadata.reader(INFO, 'step-7/kept')}) remain."
    )
    steps[7], access = steps[7].split("<br>")
    assert access == (
        "We want measurements that are widely available. "
        "To make this less arbitrary, we use routine bloodwork as our benchmark for "
        "accessibility."
        f" [{study.survivors[7]:,} biomarkers]({metadata.reader(INFO, 'step-8/kept')}) remain."
    )
    steps[8], use = steps[8].split("<br>")
    assert steps[8] == "9. [Require a recommended use](docs/recognition.md)"
    assert use == (
        "We excluded measurements with no documented recommendation for their use. "
        f"[{study.survivors[8]:,} biomarkers]({metadata.reader(INFO, 'step-9/kept')}) remain."
    )
    steps[9], research = steps[9].split("<br>")
    assert (
        steps[9] == "10. [Require a dedicated systematic review or meta-analysis](docs/reviews.md)"
    )
    assert research == (
        "We want well-researched biomarkers. We use the existence of a dedicated "
        "systematic review or meta-analysis as a proxy for that. "
        f"[{study.survivors[9]:,} biomarkers]({metadata.reader(INFO, 'step-10/kept')}) remain."
    )
    steps[10], description = steps[10].split("<br>")
    assert steps[10] == "11. [Acquire age and mortality data](docs/surveys.md)"
    assert description == (
        "We need to know each person’s age and sex at the time of measurement, how long they were followed and whether they died during that period. "
        f"[{study.survivors[10]:,} biomarkers]({metadata.reader(INFO, 'step-11/kept')}) remain."
    )
    steps[11], description = steps[11].split("<br>")
    assert steps[11] == "12. [Require predictive value for mortality](docs/screen.md)"
    assert description == (
        "We can argue endlessly about what constitutes good health. Death leaves considerably less room for interpretation. "
        f"[{study.survivors[11]:,} biomarkers]({metadata.reader(INFO, 'step-12/kept')}) remain."
    )
    steps[12], description = steps[12].split("<br>")
    assert steps[12] == "13. [Exclude conflicts with recommendations](docs/direction.md)"
    assert description == (
        "We exclude a relationship if any of our 99 sources recommends moving in the opposite direction. "
        f"[{study.survivors[12]:,} biomarkers]({metadata.reader(INFO, 'step-13/kept')}) remain."
    )
    steps[13], description = steps[13].split("<br>")
    assert steps[13] == "14. [Eliminate unreliable measurements](docs/repeatability.md)"
    kept = json.loads((ROOT / "studies/variation/retained-14.json").read_text(encoding="utf-8"))
    assert set(kept["retained"]) == {
        k for k, r in study.retest.items() if r["decision"] == "retain"
    }
    assert description == (
        "If your health hasn’t changed, your biological age shouldn’t either. "
        f"[{len(kept['retained']):,} biomarkers]({metadata.reader(INFO, 'step-14/kept')}) remain."
    )
    assert all("<br>" not in step for step in steps[14:])
    assert [page for title, page in STEPS] == [
        "inventory",
        "filters",
        "age-dependency",
        "personal-history",
        "progression",
        "behavior",
        "modifiability",
        "access",
        "recognition",
        "reviews",
        "surveys",
        "screen",
        "direction",
        "repeatability",
        "model",
        "missing",
        "groups",
        "ranking",
        "panel",
        "risk-curves",
        "performance",
        "years",
    ]
    for i, step in enumerate(steps, 1):
        m = re.fullmatch(rf"{i}\. \[([^\]]+)\]\((docs/[a-z-]+\.md)\)", step)
        assert m and m[2] in pages
        name, slug = STEPS[i - 1]
        assert step == f"{i}. [{name}](docs/{slug}.md)"
        if i < len(steps):
            assert f"[Next → {STEPS[i][0]}]({STEPS[i][1]}.md)" in pages[m[2]]
    assert "inventory" in steps[0] and "years" in steps[-1]
    assert GROUPS[11] == "What makes a longevity biomarker?"
    assert pages["docs/screen.md"].startswith(
        "# Require predictive value for mortality\n\nEven if we replaced every biomarker"
    )
    assert (
        f"We selected {study.screen['documents']} guidelines and recommendations covering preventive medicine, clinical practice, sports science and longevity. We excluded measurements for which none of these sources recommended a use."
        in pages["docs/recognition.md"]
    )
    for _, slug in STEPS:
        body = pages[f"docs/{slug}.md"]
        assert "We fixed the source list before this reassessment" not in body
        assert not any(
            p in body
            for p in (
                "screen-history.md",
                "Changes by edition",
                "earlier equation",
                "old workbook",
                "previous release",
            )
        )
    assert "Convert the mortality score to years" in steps[-1]
    for name, page in pages.items():
        if name.endswith(".md") and "[Next →" in page:
            ending = page.partition("[Next →")[0].rstrip()
            assert not ending.endswith("?"), name
    for author in INFO["authors"]:
        assert f'  - name: "{author}"' in pages["CITATION.cff"]


def test_painful_losses_link_the_exact_decisions(study, pages):
    for step, (_, slug) in enumerate(STEPS, 1):
        page = pages[f"docs/{slug}.md"]
        if step == 14:
            block = page.split("## Painful losses\n\n", 1)[1]
            lines = block.partition("\n\n")[0].splitlines()
            assert lines[:2] == ["| Measurement | Why it fell out |", "|---|---|"]
            highlighted = set()
            for line in lines[2:]:
                _, names, reason, _ = line.split("|")
                ids = [int(k) for k in re.findall(r"#test/(\d+)\)", names)]
                assert ids and reason.strip()
                for k in ids:
                    assert metadata.reader(INFO, f"test/{k}") in names
                    assert study.retest[k]["decision"] != "retain"
                    assert k not in highlighted
                    highlighted.add(k)
            assert {
                k for k, row in study.retest.items() if row["decision"] == "inputs"
            } <= highlighted
            assert "#step-14/readings" in page
            assert "#step-14/all" in block
            for outcome in ("below", "insufficient", "untested", "inputs"):
                n = sum(r["decision"] == outcome for r in study.retest.values())
                if n:
                    assert re.search(rf"\[{n} [^\]]+\]\([^)]*#step-14/{outcome}\)", page)
                else:
                    assert f"#step-14/{outcome}" not in page
            assert "#step-14/kept" in page and "Step 13" in page
            continue
        if step not in range(2, 14):
            assert "## Painful losses" not in page
            continue
        block = page.split("## Painful losses\n\n", 1)[1].split("\n\n[Next → ")[0]
        if step >= 12:
            assert study.evidence.url in block
            for metric, side in re.findall(r"#(?:test|review)/(\d+)(?:/(men|women))?", block):
                sexes = [SIDES.index(side) + 1] if side else (1, 2)
                assert any(
                    int(metric) in study.evidence.set(step - 1, sex) - study.evidence.set(step, sex)
                    for sex in sexes
                ), metric
        else:
            rows = block.partition("\n\n")[0].splitlines()
            assert rows[:2] == ["| Measurement | Why it fell out |", "|---|---|"]
            assert len(rows) > 2
            for row in rows[2:]:
                _, link, reason, _ = row.split("|")
                assert reason.strip() and metadata.reader(INFO, "") in link
                kind, key, side = re.search(r"#(entry|test)/(\d+)(?:/(men|women))?", link).groups()
                if kind == "entry":
                    assert step == 2 and int(key) in study.catalogue["raw"]
                elif side:
                    assert step == 11
                    assert study.catalogue["metrics"][int(key)][side]["exit"] == step - 1
                else:
                    assert study.first_exclusion[int(key)] == step
    assert "For families such as circulating proteins" not in pages["docs/modifiability.md"]
    assert "#test/98" in pages["docs/screen.md"]
    assert "#test/93" in pages["docs/screen.md"]
    assert "#test/6636/women" in pages["docs/model.md"]
    for k in (866, 911, 6705):
        result = study.catalogue["metrics"][k]["women"]
        assert result["mortality"]["pass13"] and result["exit"] == 13
        assert f"#test/{k}" in pages["docs/repeatability.md"]
    assert study.catalogue["metrics"][7085]["women"]["exit"] in ("selection", None)
    assert "Passed Step 14" in pages["docs/model.md"]
    for side in SIDES:
        frequency = {r["metric"]: r for r in study[side]["path"]["stability"]}
        assert {7, 53, 958} <= set(frequency) and {115, 866, 1454, 6705, 7235}.isdisjoint(frequency)
        assert 7085 in frequency
        assert (165 in frequency) == (side == "men")
        assert {136, 1235, 2719}.intersection(frequency) == (
            {136, 1235, 2719} if side == "women" else set()
        )
        assert frequency[7]["selected"] and not frequency[53]["selected"]
        assert frequency[958]["selected"] == (side == "women")
        assert set(frequency) == set(study[side]["path"]["panels"]["full"]["ids"])
        assert {r["metric"] for r in frequency.values() if r["selected"]} == {
            t["metric"] for t in study[side]["formula"]["terms"]
        }
        for r in study[side]["path"]["stability"]:
            if r["n"] and not r["selected"]:
                assert f"#test/{r['metric']}/{side}" in pages["docs/panel.md"]
    assert "#entry/8407)" in pages["docs/filters.md"]


def test_guidelines_are_grouped_and_link_their_own_step_9_decisions(study, pages):
    page = pages["docs/recognition.md"]
    body, directory = page.split("\n## Guidelines and recommendations\n")
    assert body.index("## Painful losses") < body.index("[Next → ")
    assert "](#guidelines-and-recommendations)" in body
    docs = study.catalogue["docs"]
    assert len(docs) == 99 and 13 not in docs
    counts = Counter(
        r["doc"]
        for m in study.catalogue["metrics"].values()
        if (r := m["decisions"].get(8)) and r["allow"]
    )
    assert len(docs) == study.screen["documents"]
    assert counts.total() == study.survivors[8]
    notes = study.catalogue["links"]
    index, *sections = directory.split("\n### ")
    assert len(sections) > 1
    found = []
    for section in sections:
        heading, _, table = section.partition("\n")
        slug = heading.lower().replace(",", "").replace(" ", "-")
        assert f"[{heading}](#{slug})" in index
        rows = [line for line in table.splitlines() if re.match(r"^\| \d+ \|", line)]
        assert rows, heading
        for row in rows:
            number, source, matches = row.strip("| ").split(" | ")
            doc = docs[int(number)]
            found.append(doc["doc"])
            url = notes.get(doc["url"], {}).get("url", doc["url"])
            assert source.startswith(f"[{doc['source']}]({url})")
            n = counts[doc["doc"]]
            target = metadata.reader(INFO, "step-9/kept?source=" + number)
            assert matches == (f"[{n:,}]({target})" if n else "0")
    assert sorted(found) == sorted(docs)


def test_recommendation_and_volition_history_stays_separate(study, pages):
    from lwc.catalogue import SOURCE_SPAN
    from lwc.compare_access import GUIDELINES97, GUIDELINES97_LOCK

    before = study.editions["guidelines97"]
    check = study.source_check
    after = study.editions["current"]
    assert before["edition"] == GUIDELINES97 and before["lock"] == GUIDELINES97_LOCK
    assert check["lock"] not in (before["lock"], after["lock"])
    assert check["documents"] == sha256(ROOT / "evidence/documents.jsonl")
    for i, d in enumerate(check["changes_from_97"]):
        assert check["counts"][i] == before["counts"][i] + len(d["added"]) - len(d["removed"])
    assert len(set(check["entered4"])) == check["counts"][2]
    assert len(set(check["step4"])) == check["counts"][3]
    assert set(check["step4"]) <= set(check["entered4"])
    assert len(study.passed_volition) == study.survivors[5]
    text = pages["docs/screen-history.md"]
    from lwc.compare_access import BEFORE_STATE, BEFORE_STATE_LOCK

    prev = study.editions["previous"]
    assert prev["edition"] == BEFORE_STATE and prev["lock"] == BEFORE_STATE_LOCK
    assert "/blob/v2026-12-25.5/docs/screen-history.md" in text
    assert f"| End of step | v2026-12-25.5 | {INFO['version']} |" in text
    prior = [*after["counts"], *[r["either"] for r in after["sex"]]]
    for old, n in zip(prior, study.survivors[:13], strict=True):
        assert f"| {old:,} | {n:,} | {n - old:+,} |" in text
    for side in SIDES:
        assert f"{INFO['version']} uses {study.n_inputs(side)}." in text
    assert "provenance/readout-comparison.json" in text
    assert "provenance/reliability-comparison.json" in text
    assert "v2026-12-27.7" in text
    assert "provenance/scale-comparison.json" in text
    assert "v2026-12-28.2" in text
    assert "provenance/rms-comparison.json" in text
    assert "v2026-12-28.1" in text
    assert "provenance/shape-comparison.json" in text
    assert "v2026-12-27.9" in text
    assert "provenance/repeatability-comparison.json" in text
    assert "v2026-12-27.8" in text
    assert "research/changes.md" in text
    assert "v2026-12-27.5" in text
    assert SOURCE_SPAN in study.editions["documents"]["edition"]
    assert "../docs/model.md" in pages["research/README.md"]
    assert "This study ends at Step 13" not in pages["research/README.md"]
    assert "This page describes the [" not in (ROOT / "docs/assays.md").read_text("utf-8")
    assert "An unavailable section contributes no evidence." in (
        ROOT / "research/reproduce.md"
    ).read_text(encoding="utf-8")


def test_each_step_opens_its_own_counts_and_evidence(study, pages):
    history = pages["docs/screen-history.md"]
    assert INFO["version"] in history and "v2026-12-25.5" in history
    assert "Difference across editions" in history and "Removed here" in history
    total, kept = study.repeat_counts["total"], study.repeat_counts["retain"]
    assert f"](repeatability.md) | {total:,} | {total - kept:,} | {kept:,} |" in history
    assert "/blob/v2026-12-27.6/studies/variation/decisions-14.md" in history
    for step, (title, slug) in enumerate(STEPS[:13], 1):
        body = pages[f"docs/{slug}.md"]
        n = study.survivors[step - 1]
        assert body.startswith("# " + title + "\n")
        if step >= 3:
            before = study.survivors[step - 2]
            assert (
                f"| [{step}. {title}]({slug}.md) | {before:,} | {before - n:,} | {n:,} |" in history
            )
        if step > 11:
            assert f"[{n} biomarkers]({study.evidence.url}#step-{step}/kept)" in body
            for sex in SIDES:
                count = study.evidence.count(step)[sex]
                assert (
                    f"[{count} in {sex}]({study.evidence.url}#step-{step}/kept?sex={sex})" in body
                )
            continue
        if step == 1:
            assert f"{n:,}" in body and "#inventory" in body
            continue
        url = metadata.reader(INFO, f"step-{step}")
        assert set(re.findall(r"#step-(\d+)", body)) == {str(step)}
        assert f"{url}/kept)" in body and f"{url}/lost)" in body
        if step == 2:
            assert f"[{n:,} distinct objective measurements]" in body
            continue
        before = study.survivors[step - 2]
        if step <= 10:
            assert f"[{n:,} passed]({url}/kept)" in body
            assert f"[{before - n:,} fell out]({url}/lost)" in body
            continue
        by_sex = study.sex_counts[f"r{step - 1}"]
        for sex in SIDES:
            assert f"[{by_sex[sex]}]({url}/kept?sex={sex})" in body
        assert f"[{n}]({url}/kept)" in body
        assert f"[{before - n}]({url}/lost)" in body


def test_published_budgets_show_the_first_crossing_without_early_rounding(study, pages):
    for side in SIDES:
        path = study[side]["path"]
        summary = (
            pages["docs/full-results.md"].split(f"## {side.title()}\n", 1)[1].split("## ", 1)[0]
        )
        for row in path["curve"]:
            gain = (row["c"] - 0.5) / (path["full_oof"] - 0.5)
            assert f"| {row['c']:.5f} | {gain:.2%} |" in summary
            if row["budget"] == path["chosen_budget"]:
                assert gain >= 0.95
                assert f"| **{row['budget']}** |" in summary
            elif row["budget"] < path["chosen_budget"]:
                assert gain < 0.95
    assert {118, 1239} <= {t["metric"] for t in study["men"]["formula"]["terms"]}


def test_equations_name_measurements_without_decomposing_them(study):
    assert text.equipment_icons(7414) == ("🩺",)  # Two pressures from the same cuff.
    assert text.equipment_icons(6628) == ("📏", "🗜️")  # Arm circumference and skinfold.
    assert text.equipment_icons(103) == ("🩸",)
    assert text.equipment_icons(118) == ("🧪",)
    for side in SIDES:
        form = study[side]["formula"]
        eq = text.equation(side, form)
        names = re.findall(r"\\text\{([^{}]+)\}\)", eq)
        assert len(names) == len(form["terms"])
        assert Counter(names) == Counter(LABELS[t["metric"]][0] for t in form["terms"])
        from lwc.inputs import bill

        assert set(bill([t["metric"] for t in form["terms"]])) == set(form["fields"])
        assert not any("gum" in name.lower() or "attachment" in name.lower() for name in names)


@pytest.mark.parametrize("side", SIDES)
def test_publication_requires_current_years_table(tmp_path, monkeypatch, side):
    # Exercise the same check as the publisher, without modifying a study file.
    from lwc import lock

    for name in [*lock.reference_hashes(), "years-lock.json"]:
        shutil.copyfile(lock.RESULTS / name, tmp_path / name)
    monkeypatch.setattr(lock, "RESULTS", tmp_path)
    lock.verify_reference()
    target = tmp_path / f"years-{side}.json"
    target.unlink()
    with pytest.raises(FileNotFoundError):
        lock.verify_reference()
    # A shared smoothing fit may be byte-identical. Alter one ordinate explicitly.
    content = json.loads((tmp_path / f"years-shared-{side}.json").read_bytes())
    content["years"][1] += 0.001
    target.write_text(json.dumps(content), encoding="utf8")
    with pytest.raises(ValueError, match="Reference or equation changed"):
        lock.verify_reference()


def test_unchanged_chapters_are_left_in_place(tmp_path):
    pages = {"chapter.md": "kept\n", "appendix.md": "old\n"}
    build.save_text(tmp_path, pages)
    prior = (tmp_path / "chapter.md").stat().st_mtime_ns
    pages["appendix.md"] = "updated\n"
    build.save_text(tmp_path, pages)
    assert (tmp_path / "chapter.md").stat().st_mtime_ns == prior
    assert (tmp_path / "appendix.md").read_bytes() == b"updated\n"


def test_local_links(pages):
    docs = dict(pages)
    for path in [ROOT / "AGENTS.md", *sorted((ROOT / "docs").glob("*.md"))]:
        docs.setdefault(path.relative_to(ROOT).as_posix(), path.read_text(encoding="utf-8"))
    for name, body in docs.items():
        if name.endswith(".md"):
            assert not re.search(r"/research/(?:\?[^#]*)?#r\d+", body), name
            for link in re.findall(r"\]\(([^)\s]+)\)", body):
                if link.startswith(("https://", "#")):
                    continue
                path = (ROOT / name).parent / link.split("#", 1)[0]
                assert path.is_file() or path.relative_to(ROOT).as_posix() in docs, (name, link)


def section(pdf, name):
    return pdf.pages[next(i for i, f in enumerate(manuscript.pages()) if f.__name__ == name)]


def test_pdf_reconstruct_from_printed_values(artifacts, study):
    # Read through the PDF to catch transcription, alignment and rounding errors.
    pdf = PdfReader(artifacts / metadata.PDF, strict=True)
    assert pdf.metadata.author == ", ".join(INFO["authors"])
    assert pdf.metadata.creation_date.date() == date.fromisoformat(INFO["date"])
    first = pdf.pages[0].extract_text()
    assert all(a in first for a in INFO["authors"])
    for side in SIDES:
        d = study[side]
        raw = "\n".join(
            page.extract_text().replace("−", "-")
            for func, page in zip(manuscript.pages(), pdf.pages, strict=False)
            if func.__name__.startswith("parameters_" + side)
        )
        total = 0.0
        for i, t in enumerate(d["formula"]["terms"], 1):
            name = text.letter(side) + str(i)
            entries = re.findall(rf"^{name}\s+(.+)$", raw, flags=re.M)
            assert len(entries) == 2, entries
            line = entries[0].split()
            n = len(t["knots"])
            assert line[-n - 3] == ("ln" if t["log"] else "raw")
            center, scale, *knots = map(float, line[-n - 2 :])
            vals = [float(tok) for tok in entries[1].split() if tok != "—"]
            assert t["taper"] == 1
            assert len(vals) == len(knots) + 2
            spline = CubicSpline(knots, vals[:-2], bc_type="natural")

            def printed(x, log=t["log"], c=center, s=scale, q=knots, h=vals, fn=spline):
                z = ((math.log(x) if log else x) - c) / s
                if z < q[0]:
                    return h[0] + h[-2] * math.tanh(q[0] - z)
                if z > q[-1]:
                    return h[-3] + h[-1] * math.tanh(z - q[-1])
                return float(fn(z))

            total += printed(compute(t["metric"], d["example"], d["sex"]))
            assert max(abs(printed(x) - y) for _, x, y in grid(t, 201, margin=100)) < 0.00004
        assert total == pytest.approx(d["demo"]["score"], abs=0.00005)
        assert d["scale"](total) == pytest.approx(d["demo"]["years"], abs=0.01)


def test_live_and_versioned_calculator_links(artifacts, study, pages):
    live = metadata.CALCULATOR
    assert live == "https://nopara73.github.io/LongevityWorldClock/"
    pdf = PdfReader(artifacts / metadata.PDF)
    cover = {
        link.get_object()["/A"]["/URI"]
        for link in pdf.pages[0]["/Annots"]
        if "/A" in link.get_object()
    }
    assert live in cover
    for side in SIDES:
        doc = pages[f"docs/{side}.md"]
        assert live in doc and metadata.download(INFO, metadata.TOOL) in doc
    html = (artifacts / metadata.TOOL).read_text(encoding="utf-8")
    kit = html.split('<div class="need"', 1)[1].split('<p class="private">', 1)[0]
    sections = {
        k: set(re.findall(r'<use href="#icon-(.*?)"', body))
        for k, body in re.findall(
            r'<section class="(both|men|women)"[^>]+>(.*?)</section>', kit, re.S
        )
    }
    # Check equipment against the readings actually needed by this release.
    devices = {
        "spirometer": {"pef", "fev1", "fvc"},
        "tape": {"arm", "thigh", "waist", "hip", "height"},
        "caliper": {"triceps", "suprailiac"},
        "scale": {"mass"},
        "grip": {"grip", "other_grip"},
        "pressure": {"sbp", "dbp"},
        "watch": {"pulse"},
        "urine": {"urine_albumin", "urine_creatinine"},
        "blood": set(
            "hb hct rbc rdw wbc lymphocytes lymph_pct platelets "
            "glucose hdl tc creatinine urate albumin total_protein alp ggt alt ast bili ldh "
            "chloride iron potassium bun phosphorus tibc fpg insulin tg "
            "crp hcy b12 c_peptide ferritin folate vitd a1c".split()
        ),
    }
    expected = {}
    profiles = {side: set(study[side]["formula"]["fields"]) for side in SIDES}
    for equipment, readings in devices.items():
        use = [s for s in SIDES if profiles[s] & readings]
        if use:
            expected.setdefault("both" if len(use) == 2 else use[0], set()).add(equipment)
    assert sections == expected
    fields = set.union(*profiles.values())
    assert fields <= set.union(*devices.values())
    # These readings fell out of accessibility, lack retests or fail the new null.
    assert fields.isdisjoint({"fev6", "ecg_rate", "ogtt", "calcium", "sodium", "bicarb"})
    lung = fields & devices["spirometer"]
    assert ("Peak flow meter" in kit) == (lung == {"pef"})
    assert ("Spirometry" in kit) == bool(lung - {"pef"})
    for item in set.union(*sections.values()):
        assert html.count(f'id="icon-{item}"') == 1
    assert metadata.download(INFO, metadata.PDF) in html
    assert f"{metadata.BASE}/releases/tag/{INFO['version']}" in html
    assert 'content="no-referrer"' in html and "form-action 'none'" in html
    assert not re.search(r"\b(?:localStorage|sessionStorage|indexedDB|document\.cookie)\b", html)


def test_subgroup_evidence_and_scope_in_the_published_files(artifacts, study, pages):
    check = pages["docs/interpretation.md"]
    route = "interpretation.md#pregnancy"
    html = (artifacts / metadata.TOOL).read_text(encoding="utf-8")
    assert f"{metadata.BASE}/blob/{INFO['version']}/docs/" + route in html
    assert 'el("scope").hidden = side !== "women"' in html
    assert route in pages["docs/women.md"] and route in pages["docs/years.md"]
    assert route not in pages["docs/men.md"]
    assert "## Pregnancy" in check and "#RIDEXPRG" in check
    pdf = PdfReader(artifacts / metadata.PDF)
    discussion = " ".join(section(pdf, "discussion").extract_text().split())
    assert "Interpretation and limitations" in discussion
    assert "unsuitable during pregnancy" in discussion
    for key in ("positive", "negative"):
        result = study.limits["pregnancy"]["total"][key]
        assert f"{result['n']:,}" in check
        for body in [check, pages["docs/years.md"], discussion]:
            assert f"{result['median']:.1f}" in body
    for side in SIDES:
        assert f"{study.limits[side]['upper']:,}" in check
        assert f"{study.reference[side]['checks']['young']['over_80']:.1%}" in check


def test_public_html_against_python(artifacts, study):
    # Run the exact shipped kernel in Node. The executable contains only local code
    # and the fixture uses no patient data.
    node = shutil.which("node")
    if not node:
        pytest.fail("Install Node.js 22+ to verify the offline implementation.")
    body = (artifacts / metadata.TOOL).read_text(encoding="utf-8")
    data = json.loads(
        re.search(r'<script id="data" type="application/json">(.*?)</script>', body, re.S)[1]
    )
    assert "connect-src 'none'" in body and "<script src=" not in body
    js = re.findall(r"<script>\s*(.*?)\s*</script>", body, re.S)[0]
    script = (
        js
        + r"""
    const input=JSON.parse(require("fs").readFileSync(0,"utf8"));
    const out=input.cases.map(([sex,row]) => evaluate(input.model[sex],row));
    const ages=input.probes.map(([sex,s]) => referenceYears(input.model[sex].scale,s));
    for (const sex of Object.keys(input.model)) {
        const [,row]=input.cases.find(([s]) => s===sex);
        for (const name of ["age","dob","birth_year"]) {
            let rejected=false;
            try { evaluate(input.model[sex],{...row,[name]:25}); }
            catch(e) { rejected=e.message==="Unrecognized field"; }
            if(!rejected) throw new Error("Unexpected age input accepted");
        }
    }
    process.stdout.write(JSON.stringify({out, ages}));
    """
    )
    rng = random.Random(4501)
    cases = []
    expected = []
    probes = []
    for side in SIDES:
        d = study[side]
        scale = d["scale"]
        probes.extend(
            (side, (scale.first_tick + i) / scale.ticks_per_score)
            for i in range(-1, len(scale.years) + 1)
        )
        probes.extend((side, v) for v in (-100, -0.22, 0.85, 1.0, 1.2, 2.5, 10))
        example = d["example"]
        profiles = [example, {}, *[{**example, k: 0} for k in example]]
        for changes in (
            dict(waist=50),
            dict(waist=35),
            dict(height=66),
            dict(height=400),
            dict(waist=49, height=194, mass=103),
            dict(pef=1e6),
            dict(esr=0),
            dict(esr=-1),
            dict(esr=1e-100),
            dict(crp=0.001),
            dict(sbp=300),
            dict(sbp=45),
            dict(lymphocytes=10),
            dict(mass=42),
            dict(urine_albumin=0.01, urine_creatinine=200),
            dict(urine_albumin=3500, urine_creatinine=1),
            dict(hct=106),
            dict(fev1=0.1),
            dict(grip=80),
            dict(grip=30, other_grip=45),
            dict(grip=45, other_grip=45),
            dict(waist=50, thigh=90),
            dict(waist=110, mass=70, height=175),
            dict(fev1=6.0, fvc=5.0),
        ):
            if changes.keys() <= example.keys():
                profiles.append(example | changes)
        for key, x in example.items():
            profiles.extend({**example, key: x * factor} for factor in (1e-4, 1e4))
        # Check each required measurement, including the denominator of a ratio.
        for missing in example:
            profiles.append({k: v for k, v in example.items() if k != missing})
            profiles.append({**example, missing: None})
        for _ in range(150):
            profiles.append({k: x * rng.uniform(0.85, 1.15) for k, x in example.items()})
        for t in d["formula"]["terms"]:
            k = t["metric"]
            left, right = t["support"]
            term = next(v for v in data[side]["terms"] if v["metric"] == k)
            # Invert the actual transformation so the probes cross both training limits.
            a = term["fields"][0]
            lower = left * 0.85 if left > 0 else left - 1
            for x in (left, right, lower, right * 1.15):
                candidate = example.copy()
                if k in (7482, 7569):
                    ref = (
                        lorentz(candidate["height"], d["sex"])
                        if k == 7482
                        else 22 * (candidate["height"] / 100) ** 2
                    )
                    candidate["albumin"] = (x - 41.7 * min(1, candidate["mass"] / ref)) / 14.89
                elif k == 7235:
                    candidate["calcium"] = x - 0.8 * (4 - example["albumin"])
                elif k == 7152:
                    candidate["albumin"] = (x - 5 * example["lymphocytes"]) / 10
                elif k == 7414:
                    candidate["sbp"] = x + example["dbp"]
                elif k == 7088:
                    candidate["hip"] = (x + 18) * (example["height"] / 100) ** 1.5
                elif k == 36:
                    candidate["mass"] *= x / compute(k, example, d["sex"])
                elif k == 7074:
                    candidate["grip"] = x * 0.55
                    candidate["other_grip"] = x * 0.45
                elif k == 6628:
                    candidate["arm"] = x + math.pi * example["triceps"] / 10
                elif k == 6626:
                    candidate["tg"] = 2 * math.exp(x) / example["fpg"]
                elif k == 7084:
                    candidate["waist"] = x / math.log(example["tg"] * example["fpg"] / 2)
                elif k == 7079:
                    candidate["tg"] = x / ((example["waist"] - 58) * 0.01129)
                else:
                    candidate[a] = x * example[a] / compute(k, example, d["sex"])
                if k == 83 and x > 1:
                    # A ratio above one would mean FEV1 exceeds the entire forced volume.
                    with pytest.raises(ValueError, match="FEV1 exceeds"):
                        evaluate(d["formula"], candidate)
                    profiles.append(candidate)
                    continue
                # Hold the targeted value fixed while keeping its paired reading possible.
                for low, high, delta in (
                    ("albumin", "total_protein", 1),
                    ("dbp", "sbp", 30),
                    ("fev1", "fvc", 0),
                    ("other_grip", "grip", 0),
                    ("lymphocytes", "wbc", 0),
                ):
                    if low in candidate and high in candidate and candidate[low] >= candidate[high]:
                        if a == high:
                            candidate[low] = candidate[high] * 0.6
                        elif a == low:
                            candidate[high] = candidate[low] + delta
                assert compute(k, candidate, d["sex"]) == pytest.approx(x, rel=1e-13)
                profiles.append(candidate)
                if x < left or x > right:
                    flags = evaluate(d["formula"], candidate)["extrapolated"]
                    assert k in [r["metric"] for r in flags]
        for row in profiles:
            cases.append([side, row])
            try:
                expected.append(evaluate(d["formula"], row))
            except ValueError:
                expected.append(None)
    answer = subprocess.run(
        [node, "-e", script],
        input=json.dumps(dict(model=data, cases=cases, probes=probes)),
        text=True,
        encoding="utf8",
        check=True,
        stdout=subprocess.PIPE,
    )
    result = json.loads(answer.stdout)
    for value, (side, s) in zip(result["ages"], probes, strict=True):
        assert value == pytest.approx(study[side]["scale"](s), abs=2e-12)
    for x, y, (side, _profile) in zip(result["out"], expected, cases, strict=True):
        if y is None:
            assert x["score"] is None
            assert x["years"] is None
        else:
            assert [t["metric"] for t in x["extrapolated"]] == [
                t["metric"] for t in y["extrapolated"]
            ]
            for a, b in zip(x["extrapolated"], y["extrapolated"], strict=True):
                assert a["value"] == pytest.approx(b["value"], rel=1e-14, abs=1e-14)
                assert a["support"] == b["support"]
            if _profile.get("esr") == 0:
                assert any(t["metric"] == 135 and t["value"] == 0 for t in x["extrapolated"])
            assert x["score"] == pytest.approx(y["score"], abs=2e-13)
            assert x["years"] == pytest.approx(study[side]["scale"](y["score"]), abs=1e-10)
            np.testing.assert_allclose(
                [t["effect"] for t in x["terms"]],
                list(y["contributions"].values()),
                atol=2e-13,
                rtol=0,
            )


def test_reader_matches_the_released_study(artifacts, study, pages):
    reader = (artifacts / metadata.RESEARCH).read_text(encoding="utf-8")
    calculator = (artifacts / metadata.TOOL).read_text(encoding="utf-8")
    edition = json.loads(
        re.search(r'<script type="application/json" id="study-data">(.*?)</script>', reader, re.S)[
            1
        ]
    )
    profiles = json.loads(
        re.search(r'<script id="data" type="application/json">(.*?)</script>', calculator, re.S)[1]
    )
    assert edition["version"] == INFO["version"]
    assert edition["pregnancy"] == study.limits["pregnancy"]["total"]
    assert (
        "during pregnancy" in profiles["women"]["note"]
        and "pregnancy" not in profiles["men"]["note"]
    )
    assert edition["paper"] == metadata.download(INFO, metadata.PDF)
    assert edition["offline"] == metadata.download(INFO, metadata.RESEARCH)
    assert "<script src=" not in reader and "default-src 'none'" in reader
    for side, model in edition["models"].items():
        assert model["example"] == profiles[side]
        assert set(profiles[side]["tips"]) == set(study[side]["formula"]["fields"])
        assert model["reference"]["synthetic"]["published"] == pytest.approx(
            study[side]["demo"]["years"], abs=1e-8
        )
    for _, chapter in text.STEPS:
        link = (
            study.evidence.url if chapter in {"screen", "direction"} else metadata.reader(INFO, "")
        )
        assert link in pages[f"docs/{chapter}.md"]
    anchors = set()
    for body in pages.values():
        anchors.update(re.findall(re.escape(metadata.reader(INFO, "")) + r"([^\s)]+)", body))
    assert {"inventory", "step-13", "step-14/kept", "years/men", "years/women"} <= anchors
    assert edition["repeatCounts"] == study.repeat_counts
    losses = pages["docs/repeatability.md"].split("## Painful losses\n\n", 1)[1]
    for row in edition["exclusions"]["repeatability"]["rows"]:
        assert row["reason"] in losses
        for item in [row, *row["related"]]:
            assert f"[{item['name']}]({metadata.reader(INFO, item['path'])})" in losses
    assert set(map(int, edition["repeats"])) == study.evidence.set(13, 1) | study.evidence.set(
        13, 2
    )
    assert set(map(int, edition["extraReadings"])) == {
        r["metric"] for r in study.repeats["auxiliary"]
    }
    for key, entry in edition["repeats"].items():
        source = study.retest[int(key)]
        assert entry["decision"] == source["decision"] and entry["q"] == source["q"]
        assert entry["inputs"] == source.get("inputs", [])
        assert entry["blocked_by"] == source.get("blocked_by", [])
        for field in entry["inputs"]:
            assert str(field) in edition["repeats"] or str(field) in edition["extraReadings"]
        assert entry["reduction"] == source.get("pooled", {}).get("reduction")
    valid_views = (
        {
            "entry",
            "test",
            "inventory",
            "sources",
            "surveys",
            "direct",
            "robust",
            "changes",
            "distribution",
            "projection",
            "recovery",
        }
        | {chapter["view"] for chapter in edition["chapters"][13:]}
        | {f"step-{n}" for n in range(2, 14)}
    )
    for anchor in anchors:
        name, _, key = anchor.partition("?")[0].partition("/")
        assert name in valid_views, anchor
        if name in ("entry", "test"):
            key = key.split("/")[0]
            if name == "entry":
                assert key in edition["raw"] or key in edition["grouped"]["rows"], anchor
            else:
                assert (
                    key in edition["metrics"]
                    or key in edition["retired"]
                    or key in edition["grouped"]["lookup"]
                ), anchor
    for row in edition["raw"].values():
        if "target" in row.get("backfill", {}):
            assert row["previousTargets"] and row["urls"]
            assert all(x["url"] in row["urls"] for x in row["previousTargets"])
    kernel, views, _ = re.findall(r"<script>\s*(.*?)\s*</script>", reader, re.S)
    script = "\n".join(
        [
            "const document={getElementById:()=>({textContent:require('fs').readFileSync(process.argv[2],'utf8').match(/id=\"study-data\">(.*?)<\\/script>/s)[1]})};",
            kernel,
            views,
            (ROOT / "tests" / "reader.js").read_text(encoding="utf-8"),
        ]
    )
    subprocess.run(
        ["node", "-", str(artifacts / metadata.RESEARCH)],
        input=script,
        encoding="utf-8",
        check=True,
    )


def test_survival_reader_uses_current_names_and_preserves_source_links(artifacts, study):
    html = (artifacts / build.SUPPLEMENT).read_text(encoding="utf-8")
    data, _ = json.JSONDecoder().raw_decode(html.split("const E=", 1)[1])
    e = study.evidence
    assert data["version"] == e.tag
    assert data["clock"] == INFO["version"]
    assert data["source"] == f"{metadata.BASE}/blob/{INFO['version']}/"
    assert data["paper"] == f"{metadata.CALCULATOR}screening/{e.tag}/paper.pdf"
    assert data["counts"] == {str(i): e.count(i) for i in (11, 12, 13)}
    markers = {r["k"]: r for r in data["markers"]}
    assert set(markers) == set(e.order)
    assert markers[958]["name"] == "Random blood glucose"
    assert markers[958]["original"] == "Glucose, refrigerated serum"
    assert markers[85]["name"] == "Fasting plasma glucose"
    assert "75 g" in markers[966]["name"]


def test_sums(artifacts):
    rows = (artifacts / build.CHECKSUMS).read_text(encoding="utf-8").splitlines()
    assert rows == [
        f"{sha256(artifacts / p)}  {p}"
        for p in (metadata.PDF, metadata.TOOL, metadata.RESEARCH, build.SUPPLEMENT)
    ]


def test_reference_guide_matches_both_calculators(study, pages):
    guide = pages["docs/years.md"]
    for s in (-0.22, 0.85, 1.00, 1.20):
        row = [f"{s:.2f}".replace("-", "−"), *(f"{study[side]['scale'](s):.1f}" for side in SIDES)]
        assert "| " + " | ".join(row) + " |" in guide
    for before in (20, 60, 100, 120):
        row = [str(before)]
        for side in SIDES:
            readings = study[side]["reference"]["point_reference"]["readings"]
            match = next(r for r in readings if r["before"] == before)
            after = study[side]["scale"](match["score"])
            lo, hi = match["change_interval"]
            row.extend([f"{after:.2f}", f"{after - before:+.2f} ({lo:+.2f} to {hi:+.2f})"])
        assert "| " + " | ".join(row).replace("-", "−") + " |" in guide


def test_reference_pages(artifacts, study):
    pdf = PdfReader(artifacts / metadata.PDF)
    scale, changes, masked, checks = [
        " ".join(section(pdf, k).extract_text().split())
        for k in ("reference_years", "correction", "recovery", "boundary_checks")
    ]
    assert "From a mortality score to years" in scale
    assert f"{study.reference['draws_per_person']:,} profiles" in changes
    assert "80–89" in checks and "18–19" in checks
    rankings = [record for side in SIDES for record in study.reference[side]["all_pairs"].values()]
    assert f"{sum(r['pairs'] for r in rankings):,} pairs" in checks
    assert f"{sum(r['rounded_ties'] for r in rankings):,} ties" in checks
    assert ("separated" in checks) == any(r["resolved_ties"] for r in rankings)
    for side in SIDES:
        d = study[side]
        ref = d["reference"]
        assert f"{ref['n']:,}" in checks
        assert f"{ref['annual'][2]['median']:.1f}" in scale
        assert f"{ref['slope']:.5f}" in scale
        assert f"{ref['complete']:,} of {ref['n']:,} {side}" in checks
        assert ref["complete"] == (6805 if side == "men" else 6963)
        assert ref["checks"]["older"]["complete"] == (200 if side == "men" else 189)
        assert ref["recovery"][side]["partial"] is False
        for row in ref["point_reference"]["readings"]:
            if row["before"] in (20, 40, 60, 80, 100, 120):
                assert f"{d['scale'](row['score']):.2f}" in changes
                # Endpoint signs disappear only when the printed value rounds to zero.
                lo, hi = [
                    "0.00" if round(v, 2) == 0 else f"{v:+.2f}".replace("-", "−")
                    for v in row["change_interval"]
                ]
                assert f"({lo}, {hi})" in changes
        for panel in ref["recovery"].values():
            assert f"{panel['n']:,}" in masked
            for key in ["original", "basic", "corrected"]:
                assert f"{panel[key]['mae']:.3f}" in masked
                if "projected_mae" in panel[key]:
                    assert f"{panel[key]['projected_mae']:.2f}" in masked
        for bound in ("young", "older"):
            result = ref["checks"][bound]["survival"]
            for key in ("n", "deaths", "pairs"):
                assert f"{result[key]:,}" in checks
            for key in ("c", "lo", "hi"):
                assert f"{result['estimates']['years'][key]:.3f}" in checks


def test_curve_comparison_in_all_outputs(artifacts, study, pages):
    pdf = PdfReader(artifacts / metadata.PDF)
    article = " ".join(section(pdf, "curve_comparison").extract_text().split())
    assert "Bends, plateaus and uncertainty" in article
    guide = pages["docs/curves.md"]
    assert "Choices made in development" in guide
    from paper.curve_checks import settings_table

    for side in SIDES:
        d = study[side]
        j, term, _turns, n, included = illustration(d)
        assert term == d["formula"]["terms"][j]
        assert 0 <= n <= 5 and 0 <= included <= 5
        assert LABELS[term["metric"]][1] in article
        assert settings_table(d["curves"]) in guide
    html = (artifacts / metadata.TOOL).read_text(encoding="utf-8")
    data = json.loads(
        re.search(r'<script id="data" type="application/json">(.*?)</script>', html, re.S)[1]
    )
    assert 'id="select"' in html and 'id="fullRange"' in html
    for side in SIDES:
        d = study[side]
        if d["audit"]["measured"]["n"]:
            assert f"Among {d['audit']['measured']['n']:,} {side}" in data[side]["note"]
        else:
            assert "No participant" in data[side]["note"] and "unknown" in data[side]["note"]
        for term, actual in zip(data[side]["terms"], d["formula"]["terms"], strict=True):
            assert all(term[k] == v for k, v in actual.items())
            checks = d["audit"]["extremes"][str(term["metric"])]
            for edge, number in term["tail_counts"].items():
                assert checks[edge]["pairs"] == number
                assert checks[edge]["edge_contributors"] == term["contributors"][edge]
        for split in ("audit", "later"):
            for key in ("all", "tail_pairs"):
                result = d[split][key]
                for model in ("shared", "small"):
                    value = f"{result['estimates'][model]['c']:.4f}"
                    assert value in guide
                assert interval(result["deltas"]["shared"], "diff", 4) in guide


def test_author_approved_abstract(study):
    # Pin the published words, paragraph breaks and emphasis across study updates.
    abstract = text.readme(INFO, study).split("## Abstract\n\n")[1].split("\n\n## ")[0]
    approved = "7a8bb153a36e9911d715d1256ab4e39cd02a0f2979a8281cc7e0715e8e39033c"
    assert hashlib.sha256(abstract.encode()).hexdigest() == approved, (
        "The author’s abstract changed. Only update this check for an explicitly approved edit."
    )


def test_paper_and_readme_share_abstract(artifacts, study):
    readme = text.readme(INFO, study)
    abstract = readme.split("## Abstract\n\n")[1].split("\n\n## ")[0]
    bold = re.findall(r"\*\*([^*]+)\*\*", abstract)
    assert len(bold) == 2
    assert abstract.endswith(f"\\\n**{bold[-1]}**")
    plain = abstract.replace("\\\n", "\n").replace("**", "")
    italics = []
    strong = []
    in_abstract = False

    def collect_emphasis(content, cm, tm, font, size):
        nonlocal in_abstract
        if content.strip() == "ABSTRACT":
            in_abstract = True
        elif content.strip().startswith("INTRODUCTION"):
            in_abstract = False
        elif in_abstract and font and "Italic" in font["/BaseFont"]:
            italics.append(content)
        elif in_abstract and font and "Bold" in font["/BaseFont"]:
            strong.append(content)

    cover = PdfReader(artifacts / metadata.PDF).pages[0].extract_text(visitor_text=collect_emphasis)
    printed = cover.split("ABSTRACT")[1].split("INTRODUCTION")[0].strip()
    assert printed.split() == plain.replace("*", "").split()
    assert printed.splitlines()[-1].strip() == bold[-1]
    assert " ".join(strong).split() == " ".join(bold).split()
    assert " ".join(italics).split() == " ".join(re.findall(r"\*([^*]+)\*", plain)).split()


def test_training_weights_distinguish_new_us_and_international_data(artifacts, study, pages):
    mix = study.training_mix
    cohorts = pages["docs/cohorts.md"]
    for side in SIDES:
        train = study.participation[side]["sources"]["development"]
        assert sum(g[side]["n"] for g in mix.values()) == sum(row["n"] for row in train.values())
        added = sum(row["share"] for k, row in train.items() if k not in ["III", *"ABCDEFGH"])
        assert 1 - mix["NHANES III & 1999–2014"][side]["share"] == pytest.approx(added)
        assert f"{mix['Other US studies'][side]['share']:.1%}" in cohorts
        for src in study.cohorts:
            assert src["title"] in cohorts
        internal = study.participation[side]["balanced"]["audit"]
        assert sum(internal["shares"].values()) == pytest.approx(1.0)
        assert len(internal["countries"]) <= study.country_count
        assert "Kitano" in cohorts and "Utano" in cohorts
        assert set(internal["shares"]) == set(internal["countries"])
        for country in {r["country"] for r in train.values()} - {"United States"}:
            assert mix[country][side]["share"] == pytest.approx(
                sum(row["share"] for row in train.values() if row["country"] == country)
            )


def test_paper_examples_follow_actual_first_exclusions(artifacts, study):
    # Steps 4–10 use these tests as illustrations in the printed tables and text.
    for step, readings in {
        4: {7044, 6707, 6835},
        5: {7522, 7523, 7524, 7561},
        6: {67, 64, 11, 7008, 799, 41, 75},
        7: {99, 6623, 1770},
        8: {7182, 7279, 6476, 117, 1771, 6581, 6582},
        10: {6693},
    }.items():
        assert all(study.first_exclusion[k] == step for k in readings)
    assert {39, 135} <= set(study.screen["ids"])
    assert {6860, 7478, 111, 1512} <= study.passed_volition
    assert all(study.first_exclusion.get(k, 11) > 8 for k in (52, 81, 82, 83, 84, 6693))
    assert all(
        study.first_exclusion[k] == 8 for k in (1594, 1599, 6629, 1222, 2489, 7430, 1055, 1033)
    )
    pdf = PdfReader(artifacts / metadata.PDF)
    step = " ".join(section(pdf, "progression_and_behavior").extract_text().split())
    assert "We excluded the Sleep Regularity Index" in step
    content = " ".join(section(pdf, "literature").extract_text().split())
    assert "Ground contact time Unexamined Unexamined Excluded in Step 6" in content
    assert "Estimated oxygen uptake Yes None verified Excluded in Step 10" in content
    assert "Distance run Yes Yes Eligible" in content


def test_readme_path_through_the_paper(artifacts, study):
    from paper.screening import PAPER_CHAPTERS

    pdf = PdfReader(artifacts / metadata.PDF)
    index = section(pdf, "contents")
    body = " ".join(index.extract_text().split())
    assert "Contents" in body
    assert "What we can learn from one visit" not in body
    assert "Entries left" not in body and "RESULTS AT A GLANCE" not in body
    assert all(f"{v:,}" not in body for v in study.survivors if v > 1000)
    order = [f.__name__ for f in manuscript.pages()]
    ends = {12: "mortality_results", 21: "results", 22: "scorecard_women"}
    destinations = {
        ref.get_object()["/Contents"]: ref.get_object()["/Dest"][0]
        for ref in index["/Annots"]
        if "/Dest" in ref.get_object()
    }
    links = {ref.get_object()["/A"]["/URI"] for ref in index["/Annots"] if "/A" in ref.get_object()}
    for title in GROUPS.values():
        assert title in body
    for step, (title, slug) in enumerate(STEPS, 1):
        assert title in body
        destination = section(pdf, PAPER_CHAPTERS[step])
        if step >= 14:
            assert f"STEP {step} " in " ".join(destination.extract_text().upper().split())
        assert destinations[title] == destination.indirect_reference
        printed = str(order.index(PAPER_CHAPTERS[step]) + 1)
        if step in ends:
            printed += f"–{order.index(ends[step]) + 1}"
        assert f"{step:02} {title} {printed}" in body
        assert destinations[printed] == destination.indirect_reference
        assert f"{metadata.BASE}/blob/{INFO['version']}/docs/{slug}.md" in links
    for page in pdf.pages:
        for ref in page.get("/Annots", []):
            obj = ref.get_object()
            if "/A" in obj:
                assert not re.search(r"#r\d+", obj["/A"]["/URI"])
    for side in SIDES:
        demo = study[side]["demo"]
        ref = study[side]["reference"]["synthetic"]
        title = "scorecard" if side == "men" else "scorecard_women"
        table = section(pdf, title).extract_text().replace("−", "-")
        for v in demo["contributions"].values():
            printed = "0.00000" if abs(v) < 0.000005 else f"{v:+.5f}"
            assert printed in table
        assert f"{demo['score']:+.5f}" in table
        for key in ("observed_years", "projected_years"):
            assert f"{ref[key]:.5f}" in table
        assert f"{demo['years']:.1f} y" in table
        assert round(18 + ref["observed_years"] + ref["projected_years"], 1) == round(
            demo["years"], 1
        )


def test_inventory_and_holdout_tables_agree_with_freeze(artifacts, study, pages):
    from paper.steps import FILTERS

    pdf = PdfReader(artifacts / metadata.PDF)
    from paper.screening import PAPER_CHAPTERS

    history = pages["docs/screen-history.md"]
    appendix = pages["docs/criteria.md"]
    assert "@@" not in appendix
    for i, (_, n) in enumerate(zip(FILTERS, study.survivors, strict=True)):
        start = f"{study.survivors[i - 1]:,}" if i else "—"
        if i >= 2:
            lost = study.survivors[i - 1] - n
            assert f"| {start} | {lost:,} | {n:,} |" in history
        page = section(pdf, PAPER_CHAPTERS[i + 1] if i != 11 else "mortality_results")
        body = " ".join(page.extract_text().split())
        if i <= 9:
            assert f"{n:,}" in body
            assert f"| {n:,} |" in appendix
            if i >= 2:
                assert f"{start} → {n:,} measurements" in body
        else:
            sex = study.sex_counts[f"r{i}"]
            if i == 13:
                assert sex["either"] == n == study.repeat_counts["retain"]
                assert f"{sex['men']} candidates for men and {sex['women']} for women" in body
                assert f"| {sex['men']} | {sex['women']} | {n} |" in appendix
                continue
            assert sex == study.evidence.count(i + 1)
            if i == 11:
                assert f"{sex['men']} {sex['women']} {n}" in body
            else:
                assert f"Step {i + 1} / {start} considered" in body
                assert f"{sex['men']} in men {sex['women']} in women {n} in either sex" in body
    results = section(pdf, "results").extract_text()
    direct = section(pdf, "direct").extract_text()
    for side in SIDES:
        a = study[side]["audit"]
        main = a["all"]
        assert f"{main['estimates']['small']['c']:.3f}" in results
        assert f"{main['retained']['fraction']:.1%}" in results
        assert f"{a['verified']['complete']:,} / {main['n']:,}" in direct
        assert a["verified"]["complete"] == a["measured"]["n"]

        def printed_interval(*args):
            return " ".join(interval(*args).split())

        observed = a["measured"]
        line = " ".join(direct.split())
        assert (
            f"{side.title()} Selected {study.n_inputs(side)} {observed['n']:,} "
            f"{observed['deaths']:,} {observed['pairs']:,} {printed_interval(observed['estimates'].get('small'))}"
        ) in line
        coverage = a["coverage"]["small"]
        assert coverage["complete"] == observed["n"]
        assert coverage["fields"] == study.n_inputs(side)
        assert coverage["terms"] == len(study[side]["formula"]["terms"])
        chapter = pages["docs/performance.md"]
        assert (
            f"| {side.title()} | Internal | {study.n_inputs(side)} | {observed['n']:,} | {observed['deaths']:,} | {observed['pairs']:,} |"
            in chapter
        )
        n = study[side]["path"]["thresholds"]["90"]
        alt = a["budgets"][n - 1]["measured"]
        assert f"{alt['n']:,}" in direct
        assert printed_interval(alt["estimates"].get("small")) in line


def test_sample_counts_and_linked_tables(artifacts, study, pages):
    pdf = PdfReader(artifacts / metadata.PDF)
    cohort = " ".join(section(pdf, "cohort").extract_text().split())
    groups = [
        row
        for side in SIDES
        for part in study.participation[side]["sources"].values()
        for row in part.values()
    ]
    assert sum(g["linked"] for g in groups) == study.linked
    people = sum(g["n"] for g in groups)
    deaths = sum(g["deaths"] for g in groups)
    for n in (
        people,
        deaths,
        study.linked,
        study.deaths,
    ):
        assert f"{n:,}" in cohort
    cohorts = pages["docs/cohorts.md"]
    assert r"|\n|" not in cohorts
    intro, directory = pages["docs/surveys.md"].split("\n## Databases\n")
    assert "](#databases)" in intro
    assert intro.index("## Painful losses") < intro.index("[Next → ")
    assert "| Study |" not in intro
    cohorts_table, checks = directory.split("\n### Separate checks\n")
    assert "| [INCART]" in checks and "| [Mayo primary biliary cholangitis]" in checks
    assert len(re.findall(r"^\| \[", cohorts_table, re.M)) == len(study.cohorts)
    for src in study.cohorts:
        url = next(iter(src["links"].values()))
        assert f"| [{src['title']}]({url}) | {src['country']} | {src['period']} |" in cohorts_table
        assert src["title"] in cohorts
        counts = [
            sum(row[key] for row in study.coverage["waves"] if row["wave"] in src["waves"])
            for key in ("examined", "linked")
        ]
        assert f"| {counts[0]:,} | {counts[1]:,} |" in cohorts


def test_age_adjustment_and_support_are_reported(artifacts, study, pages):
    chapter = pages["docs/sensitivity.md"]
    for side in SIDES:
        for sample in ("audit", "later"):
            check = study.age_checks[side][sample]
            assert check["pairs"] == study[side][sample]["all"]["pairs"]
            assert check["matched"]["pairs"] <= check["pairs"]
            for score in ("age", "quadratic", "cyclic", "clock"):
                assert interval(check["adjusted"][score]) in chapter
            assert interval(check["matched"]["estimate"]) in chapter
    direction = pages["docs/direction.md"]
    assert "99 sources from Step 9" in direction
    for vote in ("aligned", "opposite", "silent"):
        assert f"#step-13/{vote}" in direction
    e = study.evidence
    for sex in (1, 2):
        for k in e.set(12, sex):
            review = e.reviews[k, sex]
            assert (k in e.set(13, sex)) == (review["judgment"] != "opposite")
            assert e.rows[k, sex]["q"] <= 0.05


def test_edition_comparisons_dont_report_changed_methods_as_lost_measurements():
    from lwc.trace import Ledger
    from paper.behavior import current_identities

    earlier = [7, 528, 529, 953, 558, 9, 7081, 7080]
    assert current_identities(earlier, Ledger().retired) == {7, 958, 9, 7080}


def test_refits_comparable_and_reported(artifacts, study, pages):
    from copy import deepcopy

    from lwc.editions import validate

    compare = study.editions
    validate(compare, archived=True)
    stale = deepcopy(compare)
    stale["community"]["paired"]["women"]["audit"]["all"]["n"] += 1
    with pytest.raises(ValueError, match="overlap"):
        validate(stale, archived=True)

    chapter = pages["docs/sensitivity.md"]
    for side in SIDES:
        for sample in ("community", "us"):
            fit = study.participation[side]["refit_" + sample]
            if fit["unsupported"]:
                assert all(study.names[k] in chapter for k in fit["unsupported"])
                continue
            comparison = fit["tests"]["pooled"]
            assert f"{comparison['n']:,}" in chapter
            for label in ("all", "same", sample):
                assert interval(comparison["estimates"][label]) in chapter
            change = comparison["deltas"]["same-" + sample]
            assert interval(change, "diff", 4) in chapter
            assert change["diff"] == pytest.approx(
                comparison["estimates"]["same"]["c"] - comparison["estimates"][sample]["c"]
            )
    from paper.behavior import history

    preview = history(study, dict(INFO, version="v2026-12-25.5"))
    assert "| v2026-12-25.5 | Preview |" in preview


def test_reference_requires_the_linked_heading_in_the_generated_edition():
    path = "docs/cohorts.md"
    target = f"{metadata.BASE}/blob/{INFO['version']}/{path}#paired-results"
    build.verify_source_link(target, INFO, {path: "## Paired results"})
    with pytest.raises(ValueError, match="Missing source heading"):
        build.verify_source_link(target, INFO, {path: "## A different table"})


def test_intro_compares_designs_not_cross_cohort_performance(artifacts, study, pages):
    pdf = PdfReader(artifacts / metadata.PDF)
    opening = " ".join(pdf.pages[0].extract_text().split())
    assert opening.index("ABSTRACT") < opening.index("INTRODUCTION") < opening.index("17.8 years")
    assert "0.09165" not in opening and "0.090165" not in opening
    table = section(pdf, "clock_comparison")
    rows = " ".join(table.extract_text().split())
    links = {x.get_object()["/A"]["/URI"] for x in table["/Annots"] if "/A" in x.get_object()}
    details = pages["docs/clocks.md"]
    assert "0.090165" in details and "0.09165" not in details and clocks.CLINICAL in details
    assert len(clocks.CLOCKS) == 17
    assert sum(x.age == "Yes" for x in clocks.CLOCKS) == 7
    age_rule = pages["docs/age-dependency.md"]
    assert "[17.8 years apart](clocks.md)" in age_rule
    assert "7 clocks trained to predict mortality. Of those, 6 use" in age_rule
    assert sum(x.data.startswith("1 ·") for x in clocks.CLOCKS) == 14
    for x in clocks.CLOCKS:
        assert x.model in rows and x.url in links
        assert x.model in details and x.data in details and x.url in details
    order = [f.__name__ for f in manuscript.pages()]
    assert order[:3] == ["front", "clock_comparison", "contents"]
    assert "FIGURE 1" not in opening
    assert f"{study.screen['inventory_rows']:,}" in section(pdf, "discovery").extract_text()
    assert "≈1.2 billion readings*" in rows
    assert "variant IDs and CpG sites in two catalogues" in rows
    assert f"{study.survey_count} · {study.country_count} countries" in rows
    assert "CRELES, original cohort · Costa Rica" in pages["docs/cohorts.md"]
    for side in SIDES:
        delta = study.participation[side]["refit_us"]["tests"]["pooled"]["deltas"]["same-us"]
        assert f"| {side.title()} | US only |" in pages["docs/sensitivity.md"]
        assert interval(delta, "diff", 4) in pages["docs/sensitivity.md"]
    refs = " ".join(section(pdf, "references").extract_text().split())
    assert f"{study.source_count:,} manifest entries include two catalogues of ECG files" in refs
    assert f"{study.screen['raw']:,} individual entries" in " ".join(
        section(pdf, "discovery").extract_text().split()
    )


def test_multiple_credit_pages(tmp_path, study):
    authors = [("A" * 32 + str(i).zfill(5)) for i in range(52)]
    info = {**INFO, "authors": authors}
    build.build(tmp_path, info, study)
    pdf = PdfReader(tmp_path / metadata.PDF)
    names = " ".join(p.extract_text() for p in pdf.pages[-2:])
    assert all(user in names for user in authors)
    assert len(pdf.pages) == len(build.manuscript.pages()) + 2
