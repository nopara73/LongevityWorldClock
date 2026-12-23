"""Release identity is derived from GitHub. No contributor list is maintained by hand."""

import json
import re
import subprocess
from datetime import UTC, date, datetime

from lwc.files import ROOT, read_json

APP = "Longevity World Clock"
FULL = APP + " (LWC)"
REPOSITORY = "nopara73/LongevityWorldClock"
BASE = "https://github.com/" + REPOSITORY
CALCULATOR = "https://nopara73.github.io/LongevityWorldClock/"
PDF = "Longevity-World-Clock.pdf"
TOOL = "Longevity-World-Clock.html"
RESEARCH = "Longevity-World-Clock-Study.html"


def reader(info, section="inventory"):
    section = re.sub(r"^(?:r0|step-1)(?=/|\?|$)", "inventory", section)
    section = re.sub(r"^r(\d+)(?=/|\?|$)", lambda m: f"step-{int(m[1]) + 1}", section)
    return f"{CALCULATOR}research/?v={info['version']}#{section}"


VERSION = re.compile(r"v(\d{4}-\d{2}-\d{2})\.([1-9]\d*)")
LOGIN = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?")
SHA = re.compile(r"[0-9a-f]{40}")
# The requested initial release number reserves .1 and .2 on launch day.
FLOOR = {"2026-12-20": 2}


def next_version(day, tags):
    today = day.isoformat()
    latest = FLOOR.get(today, 0)
    for v in tags:
        m = VERSION.fullmatch(v)
        if m and m[1] == today:
            latest = max(latest, int(m[2]))
    return f"v{today}.{latest + 1}"


def contributors(records, commits):
    # Use the default-branch API. GitHub caches that list, so include newly
    # attributed commits through the source SHA as well.
    users = {}
    for r in [*records, *(v["author"] for v in commits if v.get("author"))]:
        if r.get("type") != "User":
            continue
        login = r["login"]
        if not LOGIN.fullmatch(login):
            raise ValueError("Unsupported GitHub username")
        users.setdefault(login.lower(), login)
    if not users:
        raise ValueError("No human GitHub contributors. Publication stopped.")
    return list(users.values())


def output(*args):
    return subprocess.check_output(args, cwd=ROOT, text=True, encoding="utf-8").strip()


def github(path):
    raw = output("gh", "api", "--paginate", "--slurp", "repos/" + REPOSITORY + "/" + path)
    return [r for page in json.loads(raw) for r in page]


def validate(info):
    if not VERSION.fullmatch(info["version"]) or not SHA.fullmatch(info["source"]):
        raise ValueError("Malformed version or source commit")
    if date.fromisoformat(info["date"]) != date.fromisoformat(info["version"][1:11]):
        raise ValueError("Date differs from release tag")
    names = info["authors"]
    if (
        not names
        or not all(LOGIN.fullmatch(n) for n in names)
        or len({n.lower() for n in names}) != len(names)
    ):
        raise ValueError("Missing, repeated or invalid contributor")
    return info


def live():
    sha = output("git", "rev-parse", "HEAD")
    day = datetime.now(UTC).date()
    tags = output("git", "tag", "--list", "v*").splitlines()
    releases = github("releases?per_page=100")
    tags.extend(row["tag_name"] for row in releases)
    current = ROOT / "paper" / "release.json"
    if current.exists():
        tags.append(read_json(current)["version"])
    accounts = github("contributors?per_page=100")
    commits = github(f"commits?sha={sha}&per_page=100")
    return validate(
        dict(
            version=next_version(day, tags),
            date=day.isoformat(),
            source=sha,
            authors=contributors(accounts, commits),
        )
    )


def download(info, filename):
    return f"{BASE}/releases/download/{info['version']}/{filename}"


def citation(info):
    # JSON strings are also legal quoted YAML scalars.
    people = "\n".join(
        f'  - name: "{author}"\n    website: "https://github.com/{author}"'
        for author in info["authors"]
    )
    return f"""cff-version: 1.2.0
message: "Please cite the exact release used. The byline lists GitHub contributors."
type: software
title: "{APP}"
version: "{info["version"]}"
date-released: {info["date"]}
authors:
{people}
repository-code: "{BASE}"
url: "{BASE}/releases/tag/{info["version"]}"
license: MIT
"""
