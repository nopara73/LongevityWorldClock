"""Stress tests of the conversion. Never fit mortality models or use outcomes here."""

import numpy as np
import pandas as pd

from .age import quantiles
from .inputs import DIRECT, bill
from .reference_draws import DRAWS, HEIGHT, MASS, SEED, THIGH
from .reference_map import FIT_START, PROJECT_FROM, Reference, scores_at
from .splits import partition

MASKS = 32
MASK_DRAWS = 128
PERCENTILES = np.arange(0.005, 1, 0.01)


def measured_subset(ids, values):
    """Find the largest jointly measured subset using only reference development masks.

    The resulting check is explicitly partial if the release has no complete
    US reference panels. Never treat a reconstructed value as ground truth.
    """
    observed = values[ids].notna()
    n = observed.sum(axis=1)
    if not len(n) or n.max() == 0:
        return []
    eligible = observed.loc[n == n.max()]
    if n.max() == len(ids):
        return list(ids)
    patterns, counts = np.unique(eligible.to_numpy(), axis=0, return_counts=True)
    winner = patterns[np.argmax(counts)]
    return [k for k, keep in zip(ids, winner, strict=True) if keep]


def equal_ages(frame):
    w = (frame.w / frame.groupby("age").w.transform("sum")).to_numpy()
    return w / w.sum()


def hidden_tests(pool, test, x, keys, ids, seed):
    """Borrow *availability*, never values, from disjoint development respondents."""
    if not pool.index.intersection(test.index).empty or not pool.sex.eq(test.sex.iloc[0]).all():
        raise ValueError("Invalid donors for a masked reference comparison")
    rng = np.random.default_rng(seed)
    donors = np.empty((len(test), MASKS), int)
    # Draw survey masks across waves. Nearby ages receive more weight,
    # and all development ages in the sex-specific pool remain eligible.
    source = pool.get("exam_age", pool.age).to_numpy(float)
    target = test.get("exam_age", test.age).to_numpy(float)
    for age in np.unique(target):
        loc = np.flatnonzero(target == age)
        w = pool.w.to_numpy() * np.exp(-0.5 * ((age - source) / 6) ** 2)
        donors[loc] = rng.choice(len(pool), (len(loc), MASKS), replace=True, p=w / w.sum())
    data = np.repeat(x.loc[test.index].to_numpy(), MASKS, axis=0)
    data[x.loc[pool.index].isna().to_numpy()[donors.ravel()]] = np.nan
    view = pd.DataFrame(data, columns=x.columns)

    # Withhold every copy of the hidden observation, including derived ratios.
    # Mask glucose alternatives and the whole spirometry block together.
    uses = {k: set(bill([k])) for k in keys}
    raw = {**DIRECT, MASS: "mass", HEIGHT: "height"}
    for k in sorted(({HEIGHT, MASS, THIGH} | set(keys)) & raw.keys() & set(view.columns)):
        dependent = [j for j in keys if raw[k] in uses[j]]
        view.loc[view[k].isna(), dependent] = np.nan
    # Where the original test is hidden, remove alternative ways to read it.
    # Including a derived quantity here must not expose the target by subtraction.
    for fields in [
        {"fev1", "fvc", "fev6", "pef", "fef"},
        {"fpg", "glucose", "ogtt"},
        {"hb", "rbc", "hct"},
        {"qt", "ecg_rate"},
        {"arm", "triceps"},
        {"sbp", "dbp"},
        {"wbc", "lymphocytes", "neutrophils", "monocytes"},
        {"urine_albumin", "urine_creatinine", "morning_albumin", "morning_creatinine"},
    ]:
        target = [k for k in ids if fields & uses[k]]
        if target:
            linked = [j for j in keys if fields & uses[j]]
            view.loc[view[target].isna().any(axis=1), linked] = np.nan
    return view


def recovery(test, truth, probes, cloud, extreme):
    """Rebuild reference years in exactly the same people after masking.

    Summing their age-specific CDF errors avoids treating chronological age as
    ground truth. The extra high-end check also re-estimates the projection.
    """
    w = equal_ages(test)
    n, masks, draws = cloud.shape
    ranks = (
        np.array(
            [np.searchsorted(np.sort(row), probes) for row in cloud.reshape(n * masks, draws)]
        ).reshape(n, masks, -1)
        / draws
    )
    target = (truth[:, None] < probes).astype(float)
    error = test.age.nunique() * (w @ (ranks - target[:, None, :]).reshape(n, -1))
    mae = abs(error.reshape(masks, -1)).mean(axis=1)
    means = np.average(cloud.mean(axis=2), axis=0, weights=w)
    var = np.average(((cloud - means[None, :, None]) ** 2).mean(axis=2), axis=0, weights=w)
    result = dict(mae=float(mae.mean()), score_sd=float(np.sqrt(var).mean()))
    if extreme is not None:
        # Neither side contains 18–19 here. The common offset cancels.
        target = Reference.fit(test, truth[:, None], first=20).evaluate(extreme)
        prediction = [
            Reference.fit(test, cloud[:, i, :], first=20).evaluate(extreme) for i in range(masks)
        ]
        result["projected_mae"] = float(np.mean(np.abs(prediction - target)))
    return result, mae


