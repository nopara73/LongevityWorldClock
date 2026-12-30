"""Build a release without reading participant records or fitting models."""

import argparse
import json
import os
import re
import subprocess
from datetime import UTC, datetime
from pathlib import Path
from xml.etree import ElementTree

import pypdfium2
from pypdf import PdfReader

from lwc import update
from lwc.files import ROOT, read_json, sha256
from research import browser, guidelines, notes
from research.records import HTML as SUPPLEMENT

from . import clocks, explorer, guide, ledger, manuscript, metadata, research, text
from .metadata import BASE, PDF, REPOSITORY, TOOL
from .study import SIDES, Study

RELEASE = ROOT / "paper" / "release.json"
OUT = ROOT / "output"
CHECKSUMS = "SHA256SUMS"


def identify(release=False, preview=False):
    if release:
        # Publishing identities must come from the source that triggered the run.
        env = os.environ
        if (
            env.get("GITHUB_ACTIONS") != "true"
            or env.get("GITHUB_REPOSITORY") != REPOSITORY
            or env.get("GITHUB_REF") != "refs/heads/master"
            or env.get("GITHUB_EVENT_NAME") not in {"push", "workflow_dispatch"}
            or env.get("GITHUB_SHA") != metadata.output("git", "rev-parse", "HEAD")
        ):
            raise ValueError(
                "Only a release run on the source repository's master can issue a version"
            )
        return metadata.live()
    if RELEASE.exists():
        return metadata.validate(read_json(RELEASE))
    if not preview:
        raise ValueError("No release identity here. Use --preview or check out a release tag.")
    # Offline development previews before the first release are deliberately unsigned.
    try:
        sha = metadata.output("git", "rev-parse", "HEAD")
    except (OSError, subprocess.CalledProcessError):
        sha = "0" * 40
    return metadata.validate(
        dict(version="v2026-12-20.3", date="2026-12-20", authors=["Unpublished"], source=sha)
    )


def pages(info, study):
    from .measurements import measurements

    evidence = study.evidence.for_clock(info["version"])

    files = {
        "paper/release.json": json.dumps(info, indent=2, ensure_ascii=False) + "\n",
        "CITATION.cff": metadata.citation(info),
        "README.md": text.readme(info, study),
        "research/README.md": notes.overview(evidence, fitted=True),
        "research/recommendations.md": guidelines.table(evidence),
        "research/decisions-9-11.jsonl": guidelines.ledger(evidence),
        "research/grip.md": notes.monthly(evidence),
        "research/medical.md": notes.medical(evidence),
        "research/agreement.md": notes.agreement(evidence),
        "research/checks.md": notes.checks(evidence),
        "research/exchanges.md": notes.exchanges(evidence),
        **{"research/" + name: value for name, value in evidence.files().items()},
        "docs/full-results.md": text.performance(study),
        "docs/measurements.md": measurements(study),
        "docs/clocks.md": clocks.comparison_notes(study),
        **guide.guide(info, study),
        "docs/eligibility.md": ledger.appendix(study, info),
        "docs/data-search.md": ledger.search(study, info),
        "docs/criteria.md": ledger.criteria(study),
        "docs/access-changes.md": ledger.access_changes(study),
    }
    for side in SIDES:
        files[f"docs/{side}.md"] = text.spec(info, study, side)
        svg = text.vector(side, study[side]["formula"])
        ElementTree.fromstring(svg)
        files[f"docs/assets/{side}.svg"] = svg
    return files


def save_text(target, files):
    for path, source in files.items():
        dest = target / path
        dest.parent.mkdir(exist_ok=True, parents=True)
        body = source.encode("utf-8")
        if not dest.is_file() or dest.read_bytes() != body:
            dest.write_bytes(body)


