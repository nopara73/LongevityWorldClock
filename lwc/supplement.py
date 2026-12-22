"""Post-lock checks of matching, one-marker nonlinearity and two early source files.

These analyses cannot change the screen or fitted panels. Only aggregates leave
the study directory. Run after lwc.audit.
"""

import numpy as np
from scipy.stats import false_discovery_control, t

from .audit import Model
from .files import RESULTS, read_json, write_json
from .fit import Learner
from .legacy import nhefs
from .lock import verify
from .rank import Cluster, compare, pairs
from .screen import design
from .shapes import Training
from .source import fixed
from .splits import partition, sample
from .train import name


def independently_rank(frame, scores):
    """Explicit enumeration by participant, independent of the vectorised pair engine."""
    if frame.sex.nunique() != 1 or frame.index.has_duplicates:
        raise ValueError("Require unique people in one sex")
    sums, counts = {}, {}
    blocks = {}
    for r, v in zip(frame.itertuples(), scores, strict=True):
        sums[r.wave] = sums.get(r.wave, 0.0) + r.weight
        counts[r.wave] = counts.get(r.wave, 0) + 1
        blocks.setdefault((r.wave, int(r.age)), []).append(
            (r.months, r.dead, r.weight, float(np.round(v, 12)))
        )
    n = 0
    num = den = 0.0
    for (wave, _), records in blocks.items():
        norm = (counts[wave] / sums[wave]) ** 2
        for time, died, w, score in records:
            if not died:
                continue
            for stop, _, u, other in records:
                if stop <= time:
                    continue
                p = w * u * norm
                den += p
                num += p * ((score > other) + 0.5 * (score == other))
                n += 1
    return n, num / den if n else None


def enumeration(sex):
    model = Model.frozen(sex, "primary")
    reports = read_json(RESULTS / f"audit-{name(sex)}.json")
    result = []
    for part in ("audit", "later"):
        f, x, _ = sample(part, sex, joint=True)
        f = f[x[model.shape.keys].notna().any(axis=1)]
        data = model.shape.transform(x.loc[f.index])
        for key, score in model.evaluate(data).items():
            n, c = independently_rank(f, score)
            expected = reports[part]["all"]
            delta = c - expected["estimates"][key]["c"]
            if n != expected["pairs"] or abs(delta) > 1.0e-10:
                raise ArithmeticError("Mismatch with explicit pair enumeration")
            result.append(dict(part=part, model=key, pairs=n, c=c, absolute_error=abs(delta)))
    return result


def shape_check(row, data):
    """Fit an isolated curve in development and compare its audit ranking on measured inputs."""
    key, sex = row["metric"], row["sex"]
    out = dict(metric=key, sex=sex, label=row["name"], survived=row["pass"])
    groups = []
    for frame, x, w in data:
        universe = design(frame, key)
        f = universe[
            universe.sex.eq(sex)
            & universe.dead.notna()
            & universe.age.between(row["age_from"], row["age_to"] or 79)
            & x.loc[universe.index, key].notna()
        ].copy()
        f["weight"] = w.loc[f.index, key]
        groups.append((f, x.loc[f.index, [key]]))
    (train, a), (test, b) = groups
    tp = pairs(train) if len(train) else None
    p = pairs(test) if len(test) else None
    out.update(train=len(train), test=len(test))
    if tp is None or p is None:
        return dict(out, reason="No comparable pairs in one partition")
    try:
        shape = Training.fit(train, a, [key])
    except ValueError as exc:
        if "variation" not in str(exc):
            raise
        return dict(out, reason=str(exc))
    learn = Learner.build(shape, a, tp)
    # A fixed penalty for this sensitivity analysis, without audit-based tuning.
    beta = learn.smooth([0], (0.01, 1.0))
    test_data = shape.transform(b)
    fitted = test_data.smooth @ beta
    oriented = b[key].to_numpy() * row["sign"]
    cluster = Cluster(test, universe, p)
    d = cluster.diff(p, fitted, oriented)
    if d["se"] and cluster.df > 0:
        d["p"] = float(2 * t.sf(abs(d["diff"] / d["se"]), cluster.df))
    else:
        d["p"] = 1.0
    return dict(
        out,
        **p.stats(test),
        nonlinear=cluster.estimate(p, fitted),
        directional=cluster.estimate(p, oriented),
        gain=d,
        outside=int(test_data.outside.sum()),
        term=shape.features[0].export(beta),
    )


