"""Exercise the files a reader receives, separately from the training code."""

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
from paper import build, metadata, text
from paper.study import SIDES, Study, grid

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
        "https://github.com/nopara73/LongevityWorldClock/releases/download/v2026-12-20.3/Longevity-World-Clock.pdf)",
        text.WHY,
    ]
    assert len(blocks) == 9 and len(re.findall(r"[.!?]", text.WHY)) == 1
    for i, side in enumerate(SIDES):
        h, eq = blocks[3 + 2 * i : 5 + 2 * i]
        f = study[side]["formula"]
        assert h.startswith("## [" + side.title()) and f"({f'docs/{side}.md'})" in h
        assert f"{len(f['fields'])} inputs" in h
        assert eq == text.equation(side, f) and eq in generated[f"docs/{side}.md"]
        assert eq.startswith("```math\n") and eq.endswith("\n```")
        assert eq.count(text.letter(side) + "_{") == len(f["terms"])
        assert "age" not in eq.lower()
        assert r"18 + \int_{18}^{\infty}" in eq
        assert rf"\widehat{{F}}_{{\mathrm{{{side}}},a}}" in eq
    assert blocks[-2] == "## Steps to reproduce"
    steps = blocks[-1].splitlines()
    assert 1 <= len(steps) <= 8
    for i, step in enumerate(steps, 1):
        m = re.fullmatch(rf"{i}\. \[([^\]]+)\]\((docs/[a-z-]+\.md)\)", step)
        assert m and len(m[1].split()) <= 10 and (ROOT / m[2]).is_file()
    assert "inventory" in steps[0] and "years" in steps[-1]
    assert "age-informed reference" in steps[-1]
    for author in INFO["authors"]:
        assert f'  - name: "{author}"' in generated["CITATION.cff"]


def test_local_links(study):
    docs = build.pages(INFO, study)
    for path in [ROOT / "AGENTS.md", *sorted((ROOT / "docs").glob("*.md"))]:
        docs.setdefault(path.relative_to(ROOT).as_posix(), path.read_text(encoding="utf-8"))
    for name, body in docs.items():
        if name.endswith(".md"):
            for link in re.findall(r"\]\(([^)\s]+)\)", body):
                if link.startswith(("https://", "#")):
                    continue
                path = (ROOT / name).parent / link.split("#", 1)[0]
                assert path.is_file() or path.relative_to(ROOT).as_posix() in docs, (name, link)


def test_pdf_reconstruct_from_printed_values(artifacts, study):
    # Read through the PDF to catch transcription, alignment and rounding errors.
    pdf = PdfReader(artifacts / metadata.PDF, strict=True)
    assert pdf.metadata.author == ", ".join(INFO["authors"])
    assert pdf.metadata.creation_date.date() == date.fromisoformat(INFO["date"])
    first = pdf.pages[0].extract_text()
    assert all(a in first for a in INFO["authors"])
    for side, page in zip(SIDES, pdf.pages[-2:], strict=True):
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
    for (const [sex,row] of input.cases.slice(0,1)) {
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
        for _ in range(150):
            profiles.append({k: x * rng.uniform(0.85, 1.15) for k, x in example.items()})
        for t in d["formula"]["terms"]:
            k = t["metric"]
            left, right = t["support"]
            for x in [left, right, left - 1, right + 1]:
                term = next(v for v in data[side]["terms"] if v["metric"] == k)
                a = term["fields"][0]
                if len(term["fields"]) == 1:
                    profiles.append({**example, a: x})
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
    for x, y, (side, _) in zip(result["out"], expected, cases, strict=True):
        if y is None:
            assert x["score"] is None
            assert x["years"] is None
        else:
            assert x["score"] == pytest.approx(y["score"], abs=2e-13)
            assert x["years"] == pytest.approx(study[side]["scale"](y["score"]), abs=1e-10)
            np.testing.assert_allclose(
                [t["effect"] for t in x["terms"]],
                list(y["contributions"].values()),
                atol=2e-13,
                rtol=0,
            )


def test_sums(artifacts):
    rows = (artifacts / build.CHECKSUMS).read_text(encoding="utf-8").splitlines()
    assert rows == [f"{sha256(artifacts / p)}  {p}" for p in (metadata.PDF, metadata.TOOL)]


def test_reference_guide_matches_both_calculators(study):
    guide = (ROOT / "docs" / "years.md").read_text(encoding="utf-8")
    for s in (-0.22, 0.85, 1.00, 1.20):
        row = [f"{s:.2f}".replace("-", "−"), *(f"{study[side]['scale'](s):.1f}" for side in SIDES)]
        assert "| " + " | ".join(row) + " |" in guide
    for before in (20, 60, 100, 120):
        row = [str(before)]
        for side in SIDES:
            readings = study[side]["reference"]["previous"]["readings"]
            match = next(r for r in readings if r["before"] == before)
            after = study[side]["scale"](match["score"])
            lo, hi = match["change_interval"]
            row.extend([f"{after:.2f}", f"{after - before:+.2f} ({lo:+.2f} to {hi:+.2f})"])
        assert "| " + " | ".join(row).replace("-", "−") + " |" in guide


def test_reference_pages(artifacts, study):
    pdf = PdfReader(artifacts / metadata.PDF)
    scale, changes, masked, checks = [" ".join(p.extract_text().split()) for p in pdf.pages[-6:-2]]
    assert "How a score becomes years" in scale
    assert study.reference["previous_release"] in changes
    assert f"{study.reference['draws_per_person']:,} profiles" in changes
    assert "no man" in checks.lower()
    assert "80–89" in checks and "18–19" in checks
    for side in SIDES:
        d = study[side]
        ref = d["reference"]
        assert f"{ref['n']:,}" in checks
        for age in (18, 20):
            assert f"At {age} {ref['annual'][age - 18]['median']:.1f}" in scale
        for score in (-0.22, 0.85, 1.0, 1.2, 1.5):
            assert f"{d['scale'](score):.1f}" in scale
        for row in ref["previous"]["readings"]:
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


def test_abstract_and_freeze_agree(artifacts, study):
    cover = PdfReader(artifacts / metadata.PDF).pages[0].extract_text()
    cover = " ".join(cover.split())
    assert f"{study.screen['raw']:,} candidate entries" in cover
    for side in SIDES:
        a = study[side]["audit"]
        main = a["all"]
        assert f"{main['estimates']['small']['c']:.3f}" in cover
        assert f"{main['retained']['fraction']:.0%}" in cover
    assert study["men"]["audit"]["verified"]["complete"] == 0
    women = study["women"]["audit"]
    assert f"{women['verified']['complete']:,} women" in cover
    assert f"{women['measured']['estimates']['small']['c']:.3f}" in cover


def test_multiple_credit_pages(tmp_path, study):
    authors = [("A" * 32 + str(i).zfill(5)) for i in range(52)]
    info = {**INFO, "authors": authors}
    build.build(tmp_path, info, study)
    pdf = PdfReader(tmp_path / metadata.PDF)
    names = " ".join(p.extract_text() for p in pdf.pages[-2:])
    assert all(user in names for user in authors)
    assert len(pdf.pages) == len(build.manuscript.PAGES) + 2
