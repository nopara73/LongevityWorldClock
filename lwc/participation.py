"""Trace every source and every surviving measurement to the fitted study.

All results are aggregate. None of these post-lock checks may change the fit.
"""

from collections import Counter

import numpy as np

from .audit import Model
from .files import EVIDENCE, RESULTS, clinical_exclusions, read_json, write_json
from .fit import Learner
from .inputs import REPLACED, bill, panel_ids
from .lock import verify
from .measure import load
from .rank import Cluster, compare, pairs
from .reference_checks import measured_subset
from .screen import adjust, test_one
from .shapes import Training
from .splits import N_FOLDS, folds, joint_source, mortality_records, partition
from .train import name, pick, setting


def verify_entry(f, x, train, keys, tests, sex):
    """Reconstruct entry from the full examination frame, without using sample()."""
    if not x.index.equals(f.index) or not f.index.is_unique:
        raise ValueError("Participation keys disagree")
    winners = {r["metric"] for r in tests if r["sex"] == sex and r["pass"]}
    expected = panel_ids(tests, sex)
    isolated = {r["metric"] for r in tests if r["sex"] == sex and r.get("separate")}
    if list(keys) != expected or winners - set(keys) != (
        {k for k in winners if k in REPLACED and REPLACED[k][0] in winners} | isolated
    ):
        raise ValueError("A mortality finalist is unaccounted for in the joint fit")
    base = f.sex.eq(sex) & mortality_records(f) & partition(f).eq("development")
    if (
        isolated
        and (
            x.loc[base, list(isolated)].notna().any(axis=1) & x.loc[base, keys].notna().any(axis=1)
        ).sum()
        >= 2
    ):
        raise ValueError("Isolated test now has a route to the panel")
    available = x[keys].notna().any(axis=1)
    if not f.index[base & available].equals(train.index):
        raise ValueError("Joint sample dropped or added participants")
    if not f.loc[train.index].equals(train):
        raise ValueError("Source design or endpoint changed at fit time")
    for k in keys:
        direct = x.loc[train.index, k].notna()
        if not direct.any() or len(np.unique(folds(train[direct]))) < 2:
            raise ValueError(f"Missing development support for {k} in one or more fits")


def survey_rows(frame, x, part, keys, ids, split, country):
    """The training and evaluation weights are products of within-wave weights."""
    a = part.eq(split) & mortality_records(frame)
    ok = x[keys].notna().any(axis=1)
    g = frame[a & ok]
    v = x.loc[g.index, keys]
    p = pairs(g)
    if p is None:
        raise ValueError("No comparable participants")
    source = g.wave.to_numpy()
    pair_source = source[p.earlier]
    if not np.array_equal(pair_source, source[p.later]):
        raise ValueError("Unmatched studies in survival comparisons")
    stats = {}
    for wave in frame.wave.unique():
        loc = source == wave
        mask = pair_source == wave
        z = v.loc[loc, ids].notna()
        count = int((a & frame.wave.eq(wave)).sum())
        if not count:
            continue
        stats[wave] = dict(
            country=country[wave],
            linked=count,
            n=int(loc.sum()),
            deaths=int(g.dead[loc].sum()),
            pairs=int(mask.sum()),
            share=float(p.w[mask].sum() / p.w.sum()),
            complete=int(z.all(axis=1).sum()),
            none=int((~z.any(axis=1)).sum()),
            estimated=float(1 - z.to_numpy().mean()) if loc.any() else None,
            terms={k: int(t) for k, t in v.loc[loc].count().items() if t},
        )
    return stats, p, g, v


def balance(g, f, p, scores, groups):
    """Give each country equal weight as a sensitivity check, retaining within-country pairs."""
    countries = g.wave.map(groups).to_numpy()
    cluster = Cluster(g, f, p)
    result, share = {}, {}
    for code in sorted(set(countries)):
        which = countries[p.earlier] == code
        sub = p.selected(which)
        if sub is None:
            continue
        mask = countries == code
        result[code] = dict(
            n=int(mask.sum()), deaths=int(g.dead[mask].sum()), pairs=int(which.sum()), estimates={}
        )
        share[code] = float(sub.w.sum() / p.w.sum())
        for label, score in scores.items():
            group = compare(g[mask], f, {label: score[mask]})
            if not np.isclose(group["estimates"][label]["c"], sub.c(score)):
                raise ArithmeticError("Country-specific rankings do not reconcile")
            result[code]["estimates"][label] = group["estimates"][label]
    out = dict(countries=result, shares=share, overall={})
    for label, score in scores.items():
        credits = p.credits(score)
        estimates = [
            p.selected(countries[p.earlier] == code).linearize(
                credits[countries[p.earlier] == code]
            )
            for code in result
        ]
        average = float(np.mean([v[0] for v in estimates]))
        effect = np.mean([v[1] for v in estimates], axis=0)
        actual, influence = p.linearize(credits)
        out["overall"][label] = dict(
            original=actual,
            equal=average,
            se=cluster.se(effect),
            difference=average - actual,
            difference_se=cluster.se(effect - influence),
        )
    return out


