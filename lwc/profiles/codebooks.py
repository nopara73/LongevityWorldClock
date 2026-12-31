"""Verify local copies of the CDC survey codebooks that accompany the pinned XPTs."""

import argparse
import hashlib
import html
import re
from pathlib import Path
from urllib.request import urlopen

from ..files import read_json
from ..source import MANIFEST
from .bridges import uri

NOTES = read_json(Path(__file__).with_name("codebooks.json"))


def normalize(url, body):
    text = body.decode("utf-8", "replace")
    text = re.sub(r"<(script|style).*?</\1>", "", text, flags=re.S | re.I)
    text = re.sub(r"</?(p|h\d|br|li|tr|div|td)\b[^>]*>", "\n", text, flags=re.I)
    text = html.unescape(re.sub(r"<[^>]*>", " ", text))
    lines = [" ".join(line.split()) for line in text.splitlines() if line.strip()]
    return ("\n".join([url, *lines]) + "\n").encode("utf-8")


def inventory():
    urls = {
        name[:-4]: spec["url"][:-4] + ".htm"
        for name, spec in MANIFEST.items()
        if name.endswith(".xpt") and name != "ssigf.xpt"
    }
    if urls.keys() != NOTES.keys() or any(uri(k) != v for k, v in urls.items()):
        raise ValueError("Review survey codebook inventory")
    return urls


def check_notes(folder, download):
    if download:
        folder.mkdir(exist_ok=True, parents=True)
    for name, url in inventory().items():
        path = folder / f"{name}.txt"
        if download and not path.exists():
            with urlopen(url, timeout=45) as response:
                body = normalize(url, response.read())
        else:
            body = path.read_bytes()
        if hashlib.sha256(body).hexdigest() != NOTES[name]:
            raise ValueError(f"Review changed codebook {name} at {url}")
        if download and not path.exists():
            with path.open("xb") as out:
                out.write(body)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--download", action="store_true")
    args = parser.parse_args()
    check_notes(args.folder, args.download)
    print(f"Verified {len(NOTES)} survey codebooks")