def older_check(frame, x, sampler, ids, probes, published, scores):
    """Projected versus measured CDFs at the actual age mix of older participants."""
    train = frame[frame.age.between(FIT_START, PROJECT_FROM - 1)]
    test = frame[frame.age.ge(PROJECT_FROM) & x[ids].notna().all(axis=1)]
    truth = sampler.point_scores(x.loc[test.index], ids)
    test_w = test.w.to_numpy() / test.w.sum()
    age = test.age.to_numpy()[:, None] + 0.5
    observed = (truth[:, None] < probes).astype(float)
    result = {"n": len(test)}
    subset = ids != sampler.ids
    if subset:
        # Partial panels require their own reference on the same retained terms.
        values = x.loc[train.index]
        published = sampler.point_scores(values, ids)
    for method in ("original", "basic", "corrected"):
        if method == "original":
            profiles = published[:, None]
        elif subset:
            profiles = sampler.draw(
                values,
                train.get("exam_age", train.age),
                n=512,
                seed=5517,
                ids=ids,
                basic=method == "basic",
            )
        elif method == "corrected":
            profiles = scores[-len(train) :]
        else:
            # Reproduce the basic comparator using the same respondent order and seed.
            group = frame[frame.age.lt(PROJECT_FROM)]
            basic = sampler.draw(
                x.loc[group.index],
                group.get("exam_age", group.age),
                n=DRAWS,
                seed=SEED + sampler.sex,
                basic=True,
            )
            profiles = basic[-len(train) :]
        ref = Reference.fit(train, profiles, first=FIT_START)
        predicted = ref.project(probes, at=age)
        result[method] = float(np.abs(test_w @ (predicted - observed)).mean())
    return result


def check_recovery(frame, x, sampler, scores, old):
    """Original internal audit participants supply every known test target."""
    sex = sampler.sex
    middle = frame[frame.age.between(20, 79)]
    arms = partition(middle)
    pool = middle[arms == "development"]
    results = {}
    ids = measured_subset(sampler.ids, x.loc[pool.index])
    if not ids:
        return results
    omit = [k for k in sampler.ids if k not in ids]
    label = "men" if sex == 1 else "women"
    observed = x[ids].notna().all(axis=1)
    train = pool[observed.loc[pool.index]]
    test = middle[observed.loc[middle.index] & arms.eq("audit")]
    if not len(test):
        return results
    truth = sampler.point_scores(x.loc[test.index], ids)
    dev = sampler.point_scores(x.loc[train.index], ids)
    probes = quantiles(dev, equal_ages(train), PERCENTILES)
    if not omit:
        np.testing.assert_allclose(truth, test.score, atol=1e-10, rtol=0)
    view = hidden_tests(pool, test, x, sampler.keys, ids, seed=67492 + sex)
    w = equal_ages(test)
    hidden = view[ids].isna().mean(axis=1).to_numpy().reshape(len(test), MASKS)
    output = dict(
        ids=ids,
        fields=bill(ids),
        omitted=omit,
        partial=bool(omit),
        jointly_measured_dev=len(train),
        n=len(test),
        ages=test.age.nunique(),
        masks=MASKS,
        profiles_per_mask=MASK_DRAWS,
        hidden_fraction=float(w @ hidden.mean(axis=1)),
        measured_sd=float(np.sqrt(w @ ((truth - w @ truth) ** 2))),
    )
    extreme = None
    if test.age.nunique() == 60 and (observed & frame.age.ge(PROJECT_FROM)).any():
        extreme = float(scores_at(old, 100.0)) if not omit else float(probes[-1])
        output["probe"] = "original 100 years" if not omit else "99.5th development percentile"
        output["older_cdf_error"] = older_check(
            frame,
            x,
            sampler,
            ids,
            probes,
            frame.loc[frame.age.between(FIT_START, 79), "score"].to_numpy(),
            scores,
        )
    point = sampler.point_scores(view, ids).reshape(len(test), MASKS, 1)
    output["original"], baseline = recovery(test, truth, probes, point, extreme)
    for name in ("basic", "corrected"):
        draws = sampler.draw(
            view,
            test.get("exam_age", test.age).repeat(MASKS).reset_index(drop=True),
            n=MASK_DRAWS,
            seed=97341 + sex,
            ids=ids,
            basic=name == "basic",
        )
        report, errors = recovery(
            test, truth, probes, draws.reshape(len(test), MASKS, MASK_DRAWS), extreme
        )
        report["improved_masks"] = int((errors < baseline).sum())
        output[name] = report
    results[label] = output
    return results