def refit_without(model, f, x, column):
    """Delete a term even from reconstruction, refitting all remaining full-panel weights.

    Keep the original development tuning setting fixed. This is a conditional
    sensitivity check. It does not select a new measurement budget.
    """
    keys = [k for k in model.shape.keys if k != column]
    tr, values = pick(model.train, x.loc[model.train.index], keys, False)
    train_pairs = pairs(tr)
    shape = Training.fit(tr, values, keys)
    learner = Learner.build(shape, values, train_pairs)
    hp = setting(model.sex, "primary")["smooth"]["setting"]
    beta = learner.smooth(tuple(range(len(keys))), hp)
    matched = f[partition(f).eq("audit") & mortality_records(f) & x[keys].notna().any(axis=1)]
    check = x.loc[matched.index]
    new = model.scores(model.shape.transform(check), "full")["smooth"]
    old = shape.transform(check).smooth @ beta

    def report(mask):
        scores = {"with": new[mask], "without": old[mask]}
        return compare(matched[mask], f, scores, [("with", "without")])

    return dict(
        training=train_pairs.stats(tr),
        common=report(np.ones(len(matched), bool)),
        measured=report(check[column].notna().to_numpy()),
    )


def sensitivity(sex, f, x, w):
    """Change one protocol decision at a time. Recompute the whole BH family."""
    p = partition(f).eq("development")
    base = read_json(RESULTS / "screening.json")["tests"]
    tests = [r for r in base if r["sex"] == sex]
    d = f[p].copy()
    out = {}
    for label, k in (("zero_crp", 1125), ("fast_chair", 911), ("us_grip", 53)):
        info = next((r for r in tests if r["metric"] == k), None)
        if not info:
            continue
        z, weights = x.loc[d.index, [k]].copy(), w.loc[d.index, [k]].copy()
        if label == "zero_crp":
            replace = d.crp_zero.eq(1)
            if z.loc[replace, k].notna().any():
                raise ValueError("Cannot overwrite a quantified CRP")
            z.loc[replace, k] = 0.0
            weights.loc[replace, k] = d.loc[replace, "weight"]
        elif label == "fast_chair":
            z.loc[z[k] < 3, k] = np.nan
        else:
            z.loc[~d.wave.isin(["G", "H"]), k] = np.nan
        row = test_one(d, z, weights, info)
        adjust([row if r["metric"] == k else r.copy() for r in tests])
        from .medical import expectations, interpretation

        row["pass"], row["medical_reason"] = interpretation(row, expectations()[k])
        out[label] = row
    return out


def directly_checkable(fitted, f, x):
    """Test the largest co-observed part of the fixed sum, without estimating hidden terms.

    Choose the subset from development masks. An omitted term contributes
    no variation to the partial sum. The partial sum has no scale in years.
    """
    ids = fitted.panels["small"]["ids"]
    train = x.loc[fitted.train.index]
    actual = measured_subset(ids, train)
    if not actual:
        raise ValueError("No formula terms measured in development")
    omit = [k for k in ids if k not in actual]
    ok = x[actual].notna().all(axis=1) & mortality_records(f)
    valid = f[ok & partition(f).eq("audit")]
    pars = fitted.panels["small"]
    terms = [i for i, k in enumerate(ids) if k in actual]
    n = [fitted.shape.features[j].basis.size for j in fitted.index("small")]
    beta = np.split(np.asarray(pars["beta"]), np.cumsum(n)[:-1])
    data = fitted.shape.transform(x.loc[valid.index])
    full = fitted.scores(data)["smooth"]
    cols = fitted.shape.indices([fitted.shape.keys.index(k) for k in actual])
    partial = data.smooth[:, cols] @ np.concatenate([beta[i] for i in terms])
    if not omit:
        np.testing.assert_allclose(partial, full, atol=1e-10)
    estimates = compare(
        valid,
        f[mortality_records(f)],
        {"reconstructed": full, "observed_sum": partial},
        [("reconstructed", "observed_sum")],
    )
    return dict(ids=actual, fields=bill(actual), omitted=omit, results=estimates)


