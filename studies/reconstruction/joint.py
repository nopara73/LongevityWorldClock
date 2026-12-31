"""One development law per sex for recorded exams and age-free personal estimates."""

from dataclasses import dataclass
from functools import cached_property

import numpy as np
import pandas as pd
from scipy.linalg import solve_triangular
from scipy.sparse.csgraph import connected_components
from scipy.special import ndtr, softmax

from lwc.reconstruct import complete, detrend, pairwise
from lwc.reference_draws import age_parameters

from .profiles import Marginal, calibrate, grid


@dataclass(frozen=True)
class Profiles:
    columns: pd.Index
    observed: np.ndarray
    readings: np.ndarray
    mass: np.ndarray

    def moments(self, evaluate):
        """Apply a fixed function to complete rows before integrating over missing values."""
        y = np.asarray(evaluate(self.readings), float)
        if y.ndim not in (1, 2) or len(y) != len(self.mass) or not np.isfinite(y).all():
            raise ValueError("Expected finite results for every possible profile")
        mean = self.mass @ y
        residual = y - mean
        covariance = (residual.T * self.mass) @ residual
        return mean, covariance


def population_moments(participants, evaluate):
    """Each person counts once. Retain both within- and between-person covariance."""
    mean = total = None
    columns = None
    n = 0
    for profiles in participants:
        if columns is None:
            columns = profiles.columns
        elif not columns.equals(profiles.columns):
            raise ValueError("Different measurement protocols or order")
        center, within = profiles.moments(evaluate)
        n += 1
        if n == 1:
            mean, total = center, within
        else:
            delta = center - mean
            mean = mean + delta / n
            total = total + within + np.multiply.outer(delta, center - mean)
    if n == 0:
        raise ValueError("Empty reference population")
    return mean, total / n


def _age_mass(probabilities, size=2048):
    """Split the unit interval at every age boundary and every quadrature boundary."""
    cdf = np.minimum(1.0, probabilities.cumsum())
    cdf[-1] = 1.0
    cuts = np.union1d(cdf, np.arange(size) / size)
    return np.searchsorted(cdf, cuts[:-1], side="right"), np.diff(cuts)


def _means(table, ages):
    level = np.clip(ages, 20, 79) - 20
    lo = level.astype(int)
    fraction = (level - lo)[:, None]
    return table[lo] * (1 - fraction) + table[np.minimum(59, lo + 1)] * fraction


def _one_input(plan, marginal, centers, sd, posterior):
    """Integrate each distinct reading exactly, even in a narrow feasible tail."""
    values = marginal.values[:, None]
    valid = plan.valid(values)
    if not valid.any():
        raise ValueError("No feasible value of the missing input")
    edges = np.r_[-np.inf, marginal.edges, np.inf]
    mass = np.zeros(len(values))
    # Block by age to bound scratch space. For a positive tail use survival
    # probabilities so nearby values of the CDF do not both round to one.
    for start in range(0, len(centers), 64):
        section = slice(start, start + 64)
        z = (edges[None, :] - centers[section]) / sd
        left, right = z[:, :-1], z[:, 1:]
        flip = np.where(left > 0, -1, 1)
        prob = (ndtr(right * flip) - ndtr(left * flip)) * flip
        prob[:, ~valid] = 0
        total = prob.sum(axis=1)
        if np.any((total == 0) & (posterior[section] > 0)):
            raise ValueError("No numerical support for a constrained input")
        mass += (posterior[section] / np.where(total > 0, total, 1)) @ prob
    keep = mass > 0
    return plan.finish(values[keep], mass[keep] / mass.sum())


