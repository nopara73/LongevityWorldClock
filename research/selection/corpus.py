"""Supplement to the registered recommendation passages, shared by Steps 9 and 13."""

import json
from pathlib import Path

HERE = Path(__file__).parent
BHF = "https://www.bhf.org.uk/informationsupport/risk-factors/high-cholesterol/understanding-your-cholesterol-levels"


def rows(file):
    return [json.loads(s) for s in Path(file).read_text("utf8").splitlines()]


def profiles():
    return rows(HERE / "profiles.jsonl")


# Explicitly specify *where* the added passages apply. The goal for one
# ingredient of a composite never becomes a goal for the entire composite.
ALSO = {1229: 93, 1230: 93, 1224: 93, 1235: 97, 2719: 97, 6636: 33, 7088: 33}

BEACHBODY = "https://img1.beachbodyimages.com/teambeachbody/image/upload/Teambeachbody/shared_assets/Shop/Gear/Body-Fat-Tester/Safety-Insert/Body-Fat-Tester-Saftey-Insert-us-en-122916.pdf"
ACTIVE = set(range(1, 103)) - {13}


def unlinked(item, output):
    """Keep study leads without turning published sample sizes into linked records."""
    return dict(
        metric=item["metric"],
        name=item["name"],
        unit=item["unit"],
        status="No matched data",
        source=output["source"],
        search=output["cohort"],
        note=output["reason"],
        by_sex=[
            dict(
                metric=item["metric"],
                sex=s,
                available=False,
                total=0,
                individual_only=0,
                development=0,
                development_deaths=0,
                audit=0,
                later=0,
                waves={},
            )
            for s in (1, 2)
        ],
    )
