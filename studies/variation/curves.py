"""Exploratory hazard contrasts alongside the frozen time-lived curves."""

import json
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from research.context import names
from research.fit import limits, marker, spline
from research.results import SHARED

HERE = Path(__file__).resolve().parent
SCREEN = HERE.parents[1] / "research" / "results" / "screening.json"


def survivors():
    study = json.loads(SCREEN.read_text(encoding="utf-8"))
    rows = [t for t in study["tests"] if t["pass13"]]
    keys = {(t["metric"], t["sex"]) for t in rows}
    if len(keys) != len(rows) or study["through"] != 13:
        raise ValueError("Invalid selection")
    return rows


def breslow(x, time, event, strata):
    """Negative stratified Cox partial log likelihood and gradient, Breslow ties."""
    # Largest at-risk set comes last. Every tied event sees the full risk set.
    groups = []
    for wave in np.unique(strata[event]):
        i = np.flatnonzero(strata == wave)
        i = i[np.argsort(-time[i], kind="stable")]
        end = np.flatnonzero(np.r_[time[i][:-1] != time[i][1:], True])
        d = np.diff(np.r_[0, np.cumsum(event[i])[end]])
        groups.append((x[i], end[d > 0], d[d > 0]))
    observed = x[event].sum(axis=0)

    def objective(beta):
        value = -observed @ beta
        grad = -observed
        for z, end, d in groups:
            eta = z @ beta
            peak = eta.max()
            w = np.exp(eta - peak)
            denom = np.cumsum(w)[end]
            if np.any(denom == 0):
                raise ArithmeticError("Risk set underflow")
            value += d @ (np.log(denom) + peak)
            weight = np.zeros(len(z))
            weight[end] = d / denom
            grad = grad + (w * np.cumsum(weight[::-1])[::-1]) @ z
        return value, grad

    return objective


def hazard(x, time, event, wave):
    """The same age and two marker basis columns as Step 12. No intercept."""
    if event.sum() <= x.shape[1]:
        return None, "Deaths do not exceed the number of fitted slopes"
    centered = x - x.mean(axis=0)
    if np.linalg.matrix_rank(centered) < x.shape[1]:
        return None, "Rank deficient"
    q, r = np.linalg.qr(centered)
    z = q * np.sqrt(len(x))
    try:
        objective = breslow(z, time, event, wave)
        result = minimize(
            objective,
            np.zeros(x.shape[1]),
            jac=True,
            method="BFGS",
            options={"gtol": 1.0e-6, "hess_inv0": np.eye(x.shape[1]) / event.sum()},
        )
    except ArithmeticError:
        return None, "Numerical failure"
    if not np.isfinite(result.fun) or np.max(np.abs(result.jac)) > 1.0e-6 * event.sum():
        return None, "No stable solution"
    return np.linalg.solve(r, result.x * np.sqrt(len(x)))[-2:], "Fit"


@dataclass
class Curve:
    row: dict
    values: np.ndarray
    ages: np.ndarray
    coef: np.ndarray | None
    status: str

    def expected(self, ages):
        m = self.row["model"]
        return np.column_stack([np.ones(len(ages)), spline(ages, m["age_knots"])]) @ m["age_marker"]

    @cached_property
    def centers(self):
        return self.expected(self.ages)

    @cached_property
    def ref(self):
        return np.sort(self.values - self.centers)

    @cached_property
    def years(self):
        ages = np.floor(self.ages)
        return {year: np.flatnonzero(ages == year) for year in np.unique(ages)}

    def percentile(self, v):
        # Empirical midrank. Units are percentile points.
        return (
            50
            * (self.ref.searchsorted(v, "left") + self.ref.searchsorted(v, "right"))
            / len(self.ref)
        )

    def rank_change(self, a, b, ages, within):
        """Pooled residual ranks, removing self-comparisons from modeled pairs."""
        if within and ages is not self.ages:
            raise ValueError("Within-sample comparisons must follow the fitted sample order")
        center = self.centers if within else self.expected(ages)
        u, v = a - center, b - center
        shift = abs(self.percentile(v) - self.percentile(u))
        if within:
            own = (
                abs(np.sign(v - (self.values - center)) - np.sign(u - (self.values - center))) * 50
            )
            shift = np.maximum(0, (shift * len(u) - own) / (len(u) - 1))
        return shift, u, v

    def by_year(self, a, b, ages, *, within=False):
        """Interpolated raw midranks within completed age, omitting lone observations.

        In a heavily rounded assay a tiny simulated difference can otherwise
        straddle a whole block of ties at the reporting limit.
        """
        if within and ages is not self.ages:
            raise ValueError("Within-sample comparisons must follow the fitted sample order")
        groups = (
            self.years
            if within
            else {y: np.flatnonzero(np.floor(ages) == y) for y in np.unique(np.floor(ages))}
        )
        points = np.full(len(ages), np.nan)
        for year, ix in groups.items():
            if year not in self.years:
                continue
            support, rank = self.year_reference[year]
            if len(support) < 2:
                continue
            points[ix] = np.abs(np.interp(a[ix], support, rank) - np.interp(b[ix], support, rank))
        return points

    @cached_property
    def year_reference(self):
        result = {}
        for year, ix in self.years.items():
            support, count = np.unique(self.values[ix], return_counts=True)
            rank = 100 * (np.cumsum(count) - count / 2) / count.sum()
            result[year] = support, rank
        return result

    def contrasts(self, a, b, ages, *, within=False):
        """From a to b, at the same age. Clip to the observed residual range."""
        points, u, v = self.rank_change(a, b, ages, within)
        low, high = self.ref[0], self.ref[-1]
        outside = (np.minimum(u, v) < low) | (np.maximum(u, v) > high)
        m = self.row["model"]
        diff = marker(v.clip(low, high), m["knots"]) - marker(u.clip(low, high), m["knots"])
        return (
            points,
            diff @ m["coef"],
            diff @ self.coef if self.coef is not None else None,
            outside,
        )


def fit(study, row):
    k = row["metric"]
    f = study.frame(SHARED.get(k, k), row["sex"])
    m, w = row["model"], row["winning"]
    t = w["month"]
    active = limits(f)[1] >= t
    age = f.age[active]
    age_basis = spline(age, m["age_knots"])
    values = f.value[active]
    residual = values - np.column_stack([np.ones(len(age)), age_basis]) @ m["age_marker"]
    terms = marker(residual, m["knots"])
    time = np.minimum(t, f.time[active])
    event = f.died[active] & (f.time[active] <= t + 1.0e-10)
    # Reconcile definition, eligibility, projection, selected follow-up and regression.
    if len(f) != row["n"] or len(age) != w["n"] or event.sum() != w["deaths"]:
        raise ValueError(f"Participant counts changed for {k}")
    np.testing.assert_allclose(
        np.quantile(residual, [0.005, 0.5, 0.995]), m["knots"], rtol=1e-7, atol=1e-9
    )
    design = np.column_stack([age_basis, terms])
    slopes = np.linalg.lstsq(np.column_stack([np.ones(len(age)), design]), time, rcond=None)[0]
    np.testing.assert_allclose(slopes[-2:], m["coef"], rtol=1e-6, atol=1e-7)
    coef, status = hazard(design, time, event, f.wave[active])
    return Curve(row, values, age, coef, status)


def calculate(study):
    info = names()
    for row in survivors():
        row["name"], row["unit"] = info[row["metric"]]
        yield fit(study, row)
