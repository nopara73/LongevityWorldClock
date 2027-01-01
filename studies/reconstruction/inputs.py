"""The qualified protocol fixes the ingredients, including those with no score term."""

from dataclasses import dataclass
from functools import lru_cache

import numpy as np
import pandas as pd

from lwc.profiles.protocols import CONTINUOUS, compatible, ingredients

from .joint import Profiles

# Protocol requirements, such as duration of fasting, qualify a measurement at
# collection. Do not hallucinate a fasting state for a random specimen.
FAST = {85, 951, 97}
FORMULAS = {
    118: lambda albumin, creatinine: 100 * albumin / creatinine,
    128: lambda iron, unbound: iron + unbound,
    129: lambda iron, capacity: 100 * iron / capacity,
    # An empty count has no differential. Its absolute lymphocyte count is zero.
    972: lambda white, pct: np.where(white == 0, 0.0, white * pct / 100),
    2719: lambda fasting_tg: fasting_tg / 5,
    6628: lambda arm, skin: arm - np.pi * skin / 10,
    7074: lambda best, other: best + other,
    7088: lambda hip, height: hip / (height / 100) ** 1.5 - 18,
}


@lru_cache(None)
def parents(wave, k):
    if wave == "KOMPAS" and k == 128:
        return ("transferrin",)
    if k in FAST:
        return ()
    terms = ingredients(wave, k)
    if terms and k not in FORMULAS:
        raise ValueError(f"Unreviewed formula {k} in {wave}")
    return terms


@lru_cache(None)
def bases(wave, k):
    terms = parents(wave, k)
    return tuple(dict.fromkeys(b for t in terms for b in bases(wave, t))) if terms else (k,)


def label(wave, source, k):
    if wave in CONTINUOUS:
        return (k, compatible(wave, k))
    if wave == "CRELES-2005" and k != 1125:
        source = source.split("/")[0]
    return (k, source)


def calculate(wave, k, readings):
    if k in readings:
        return readings[k]
    terms = parents(wave, k)
    if not terms:
        raise ValueError(f"Unavailable input {k}")
    if k == 128 and wave == "KOMPAS":
        return np.round(25.2 * readings["transferrin"]) * 5.5845
    value = FORMULAS[k](*(calculate(wave, b, readings) for b in terms))
    if k == 972 and wave in CONTINUOUS:
        value = np.round(value, 1)
    return value


def feasible(readings, outputs):
    """Works on arrays of joint draws. A ratio is never an independent proposal."""
    ok = True
    for lo, hi, strict in [
        (8, 7, True),
        (123, 124, True),
        (81, 82, False),
        (7191, 53, False),
        (972, 108, False),
    ]:
        if lo in readings and hi in readings:
            ok = ok & ((readings[lo] < readings[hi]) if strict else (readings[lo] <= readings[hi]))
    if 2719 in outputs and 97 in readings:
        ok = ok & (readings[97] < 400)
    if 6628 in outputs and 28 in readings and 474 in readings:
        ok = ok & (FORMULAS[6628](readings[28], readings[474]) > 0)
    return ok


def inverse(k, result, position, other):
    if k in (118, 129):
        return result * other / 100 if position == 0 else 100 * other / result
    if k in (128, 7074):
        return result - other
    if k == 2719:
        return 5 * result
    if k == 6628:
        return result + np.pi * other / 10 if position == 0 else (other - result) * 10 / np.pi
    if k == 7088:
        return (
            (result + 18) * (other / 100) ** 1.5
            if position == 0
            else 100 * (other / (result + 18)) ** (2 / 3)
        )
    if k == 972:
        return 100 * result / other
    raise ValueError("Unknown inverse")


