"""Cross-check agreement and compare the two bicarbonate estimates after screening."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.stats import t

from lwc import measure
from lwc.source import RAW
from research.cohort import Study

from .files import verify
from .first_pass import components
from .pairs import repeated


def reference(a, b, age):
    """Independent rank formula, natural interpolant basis and QR projection."""
    pool = np.sort(np.concatenate([a, b]))

    def percent(v):
        return (pool.searchsorted(v, "left") + pool.searchsorted(v, "right")) * 50.0 / len(pool)

    x, y = percent(a), percent(b)
    knots = np.unique(np.percentile(age, [0, 25, 50, 75, 100]))
    basis = (
        CubicSpline(knots, np.eye(len(knots)), bc_type="natural")(age)
        if len(knots) > 1
        else np.ones((len(age), 1))
    )
    q, _ = np.linalg.qr(basis)
    plus = x + y
    residual = plus - q @ (q.T @ plus)
    var_sum = residual @ residual / (len(age) - len(knots))
    var_diff = np.var(x - y, ddof=1)
    return (var_sum - var_diff) / (var_sum + var_diff + 2 * np.mean(x - y) ** 2)


def fixed(path, start, end):
    """Positions are 1-based. Read directly from the two laboratory layouts."""
    data = {}
    with path.open("rb") as f:
        for line in f:
            field = line[start - 1 : end].strip()
            if field and int(field) < 88:
                key = "III-" + str(int(line[:5]))
                if key in data:
                    raise ValueError("Repeated laboratory record")
                data[key] = int(field)
    return data


def sensitivity(x, y, age, baseline, sex, draws=9999):
    """Only for bicarbonate. The percentile intervals never select an exclusion."""
    pool = np.sort(baseline)

    def rank(v):
        return 50.0 * (pool.searchsorted(v, "left") + pool.searchsorted(v, "right")) / len(pool)

    # The raw column here preserves the percentiles on the chosen external scale.
    external = components(rank(x), rank(y), age)["agreement"][1]
    unadjusted = components(x, y, np.ones(len(x)))["agreement"][0]
    rng = np.random.default_rng([14, 114, sex])
    samples = []
    for _ in range(draws):
        ix = rng.integers(0, len(x), size=len(x))
        samples.append(components(x[ix], y[ix], age[ix])["agreement"][:2])
    intervals = np.quantile(samples, [0.025, 0.975], axis=0)
    return dict(
        first_exam_scale=external,
        without_age=unadjusted,
        draws=draws,
        rank_interval=intervals[:, 0].tolist(),
        raw_interval=intervals[:, 1].tolist(),
    )


def matched_order(x, y, sodium_first, sodium_second, age):
    """Descriptive check on identical pairs, untied for both tests on both visits."""
    i, j = np.triu_indices(len(age), 1)
    take = np.floor(age[i]) == np.floor(age[j])
    i, j = i[take], j[take]
    signs = []
    upper = []
    for a, b in [(x, y), (sodium_first, sodium_second)]:
        signs.append(np.sign(a[i] - a[j]) * np.sign(b[i] - b[j]))
        upper.append(float(np.quantile(components(a, b, age)["change"], 0.9)))
    one, two = signs
    both = (one != 0) & (two != 0)
    return dict(
        comparable=int(both.sum()),
        ties=int((~both).sum()),
        bicarbonate=int((one[both] < 0).sum()),
        sodium=int((two[both] < 0).sum()),
        reversed_both=int(((one < 0) & (two < 0)).sum()),
        bicarbonate_p90=upper[0],
        sodium_p90=upper[1],
    )


def compare(study, second, path, rows):
    initial = fixed(RAW / "III_lab.dat", 1729, 1730)
    repeat = fixed(path / "labse.dat", 471, 472)
    if (len(repeat), min(repeat.values()), max(repeat.values())) != (2150, 16, 44):
        raise ValueError("Check C3RSI against the laboratory codebook")
    people = study.people.loc[study.people.wave.eq("III"), ["sex", "exam_age"]]
    result = {}
    differences = {}
    count = 0
    max_error = 0.0
    for row in rows:
        k, sex = row["key"], row["sex"]
        sample = people.index[people.sex.eq(sex)]
        if k not in second or k not in study.values:
            if row["decision"] != "untested":
                raise ValueError("Test without matching data")
            continue
        a = study.values[k].reindex(sample)
        b = second[k].reindex(sample)
        i = sample[a.notna() & b.notna()]
        if len(i) != row.get("n", 0):
            raise ValueError("Inconsistent pair count")
        if row["decision"] == "untested":
            continue
        f = people.loc[i]
        x, y, age = a.loc[i].to_numpy(float), b.loc[i].to_numpy(float), f.exam_age.to_numpy(float)
        c = reference(x, y, age)
        replicates = []
        pos = np.arange(len(i))
        for omitted in pos:
            ix = pos != omitted
            replicates.append(reference(x[ix], y[ix], age[ix]))
        replicates = np.array(replicates)
        z = np.arctanh(c)
        se = np.arctanh(replicates).std() * np.sqrt(len(i) - 1)
        p = t.sf((np.arctanh(0.5) - z) / se, len(i) - 1)
        errors = np.abs(
            np.array([c, se, p]) - [row["rank"][field] for field in ("agreement", "se_z", "p")]
        )
        if not (errors < 1e-9).all():
            raise ValueError(f"Check agreement for {row['metric']}, sex {sex}")
        max_error = max(max_error, float(errors.max()))
        count += 1
        if k == 114:
            np.testing.assert_array_equal([initial[key] for key in i], x)
            np.testing.assert_array_equal([repeat[key] for key in i], y)
            first_na = study.values[111].reindex(sample)
            second_na = second[111].reindex(sample)
            if not sample[first_na.notna() & second_na.notna()].equals(i):
                raise ValueError("Reconcile the comparison between sodium and bicarbonate")
            differences[sex] = c, replicates
            result[str(sex)] = dict(
                median_absolute_change=float(np.median(abs(x - y))),
                median_first=float(np.median(x)),
                median_second=float(np.median(y)),
                min_replicate=float(replicates.min()),
                max_replicate=float(replicates.max()),
                matched=matched_order(
                    x, y, first_na.loc[i].to_numpy(float), second_na.loc[i].to_numpy(float), age
                ),
                **sensitivity(x, y, age, a.dropna().to_numpy(float), sex),
            )
    (m, men), (w, women) = differences[1], differences[2]
    delta = m - w
    variances = [x.var() * (len(x) - 1) for x in (men, women)]
    se = np.sqrt(sum(variances))
    df = se**4 / sum(v**2 / (len(x) - 1) for x, v in zip((men, women), variances, strict=True))
    margin = t.ppf(0.975, df) * se
    result["difference"] = dict(
        estimate=delta, lo=delta - margin, hi=delta + margin, p=2 * t.sf(abs(delta) / se, df), df=df
    )
    return dict(tests=count, maximum_error=max_error, bicarbonate=result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("input", type=Path, help="Unrounded Step 14 output")
    parser.add_argument("out", type=Path)
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    verify(args.data)
    if args.cache:
        measure.CACHE = args.cache
    study = Study()
    rows = json.loads(args.input.read_text(encoding="utf8"))["rows"]
    second, _ = repeated(args.data, study)
    result = compare(study, second, args.data, rows)
    text = json.dumps(result, allow_nan=False, indent=2)
    print(text)
    args.out.write_text(text + "\n", encoding="utf8")


if __name__ == "__main__":
    main()
