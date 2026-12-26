"""Audit public grip retests and the related leg measurement. Keep readings local."""

import argparse
import csv
import hashlib
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from python_calamine import CalamineWorkbook
from scipy.stats import t

from .agreement import jackknife

# Workbook, persistent record, direct download and frozen digest.
FILES = {
    "young": (
        "slovenia.xlsx",
        "https://doi.org/10.5281/zenodo.15846498",
        "https://zenodo.org/records/15846498/files/EPGT_DataSet.xlsx?download=1",
        "031a74c74c26eed8c65d9798e5f63d235e069123957af75c9945439ee4e2c34b",
    ),
    "survivors": (
        "11276762.xlsx",
        "https://doi.org/10.7717/peerj.17576/supp-3",
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC11276762.1/peerj-12-17576-s003.xlsx",
        "6edb912c6e3b55df7a53ff3742c128f5f2e9023ff601731d85b2c3026e180356",
    ),
    "controls": (
        "ext12483237-0.xlsx",
        "https://doi.org/10.1371/journal.pone.0333171.s002",
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC12483237.1/pone.0333171.s002.xlsx",
        "4bd1d6ce18b2a88ead013a95bbd5b482ac4a5f8460d1a90de78a6d44b428993b",
    ),
    "dominant": (
        "kosovo.xlsx",
        "https://doi.org/10.17632/ntsrj6hf87.1",
        "https://data.mendeley.com/public-files/datasets/ntsrj6hf87/files/7b2d363c-ea78-4311-88b4-e366a01a2191/file_downloaded",
        "2ff24336b05a6de4d2a7e1e357b3d925c2b961552a615dc4e45b12959befa00a",
    ),
    "leg": (
        "livdata.xlsx",
        "https://osf.io/dsrfv/",
        "https://osf.io/download/7bhjf/",
        "5b90e01e3f6191defab1705a4fa8f7b9f68fd5be5f23ff42036d54dc8ca7b14e",
    ),
    "exercise": (
        "aimdnjvwtvhpp0.xlsx",
        "https://doi.org/10.17632/dnjvwtvhpp.1",
        "https://data.mendeley.com/public-files/datasets/dnjvwtvhpp/files/1e4cf869-292b-477d-b69a-810823706ddb/file_downloaded",
        "3018d190777abca0551d5042a68a8c383f81cf41569a0859fd730a4ce563f2cb",
    ),
    "judo": (
        "judo.xlsx",
        "https://doi.org/10.6084/m9.figshare.35077213.v1",
        "https://ndownloader.figshare.com/files/71704603",
        "e42e41eea5e46dd36bea4cef1966d020ff5c05d843319223479c7fef1ce49769",
    ),
}
BEST, SUM = 53, 7074
SHORT = {"young": (10, 14), "survivors": (3, 7)}


def load(directory, key, *, download=False):
    name, _, url, expected = FILES[key]
    path = directory / name
    if download and not path.exists():
        directory.mkdir(parents=True, exist_ok=True)
        with urlopen(url, timeout=90) as response:
            data = response.read()
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(f"Changed download for {key}")
        path.write_bytes(data)
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Wrong workbook for {key}")
    return CalamineWorkbook.from_path(str(path))


def rows(book, start, count):
    data = book.get_sheet_by_index(0).to_python(skip_empty_area=False)[start:]
    if len(data) != count or len({r[0] for r in data}) != count or any(r[0] == "" for r in data):
        raise ValueError("Check the number of distinct people")
    return data


def maxima(trials):
    """N people × two visits × two hands × three attempts."""
    trials = np.asarray(trials, float)
    if trials.shape[1:] != (2, 2, 3) or not np.isfinite(trials).all() or np.any(trials <= 0):
        raise ValueError("Missing or invalid bilateral effort")
    return trials.max(axis=3)


def bilateral(hands):
    if hands.shape[1:] != (2, 2) or not np.isfinite(hands).all() or np.any(hands <= 0):
        raise ValueError("Expected two hands per visit")
    # Each workbook reports at most two decimal places. Respect exact ties in
    # decimal sums, which can otherwise differ by one floating-point unit.
    if not np.array_equal(hands, hands.round(2)):
        raise ValueError("Check the precision of the hand measurements")
    return {BEST: hands.max(axis=2), SUM: hands.sum(axis=2).round(2)}


def matching_hands(directory):
    """The two adult bilateral studies used for Step 14, without the proxy workbooks."""
    data = rows(load(directory, "young"), 4, 21)
    # B:G and L:Q. Right, then left. Skip the foot tests and asymmetry columns.
    young = np.array([r[1:7] + r[11:17] for r in data], float).reshape(-1, 2, 2, 3)
    data = rows(load(directory, "survivors"), 1, 32)
    # I:T. Reverse the order of the two hands here for the local export.
    cancer = np.array([r[8:20] for r in data], float).reshape(-1, 2, 2, 3)[:, :, ::-1]
    reported = np.array([[r[i] for i in [26, 20, 29, 23]] for r in data], float)
    np.testing.assert_array_equal(maxima(cancer).reshape(-1, 4), reported)
    return dict(young=maxima(young), survivors=maxima(cancer))


