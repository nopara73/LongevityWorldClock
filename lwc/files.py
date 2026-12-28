"""Validate the frozen public inputs. The fetcher never reads application credentials."""

import argparse
import hashlib
import json
import os
import re
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidence"
DATA = Path(os.environ.get("LWC_DATA", ROOT / "data"))
RESULTS = ROOT / "results"
HOSTS = {"wwwn.cdc.gov", "ftp.cdc.gov", "physionet.org"}
CRELES = {
    "CRELES-" + key + ".zip": "https://dataverse.harvard.edu/api/access/datafile/" + key
    for key in ("11002816", "11002819", "11002822")
}
LOOKUPS = {
    "rd.pbc.csv": "https://vincentarelbundock.github.io/Rdatasets/csv/survival/pbc.csv",
    "rd.flchain.csv": "https://vincentarelbundock.github.io/Rdatasets/csv/survival/flchain.csv",
    "LDLcalc-lookup.rda": "https://raw.githubusercontent.com/cran/LDLcalc/fd32807b28ad29d7e914cc16fde50b41a5d87b94/R/sysdata.rda",
}
SIGNED_IN = {"Dryad-33873.xlsx": "https://datadryad.org/dataset/doi%3A10.5061/dryad.63vc5"}
JOURNAL = {
    "Goiania.csv": "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0240104.s001",
    "Swiss-CAP.xlsx": "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0157350.s001",
    "Wuhan.xlsx": "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0243195.s003",
    "HealthABC.csv": "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0186289.s002",
    "Houston.xlsx": "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0160671.s001",
    "Shinshu.xlsx": "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0177609.s002",
    "Birmingham.xlsx": "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0204239.s006",
    "Kitano.xlsx": "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0203227.s001",
    "Flanders.xlsx": "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0268115.s002",
    "Hidaka-1993.xlsx": "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0265637.s003",
    "Nomura-2014.xlsx": "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0292287.s002",
}


