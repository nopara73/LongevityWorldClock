"""Convert the locked primary rank to reference years. Standard library only."""

import hashlib
import json
import math
from dataclasses import dataclass
from functools import lru_cache
from itertools import pairwise

from .files import RESULTS

FLOOR = 18
PROJECT_FROM = 80


@dataclass(frozen=True)
class Scale:
    """A regularly spaced, aggregate score-to-years map with a linear upper ray."""

    first_tick: int
    ticks_per_score: int
    slope: float  # score units per reference year
    years: tuple[float, ...]

    def __post_init__(self):
        if (
            type(self.first_tick) is not int
            or type(self.ticks_per_score) is not int
            or self.ticks_per_score <= 0
            or not math.isfinite(self.slope)
            or self.slope <= 0
            or len(self.years) < 2
            or self.years[0] != FLOOR
            or self.years[-1] <= PROJECT_FROM
            or not all(math.isfinite(t) for t in self.years)
            or any(a > b or (a >= PROJECT_FROM and a == b) for a, b in pairwise(self.years))
        ):
            raise ValueError("Invalid reference scale")

    def __call__(self, score):
        if type(score) not in (float, int) or not math.isfinite(score):
            raise ValueError("Expected a finite score")
        last = len(self.years) - 1
        end = (self.first_tick + last) / self.ticks_per_score
        if score >= end:
            return self.years[-1] + (score - end) / self.slope
        if score <= self.first_tick / self.ticks_per_score:
            return float(FLOOR)
        position = score * self.ticks_per_score - self.first_tick
        i = min(int(position), last - 1)
        return self.years[i] + (position - i) * (self.years[i + 1] - self.years[i])


@lru_cache(maxsize=2)
def scale_for(sex):
    if sex not in ("men", "women"):
        raise ValueError("Unknown sex")
    path = RESULTS / f"years-{sex}.json"
    raw = path.read_bytes()
    model = (RESULTS / f"formula-primary-{sex}.json").read_bytes()
    seal = json.loads((RESULTS / "years-lock.json").read_bytes())
    if any(
        hashlib.sha256(data).hexdigest() != seal[key]
        for key, data in [(path.name, raw), (f"formula-primary-{sex}.json", model)]
    ):
        raise ValueError("The age reference and the primary equation must match their release")
    data = json.loads(raw)
    if data["sex"] != sex:
        raise ValueError("Reference sex mismatch")
    return Scale(data["first_tick"], data["ticks_per_score"], data["slope"], tuple(data["years"]))