def check_all():
    tests = read_json(RESULTS / "screening.json")["tests"]
    data = [sample(p) for p in ("development", "audit")]
    out = [shape_check(row, data) for row in tests]
    for sex in (1, 2):
        family = [r for r in out if r["sex"] == sex]
        for outcome in ("nonlinear", "gain"):
            pv = [r.get(outcome, {}).get("p") for r in family]
            adj = false_discovery_control([p if p is not None else 1 for p in pv])
            for r, q in zip(family, adj, strict=True):
                if outcome in r:
                    r[outcome]["q"] = float(q)
    return out


def early_comparison():
    """NHEFS observed sedimentation, albumin and the first seated systolic pressure."""
    d = nhefs()
    lab = fixed("DU4800", "N1LB0144 N1LB0104 N1LB0232 N1LB0236 N1LB0280").reindex(d.index)
    med = fixed("DU4233", "N1ME0144 N1ME0104 N1ME0228").reindex(d.index)
    lab_ok = (lab.N1LB0144 - d.age).abs().le(1) & lab.N1LB0104.eq(d.sex)
    med_ok = (med.N1ME0144 - d.age).abs().le(1) & med.N1ME0104.eq(d.sex)
    d["sedimentation"] = lab.N1LB0280.where(lab_ok & lab.N1LB0280.between(1, 72))
    d["albumin"] = (lab.N1LB0232 / 10).where(
        lab_ok & lab.N1LB0236.eq(0) & lab.N1LB0232.between(27, 61)
    )
    d["systolic"] = med.N1ME0228.where(med_ok & med.N1ME0228.between(70, 300))
    d.index = "I-1971-" + d.index.astype(int).astype(str)
    valid = d.SWSP2.gt(0) & d.dead.notna() & d.age.ge(25)
    valid &= d[["sedimentation", "albumin", "systolic"]].notna().all(axis=1)
    result = {}
    for sex in (1, 2):
        group = {}
        for part in ("development", "audit"):
            f = d[valid & d.sex.eq(sex) & partition(d).eq(part)]
            pred = dict(
                sedimentation=f.sedimentation.to_numpy(),
                albumin=-f.albumin.to_numpy(),
                systolic=f.systolic.to_numpy(),
            )
            group[part] = compare(
                f, d, pred, [("sedimentation", s) for s in ("albumin", "systolic")]
            )
        result[name(sex)] = group
    return result


def profile_sensitivity():
    """Check two previously reviewed profiles and all new mortality finalists.

    Preserve every source-coded observation in the main fit. Use unweighted
    quantiles in each development sex stratum for trimming only, then repeat
    the same weighted-median estimator, including weight normalization.
    """
    from .age import profiles, tasks

    frame, x, w = sample()
    ids = [779, 6644, 221, 570, 966, 2235, 2489]
    saved = {(r["metric"], r["sex"]): r for r in read_json(RESULTS / "profiles.json")}
    out = []
    for k, sex, *data in tasks(frame, x[ids], w[ids]):
        original = saved[k, sex]["reference"]
        y = data[0]
        lo, hi = np.quantile(y, [0.001, 0.999])
        keep = (y >= lo) & (y <= hi)
        new = profiles((k, sex, *[a[keep] for a in data]))["reference"]
        start = max(original["start"], new["start"])
        end = min(original["end"], new["end"])

        baseline, trimmed = (
            np.array(r["values"])[start - r["start"] : end - r["start"] + 1]
            for r in (original, new)
        )

        out.append(
            dict(
                metric=k,
                sex=sex,
                n=len(y),
                removed=int((~keep).sum()),
                limits=[float(lo), float(hi)],
                start=start,
                end=end,
                max_delta=float(np.max(abs(baseline - trimmed))),
            )
        )
    return out


def run():
    verify()
    shape = check_all()
    counts = {}
    for sex in (1, 2):
        rejected = [r for r in shape if r["sex"] == sex and not r["survived"]]
        hits = [
            r["metric"]
            for r in rejected
            if r.get("nonlinear", {}).get("q", 1) <= 0.05 and r["nonlinear"]["c"] > 0.5
        ]
        counts[name(sex)] = dict(
            failed=len(rejected), assessed=sum("gain" in r for r in rejected), nonlinear_hits=hits
        )
    out = dict(
        enumeration={name(s): enumeration(s) for s in (1, 2)},
        sedimentation=early_comparison(),
        profile_sensitivity=profile_sensitivity(),
        shapes=shape,
        counts=counts,
    )
    write_json(RESULTS / "supplement.json", out)
    print(counts)


if __name__ == "__main__":
    run()
