"""Identity of a target is separate from interchangeability of its protocols."""

from .files import lines


def identity_map(q):
    """Resolve historical protocol identifiers and verify every original link."""
    by_entry = {p["entry"]: p for p in q}
    keep = {p["metric"] for p in q if p["decision"] == "retain"}
    redirects = {}
    parents = set()
    for g in lines("methods"):
        k = g["keep"]
        if (
            k in parents
            or k not in keep
            or not g["quantity"]
            or not g["policy"]
            or not g["alternatives"]
            or g["alternatives"] != [a["metric"] for a in g["former"]]
        ):
            raise ValueError(f"Incomplete protocol decision for {k}")
        parents.add(k)
        for former in g["former"]:
            a = former["metric"]
            r = by_entry[former["entry"]]
            if (
                r["decision"] != "alias"
                or r.get("metric") != k
                or r["raw"] != former["raw"]
                or r.get("method") != a
                or a in redirects
                or a in keep
            ):
                raise ValueError(f"Invalid or duplicate protocol vote {a}")
            redirects[a] = k
    for row in q:
        if "method" in row and (
            row["decision"] != "alias" or redirects.get(row["method"]) != row["metric"]
        ):
            raise ValueError(f"Dangling measurement method for {row['entry']}")
    validate_estimators(by_entry, lines("estimators"))
    return redirects


def validate_estimators(by_entry, groups):
    """A distinct estimate must have its own primary decision, never an alias."""
    seen = set()
    labels = set()
    for g in groups:
        quantity = g["quantity"]
        if not quantity.strip() or quantity in labels or len(g["estimates"]) < 2:
            raise ValueError(f"Invalid estimate comparison: {quantity}")
        labels.add(quantity)
        for item in g["estimates"]:
            k = item["metric"]
            row = by_entry.get(item["entry"], {})
            if (
                k in seen
                or row.get("decision") != "retain"
                or row.get("metric") != k
                or not item["basis"].strip()
            ):
                raise ValueError(f"Missing or merged estimate {k} for {quantity}")
            seen.add(k)


# These overlap checks use development records only. Being in the comparison
# table never qualifies or excludes a measurement. Only the screening ledger
# decides which columns go on to the mortality analysis.
COMPARISONS = {
    (9, 558): "Pulse and resting ECG",
    (9, 687): "Pulse and automated cuff",
    (9, 718): "Pulse and mean sinus interval",
    (7, 528): "Systolic visit mean and first reading",
    (7, 529): "Systolic visit mean and second reading",
    (7, 742): "Systolic mean and automated subset",
    (8, 556): "Diastolic mean and automated subset",
    (93, 1229): "Friedewald and Martin–Hopkins LDL",
    (93, 1230): "Friedewald and Sampson LDL",
    (93, 1224): "Friedewald and direct LDL",
    (958, 953): "Routine serum and unrestricted first plasma glucose",
    (6636, 234): "Body fat percentage by tape and impedance",
    (7221, 231): "Fat-free mass by tape and impedance",
    (36, 7219): "Fat-free mass index by tape and impedance",
    (1226, 7086): "Total/HDL and non-HDL/HDL plus one",
    (7080, 7081): "Triglycerides/HDL and back-transformed AIP",
    (6603, 6645): "HOMA-IR and back-transformed QUICKI",
    (31, 6637): "Waist/height and back-transformed body roundness",
    (7482, 7569): "GNRI with Lorentz and BMI 22 reference weights",
    (118, 1276): "Random and first-morning urine ACR",
    (1239, 1275): "Random and first-morning urine albumin",
    (97, 1235): "Fasting and routine triglycerides",
}
CONTEXTS = {
    (93, 1229),
    (93, 1230),
    (93, 1224),
    (6636, 234),
    (7221, 231),
    (36, 7219),
    (7482, 7569),
    (118, 1276),
    (1239, 1275),
    (97, 1235),
}
COLUMNS = {k for pair in COMPARISONS for k in pair}


def same_scale(b, y):
    if b == 6645:
        return 10 ** (1 / y) / 405
    if b == 6637:
        import numpy as np

        return np.pi * np.sqrt(1 - ((364.2 - y) / 365.5) ** 2)
    if b == 718:
        return 60000 / y.where(y > 0)
    if b == 7086:
        return y + 1
    if b == 7081:
        return (10**y) * (0.02586 / 0.01129)
    return y


def differences(x, y):
    import numpy as np

    same = x.notna() & y.notna()
    d = (y[same] - x[same]).to_numpy()
    out = dict(first=int(x.count()), second=int(y.count()), paired=len(d))
    if len(d):
        out["quantiles"] = np.quantile(d, [0.025, 0.5, 0.975]).tolist()
        out["median_absolute"] = float(np.median(np.abs(d)))
        if len(d) > 1 and x[same].nunique() > 1 and y[same].nunique() > 1:
            out["correlation"] = float(x[same].corr(y[same]))
    return out


def compare_methods(frames):
    """Never pick a method from its survival statistic. Use raw differences.

    Supplemental C uses higher = earlier for both methods on identical pairs
    with the narrower sampling design. The original protocol comparisons
    match on completed years of age and precede any fitted age adjustment.
    """
    import pandas as pd

    from .files import RESULTS, write_json
    from .rank import compare
    from .splits import mortality_records, partition

    f = pd.concat([row[0] for row in frames])
    dev = partition(f).eq("development")
    f = f.loc[dev]
    cols = sorted(COLUMNS)

    def values(i):
        return pd.concat([row[i].reindex(columns=cols) for row in frames]).loc[dev]

    x, w = values(1), values(2)
    valid = mortality_records(f)
    table = []
    for (a, b), title in COMPARISONS.items():
        left, right = x[a], same_scale(b, x[b])
        row = dict(
            first=a,
            second=b,
            label=title,
            context=(a, b) in CONTEXTS,
            total=differences(left, right),
            sex=[],
        )
        for s in (1, 2):
            which = f.sex.eq(s)
            item = dict(sex=s, **differences(left[which], right[which]))
            if a in {7, 8, 9, 93, 958}:
                both = which & valid & left.notna() & right.notna()
                if both.any():
                    g = f[both].copy()
                    g["weight"] = w.loc[both, b]
                    item["comparison"] = compare(
                        g,
                        f,
                        dict(primary=left[both].to_numpy(), other=right[both].to_numpy()),
                        [("other", "primary")],
                        adjustment="historical",
                    )
                for k, y in [(a, left), (b, right)]:
                    if k not in (558, 718, 1224, 953, 1229, 1230):
                        continue
                    available = which & valid & y.notna()
                    if available.any():
                        g = f[available].copy()
                        g["weight"] = w.loc[available, k]
                        item["other_alone"] = compare(
                            g, f, dict(other=y[available].to_numpy()), adjustment="historical"
                        )
            row["sex"].append(item)
        table.append(row)
    write_json(RESULTS / "methods.json", table)
