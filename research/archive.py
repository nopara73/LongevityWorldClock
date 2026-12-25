"""Build the local research library. No credentials, no browser automation, no redistribution."""

from __future__ import annotations

import hashlib
import html
import json
import re
import shutil
import subprocess
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from io import BytesIO
from pathlib import Path
from urllib.parse import urldefrag

import requests
from pypdf import PdfReader

root = Path("local/guidelines")


def clean(t):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", t)).strip()


def page(t):
    t = re.sub(r"<(script|style|noscript|svg)\b[^>]*>.*?</\1>", " ", t, flags=re.I | re.S)
    return clean(html.unescape(re.sub("<[^>]*>", " ", t)))


def stash(k, url, raw, day, via="direct"):
    filename = hashlib.sha256(raw).hexdigest()
    dest = root / f"{k:03}"
    dest.mkdir(exist_ok=True, parents=True)
    base = dest / filename[:18]
    if base.with_suffix(".json").exists():
        return
    if raw[:5] == b"%PDF-":
        ext = ".pdf"
        if b"%%EOF" not in raw[-4096:]:
            raise ValueError("incomplete PDF")
        if shutil.which("pdftotext"):
            result = subprocess.run(
                ["pdftotext", "-enc", "UTF-8", "-", "-"], input=raw, capture_output=True, check=True
            )
            pages = [
                clean(t) for t in result.stdout.decode("utf8", "replace").rstrip("\f").split("\f")
            ]
        else:
            pages = [clean(q.extract_text()) for q in PdfReader(BytesIO(raw)).pages]
        t = "\n".join(f"p{n}\t{v}" for n, v in enumerate(pages, 1))
    elif raw.startswith((b"ID3", b"\xff\xfb", b"\xff\xf3")):
        ext = ".mp3"
        t = ""
    elif raw.startswith(b"PK"):
        from zipfile import ZipFile

        with ZipFile(BytesIO(raw)) as z:
            t = page(z.read("word/document.xml").decode("utf8"))
        ext = ".docx"
    else:
        s = raw.decode("utf-8-sig", "replace")
        ext = (
            ".html"
            if re.search("<(html|!DOCTYPE html)", s[:900], re.I)
            else ".xml"
            if "<article" in s
            else ".txt"
        )
        t = page(s) if ext != ".txt" else clean(s)
        if len(t) < 380 or re.search(
            r"Just a moment|verifying you are human|are you a robot|access denied|enable javascript and cookies|checking your browser|protected by privacy|request blocked|captcha challenge|your request could not be|Sorry, you have been blocked|unusual traffic|forbidden|Your connection is not private",
            t[:470],
            re.I,
        ):
            raise ValueError("no text or access challenge")
    if ext != ".mp3" and len(t) < 380:
        raise ValueError("file not usable")
    data = dict(
        doc=k,
        url=url,
        date=day,
        sha256=filename,
        bytes=len(raw),
        format=ext[1:],
        via=via,
        chars=len(t),
    )
    if ext == ".pdf":
        data["pages"] = len(pages)
    base.with_suffix(ext).write_bytes(raw)
    if t:
        base.with_suffix(".search").write_bytes(t.encode("utf8"))
    base.with_suffix(".json").write_bytes(json.dumps(data, ensure_ascii=False).encode("utf8"))
    print("+", k, filename[:6], len(t), clean(t)[:92], flush=True)


def grab(row):
    k, url = row
    try:
        if not url.startswith("https://"):
            raise ValueError("HTTPS only")
        r = requests.get(
            url,
            headers={
                "User-Agent": "LongevityWorldClock/1.0 (https://github.com/nopara73/LongevityWorldClock)"
            },
            timeout=(8, 30),
        )
        if r.status_code != 200:
            print("-", k, r.status_code, url[:100], flush=True)
            return
        stash(k, url, r.content, datetime.now(UTC).date().isoformat())
    except Exception as ex:
        print("-", k, type(ex).__name__, url[:100], flush=True)


def pull(tasks):
    jobs = sorted(set((n, urldefrag(u)[0]) for n, u in tasks))
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(grab, jobs))