def clinical_exclusions():
    marker = EVIDENCE / "sensitivity.json"
    if not marker.exists() or not read_json(marker).get("omit_clinical"):
        return set()
    notes = read_json(EVIDENCE / "cohort_notes.json")["sources"]
    return {wave for study in notes if study["clinical"] for wave in study["waves"]}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(obj, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def lines(name):
    with (EVIDENCE / f"{name}.jsonl").open(encoding="utf-8") as stream:
        return [json.loads(row) for row in stream]


def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def check(path, spec):
    if ("bytes" in spec and path.stat().st_size != spec["bytes"]) or sha256(path) != spec["sha256"]:
        raise ValueError(
            f"{path.name} differs from the pinned release. Review the source before updating."
        )


MUSIC = "music-SHA256SUMS.txt"


def waveform_specs(folder):
    """The archive itself pins the 687 resting ECGs. Check it before use."""
    path = folder / MUSIC
    check(path, read_json(EVIDENCE / "files.json")[MUSIC])
    base = "https://physionet.org/files/music-sudden-cardiac-death/1.0.1/"
    out = {}
    for line in path.read_text(encoding="ascii").splitlines():
        digest, url = line.split()
        if re.fullmatch(r"High-resolution_ECG/P[0-9]{4}_H[.](hea|dat)", url):
            out[Path(url).name] = {"url": base + url, "sha256": digest}
    if len(out) != 2 * 687:
        raise ValueError("Incomplete MUSIC high-resolution series")
    archive = folder / "incart-SHA256SUMS.txt"
    check(archive, read_json(EVIDENCE / "files.json")[archive.name])
    for line in archive.read_text(encoding="ascii").splitlines():
        digest, url = line.split()
        if re.fullmatch(r"I[0-9]{2}[.](hea|dat|atr)", url):
            out[url] = {
                "url": "https://physionet.org/files/incartdb/1.0.0/" + url,
                "sha256": digest,
            }
    if len(out) != 2 * 687 + 3 * 75:
        raise ValueError("Incomplete INCART benchmark")
    return out


def creles_download(url, entry):
    """Use only a reader-supplied response. Never persist a guestbook or signed link."""
    import requests

    if url not in CRELES.values() or not entry:
        raise ValueError("Supply the CRELES archives or run lwc.files --creles-guestbook")
    try:
        res = requests.post(
            url,
            json={"guestbookResponse": dict(entry, answers=[])},
            allow_redirects=False,
            timeout=(15, 90),
        )
        res.raise_for_status()
        signed = res.json()["data"]["signedUrl"]
        parsed = urlsplit(signed)
        if (
            parsed.scheme != "https"
            or not (
                parsed.hostname == "dataverse.harvard.edu"
                or (parsed.hostname or "").endswith(".amazonaws.com")
            )
            or parsed.username is not None
            or parsed.port not in (None, 443)
        ):
            raise ValueError("Unrecognized signed link")
        return requests.get(signed, stream=True, timeout=(15, 90))
    except (requests.RequestException, ValueError, KeyError, TypeError):
        raise ValueError(
            "Dataverse guestbook download failed. Check the public dataset page."
        ) from None


def goiania_extract(body):
    """Keep only study fields. Never write the unabridged supplement to disk."""
    from io import BytesIO

    import pandas as pd

    if (
        hashlib.sha256(body).hexdigest()
        != "5af94b589fb4f411d19a16446aba66b7de0d3e951b88767571a8558cfb7d5286"
    ):
        raise ValueError("Source supplement changed")
    columns = "sexo08 idade08 pesmed08 alturame08 imcmed08 pas108 pad108 pas208 pad208 status tempo_dias tempo_diasobito tempo_diasvivo".split()
    numeric = pd.read_stata(BytesIO(body), columns=columns, convert_categoricals=False)
    if not numeric.columns.tolist() == columns or not all(
        pd.api.types.is_numeric_dtype(v) for v in numeric.dtypes
    ):
        raise ValueError("Unexpected research fields")
    return numeric.to_csv(index=False, lineterminator="\n", float_format="%.9g").encode("ascii")


def fetch_one(dest, name, spec, *, offline=False, entry=None):
    if Path(name).name != name or name in (".", ".."):
        raise ValueError("Invalid manifest filename")
    url = urlsplit(spec["url"])
    special = name in CRELES or name in JOURNAL or name in LOOKUPS or name in SIGNED_IN
    if special and spec["url"] != (CRELES | JOURNAL | LOOKUPS | SIGNED_IN)[name]:
        raise ValueError(f"Unexpected repository file for {name}")
    if not special and (
        url.scheme != "https" or url.hostname not in HOSTS or url.username or url.query
    ):
        raise ValueError(f"Invalid public source for {name}")
    path = dest / name
    if name in SIGNED_IN and not path.exists():
        raise ValueError(
            f"Download the workbook from {SIGNED_IN[name]} after signing in to Dryad "
            f"and place it at {path}. See docs/reproduce.md."
        )
    if path.exists() or offline:
        check(path, spec)
        return
    import requests

    for attempt in range(4):
        tmp = None
        try:
            download = (
                creles_download(spec["url"], entry)
                if name in CRELES
                else requests.get(spec["url"], stream=True, timeout=(15, 90))
            )
            with download as response:
                response.raise_for_status()
                with tempfile.NamedTemporaryFile(delete=False, dir=dest) as f:
                    tmp = Path(f.name)
                    if name == "Goiania.csv":
                        f.write(goiania_extract(response.content))
                    else:
                        for block in response.iter_content(1 << 18):
                            f.write(block)
            check(tmp, spec)
            tmp.replace(path)
            return
        except requests.RequestException as exc:
            if name in CRELES:
                raise ValueError(
                    "Guestbook file could not be verified. No automatic resubmission."
                ) from None
            code = exc.response.status_code if exc.response is not None else None
            if attempt == 3 or (code is not None and 400 <= code < 500 and code != 429):
                raise
            time.sleep(2**attempt)
        finally:
            if tmp is not None:
                tmp.unlink(missing_ok=True)


def fetch(*, offline=False, workers=3, dest=None, creles_guestbook=False, waveforms=True):
    entries = read_json(EVIDENCE / "files.json")
    dest = dest or DATA / "raw"
    dest.mkdir(parents=True, exist_ok=True)
    if waveforms and MUSIC in entries:
        for meta in (MUSIC, "incart-SHA256SUMS.txt"):
            fetch_one(dest, meta, entries[meta], offline=offline)
        entries.update(waveform_specs(dest))
    errors = []
    entry = None
    if creles_guestbook and not offline and any(not (dest / key).exists() for key in CRELES):
        print("Harvard Dataverse requires these details for each missing CRELES archive.")
        entry = {
            k: input(f"{k.capitalize()}: ").strip()
            for k in ("name", "email", "institution", "position")
        }
        if not all(entry.values()) or input("Submit to Harvard Dataverse? [y/N] ").lower() != "y":
            raise SystemExit("No response submitted.")
    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {
            pool.submit(
                fetch_one, dest, k, v, offline=offline, entry=entry if k in CRELES else None
            ): k
            for k, v in entries.items()
        }
        for n, job in enumerate(as_completed(jobs), 1):
            try:
                job.result()
            except (ValueError, OSError) as exc:
                errors.append(jobs[job])
                print(jobs[job], exc, flush=True)
            if n % 25 == 0 or n == len(jobs):
                print(f"{n - len(errors)}/{len(entries)} files verified", flush=True)
    if errors:
        if any(i in CRELES for i in errors):
            print(
                "CRELES requires a free guestbook entry. See docs/reproduce.md or run python -m lwc.files --creles-guestbook."
            )
        raise SystemExit(f"Missing or changed sources: {', '.join(sorted(errors))}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true", help="Verify an existing download")
    parser.add_argument(
        "--creles-guestbook",
        action="store_true",
        help="Supply your own details interactively for the three CRELES archives",
    )
    parser.add_argument("--workers", type=int, choices=range(1, 7), default=3)
    fetch(**vars(parser.parse_args()))