def linked_predictors(values, required):
    """Only use the training component containing the fixed score.

    The full study can link populations via a measurement missing entirely
    in a restricted-training experiment. After dropping studies, rebuild
    the graph from the remaining people. An isolated auxiliary may not be
    used for reconstruction. Never change the target terms to enable a refit.
    """
    from scipy.sparse.csgraph import connected_components

    if not set(required) <= set(values.columns) or not required:
        raise ValueError("Unidentified target for restricted refit")
    seen = values.notna().to_numpy(dtype=np.int64)
    overlap = seen.T @ seen
    edges = overlap >= 2
    # At a shared visit each quantity must vary to identify an association.
    for j, k in zip(*np.where(np.triu(edges, 1)), strict=True):
        both = (seen[:, j] & seen[:, k]).astype(bool)
        pair = values.iloc[both, [j, k]].to_numpy()
        if (np.ptp(pair, axis=0) == 0).any():
            edges[j, k] = edges[k, j] = False
    _, labels = connected_components(edges, directed=False)
    blocks = dict(zip(values.columns, labels, strict=True))
    supported = {k for k in values.columns if values[k].nunique() >= 2}
    if not set(required) <= supported:
        return [], sorted(set(required) - supported)
    targets = {blocks[k] for k in required}
    if len(targets) != 1:
        return [], sorted(required)
    return [k for k in values.columns if k in supported and blocks[k] in targets], []


def refit_restricted(model, f, x, groups, *, omit_clinical=None):
    """Post-lock training sensitivity. Keep the published panel and tuning fixed.

    Every learned transform, correlation, basis and coefficient is re-estimated
    on retained development records. A test not measured there cannot aid the
    refit. Also hide that test at prediction in the international fit to
    separate the training change from extra information at test time.
    """
    country = f.wave.map(groups)
    if omit_clinical is None:
        selected = model.train.loc[country.loc[model.train.index].eq("United States")]
        label = "us"
    else:
        selected = model.train.loc[~model.train.wave.isin(omit_clinical)]
        label = "community"
    side = name(model.sex)
    final = read_json(RESULTS / f"curvature-{side}.json")
    ids = final["ids"]
    keys, unsupported = linked_predictors(x.loc[selected.index, model.shape.keys], ids)
    if unsupported:
        return dict(unsupported=unsupported)
    omit = [k for k in model.shape.keys if k not in keys]
    train, values = pick(selected, x.loc[selected.index], keys, False)
    shape = Training.fit(train, values, keys)
    p = pairs(train)
    learner = Learner.build(shape, values, p)
    q = [keys.index(k) for k in ids]
    rho = [v["rho"] for v in final["settings"]]
    beta = learner.smooth(q, (final["alpha"], rho))
    test = f.loc[partition(f).eq("audit") & mortality_records(f)]
    g, z = pick(test, x.loc[test.index], keys, False)
    controls = shape.transform(z).smooth[:, shape.indices(q)] @ beta
    original = x.loc[g.index, model.shape.keys]
    fitted = model.scores(model.shape.transform(original))["smooth"]
    restricted = fitted
    if omit:
        restricted = model.scores(
            model.shape.transform(original, drop=[model.shape.keys.index(k) for k in omit])
        )["smooth"]
    if not np.array_equal(original[keys].notna(), z.notna()):
        raise ValueError("Refit comparison inputs disagree")
    sources = country.loc[g.index]
    actual = z[ids].notna()
    scores = {"all": fitted, "same": restricted, label: controls}
    comparisons = [("all", label), ("same", label), ("all", "same")]
    universe = f[mortality_records(f)]
    masks = {
        "pooled": np.ones(len(g), dtype=bool),
        "complete": actual.all(axis=1).to_numpy(),
        **{c: sources.eq(c).to_numpy() for c in sorted(sources.unique())},
    }
    if omit_clinical is not None:
        masks["community"] = ~g.wave.isin(omit_clinical).to_numpy()
        masks["clinical"] = ~masks["community"]
    output = dict(
        unsupported=[],
        omitted=omit,
        training=p.stats(train),
        samples=sorted(selected.wave.unique()),
        tests={},
    )
    for label, mask in masks.items():
        result = compare(g[mask], universe, {k: v[mask] for k, v in scores.items()}, comparisons)
        result["no_selected_term"] = int((~actual[mask].any(axis=1)).sum())
        result["estimated"] = float(1 - actual[mask].to_numpy().mean()) if mask.any() else None
        output["tests"][label] = result
    return output


