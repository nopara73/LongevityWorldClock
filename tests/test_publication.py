"""Exercise the files a reader receives, separately from the training code."""

import hashlib
import json
import math
import random
import re
import shutil
import subprocess
from datetime import date

import numpy as np
import pytest
from pypdf import PdfReader
from scipy.interpolate import CubicSpline

from lwc.files import ROOT, sha256
from lwc.inputs import compute
from lwc.score import evaluate
from paper import build, clocks, manuscript, metadata, text
from paper.curve_checks import penalty_check
from paper.steps import GROUPS, STEPS
from paper.study import LABELS, SIDES, Study, grid, interval

INFO = dict(
    source="a" * 40, authors=["One-user", "Another"], date="2026-12-20", version="v2026-12-20.3"
)


@pytest.fixture(scope="module")
def study():
    return Study()


@pytest.fixture(scope="module")
def artifacts(tmp_path_factory, study):
    out = tmp_path_factory.mktemp("paper")
    build.build(out, INFO, study)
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


def test_readme_contract(study):
    generated = build.pages(INFO, study)
    readme = generated["README.md"]
    blocks = readme.strip().split("\n\n")
    assert blocks[:3] == [
        "# Longevity World Clock (LWC)",
        "Status: Seeking Feedback · [Download Paper (PDF, v2026-12-20.3)]("
        "https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-20.3/Longevity-World-Clock.pdf)"
        " · [Open Calculator](https://nopara73.github.io/LongevityWorldClock/)",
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
        assert eq == text.equation(side, f) and eq in generated[f"docs/{side}.md"]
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
        terms = body.splitlines()[1:-1]
        actual = " ".join(
            row.removesuffix(r"\\").strip().removeprefix("&").removeprefix("{}") for row in terms
        )
        prefix = "f" if side == "men" else "g"
        assert actual == " + ".join(
            rf"{prefix}_{{{j}}}(\text{{{LABELS[t['metric']][0]}}})"
            for j, t in enumerate(f["terms"], 1)
        )
        assert not {"age", "birth", "dob"} & set(f["fields"])
    tail = blocks[split_at + 1 :]
    assert tail[::2] == [f"### {label}" for label in GROUPS.values()]
    assert [int(group.split(".", 1)[0]) for group in tail[1::2]] == [1, 3, 7, 9, 13]
    steps = [line for group in tail[1::2] for line in group.splitlines()]
    assert len(steps) == len(set(page for title, page in STEPS)) == 20
    assert len(tail) == 10 and not any("<br>" in row for row in steps[6:])
    steps[0], description = steps[0].split("<br>")
    assert description == (
        f"We consider ~{study.dna_scale} possible ways a human being can be described. "
        f"Of these, we identify {study.screen['raw']:,} as relevant."
    )
    steps[1], definitions = steps[1].split("<br>")
    assert definitions == (
        "We eliminate duplicates, remove subjective assessments and replace qualitative "
        "concepts with measurable quantities wherever possible. "
        f"{study.screen['rounds'][1]:,} biomarkers remain."
    )
    assert steps[1] == "2. [Decide what qualifies as a biomarker](docs/filters.md)"
    steps[2], age = steps[2].split("<br>")
    assert age == (
        "Most second-generation aging clocks we reviewed use chronological age as an input. "
        "If we’re trying to measure how old you are biologically, telling the clock how old you "
        "are chronologically gives it part of the answer. We therefore exclude age-dependent "
        f"biomarkers. [{study.survivors[2]:,} biomarkers]({metadata.reader(INFO, 'step-3/kept')}) remain."
    )
    steps[3], behavior = steps[3].split("<br>")
    assert behavior == (
        "How often you exercise is a measure of behavior. How fit you are is a measure of its "
        "outcome. We’re interested in the latter. "
        f"[{study.survivors[3]:,} biomarkers]({metadata.reader(INFO, 'step-4/kept')}) remain."
    )
    steps[4], modifiability = steps[4].split("<br>")
    assert modifiability == (
        "We want targets we can actually do something about. "
        f"[{study.survivors[4]:,} biomarkers]({metadata.reader(INFO, 'step-5/kept')}) remain."
    )
    steps[5], access = steps[5].split("<br>")
    assert access == (
        "We want measurements that are widely available and reasonably affordable. "
        "To make this less arbitrary, we use routine bloodwork as our benchmark for "
        "both cost and accessibility."
        f" [{study.survivors[5]:,} biomarkers]({metadata.reader(INFO, 'step-6/kept')}) remain."
    )
    assert [page for title, page in STEPS] == [
        "inventory",
        "filters",
        "age-dependency",
        "behavior",
        "modifiability",
        "access",
        "recognition",
        "reviews",
        "surveys",
        "trajectories",
        "direction",
        "screen",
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
        assert m and m[2] in generated
        name, slug = STEPS[i - 1]
        assert step == f"{i}. [{name}](docs/{slug}.md)"
        if i < len(steps):
            assert f"[Next → {STEPS[i][0]}]({STEPS[i][1]}.md)" in generated[m[2]]
    assert "inventory" in steps[0] and "years" in steps[-1]
    assert "Convert the mortality score to years" in steps[-1]
    for name, page in generated.items():
        if name.endswith(".md") and "[Next →" in page:
            ending = page.partition("[Next →")[0].rstrip()
            assert not ending.endswith("?"), name
    for author in INFO["authors"]:
        assert f'  - name: "{author}"' in generated["CITATION.cff"]


def test_exclusions_close_the_filter_chapters_and_link_the_exact_decisions(study):
    pages = build.pages(INFO, study)
    for step, (_, slug) in enumerate(STEPS, 1):
        page = pages[f"docs/{slug}.md"]
        if step not in (*range(2, 14), 17):
            assert "## Notable exclusions" not in page
            continue
        title = {
            13: "Readings represented by another measurement",
            17: "Finalists left out of the shorter equations",
        }.get(step, "Notable exclusions")
        block = page.split("## " + title + "\n\n")[1].split("\n\n[Next → ")[0]
        rows = block.splitlines()
        assert len(rows) >= 3
        for row in rows:
            assert row.startswith("- [") and " — " in row
            assert metadata.reader(INFO, "") in row
            if step >= 9:
                assert any(f"({label})" in row for label in ("both sexes", *SIDES))
    assert "For families such as circulating proteins" not in pages["docs/modifiability.md"]
    assert "#test/98/men) (men)" in pages["docs/trajectories.md"]
    assert "#test/98/women) (women)" in pages["docs/panel.md"]
    assert "#entry/8407)" in pages["docs/filters.md"]


def test_each_step_opens_its_own_counts_and_evidence(study):
    pages = build.pages(INFO, study)
    history = pages["docs/screen-history.md"]
    for step, (title, slug) in enumerate(STEPS[:12], 1):
        body = pages[f"docs/{slug}.md"]
        n = study.survivors[step - 1]
        assert body.startswith("# " + title + "\n")
        row = next(line for line in history.splitlines() if line.startswith(f"| [{step}. "))
        assert f"({slug}.md)" in row
        if step <= 8:
            previous = study.behavior["counts"][step - 1]
            assert row.endswith(f"| {previous:,} | {n:,} | {n - previous:+,} |")
        else:
            assert row.endswith(f"→ {n:,} |")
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
        if step <= 8:
            assert f"[{n:,} passed]({url}/kept)" in body
            assert f"[{before - n:,} fell out]({url}/lost)" in body
            continue
        by_sex = (
            study.screening["summary"] if step == 12 else study.phases["summary"][f"r{step - 1}"]
        )
        for sex in SIDES:
            assert f"[{by_sex[sex]}]({url}/kept?sex={sex})" in body
        assert f"[{n}]({url}/kept)" in body
        assert f"[{before - n}]({url}/lost)" in body


def test_equations_name_measurements_without_decomposing_them(study):
    for side in SIDES:
        form = study[side]["formula"]
        eq = text.equation(side, form)
        names = re.findall(r"[fg]_\{\d+\}\(\\text\{([^{}]+)\}\)", eq)
        assert len(names) == len(form["terms"])
        assert all(len(name.split()) > 1 and "/" not in name for name in names)
        assert "Urine albumin-to-creatinine ratio" in names
        assert ("Waist-to-height ratio" in names) == (side == "women")
        assert ("A Body Shape Index" in names or "A Body Shape Index (ABSI)" in names) == (
            side == "women"
        )
        assert "Blood cadmium" not in names
        assert ("Erythrocyte sedimentation rate" in names) == (side == "women")
        assert "Forced expiratory volume in one second" in names
        assert ("C-reactive protein" in names) == (side == "women")
        assert not any("gum" in name.lower() or "attachment" in name.lower() for name in names)


@pytest.mark.parametrize("side", SIDES)
def test_publication_requires_current_years_table(tmp_path, monkeypatch, side):
    # Exercise the same check as the publisher, without modifying a study file.
    lock = build.lock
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


def test_local_links(study):
    docs = build.pages(INFO, study)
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
    return pdf.pages[next(i for i, f in enumerate(manuscript.PAGES) if f.__name__ == name)]


def test_pdf_reconstruct_from_printed_values(artifacts, study):
    # Read through the PDF to catch transcription, alignment and rounding errors.
    pdf = PdfReader(artifacts / metadata.PDF, strict=True)
    assert pdf.metadata.author == ", ".join(INFO["authors"])
    assert pdf.metadata.creation_date.date() == date.fromisoformat(INFO["date"])
    first = pdf.pages[0].extract_text()
    assert all(a in first for a in INFO["authors"])
    for side in SIDES:
        page = section(pdf, "parameters_" + side)
        d = study[side]
        raw = page.extract_text().replace("−", "-")
        total = 0.0
        for i, t in enumerate(d["formula"]["terms"], 1):
            name = text.letter(side) + str(i)
            entries = re.findall(rf"^{name}\s+(.+)$", raw, flags=re.M)
            assert len(entries) == 2, entries
            line = entries[0].split()
            assert line[-8] == ("ln" if t["log"] else "raw")
            center, scale, *knots = map(float, line[-7:])
            vals = list(map(float, entries[1].split()))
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


def test_live_and_versioned_calculator_links(artifacts, study):
    live = metadata.CALCULATOR
    assert live == "https://nopara73.github.io/LongevityWorldClock/"
    pdf = PdfReader(artifacts / metadata.PDF)
    cover = {
        link.get_object()["/A"]["/URI"]
        for link in pdf.pages[0]["/Annots"]
        if "/A" in link.get_object()
    }
    assert live in cover
    pages = build.pages(INFO, study)
    for side in SIDES:
        doc = pages[f"docs/{side}.md"]
        assert live in doc and metadata.download(INFO, metadata.TOOL) in doc
    html = (artifacts / metadata.TOOL).read_text(encoding="utf-8")
    kit = html.split('<div class="need"', 1)[1].split('<p class="private">', 1)[0]
    shared, extra = kit.split('<section class="women"')
    assert set(re.findall(r'<use href="#icon-(.*?)"', shared)) == {
        "spirometer",
        "blood",
        "urine",
    }
    assert set(re.findall(r'<use href="#icon-(.*?)"', extra)) == {"pressure", "tape", "scale"}
    for side in SIDES:
        fields = set(study[side]["formula"]["fields"])
        assert {"albumin", "rdw", "urine_albumin", "urine_creatinine", "fev1", "pef"} <= fields
        assert ({"sbp", "waist", "height", "mass", "esr", "crp", "glucose"} <= fields) == (
            side == "women"
        )
    assert metadata.download(INFO, metadata.PDF) in html
    assert f"{metadata.BASE}/releases/tag/{INFO['version']}" in html
    assert 'content="no-referrer"' in html and "form-action 'none'" in html
    assert not re.search(r"\b(?:localStorage|sessionStorage|indexedDB|document\.cookie)\b", html)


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
        profiles += [
            {**example, "pef": 1e6},
            {**example, "urine_albumin": 0.01, "urine_creatinine": 200},
            {**example, "urine_albumin": 3500, "urine_creatinine": 1},
        ]
        if side == "women":
            profiles += [
                example | dict(waist=w) for w in (35, 38.99, 39, 39.01, 58, 58.01, 58.5, 59)
            ]
            profiles += [
                example | dict(waist=49, height=194, mass=103),
                example | dict(height=1e-310),
            ]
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
                if k == 6628:
                    candidate["arm"] = x + math.pi * example["triceps"] / 10
                elif k == 6626:
                    candidate["tg"] = 2 * math.exp(x) / example["fpg"]
                elif k == 7084:
                    candidate["waist"] = x / math.log(example["tg"] * example["fpg"] / 2)
                elif k == 7079:
                    candidate["tg"] = x / ((example["waist"] - 58) * 0.01129)
                else:
                    candidate[a] = x * example[a] / compute(k, example, d["sex"])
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
        capture_output=True,
    )
    result = json.loads(answer.stdout)
    for value, (side, s) in zip(result["ages"], probes, strict=True):
        assert value == pytest.approx(study[side]["scale"](s), abs=2e-12)
    for x, y, (side, _profile) in zip(result["out"], expected, cases, strict=True):
        if y is None:
            assert x["score"] is None
            assert x["years"] is None
        else:
            assert x["extrapolated"] == y["extrapolated"]
            assert x["score"] == pytest.approx(y["score"], abs=2e-13)
            assert x["years"] == pytest.approx(study[side]["scale"](y["score"]), abs=1e-10)
            np.testing.assert_allclose(
                [t["effect"] for t in x["terms"]],
                list(y["contributions"].values()),
                atol=2e-13,
                rtol=0,
            )


def test_reader_matches_the_released_study(artifacts, study):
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
    assert edition["paper"] == metadata.download(INFO, metadata.PDF)
    assert edition["offline"] == metadata.download(INFO, metadata.RESEARCH)
    assert "<script src=" not in reader and "default-src 'none'" in reader
    for side, model in edition["models"].items():
        assert model["example"] == profiles[side]
        assert set(profiles[side]["tips"]) == set(study[side]["formula"]["fields"])
        assert model["reference"]["synthetic"]["published"] == pytest.approx(
            study[side]["demo"]["years"], abs=1e-8
        )
    pages = build.pages(INFO, study)
    for _, chapter in text.STEPS:
        assert metadata.reader(INFO, "") in pages[f"docs/{chapter}.md"]
    anchors = set()
    for body in pages.values():
        anchors.update(re.findall(re.escape(metadata.reader(INFO, "")) + r"([^\s)]+)", body))
    assert {"inventory", "step-12", "years/men", "years/women"} <= anchors
    for anchor in anchors:
        name, _, key = anchor.partition("?")[0].partition("/")
        if name in ("entry", "test"):
            assert key.split("/")[0] in edition["raw" if name == "entry" else "metrics"], anchor
    # Exercise the renderers actually embedded in the download, without a network or browser.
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


def test_sums(artifacts):
    rows = (artifacts / build.CHECKSUMS).read_text(encoding="utf-8").splitlines()
    assert rows == [
        f"{sha256(artifacts / p)}  {p}" for p in (metadata.PDF, metadata.TOOL, metadata.RESEARCH)
    ]


def test_reference_guide_matches_both_calculators(study):
    guide = build.pages(INFO, study)["docs/years.md"]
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
    assert "From mortality rank to years" in scale
    assert f"{study.reference['draws_per_person']:,} profiles" in changes
    assert "80–89" in checks and "18–19" in checks
    for side in SIDES:
        d = study[side]
        ref = d["reference"]
        assert f"{ref['n']:,}" in checks
        assert f"{ref['annual'][2]['median']:.1f}" in scale
        assert f"{ref['slope']:.5f}" in scale
        assert f"{ref['complete']:,}" in checks
        assert f"{ref['checks']['older']['complete_in_range']}" in checks
        for row in ref["point_reference"]["readings"]:
            if row["before"] in (20, 40, 60, 80, 100, 120):
                assert f"{d['scale'](row['score']):.2f}" in changes
                for bound in row["change_interval"]:
                    assert f"{bound:+.2f}".replace("-", "−") in changes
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


def test_curve_comparison_in_all_outputs(artifacts, study):
    pdf = PdfReader(artifacts / metadata.PDF)
    article = " ".join(
        section(pdf, name).extract_text() for name in ("curve_comparison", "shape_controls")
    )
    assert "Sum of all five waist terms" in article
    assert "The cost of allowing more curvature" in article
    guide = build.pages(INFO, study)["docs/curves.md"]
    sim = json.loads((ROOT / "results/known-shapes.json").read_bytes())
    summary = penalty_check(sim)
    assert summary in " ".join(article.split()) and summary in guide
    for strength in ("strong", "modest"):
        scenario = sim["scenarios"]["j_" + strength]
        for side in SIDES:
            values = [
                np.median([row["settings"][side][key]["plateau_drift"] for row in scenario["runs"]])
                for key in ("shared", "revised", "unsmoothed")
            ]
            assert values == pytest.approx(
                [
                    scenario["summary"][side][k]["median_plateau_drift"]
                    for k in ("shared", "revised", "unsmoothed")
                ]
            )
            row = [strength.title(), side.title(), *(f"{x:.3f}" for x in values)]
            assert "| " + " | ".join(row) + " |" in guide
    assert "What changed when we allowed more bending?" in guide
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
            assert side == "women"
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


def test_training_weights_distinguish_new_us_and_international_data(artifacts, study):
    mix = study.training_mix
    pdf = section(PdfReader(artifacts / metadata.PDF), "source_map").extract_text()
    cohorts = build.pages(INFO, study)["docs/cohorts.md"]
    for side in SIDES:
        train = study.participation[side]["sources"]["development"]
        assert sum(g[side]["n"] for g in mix.values()) == sum(row["n"] for row in train.values())
        added = sum(row["share"] for k, row in train.items() if k not in ["III", *"ABCDEFGH"])
        assert 1 - mix["US · previous samples"][side]["share"] == pytest.approx(added)
        assert f"{mix['US · added samples'][side]['share']:.1%}" in cohorts
        share = sum(row["share"] for row in train.values() if row["country"] == "United States")
        assert f"{share:.1%}" in pdf and f"{1 - share:.1%}" in pdf
        for country in ("Costa Rica", "Japan"):
            assert mix[country][side]["share"] == pytest.approx(
                sum(row["share"] for row in train.values() if row["country"] == country)
            )


def test_readme_path_through_the_paper(artifacts, study):
    from paper.screening import PAPER_CHAPTERS

    pdf = PdfReader(artifacts / metadata.PDF)
    index = section(pdf, "contents")
    body = " ".join(index.extract_text().split())
    assert "Contents" in body
    assert "What we can learn from one visit" not in body
    assert "Entries left" not in body and "RESULTS AT A GLANCE" not in body
    assert all(f"{v:,}" not in body for v in study.survivors if v > 1000)
    order = [f.__name__ for f in manuscript.PAGES]
    ends = {12: "single", 19: "results", 20: "reference_years"}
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
        table = section(pdf, "scorecard").extract_text().replace("−", "-")
        for v in demo["contributions"].values():
            assert f"{v:+.6f}" in table
        assert f"{demo['score']:+.6f}" in table
        for key in ("observed_years", "projected_years"):
            assert f"{ref[key]:+.5f}" in table
        assert f"{demo['years']:.1f} y" in table
        assert round(18 + ref["observed_years"] + ref["projected_years"], 1) == round(
            demo["years"], 1
        )


def test_inventory_and_holdout_tables_agree_with_freeze(artifacts, study):
    from paper.steps import FILTERS

    pdf = PdfReader(artifacts / metadata.PDF)
    from paper.screening import PAPER_CHAPTERS

    pages = build.pages(INFO, study)
    history = pages["docs/screen-history.md"]
    appendix = pages["docs/criteria.md"]
    assert "@@" not in appendix
    for i, (name, n) in enumerate(zip(FILTERS, study.survivors, strict=True)):
        start = f"{study.survivors[i - 1]:,}" if i else "—"
        prev = study.behavior
        if i < 8:
            old = prev["counts"][i]
            line = f"{old:,} | {n:,} | {n - old:+,}"
        else:
            current = study.phases["summary"][f"r{i}"] if i < 11 else study.screening["summary"]
            line = " | ".join(f"{prev['sex'][i - 8][s]} → {current[s]}" for s in (*SIDES, "either"))
        assert f"| [{i + 1}. {name}]({STEPS[i][1]}.md) | {line} |" in history
        page = section(pdf, PAPER_CHAPTERS[i + 1] if i != 11 else "single")
        body = " ".join(page.extract_text().split())
        if i <= 7:
            assert f"{n:,}" in body
            assert f"| {n:,} |" in appendix
            if i >= 2:
                assert f"{start} → {n:,} measurements" in body
        else:
            sex = study.phases["summary"][f"r{i}"] if i < 11 else study.screening["summary"]
            assert f"Step {i + 1} / {start} considered" in body
            assert f"{sex['men']} in men {sex['women']} in women {n} in either sex" in body
    tests = study.phases["summary"]["r10"]
    assert f"{tests['men']} tests in men and {tests['women']} in women" in appendix
    results = section(pdf, "results").extract_text()
    direct = section(pdf, "direct").extract_text()
    for side in SIDES:
        a = study[side]["audit"]
        main = a["all"]
        assert f"{main['estimates']['small']['c']:.3f}" in results
        assert f"{main['retained']['fraction']:.1%}" in results
        assert f"{a['verified']['complete']:,} / {main['n']:,}" in direct
        assert a["verified"]["complete"] == a["measured"]["n"]
        if side == "men":
            assert a["measured"]["n"] == 3474
            assert f"{a['measured']['estimates']['small']['c']:.3f}" in direct
        else:
            assert a["measured"][
                "n"
            ] == 0 and f"No woman had all {study.n_inputs(side)}" in " ".join(direct.split())
            partial = study.participation[side]["direct"]
            assert partial["omitted"] == [135]
            assert f"{partial['results']['estimates']['observed_sum']['c']:.3f}" in direct


def test_sample_counts_and_linked_tables(artifacts, study):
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
        study.linked - people,
        study.deaths - deaths,
    ):
        assert f"{n:,}" in cohort
    cohorts = build.pages(INFO, study)["docs/cohorts.md"]
    assert r"|\n|" not in cohorts
    for side in SIDES:
        for sample in ("audit", "later"):
            comp = study.comparison[side][sample]["all"]
            assert interval(comp["deltas"]["current-prior"], "diff", 4) in cohorts
        est = study.supplement["sedimentation"][side]["audit"]["estimates"]
        assert (
            " | ".join(f"{est[k]['c']:.3f}" for k in ("sedimentation", "albumin", "systolic"))
            in cohorts
        )


