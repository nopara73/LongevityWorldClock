"""Restrict the enrollment register to quantities that reached linkage."""

from lwc.files import RESULTS, read_json

from .accessible import DROPPED


def availability():
    rows = read_json(RESULTS / "availability.json")
    return [r for r in rows if r["metric"] not in DROPPED]


def baseline():
    """Check the population against Step 11, including newly separated estimates.

    Historical screening decisions cover only their own set of definitions.
    They cannot determine which new formulas are allowed into this analysis.
    """
    return {
        (r["metric"], row["sex"]): dict(n=row["development"], deaths=row["development_deaths"])
        for r in availability()
        for row in r["by_sex"]
        if row["available"]
    }