def trace(sex, frame, values, w, tests, country, previous):
    fitted = Model.frozen(sex, "primary")
    keys, ids = fitted.shape.keys, fitted.panels["small"]["ids"]
    verify_entry(frame, values, fitted.train, keys, tests, sex)
    f = frame[frame.sex == sex]
    x = values.loc[f.index]
    part = partition(f)
    side = name(sex)
    audit = read_json(RESULTS / f"audit-{side}.json")
    path = read_json(RESULTS / f"path-primary-{side}.json")
    out = dict(
        sources={}, balanced={}, candidates={}, changes={}, protocols=sensitivity(sex, f, x, w)
    )
    out["direct"] = directly_checkable(fitted, f, x)
    out["refit_us"] = refit_restricted(fitted, f, x, country)
    excluded = {
        wave
        for r in read_json(EVIDENCE / "cohort_notes.json")["sources"]
        if r["clinical"]
        for wave in r["waves"]
    }
    out["refit_community"] = refit_restricted(fitted, f, x, country, omit_clinical=excluded)
    winners = [r for r in tests if r["sex"] == sex and r["pass"]]
    out["separate"] = [r["metric"] for r in winners if r.get("separate")]
    out["represented"] = {
        r["metric"]: REPLACED[r["metric"]]
        for r in winners
        if r["metric"] in REPLACED and REPLACED[r["metric"]][0] in keys
    }
    for split in ("development", "audit", "later"):
        rows, p, g, v = survey_rows(f, x, part, keys, ids, split, country)
        out["sources"][split] = rows
        target = path["train"] if split == "development" else audit[split]["all"]
        if (len(g), int(g.dead.sum()), len(p.w)) != (
            target["n"],
            target["deaths"],
            target["pairs"],
        ):
            raise ValueError("Cohort totals do not reproduce the reported population")
        if split != "development":
            scores = fitted.evaluate(fitted.shape.transform(v))
            selected = {k: scores[k] for k in ("small", "full")}
            out["balanced"][split] = balance(g, f[mortality_records(f)], p, selected, country)
            for key, pred in selected.items():
                if abs(p.c(pred) - target["estimates"][key]["c"]) > 1.0e-10:
                    raise ValueError("Reported performance disagrees with the input ledger")
            continue
        presence = v.notna()
        fold = folds(g)
        observed = presence.to_numpy(dtype=np.int64)
        overlap = observed.T @ observed
        if not np.array_equal(overlap, fitted.shape.geometry.shared):
            raise ValueError("Measurement overlap does not match the fitted model")
        for j, k in enumerate(keys):
            seen = presence[k].to_numpy()
            both = seen[p.earlier] & seen[p.later]
            sources = Counter(g.wave[seen])
            info = dict(
                n=int(seen.sum()),
                deaths=int(g[seen].dead.sum()),
                pairs=int(both.sum()),
                folds=[int((seen & (fold != i)).sum()) for i in range(N_FOLDS)],
                sources=dict(sorted(sources.items())),
                in_formula=k in ids,
                ages=[int(g.age[seen].min()), int(g.age[seen].max())],
                exclusive=not bool(set(sources) & previous),
                bridges={
                    col: int(overlap[j, i])
                    for i, col in enumerate(keys)
                    if j != i and overlap[j, i]
                },
            )
            out["candidates"][k] = info
            if info["exclusive"]:
                out["changes"][k] = refit_without(fitted, f, x, k)
    return out


def run():
    verify()
    f, x, w = joint_source(*load())
    notes = read_json(EVIDENCE / "cohort_notes.json")
    groups = {wave: row["country"] for row in notes["sources"] for wave in row["waves"]}
    if set(groups) - clinical_exclusions() != set(f.wave) or len(groups) != sum(
        len(r["waves"]) for r in notes["sources"]
    ):
        raise ValueError("Describe each supplied research population once")
    previous = set(notes["previous_fit"])
    tests = read_json(RESULTS / "screening.json")["tests"]
    result = {}
    for sex in [1, 2]:
        t = trace(sex, f, x, w, tests, groups, previous)
        print(
            name(sex),
            len(t["candidates"]),
            "eligible joint predictors",
            list(t["changes"]),
            "exclusive to newly admitted studies",
            flush=True,
        )
        result[name(sex)] = t
    write_json(RESULTS / "participation.json", result)


if __name__ == "__main__":
    run()