def verify_source_link(url, info, generated):
    prefix = f"{BASE}/blob/{info['version']}/"
    target, _, fragment = url.removeprefix(prefix).partition("#")
    path = ROOT / target
    if not url.startswith(prefix) or not (path.is_file() or target in generated):
        raise ValueError(f"Invalid source reference {url}")
    if fragment:
        # Only plain Markdown headings are used for deep links from the paper.
        content = generated[target] if target in generated else path.read_text(encoding="utf-8")
        headings = re.findall(r"^#{1,6} +(.+)$", content, re.MULTILINE)
        anchors = {re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-") for title in headings}
        if fragment not in anchors:
            raise ValueError(f"Missing source heading {url}")


def verify_pdf(path, info, generated=(), *, expected_pages=None):
    reader = PdfReader(path, strict=True)
    auth = ", ".join(info["authors"])
    if reader.metadata.author != auth or info["version"] not in reader.metadata.title:
        raise ValueError("Inconsistent PDF metadata")
    if len(reader.pages) != (
        expected_pages or len(manuscript.pages()) + len(manuscript.credits(info))
    ) or len(reader.outline) != len(reader.pages):
        raise ValueError("Page count or outline changed")
    links = set()
    for i, page in enumerate(reader.pages, 1):
        raw = page.extract_text()
        if (
            "\ufffd" in raw
            or info["version"] not in raw
            or len(raw) < 450
            or f"{i:02}   /   {len(reader.pages):02}" not in raw
        ):
            raise ValueError(f"Check the paper contents on p. {i}")
        for a in page.get("/Annots", []):
            annotation = a.get_object()
            if "/Dest" in annotation:
                ref = annotation["/Dest"][0]
                if not any(p.indirect_reference == ref for p in reader.pages):
                    raise ValueError(f"Broken page reference on p. {i}")
                continue
            url = annotation["/A"]["/URI"]
            if not url.startswith("https://"):
                raise ValueError(f"Unexpected link on p. {i}")
            links.add(url)
    required = {
        metadata.CALCULATOR,
        metadata.download(info, TOOL),
        BASE + "/commit/" + info["source"],
    }
    for url in links:
        if url.startswith(BASE + "/blob/"):
            verify_source_link(url, info, generated)
    if not required <= links:
        raise ValueError("Paper has missing release or source links")
    with pypdfium2.PdfDocument(str(path)) as doc:
        for i in range(len(doc)):
            page = doc[i]
            bitmap = page.render(scale=1.1)
            try:
                img = bitmap.to_pil().convert("L")
                if sum(img.histogram()[:190]) < 4500:
                    raise ValueError(f"Empty rendered page {i + 1}")
            finally:
                bitmap.close()
                page.close()


def build(out: Path, info, study, generated=None):
    metadata.validate(info)
    # Date the deterministic PDF at the release's UTC midnight.
    date = datetime.fromisoformat(info["date"]).replace(tzinfo=UTC)
    previous = os.environ.get("SOURCE_DATE_EPOCH")
    try:
        os.environ["SOURCE_DATE_EPOCH"] = str(int(date.timestamp()))
        pdf = manuscript.render(out, info, study)
    finally:
        if previous is None:
            os.environ.pop("SOURCE_DATE_EPOCH", None)
        else:
            os.environ["SOURCE_DATE_EPOCH"] = previous
    verify_pdf(pdf, info, generated if generated is not None else pages(info, study))
    html = explorer.render(out, info, study)
    body = html.read_text(encoding="utf-8")
    if "@@" in body or info["version"] not in body:
        raise ValueError("Incomplete offline explorer")
    reader = research.render(out, info, study)
    supplement = out / SUPPLEMENT
    supplement.write_text(
        browser.build(study.evidence.for_clock(info["version"])), encoding="utf-8", newline="\n"
    )
    sums = "".join(f"{sha256(p)}  {p.name}\n" for p in [pdf, html, reader, supplement])
    (out / CHECKSUMS).write_text(sums, encoding="utf-8", newline="\n")
    return sums


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--preview", action="store_true", help="Write only under output/preview/")
    group.add_argument(
        "--release", action="store_true", help="Issue a new identity from GitHub Actions"
    )
    args = parser.parse_args()
    from .integrated import publish

    return publish(args)


def archived(args):
    """Rebuild the comparison release with its own selection and equations."""
    update.verify()
    from research.verify import full_check

    info = identify(args.release, args.preview)
    study = Study()
    full_check()
    files = pages(info, study)
    out = OUT / "preview" if args.preview else OUT
    if not args.preview and not args.release:
        drift = [
            name
            for name, body in files.items()
            if not (ROOT / name).exists() or (ROOT / name).read_bytes() != body.encode("utf-8")
        ]
        if drift:
            raise ValueError(f"Unpublished changes to {drift}. Use --preview to inspect them.")
    print(f"Building {info['version']} from {info['source']} · {', '.join(info['authors'])}")
    print(build(out / "pdf", info, study, files))
    if args.preview or args.release:
        save_text(out / "text" if args.preview else ROOT, files)
        # The release commit must contain every generated chapter, including new ones.
        (out / "generated.txt").write_text(
            "".join(f"{name}\n" for name in sorted(files)), encoding="utf-8", newline="\n"
        )
    print(
        f"Verified {out / 'pdf' / PDF} , {out / 'pdf' / TOOL} and {out / 'pdf' / metadata.RESEARCH}"
    )


if __name__ == "__main__":
    main()
