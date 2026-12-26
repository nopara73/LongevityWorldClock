"""Verify the public Second Exam data separately from the frozen screening."""

import argparse
import hashlib
from pathlib import Path
from urllib.request import urlopen

BASE = "https://wwwn.cdc.gov/nchs/data/nhanes3/3a/"
SHA256 = {
    "EXAMSE-acc.pdf": "84c53d66db004099e654f8e43b862c56219b7ece4ea79e9f51e45bf800e63af7",
    "examse.dat": "3ab1c4e145a4939d525367ee04e40ebfa77d1b5bf3ef2044cbc34ad8ddca1b37",
    "examse.sas": "5dcfc7ed6820323f5b04b047ba4f1216dd70440b04d8a23e873d3a238382ae7a",
    "LAB2SE-acc.pdf": "e76053a98901fe6a9747fb5f4c2f42841c781819913a3e04fa0d177a9a7f68f1",
    "lab2se.dat": "ac14815345cda44d1a8cead84be48eeec2b0aa42499b1d6e76e7187c0a2cb278",
    "lab2se.sas": "89a13ee0c0a61b4a61f505f6f1757e7e79797984f8c9feeea401a546b02f53c4",
    "LABSE-acc.pdf": "a9e7b8ea0a47b770867e83ad72ff092864f5bdba4f41a0bdfad6c9255c8538e2",
    "labse.dat": "29f9fc2c63d3191fae86dea8429092cf202a9cf60ba7046b9513440f8841c2fe",
    "labse.sas": "d733af58ce19836507f1d287135c1a3511dbe36e8145091564d29386cbf8b786",
}


def verify(root, *, download=False):
    for name, expected in SHA256.items():
        path = root / name
        stored = path.exists()
        if not stored and download:
            with urlopen(BASE + name, timeout=90) as response:
                data = response.read()
        else:
            data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(f"Check the CDC release for {name}")
        if not stored:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as dest:
                dest.write(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--download", action="store_true", help="Retrieve missing files")
    args = parser.parse_args()
    verify(args.folder, download=args.download)
    print(f"{len(SHA256)} files verified")