HERE = Path(__file__).resolve().parent
INDEX = HERE / "source-access.json"
PUBLIC = {
    9: "Jäger et al.",
    15: "Joisten et al.",
    31: "Brandão et al.",
    47: "OECD",
    49: "Dent et al.",
    67: "Perri et al.",
    68: "Herzog et al.",
    83: "Bentvelzen et al.",
}
SCOPE = {
    3: "Book text, 31 sections including appendices.",
    13: "12th edition. Publisher excerpt and changes by chapter only. The fitness testing chapter requires access to the book.",
    25: "Author manuscript. Separate supplemental material unavailable.",
    26: "2026 recommendations via Guideline Central and AHA highlights. Full journal text unavailable.",
    45: "Main text by chapter. Links to web annexes do not supply the annexes themselves.",
    58: "Cancer prevention recommendations, including the individual topic pages.",
    70: "Episode 471. Recording with local time-coded transcript.",
    72: "Episode 311. Recording with local time-coded transcript.",
    73: "Book text, July 2026 archive of the registered page. Excludes publicity pages and bibliographic summaries.",
    75: "The named protocol page only. Linked episodes are outside this source.",
    76: "The twelve named safety pathways, including the protocol files.",
    78: "Rendered test lists for men and women.",
    81: "STEADI clinical assessments and their instructions.",
    83: "Consensus article and tables. Online supplement unavailable.",
    88: "2024 programme, manual and associated files.",
    97: "Chapter 2, summary guidance for dental teams.",
}


def public_file(n):
    return HERE / "open" / f"{n:03}.pdf"


def documents():
    return [
        json.loads(x) for x in (HERE.parent / "evidence/documents.jsonl").read_bytes().splitlines()
    ]


def fingerprint(file):
    with file.open("rb") as fd:
        return hashlib.file_digest(fd, "sha256").hexdigest()


CROWN = {
    87: "Public Health England, © Crown copyright 2019",
    97: "Department of Health and Social Care and NHS England, © Crown copyright 2025",
}


def searchable_copy(n, index, url):
    t = index.read_text("utf8")
    if n == 97:
        t = t[
            t.index("Department of Health & Social Care NHS England Guidance Chapter 2") : t.index(
                "Back to top Is this page useful?"
            )
        ]
    if "Open Government Licence" not in t:
        raise ValueError(n)
    header = f"{CROWN[n]}\n{url}\nContains public sector information licensed under the Open Government Licence v3.0.\nhttps://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/\n\nPlain text for searching. Refer to the original for tables, figures and layout.\n\n"
    dest = HERE / f"open/{n:03}.txt"
    dest.write_bytes(
        (header + "\n".join(line.rstrip() for line in t.strip().splitlines()) + "\n").encode()
    )
    return dict(text_copy=f"open/{dest.name}", text_sha256=fingerprint(dest))


def manifest():
    records = []
    for d in documents():
        n = d["doc"]
        files = []
        for j in sorted((root / f"{n:03}").glob("*.json")):
            if n == 73 and not j.stem.startswith("48b98e"):
                continue
            z = json.loads(j.read_bytes())
            raw = j.with_suffix("." + z["format"])
            assert (
                j.stem == z["sha256"][:18]
                and z.pop("doc") == n
                and fingerprint(raw) == z["sha256"]
                and raw.stat().st_size == z["bytes"]
            )
            is_audio = z["format"] == "mp3"
            index = j.with_suffix(".transcript" if is_audio else ".search")
            assert index.stat().st_size > 375
            z["search_sha256"] = fingerprint(index)
            if is_audio:
                z["segments"] = len(index.read_bytes().splitlines())
            if n in PUBLIC and z["format"] == "pdf":
                target = public_file(n)
                target.parent.mkdir(exist_ok=True)
                shutil.copyfile(raw, target)
                z["copy"] = "open/" + target.name
            if n in CROWN:
                z.update(searchable_copy(n, index, z["url"]))
            files.append(z)
        if not files:
            raise ValueError(n)
        status = "excerpt" if n == 13 else "partial" if n in (25, 26, 45, 83) else "main"
        records.append(
            {
                **d,
                "access": status,
                "edition": d.get(
                    "edition", f"Registered work, snapshot {max(f['date'] for f in files)}"
                ),
                "scope": SCOPE.get(n, d.get("scope", "Registered text or recommendations.")),
                "files": files,
            }
        )
    return records


