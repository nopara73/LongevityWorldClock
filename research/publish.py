"""Generate the screening supplement without calling the clock build."""

import argparse
import os
import re
import subprocess
from datetime import UTC, datetime
from pathlib import Path

from lwc.files import ROOT, read_json, sha256, write_json
from paper.metadata import BASE, contributors, github, next_version, validate
from paper.steps import CHAPTERS
from paper.text import DIRECTION, screening_readme

from . import articles, browser, figures, notes, paper
from .records import HTML, PDF, Evidence, history
from .results import DATA, HERE
from .review import QUESTION
from .verify import full_check

SCOPE = HERE / "scope.json"
STUDY = ("grip.json", "months.jsonl", "screening.json", "calibration.json", "audit.json")
ASSETS = ("records", "age", "fifths", "curve", "months", "null")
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
        raise ValueError("Clock inputs or reference results changed. " + changes[:250])
    assert set(STUDY) == {p.name for p in DATA.iterdir()}
    return dict(
        clock=tag,
        commit=freeze,
        active_steps=[12, 13],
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
        "For the current Steps 12 and 13, see the [survival study](../research/README.md)."
    )
    return title + "\n\n" + note + "\n" + rest


def render(e, original):
    pages = {
        "README.md": screening_readme(original("README.md"), clock(), e),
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
        "research/changes.md": history(e),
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
        if path.startswith("docs/") and path[5:-3] in APPENDICES:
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
        if step not in (12, 13):
            assert old == new
        else:
            n = e.count(step)["either"]
            assert new.endswith(f"[{n:,} biomarkers]({e.url}#step-{step}/kept) remain.")
            lines = contents[f"research/retained-{step}.md"].splitlines()
            assert sum(line.startswith("| [") for line in lines) == n
    chapter = contents["docs/screen.md"]
    assert chapter.startswith(articles.OPENING + articles.PURPOSE + articles.PLAN)
    assert re.findall(r"^### (.*)$", chapter, flags=re.M) == [
        "How we test each biomarker",
        *articles.HEADINGS,
        "Painful losses",
    ]
    assert all(
        f"grip-{key}.png" in chapter
        and (directory / "research/figures" / f"grip-{key}.png").is_file()
        for key in ASSETS
    )
    assert not any(
        t in chapter for t in ("C-index", "cross-validation", "paired margin", "sign flip")
    )
    for key in ["screen", "direction"]:
        assert "### Painful losses" in contents[f"docs/{key}.md"]
    direct = contents["docs/direction.md"]
    assert direct.startswith("# " + CHAPTERS[12][0] + "\n")
    assert CHAPTERS[12][0] in chapter and CHAPTERS[12][0] in b[12]
    assert DIRECTION in direct and DIRECTION in b[12] and QUESTION in direct
    records = contents["research/medical.md"]
    for s, label in ((1, "Men"), (2, "Women")):
        assert records.count(f"**{label} · ") == len(e.set(12, s))
    for k in e.set(12):
        assert records.count(notes.review_card(e, k)) == 1
    assert notes.agreement_table(e) in contents["research/agreement.md"]
    assert notes.agreement_table(e) in direct
    assert all(v["input"] == v["description"] + "\n\n" + QUESTION for v in e.reviews.values())
    validate_links(contents, directory)


def publish(out, meta, write=False):
    scope = read_json(SCOPE)
    if scope != pin():
        raise ValueError("The study no longer matches the screening lock")

    def original(name):
        return git("show", scope["commit"] + ":" + name)

    assert original("docs/screen.md").startswith(articles.OPENING)
    e = Evidence(meta, scope["clock"])
    pages = render(e, original)
    out.mkdir(exist_ok=True, parents=True)
    dest = ROOT if write else out / "preview"
    charts = dest / "research/figures"
    figures.render(charts, e.rows[53, 1], e.series(53, 1))
    for name, value in pages.items():
        p = dest / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(value.encode("utf8"))
    fields = sorted(
        [*pages, "research/release.json", *(f"research/figures/grip-{v}.png" for v in ASSETS)]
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
