"""Estimate a constrained smooth at each estimable Step 12 winning month."""

import argparse
import hashlib
import json
import time
from pathlib import Path

from lwc.files import read_json, write_json

from .cohort import Study
from .curves import summary
from .run import checkpoint, output_path
from .search import SEED, collect, winner


def source():
    return {
        name: hashlib.sha256(
            Path(__file__).with_name(name).read_bytes().replace(b"\r\n", b"\n")
        ).hexdigest()
        for name in ("curves.py", "smoothing.py", "estimate.py")
    }


def binding(r):
    """Only the observed fit enters the smoother. Verify it against the full search."""
    target = {k: r[k] for k in ("metric", "sex", "seed", "winning", "model")}
    body = json.dumps(target, sort_keys=True, allow_nan=False, separators=(",", ":")).encode()
    return hashlib.sha256(body).hexdigest()


def observed(data, k, s):
    """Optional early fit while the permutation search runs. Never supplies a p-value."""
    f = data.frame(k, s)
    rows, _ = collect(f)
    if not rows:
        return {}
    w = max(rows, key=lambda x: x["stat"])
    _, fit = winner(f, w["month"])
    return dict(metric=k, sex=s, seed=SEED + 2 * k + s, winning=w, model=fit.details)


def result(work, k, s, raw):
    z = read_json(work / "estimates" / f"{k}-{s}.json")
    if z["search"] != binding(raw) or z["code"] != source():
        raise ValueError(f"Stale fitted curve for {k}/{s}")
    return z["curve"]


def extend(work, k, s, r):
    if not r.get("model"):
        return
    m = r["model"]
    c = result(work, k, s, r)
    w = r["winning"]
    # Keep the auxiliary regression information with the monthly score.
    m["screen"] = {key: m.pop(key) for key in ("coef", "covariance", "sse")}
    for field in ("partial", "r2"):
        m["screen"][field] = w[field]
        w[field] = c[field]
    m["sse"] = c["sse"]
    m["smooth"] = c


def estimate(work, partial=False, metrics=None, shard=0, shards=1, early=False):
    if not 0 <= shard < shards:
        raise ValueError("Invalid shard number")
    work = checkpoint(work)
    dest = work / "estimates"
    dest.mkdir(parents=True, exist_ok=True)
    data = Study()
    rows = sorted(data.rows, key=lambda r: (r["metric"], r["sex"]))[shard::shards]
    start = time.monotonic()
    sig = source()
    for r in rows:
        k, s = r["metric"], r["sex"]
        if metrics and k not in metrics:
            continue
        path = output_path(work, "primary", k, s)
        if k == 6636:  # one shared test with waist-to-height ratio
            continue
        if partial and not path.exists():
            continue
        target = dest / path.name
        if early and not path.exists() and target.exists():
            if read_json(target)["code"] != sig:
                raise ValueError(f"Stale curve for {k}/{s}")
            continue
        raw = observed(data, k, s) if early and not path.exists() else read_json(path)
        if not raw.get("model"):
            continue
        if target.exists():
            result(work, k, s, raw)
            continue
        tic = time.monotonic()
        try:
            c = summary(data.frame(k, s), raw)
        except Exception as exc:
            raise RuntimeError(f"Failed fit for {k}/{s}") from exc
        if sig != source():
            raise ValueError("Curve code changed during estimation")
        out = dict(
            metric=k, sex=s, search=binding(raw), month=raw["winning"]["month"], code=sig, curve=c
        )
        temp = target.with_suffix(".part")
        write_json(temp, out)
        temp.replace(target)
        print(
            k,
            s,
            c["knots"],
            c["penalty"],
            c["turn"],
            round(time.monotonic() - tic, 2),
            round(time.monotonic() - start),
            flush=True,
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--partial", action="store_true")
    parser.add_argument(
        "--early", action="store_true", help="Fit observed curves while waiting for permutations"
    )
    parser.add_argument("--metrics", nargs="+", type=int)
    parser.add_argument("--shard", type=int, default=0)
    parser.add_argument("--shards", type=int, default=1)
    opts = parser.parse_args()
    estimate(opts.folder, opts.partial, opts.metrics, opts.shard, opts.shards, opts.early)