@dataclass
class Plan:
    wave: str
    row: pd.Series
    given: list
    targets: list
    known: np.ndarray
    constraints: dict

    @classmethod
    def for_row(cls, wave, row):
        keys = row.index
        if (
            not isinstance(keys, pd.MultiIndex)
            or keys.nlevels != 2
            or not len(keys)
            or keys.get_level_values(0).has_duplicates
        ):
            raise ValueError("Expected one protocol per requested quantity")
        if np.isinf(row.to_numpy(float)).any():
            raise ValueError("Nonfinite measurement")
        source = next((s for k, s in keys if k == 1125), keys[0][1])
        if wave not in CONTINUOUS and not (source == wave or source.startswith(wave + "/")):
            raise ValueError("Unexpected source")
        if any(label(wave, source, k) != (k, s) for k, s in keys):
            raise ValueError("Incompatible protocol")
        known = {k: float(v) for (k, _), v in row.items() if pd.notna(v)}
        wanted = {k for (k, _), v in row.items() if pd.isna(v)}
        need = {b for k in wanted for b in bases(wave, k)}
        # Apply exact inverses only. A rounded cell count cannot identify its inputs.
        changed = True
        while changed:
            changed = False
            for k, v in list(known.items()):
                deps = parents(wave, k)
                if not deps or (k == 972 and wave in CONTINUOUS) or (k == 128 and wave == "KOMPAS"):
                    continue
                absent = [j for j, b in enumerate(deps) if b not in known]
                if len(absent) == 1:
                    j = absent[0]
                    other = known[deps[1 - j]] if len(deps) == 2 else None
                    if (k in (118, 129) and j == 1 and v <= 0) or (k == 972 and other <= 0):
                        continue
                    known[deps[j]] = inverse(k, v, j, other)
                    changed = True
        constraints = {}
        for k, v in known.items():
            if not parents(wave, k):
                continue
            deps = set(bases(wave, k))
            if deps.issubset(known):
                implied = calculate(wave, k, {b: known[b] for b in deps})
                if k == 972:
                    implied = FORMULAS[972](known[108], known[1022])
                tol = 0.051 if k == 972 and wave in CONTINUOUS else 1e-7
                if abs(implied - v) > tol:
                    raise ValueError("Inconsistent observed combination")
            elif need - known.keys():
                # The reported combination constrains the joint possibilities.
                # Never pick an arbitrary decomposition or ignore its information.
                constraints[k] = v
                need.update(deps)
        inputs = [k for k in known if not parents(wave, k)]
        missing = list(
            dict.fromkeys(
                b for k, _ in keys for b in bases(wave, k) if b in need and b not in known
            )
        )
        return cls(
            wave,
            row,
            [label(wave, source, k) for k in inputs],
            [label(wave, source, k) for k in missing],
            np.array([known[k] for k in inputs]),
            constraints,
        )

    def values(self, draws):
        x = {k: v for (k, _), v in zip(self.given, self.known, strict=True)}
        if draws is not None:
            x.update({k: v for (k, _), v in zip(self.targets, draws.T, strict=True)})
        return x

    def valid(self, draws):
        return np.broadcast_to(
            feasible(self.values(draws), self.row.index.get_level_values(0)), (len(draws),)
        )

    def finish(self, draws, mass):
        values = self.values(draws)
        x = np.broadcast_to(self.row.to_numpy(float), (len(mass), len(self.row))).copy()
        observed = self.row.notna().to_numpy()
        for j, (k, _) in enumerate(self.row.index):
            if not observed[j]:
                x[:, j] = calculate(self.wave, k, values)
        if not np.isfinite(x).all() or not np.all(
            feasible(values, self.row.index.get_level_values(0))
        ):
            raise ValueError("Impossible reconstruction")
        if self.constraints:
            keep = np.ones(len(mass), bool)
            for k, result in self.constraints.items():
                keep &= np.isclose(calculate(self.wave, k, values), result, rtol=1e-12, atol=1e-12)
            if not keep.any():
                raise ValueError("No supported decomposition of the reported combination")
            x, mass = x[keep], mass[keep] / mass[keep].sum()
        return Profiles(self.row.index, observed, x, mass)
