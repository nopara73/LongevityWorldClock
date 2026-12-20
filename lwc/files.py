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
SCHEMES = {"wwwn.cdc.gov", "ftp.cdc.gov", "physionet.org"}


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


def fetch_one(dest, name, spec, *, offline=False):
    if Path(name).name != name or name in (".", ".."):
        raise ValueError("Invalid manifest filename")
    url = urlsplit(spec["url"])
    if url.scheme != "https" or url.hostname not in SCHEMES or url.username or url.query:
        raise ValueError(f"Invalid public source for {name}")
    path = dest / name
    if path.exists() or offline:
        check(path, spec)
        return
    import requests

    for attempt in range(4):
        tmp = None
        try:
            with requests.get(spec["url"], stream=True, timeout=(15, 90)) as response:
                response.raise_for_status()
                with tempfile.NamedTemporaryFile(delete=False, dir=dest) as f:
                    tmp = Path(f.name)
                    for block in response.iter_content(1 << 18):
                        f.write(block)
            check(tmp, spec)
            tmp.replace(path)
            return
        except requests.RequestException as exc:
            code = exc.response.status_code if exc.response is not None else None
            if attempt == 3 or (code is not None and 400 <= code < 500 and code != 429):
                raise
            time.sleep(2**attempt)
        finally:
            if tmp is not None:
                tmp.unlink(missing_ok=True)


def fetch(*, offline=False, workers=3, dest=None):
    entries = read_json(EVIDENCE / "files.json")
    dest = dest or DATA / "raw"
    dest.mkdir(parents=True, exist_ok=True)
    errors = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {pool.submit(fetch_one, dest, k, v, offline=offline): k for k, v in entries.items()}
        for n, job in enumerate(as_completed(jobs), 1):
            try:
                job.result()
            except (ValueError, OSError) as exc:
                errors.append(jobs[job])
                print(jobs[job], exc, flush=True)
            if n % 25 == 0 or n == len(jobs):
                print(f"{n - len(errors)}/{len(entries)} files verified", flush=True)
    if errors:
        raise SystemExit(f"Missing or changed sources: {', '.join(sorted(errors))}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true", help="Verify an existing download")
    parser.add_argument("--workers", type=int, choices=range(1, 7), default=3)
    fetch(**vars(parser.parse_args()))
