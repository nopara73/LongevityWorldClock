"""Prepare or inspect a new private database without refreshing any published inputs."""

import argparse
from pathlib import Path

from ..files import DATA
from .database import build, verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmds = parser.add_subparsers(dest="action", required=True)
    prep = cmds.add_parser("build")
    masked = cmds.add_parser("masked")
    masked.add_argument(
        "--isolate-h",
        action="store_true",
        help="Keep the first all-DxH cycle separate as a sensitivity check.",
    )
    for key in ("supplement", "repeat", "grip"):
        prep.add_argument("--" + key, type=Path, required=True)
    for command in (
        prep,
        cmds.add_parser("verify"),
        cmds.add_parser("audit"),
        masked,
    ):
        command.add_argument("name", type=str)
    args = parser.parse_args()
    if not args.name.isidentifier():
        parser.error("Expected a private run name")
    folder = DATA / "profiles" / args.name
    if args.action == "build":
        build(args.name, args.supplement, args.repeat, args.grip)
    counts = verify(folder)["records"]
    print(f"Verified {sum(counts.values())} examinations in {len(counts)} waves")
    if args.action == "audit":
        from .audit import audit

        audit(folder)
    if args.action == "masked":
        from .masked import compare

        compare(folder, isolate_h=args.isolate_h)


if __name__ == "__main__":
    main()
