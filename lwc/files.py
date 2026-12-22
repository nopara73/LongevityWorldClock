"""Validate the frozen public inputs. The fetcher never reads application credentials."""

import argparse
import hashlib
import json
import os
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
JOURNAL = {
    "Hidaka-1993.xlsx": "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0265637.s003",
    "Nomura-2014.xlsx": "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0292287.s002",
}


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
    if path.stat().st_size != spec["bytes"] or sha256(path) != spec["sha256"]:
        raise ValueError(
            f"{path.name} differs from the pinned release. Review the source before updating."
        )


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


def fetch_one(dest, name, spec, *, offline=False, entry=None):
    if Path(name).name != name or name in (".", ".."):
        raise ValueError("Invalid manifest filename")
    url = urlsplit(spec["url"])
    special = name in CRELES or name in JOURNAL
    if special and spec["url"] != (CRELES | JOURNAL)[name]:
        raise ValueError(f"Unexpected repository file for {name}")
    if not special and (
        url.scheme != "https" or url.hostname not in HOSTS or url.username or url.query
    ):
        raise ValueError(f"Invalid public source for {name}")
    path = dest / name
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


def fetch(*, offline=False, workers=3, dest=None, creles_guestbook=False):
    entries = read_json(EVIDENCE / "files.json")
    dest = dest or DATA / "raw"
    dest.mkdir(parents=True, exist_ok=True)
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