@dataclass
class JointModel:
    sex: int
    columns: pd.MultiIndex
    unsupported: pd.MultiIndex
    marginals: list
    ages: np.ndarray
    prior: np.ndarray
    trends: np.ndarray
    covariance: np.ndarray
    shared: np.ndarray

    @classmethod
    def fit(cls, frame, values, *, completion=complete):
        """Fit once, retaining distinct protocol columns and their actual overlaps."""
        from .inputs import parents

        cls._development(frame, values)
        for wave, rows in frame.groupby("wave").indices.items():
            # Public fits always use base readings. A column can be an assay
            # in one study and a calculation in another.
            candidates = [i for i, (k, _) in enumerate(values) if parents(wave, k)]
            if candidates and values.iloc[rows, candidates].notna().to_numpy().any():
                raise ValueError("Fit underlying measurements instead of calculated quantities")
        return cls._estimate(frame, values, completion=completion)

    @staticmethod
    def _development(frame, values):
        from .external import groups

        if not frame.index.equals(values.index) or not groups(frame).eq("development").all():
            raise ValueError("Expected aligned development participants only")
        if "partition" in frame and not frame.partition.eq("development").all():
            raise ValueError("Reference and test participants cannot train the model")

    @classmethod
    def _estimate(cls, frame, values, *, completion=complete):
        """Internal estimator also used in isolated reconstruction experiments."""
        if frame.index.has_duplicates or not frame.index.equals(values.index):
            raise ValueError("Duplicate or misaligned training records")
        if frame.empty or frame.sex.nunique() != 1 or not frame.sex.isin([1, 2]).all():
            raise ValueError("Fit separately for each sex")
        columns = values.columns
        if not isinstance(columns, pd.MultiIndex) or columns.nlevels != 2 or not columns.is_unique:
            raise ValueError("Expected unique (measurement, protocol) columns")
        ages = frame.exam_age.to_numpy(float)
        if not np.isfinite(ages).all() or np.isinf(values.to_numpy(float)).any():
            raise ValueError("Invalid age or reading")
        ages, counts = np.unique(ages, return_counts=True)
        unit = np.ones(len(frame))
        usable = values.nunique().to_numpy() >= 2
        x = values.loc[:, usable].to_numpy(float)
        raw = detrend(x, frame, unit, True)
        # Some small sources have no residual variation after wave and age adjustment.
        varying = np.nansum(raw**2, axis=0) > 1e-12
        usable[usable] = varying
        if not usable.any():
            raise ValueError("No variation supported by development measurements")
        data = values.loc[:, usable]
        raw = raw[:, varying]
        target, support, shared = pairwise(raw, unit)
        x = data.to_numpy(float)
        marginals = [Marginal.fit(v) for v in x.T]
        z = np.column_stack([m.normal(v) for m, v in zip(marginals, x.T, strict=True)])
        trends, sd = age_parameters(z, frame, unit)
        # A single covariance supplies the age likelihood, regression and joint uncertainty.
        # No invented association between protocols that have no path of shared records.
        covariance = np.full_like(target, np.nan)
        components, labels = connected_components(np.isfinite(target), directed=False)
        for label in range(components):
            ids = np.flatnonzero(labels == label)
            block = np.ix_(ids, ids)
            r = calibrate(
                [marginals[i] for i in ids], target[block], support[block], completion=completion
            )
            covariance[block] = r * np.outer(sd[ids], sd[ids])
        return cls(
            int(frame.sex.iloc[0]),
            data.columns,
            columns[~usable],
            marginals,
            ages,
            counts / counts.sum(),
            trends,
            covariance,
            shared,
        )

    @cached_property
    def locations(self):
        return {k: i for i, k in enumerate(self.columns)}

    def conditional(self, given, targets, readings, ages):
        """Rows share one observation pattern. For personal use broadcast one row over ages."""
        ids = np.array([self.locations.get(key, -1) for key in (*given, *targets)])
        if (ids < 0).any() or len(np.unique(ids)) != len(ids):
            raise ValueError("Unsupported or duplicate protocol")
        covariance = self.covariance[np.ix_(ids, ids)]
        if not np.isfinite(covariance).all():
            raise ValueError("Disconnected measurement protocols")
        factor = np.linalg.cholesky(covariance)
        n = len(given)
        means = _means(self.trends[:, ids], self.ages if ages is None else ages)
        if n:
            z = np.column_stack(
                [self.marginals[j].normal(x) for j, x in zip(ids[:n], readings.T, strict=True)]
            )
            residual = solve_triangular(factor[:n, :n], (z - means[:, :n]).T, lower=True)
            centers = means[:, n:] + residual.T @ factor[n:, :n].T
            loglik = -0.5 * (residual**2).sum(axis=0)
        else:
            centers, loglik = means, np.zeros(len(means))
        prior = softmax(np.log(self.prior) + loglik) if ages is None else None
        return centers, factor[n:, n:], prior

    def research(self, row, exam_age, *, wave):
        """Row contains observed inputs and blank requested outputs, with protocol labels."""
        if not np.isfinite(exam_age):
            raise ValueError("Missing examination age")
        return self._profiles(row, np.array([exam_age]), wave)

    def personal(self, row, *, wave):
        """Wave identifies the measurement procedures only. Never accept a personal age."""
        return self._profiles(row, None, wave)

    def _profiles(self, row, ages, wave):
        from .inputs import Plan

        plan = Plan.for_row(wave, row)
        if not plan.targets:
            return plan.finish(None, np.ones(1))
        centers, factor, p = self.conditional(plan.given, plan.targets, plan.known[None, :], ages)
        posterior = np.ones(1) if p is None else p
        marginals = [self.marginals[self.columns.get_loc(k)] for k in plan.targets]
        if len(marginals) == 1:
            return _one_input(plan, marginals[0], centers, factor[0, 0], posterior)
        age_index, mass = _age_mass(posterior)
        # Retry at the same age to keep every age's probability intact.
        result = np.empty((len(mass), len(plan.targets)))
        pending = np.arange(len(mass))
        start = 0
        size = 1 << (len(mass) - 1).bit_length()
        for _ in range(6):
            nodes, normal = grid(len(plan.targets) + 1, size)
            batch = np.arange(start, size)
            batch = batch[np.argsort(nodes[batch, -1])]
            slot = np.arange(len(batch)) * len(pending) // len(batch)
            which = pending[slot]
            latent = centers[age_index[which]] + normal[batch, :-1] @ factor.T
            draws = np.column_stack(
                [m.readings(z) for m, z in zip(marginals, latent.T, strict=True)]
            )
            valid = plan.valid(draws)
            take, first = np.unique(slot[valid], return_index=True)
            result[pending[take]] = draws[np.flatnonzero(valid)[first]]
            pending = np.delete(pending, take)
            if not len(pending):
                return plan.finish(result, mass)
            start, size = size, size * 2
        raise ValueError("No feasible support for some conditional profiles")
