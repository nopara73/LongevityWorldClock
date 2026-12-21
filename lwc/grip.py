"""Audit an omitted two-hand quantity without reopening the locked selection.

The published bilateral sum, the sum of best technician-accepted attempts
and the best single accepted attempt are distinct measurements. Compare them
on identical participants using the age window already set for grip strength.
"""

import numpy as np
import pandas as pd

from .age import curve
from .files import RESULTS, read_json, write_json
from .lock import verify
from .rank import compare
from .source import harmonized_raw
from .splits import sample


def raw_grip():
    records = []
    for wave in "GH":
        d = harmonized_raw(wave)
        maxima = []
        valid = []
        for hand in (1, 2):
            t = d[[f"MGXH{hand}T{i}" for i in (1, 2, 3)]]
            markers = d[[k + "E" for k in t]].set_axis(t.columns, axis=1)
            maxima.append(t.max(axis=1))
            valid.append(t.where(markers.eq(1)).max(axis=1))
        # Both hands must be observed. Avoid pandas' default NA-skipping sum.
        published = d["MGDCGSZ"]
        if not np.allclose(maxima[0] + maxima[1], published, rtol=0, atol=1e-7, equal_nan=True):
            raise ValueError("Official combined grip differs from the two hand maxima")
        a = pd.DataFrame(
            {
                "published": published,
                "both": valid[0] + valid[1],
                "best": pd.concat(valid, axis=1).max(axis=1),
            }
        )
        a.index = wave + "-" + a.index.astype(int).astype(str)
        records.append(a)
    return pd.concat(records, verify_integrity=True)


def profile(f, v):
    return curve(
        v.to_numpy(dtype=float),
        f.weight.to_numpy(dtype=float),
        f.wave.to_numpy(dtype=str),
        f.age.to_numpy(dtype=int),
        False,
    )


def run():
    verify()
    r = read_json(RESULTS / "phases.json")["rows"]
    ages = {x["sex"]: x for x in r if x["metric"] == 53 and x["r10"]}
    raw = raw_grip()
    out = {
        "raw": 1221,
        "comparison": 53,
        "age_source": "single-hand baseline window",
        "variables": {
            "best": "best valid single hand",
            "both": "sum of two valid hand maxima",
            "published": "official MGDCGSZ",
        },
        "profiles": {},
        "development": {},
        "audit": {},
    }
    for part in ("development", "audit"):
        f, x, w = sample(part, joint=True)
        for sex, side in enumerate(("men", "women"), 1):
            design = f[f.sex.eq(sex)]
            subset = design.index.intersection(raw.index)
            base = design.loc[subset].copy()
            t = raw.loc[subset]
            if not np.allclose(t.best, x.loc[subset, 53], equal_nan=True):
                raise ValueError("Single-hand rederivation failed")
            if not np.allclose(t.both, x.loc[subset, 7074], equal_nan=True):
                raise ValueError("Two-hand rederivation failed")
            common = t.dropna()
            base = base.loc[common.index].copy()
            base["weight"] = w.loc[base.index, 53]
            if part == "development":
                out["profiles"][side] = {k: profile(base, common[k]) for k in t}
            age = ages[sex]
            a = base[base.age.between(age["first_age"], age["last_age"] or 79)]
            if set(a.wave.unique()) != {"G", "H"} or age["sign"] != -1:
                raise ValueError("Verify grip protocol and orientation")
            inputs = common.loc[a.index]
            scores = {k: -inputs[k].to_numpy(dtype=float) for k in common}
            result = compare(a, design, scores, [("both", "best"), ("published", "best")])
            result.update(
                changed_effort=int((abs(inputs.both - inputs.published) > 1e-6).sum()),
                distinct_sums=int((abs(inputs.both - inputs.best) > 1e-6).sum()),
            )
            out[part][side] = result
            print(
                part,
                side,
                result["n"],
                result["deaths"],
                result["pairs"],
                {k: round(t["c"], 5) for k, t in result["estimates"].items()},
                result["deltas"]["both-best"],
            )
    write_json(RESULTS / "grip.json", out)


if __name__ == "__main__":
    run()
