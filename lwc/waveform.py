"""Build the resting ECG measurements, then check timing on an annotated series.

This module cannot see mortality outcomes. Only signal identifiers and rhythm
eligibility enter extraction. INCART has no role in panel fitting.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from .files import RESULTS, write_json
from .pulse import complexes, features, signals, window
from .source import CACHE, RAW

# MIT labels for beat events. Metadata, blocked beats and rhythm annotations
# are not heartbeats. Accept only N for the reference normal-to-normal test.
BEATS = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 25, 30, 34, 35, 38, 41}
METRICS = (13, 718, 6462, 6463, 6465, 6466, 7113)


def reference(path):
    """Decode INCART WFDB binary annotations, preserving native integer time."""
    words = np.fromfile(path, dtype="<u2")
    j = time = 0
    output = []
    while j < len(words):
        block = int(words[j])
        j += 1
        if block == 0:
            break
        kind, n = divmod(block, 1024)
        if kind == 59:
            skip = (int(words[j]) << 16) + int(words[j + 1])
            time += skip if skip < 2**31 else skip - 2**32
            j += 2
        elif kind == 63:
            j += (n + 1) // 2
        elif kind < 59:
            time += n
            if kind in BEATS:
                output.append((time, kind))
    ans = np.asarray(output)
    if not len(ans) or np.diff(ans[:, 0]).min() < 0:
        raise ValueError("INCART time order")
    return ans


def matches(ref, est, radius=0.10):
    """One-to-one matches. Unmatched detections count even on rejected strips."""
    i = j = 0
    count = 0
    while i < len(ref) and j < len(est):
        if ref[i] < est[j] - radius:
            i += 1
        elif est[j] < ref[i] - radius:
            j += 1
        else:
            count += 1
            i += 1
            j += 1
    return count


def benchmark(code):
    ann = reference(RAW / (code + ".atr"))
    out = []
    for start in range(0, 1800, 300):
        y, fs = signals(RAW, code, start, 300, (0, 7, 10))
        sel = ann[(ann[:, 0] >= start * fs) & (ann[:, 0] < (start + 300) * fs)]
        t = sel[:, 0] / fs - start
        # INCART records are ambulatory. This check tests timing and cleaning,
        # and cannot establish that the physiological context is transferable.
        peaks = complexes(y, fs)
        got = features(peaks)
        use = (t, sel[:, 1] == 1)
        known = features(use)
        est = peaks[0] if peaks is not None else np.array([])
        out.append((len(t), len(est), matches(t, est), known, got))
    return out


def extract(code):
    # The specified segment is minutes 5 to 10. The next segment is an audit
    # of sensitivity to that choice. It never fills in a failed segment.
    return window(RAW, code), window(RAW, code, 600)


def agreement(pairs):
    result = {}
    for k in METRICS:
        data = [(a[k], b[k]) for a, b in pairs if a and b and k in a and k in b]
        if len(data) < 2:
            result[str(k)] = {"n": len(data)}
            continue
        x, y = np.array(data).T
        diff = y - x
        result[str(k)] = dict(
            n=len(x),
            bias=float(np.median(diff)),
            mad=float(np.median(abs(diff))),
            p90=float(np.quantile(abs(diff), 0.9)),
            rho=float(pd.Series(x).corr(pd.Series(y), method="spearman")),
        )
    return result


def eligible():
    x = pd.read_csv(
        RAW / "music-subject-info.csv",
        sep=";",
        encoding="latin1",
        usecols=["Patient ID", "Hig-resolution ECG available", "ECG rhythm "],
    )
    codes = x[x["Hig-resolution ECG available"].eq(1) & x["ECG rhythm "].eq(0)]["Patient ID"]
    if (
        not codes.is_unique
        or not codes.str.fullmatch(r"P[0-9]{4}").all()
        or not all((RAW / f"{code}_H.hea").is_file() for code in codes)
    ):
        raise ValueError("MUSIC ECG links do not reconcile")
    return list(codes)


def summarize(rows):
    n, a, tp = np.sum([t[:3] for t in rows], axis=0).tolist()
    return dict(
        reference_beats=n,
        detected=a,
        tp=tp,
        sensitivity=tp / n,
        ppv=tp / a,
        windows=len(rows),
        reported=sum(t[4] is not None for t in rows),
        reference_windows=sum(t[3] is not None for t in rows),
        agreements=agreement([r[3:] for r in rows]),
    )


def run(workers):
    codes = eligible()
    with ProcessPoolExecutor(max_workers=workers) as pool:
        bench = [r for sub in pool.map(benchmark, [f"I{i:02d}" for i in range(1, 76)]) for r in sub]
        results = list(pool.map(extract, codes))
    measures = pd.DataFrame([v or {} for v, b in results], index=codes, columns=list(METRICS))
    measures.columns = measures.columns.astype(str)
    CACHE.mkdir(exist_ok=True, parents=True)
    measures.to_parquet(CACHE / "music.parquet")
    write_json(
        RESULTS / "ecg.json",
        dict(
            incart=summarize(bench),
            music=dict(
                eligible=len(codes), retained=measures.count().to_dict(), repeat=agreement(results)
            ),
        ),
    )
    print(
        f"Inspected {len(bench)} reference segments. MUSIC {measures['13'].count()}/{len(codes)} usable."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=3)
    run(**vars(parser.parse_args()))
