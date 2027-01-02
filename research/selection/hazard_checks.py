"""Independent small-data checks and offline replay of the hazard supplement."""

from types import SimpleNamespace

import numpy as np
from scipy.optimize import root
from scipy.stats import chi2

from research.fit import Design, spline

from . import hazards


def numerical():
    # Reference fit: explicitly rebuild each risk set at every death time,
    # including ties at zero and deaths at the censoring boundary.
    rng = np.random.default_rng(931)
    x = rng.normal(size=(60, 3))
    t = rng.integers(0, 8, len(x))
    dead = rng.random(len(t)) < 0.6
    dead[[0, 1, 2, 3]] = [True, True, True, False]
    t[:4] = [0, 0, 7, 7]

    def gradient(beta, weight):
        risk = np.exp(x @ beta) * weight
        return sum(
            weight[i] * (x[i] - np.average(x[t >= t[i]], weights=risk[t >= t[i]], axis=0))
            for i in np.flatnonzero(dead)
        )

    beta, derivative = hazards.coefficients(x, t, dead)
    np.testing.assert_allclose(gradient(beta, np.ones(len(t))), 0, atol=1e-6)
    group = np.arange(len(t)) // 3
    strata = np.repeat([0, 1, 2, 3], [2, 4, 1, 13])
    frame = SimpleNamespace(unit=group, stratum=strata, value=x[:, 1], time=t, died=dead)
    fit, units = hazards.period(frame, np.arange(len(t)), 7, Design.make(frame), x, 0)
    # Central differences in each PSU's case weight also test the meat
    # of the sandwich, independently of the analytic influence function.
    step = 1e-4
    numeric = []
    for k in np.unique(group):
        w = (group == k) * step
        b = [root(gradient, beta, args=(1 + sign * w,)).x for sign in (1, -1)]
        numeric.append((b[0] - b[1]) / (2 * step))
    numeric = np.array(numeric)
    np.testing.assert_allclose(
        numeric, np.stack([derivative[group == j].sum(0) for j in range(len(strata))]), atol=3e-7
    )
    cov = np.zeros((3, 3))
    for j in np.unique(strata):
        z = numeric[strata == j]
        cov += np.cov(z.T) * len(z) if len(z) > 1 else z.T @ z
    np.testing.assert_allclose(fit["covariance"], cov[1:, 1:], atol=1e-6)
    assert units is not None
    # No fabricated curve when outcomes are sparse.
    frame.died = t < 0
    assert "gap" in hazards.period(frame, np.arange(len(t)), 7, Design.make(frame), x, 0)[0]


def verify(ts, cc, data):
    numerical()
    hr = hazards.stored()
    ts = {k: r for k, r in ts.items() if r["retested"]}
    assert hr.keys() == ts.keys()
    items = {r["k"]: r for r in data["items"]}
    for (k, s), test in ts.items():
        record = hr[k, s]
        assert record.get("shared") == test.get("shared")
        r = hr[record.get("shared", k), s]
        a = items[k]["sexes"][s - 1]
        assert a["hr"] == r
        if test["winning"]:
            curve = cc[k, s]
            assert r["month"] == test["winning"]["month"] and r["n"] == curve["n"]
            assert r["deaths"] <= test["winning"]["deaths"]
            if "gap" not in r:
                assert r["age_knots"] == test["model"]["age_knots"]
                if k != 6636:
                    i, j = curve["measured"]
                    np.testing.assert_allclose(r["bounds"], [curve["x"][i], curve["x"][j - 1]])
        else:
            assert r.get("calendar") or "gap" in r
        if "gap" in r:
            assert r["gap"] and "beta" not in r
            continue
        assert r["early"]["deaths"] + r["late"]["deaths"] == r["deaths"]
        assert r["n"] - r["early"]["deaths"] == r["late"]["n"]
        assert r["central"][0] <= r["ref"] <= r["central"][1]
        for d in (r, r["early"], r["late"]):
            if "gap" in d:
                continue
            assert d["bounds"][0] <= r["ref"] <= d["bounds"][1]
            assert len(d["beta"]) == len(r["age_knots"]) + 1
            assert d["n"] >= d["deaths"] > len(d["beta"])
            assert np.linalg.eigvalsh(d["covariance"]).min() > 0
            x = np.r_[r["ref"], np.linspace(*d["bounds"], 101)]
            contrasts = spline(x, r["knots"]) - spline(x[:1], r["knots"])
            y = contrasts @ d["beta"][-2:]
            se = np.sqrt(np.diag(contrasts @ d["covariance"] @ contrasts.T))
            assert y[0] == se[0] == 0 and np.isfinite([y, se]).all()
        if "p" in r:
            delta = np.subtract(r["late"]["beta"][-2:], r["early"]["beta"][-2:])
            np.testing.assert_allclose(
                chi2.sf(delta @ np.linalg.solve(r["change_cov"], delta), 2), r["p"]
            )
    rerun = [dict(d) for d in hr.values()]
    for row in rerun:
        row.pop("q", None)
    hazards.timing(rerun)
    assert all(d.get("q") == hr[d["metric"], d["sex"]].get("q") for d in rerun)