def test_reference_requires_the_linked_heading_in_the_generated_edition():
    path = "docs/cohorts.md"
    target = f"{metadata.BASE}/blob/{INFO['version']}/{path}#paired-results"
    build.verify_source_link(target, INFO, {path: "## Paired results"})
    with pytest.raises(ValueError, match="Missing source heading"):
        build.verify_source_link(target, INFO, {path: "## A different table"})


def test_intro_compares_designs_not_cross_cohort_performance(artifacts, study):
    pdf = PdfReader(artifacts / metadata.PDF)
    opening = " ".join(pdf.pages[0].extract_text().split())
    assert opening.index("ABSTRACT") < opening.index("INTRODUCTION") < opening.index("17.8 years")
    assert "0.09165" not in opening and "0.090165" not in opening
    table = section(pdf, "clock_comparison")
    rows = " ".join(table.extract_text().split())
    links = {x.get_object()["/A"]["/URI"] for x in table["/Annots"] if "/A" in x.get_object()}
    details = build.pages(INFO, study)["docs/clocks.md"]
    assert "0.090165" in details and "0.09165" not in details and clocks.CLINICAL in details
    assert len(clocks.CLOCKS) == 17
    assert sum(x.age == "Yes" for x in clocks.CLOCKS) == 7
    assert sum(x.data.startswith("1 ·") for x in clocks.CLOCKS) == 14
    for x in clocks.CLOCKS:
        assert x.model in rows and x.url in links
        assert x.model in details and x.data in details and x.url in details
    order = [f.__name__ for f in manuscript.PAGES]
    assert order[:3] == ["front", "clock_comparison", "contents"]
    assert "FIGURE 1" not in opening
    assert f"{study.screen['inventory_rows']:,}" in section(pdf, "discovery").extract_text()
    assert "≈1.2 billion readings*" in rows
    assert "variant IDs and CpG sites in two catalogues" in rows
    assert f"{study.survey_count} · Three countries" in rows
    assert "CRELES" in section(pdf, "source_map").extract_text()
    assert "ESR" in section(pdf, "country_results").extract_text()
    for side in SIDES:
        delta = study.participation[side]["refit_us"]["tests"]["pooled"]["deltas"]["all-us"]
        assert " ".join(interval(delta, "diff", 4).split()) in " ".join(
            section(pdf, "country_results").extract_text().split()
        )
    refs = " ".join(section(pdf, "references").extract_text().split())
    assert f"{study.source_count:,} input files" in refs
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
    assert len(pdf.pages) == len(build.manuscript.PAGES) + 2