def contents():
    items = json.loads(INDEX.read_bytes())
    assert len(items) == 100
    for doc, item in zip(documents(), items, strict=True):
        assert all(item[k] == v for k, v in doc.items())
        for f in item["files"]:
            if "text_copy" in f:
                assert fingerprint(HERE / f["text_copy"]) == f["text_sha256"]
            if "copy" in f:
                assert fingerprint(public_file(doc["doc"])) == f["sha256"]
    return items


def public_notes():
    lines = [
        "# Redistributed guidance",
        "",
        "The PDFs are unmodified copies. The authors retain their rights under the Creative Commons Attribution licenses stated in the works. See the [CC BY 4.0 terms](https://creativecommons.org/licenses/by/4.0/) and each file’s own notice, including separate credits for third-party material. The repository’s MIT license applies to our code.",
        "",
    ]
    for d in contents():
        for f in d["files"]:
            if "copy" in f:
                lines.append(
                    f"- [{d['doc']}. {d['source']}]({Path(f['copy']).name}) · {PUBLIC[d['doc']]} · [Publisher or repository]({f['url']})"
                )
    lines += [
        "",
        "## Crown copyright",
        "",
        "Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). These text extracts omit navigation, images and formatting. Use the originals for tables and layout.",
        "",
    ]
    for d in contents():
        for f in d["files"]:
            if "text_copy" in f:
                lines.append(
                    f"- [{d['doc']}. {d['source']}]({Path(f['text_copy']).name}) · {CROWN[d['doc']]} · [Original]({f['url']})"
                )
    return "\n".join(lines) + "\n"


def library(items):
    for d in items:
        for f in d["files"]:
            base = root / f"{d['doc']:03}" / f["sha256"][:18]
            yield (
                d["doc"],
                f,
                base.with_suffix("." + f["format"]),
                base.with_suffix(".transcript" if f["format"] == "mp3" else ".search"),
            )


def main():
    import argparse

    p = argparse.ArgumentParser(description=__doc__)
    a = p.add_mutually_exclusive_group(required=True)
    for name in ("record", "check", "fetch"):
        a.add_argument("--" + name, action="store_true")
    a.add_argument("--find")
    p.add_argument("--doc", type=int)
    args = p.parse_args()
    if args.record:
        INDEX.write_bytes((json.dumps(manifest(), ensure_ascii=False, indent=2) + "\n").encode())
        (HERE / "open/README.md").write_bytes(public_notes().encode())
    items = [d for d in contents() if args.doc in (None, d["doc"])]
    if args.fetch:
        jobs = []
        for n, f, raw, _ in library(items):
            if raw.exists():
                continue
            if "copy" in f:
                stash(n, f["url"], public_file(n).read_bytes(), f["date"])
            elif f["via"] == "visible article text, browser":
                print(n, "Rendered text required:", f["url"])
            else:
                jobs.append((n, f["url"]))
        pull(jobs)
    missing = []
    for n, f, raw, idx in library(items):
        if (
            not raw.exists()
            or not idx.exists()
            or (
                not args.find
                and (fingerprint(raw) != f["sha256"] or fingerprint(idx) != f["search_sha256"])
            )
        ):
            missing.append((n, raw.name))
            continue
        if args.find:
            for line in idx.read_text("utf8").splitlines():
                for hit in re.finditer(re.escape(args.find), line, re.I):
                    place = line.split("\t", 1)[0] if "\t" in line else "text"
                    print(
                        n,
                        idx.stem,
                        place,
                        hit.start(),
                        line[max(0, hit.start() - 90) : hit.end() + 90],
                    )
    if missing:
        raise SystemExit(f"{len(missing)} files absent or changed: {missing}")
    if not args.find:
        print(
            sum(len(d["files"]) for d in items),
            "file and search-text pairs verified. See scope for gaps.",
        )


if __name__ == "__main__":
    main()