def readings(directory):
    primary = matching_hands(directory)
    book = load(directory, "controls")
    before, after = (
        book.get_sheet_by_name(s).to_python(skip_empty_area=False)[1:] for s in ("CGpre", "CGpost")
    )
    # There is no linking ID. Check the published row order and invariant
    # columns without using either in the fit. Keep this comparison separate.
    if len(before) != 24 or any(a[3:5] != b[3:5] for a, b in zip(before, after, strict=True)):
        raise ValueError("Control rows no longer correspond")
    control = np.array([[a[21:23], b[21:23]] for a, b in zip(before, after, strict=True)], float)
    # Only the control arm. Both groups had an exercise intervention.
    data = rows(load(directory, "exercise"), 1, 24)
    exercise = np.array([[r[21], r[24], r[23], r[26]] for r in data if r[2] == "CG"], float)
    data = rows(load(directory, "judo"), 3, 30)
    # Seven-second breaks. Use only attempts 1–3. Many participants are minors.
    judo = np.array([[v for j in [7, 16, 25, 34] for v in r[j : j + 3]] for r in data], float)
    data = rows(load(directory, "dominant"), 2, 118)
    dominant = np.array([[r[11], r[22], r[51]] for r in data], float)
    if not np.isfinite(dominant).all() or np.any(dominant <= 0):
        raise ValueError("Invalid dominant-hand retests")
    return dict(
        **primary,
        controls=control,
        exercise=exercise.reshape(12, 2, 2),
        judo=maxima(judo.reshape(-1, 2, 2, 3)),
    ), dominant


def pool(groups):
    """Study-specific pooled ranks, with one vote per person in the point estimate."""
    fits = []
    for values in groups:
        result, deletions = jackknife(*values.T)
        if "p" not in result.get("rank", {}):
            return {}
        fits.append((len(values), result["rank"]["agreement"], deletions))
    if not fits:
        return {}
    n = sum(m for m, _, _ in fits)
    c = sum(m * u for m, u, _ in fits) / n
    z = np.arctanh(c)
    variances = []
    for m, u, deletions in fits:
        replicates = np.arctanh(c + (m / n) * (deletions - u))
        var = (m - 1) / m * ((replicates - replicates.mean()) ** 2).sum()
        variances.append((var, m - 1))
    total = sum(v for v, _ in variances)
    se = np.sqrt(total)
    df = total**2 / sum(v**2 / d for v, d in variances)
    lo, hi = np.tanh(z + np.array([-1, 1]) * se * t.ppf(0.975, df))
    p = t.sf((z - np.arctanh(0.5)) / se, df)
    return dict(
        n=n,
        rank=dict(
            agreement=float(c), se_z=float(se), df=float(df), lo=float(lo), hi=float(hi), p=float(p)
        ),
    )


def classify(low, high, boundary, last):
    """An interval must fit entirely in one window. Never substitute a midpoint."""
    if not 0 < low <= high:
        raise ValueError("Invalid interval")
    if high <= boundary:
        return "early"
    if boundary < low and high <= last:
        return "late"
    return None


def leg_check(directory):
    """A different site during treatment. Never enter it as maximal calf circumference."""
    sheet = load(directory, "leg").get_sheet_by_name("Original")
    rows = sheet.to_python(skip_empty_area=False)
    # M3, 5 cm distal to the tibial tuberosity. Exclude the last row of means.
    x = np.asarray([row[8:12] for row in rows[2:34]], float)
    if x.shape != (32, 4) or len(rows) != 35:
        raise ValueError("Check the paired leg observations")
    np.testing.assert_allclose(x.mean(axis=0), rows[34][8:12])
    return {side: pool([x[:, i::2]]) for i, side in enumerate(("left", "right"))}


def analyze(directory, boundary, last):
    hands, dominant = readings(directory)
    trials = {key: bilateral(x) for key, x in hands.items()}
    output = {}
    for k in (BEST, SUM):
        source = {key: pool([v[k]]) for key, v in trials.items()}
        windows = {}
        for name, cut, end, period in (
            ("early", boundary, last, "early"),
            ("late", boundary, last, "late"),
            ("all", last, last, "early"),
            ("first14", 14, last, "early"),
            ("after14", 14, last, "late"),
            ("next14", 14, 28, "late"),
        ):
            keys = [s for s, (a, b) in SHORT.items() if classify(a, b, cut, end) == period]
            windows[name] = pool([trials[s][k] for s in keys])
            if windows[name]:
                windows[name].update(
                    minimum_days=min(SHORT[s][0] for s in keys),
                    maximum_days=max(SHORT[s][1] for s in keys),
                )
        output[k] = dict(**windows, studies=source)
    days = dominant[:, 0]
    check = {}
    for name, take in (
        ("early", days <= boundary),
        ("late", (days > boundary) & (days <= last)),
        ("outside", days > last),
    ):
        x = dominant[take]
        if len(x):
            check[name] = dict(
                first_day=int(x[:, 0].min()), last_day=int(x[:, 0].max()), **pool([x[:, 1:]])
            )
    return output, check


def export(directory, dest):
    """Local convenience extract of the two directly matching public retests."""
    hands = matching_hands(directory)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "source",
                "minimum_days",
                "maximum_days",
                "unit",
                "right_1",
                "left_1",
                "right_2",
                "left_2",
                "best_1",
                "best_2",
                "sum_1",
                "sum_2",
            ]
        )
        for key, bounds in SHORT.items():
            values = hands[key]
            scores = bilateral(values)
            unit = "workbook units" if key == "young" else "kgf"
            for x, best, total in zip(values, scores[BEST], scores[SUM], strict=True):
                writer.writerow([FILES[key][1], *bounds, unit, *x.ravel(), *best, *total])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--matching", action="store_true", help="Only the two Step 14 studies")
    parser.add_argument("--export", type=Path)
    args = parser.parse_args()
    for name in SHORT if args.matching else FILES:
        load(args.directory, name, download=args.download)
    if args.export:
        export(args.directory, args.export)
