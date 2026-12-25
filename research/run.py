"""Run the independent Step 12 screen. No clock imports or fitting entry point."""

import argparse
import hashlib
import time
from pathlib import Path

import numpy as np

from lwc.files import ROOT, read_json, write_json

from .cohort import Study
from .fit import limits
from .search import SEED, search


def stamp():
    return {
        p: hashlib.sha256(
            Path(__file__).with_name(p).read_bytes().replace(b"\r\n", b"\n")
        ).hexdigest()
        for p in (
            "cohort.py",
            "intake.py",
            "fit.py",
            "search.py",
            "permutations.py",
            "refit.c",
            "run.py",
        )
    }


def checkpoint(folder):
    root = folder.resolve()
    if root.is_relative_to(ROOT) and not root.is_relative_to(ROOT / ".artifacts"):
        raise ValueError("Keep development checkpoints outside the published tree")
    source = stamp()
    dest = root / "inputs.json"
    if dest.exists():
        if source != read_json(dest):
            raise ValueError("Checkpoint uses different analytical code")
    else:
        write_json(dest, source)
    return root


def output_path(folder, mode, k, sex):
    if mode != "primary":
        raise ValueError("One pooled screen")
    return folder / mode / f"{k}-{sex}.json"


def analyse(folder, sexes, priority=None, shard=0, shards=1):
    if not 0 <= shard < shards:
        raise ValueError("Invalid shard number")
    path = checkpoint(folder)
    data = Study()
    rows = sorted(data.rows, key=lambda r: (r["metric"] not in (53, 75), r["metric"], r["sex"]))[
        shard::shards
    ]
    rows = [r for r in rows if r["sex"] in sexes and (priority is None or r["metric"] in priority)]
    start = time.monotonic()
    for j, row in enumerate(rows, 1):
        k, sex = row["metric"], row["sex"]
        target = output_path(path, "primary", k, sex)
        if target.is_file():
            saved = read_json(target)
            assert saved["sex"] == sex and saved["metric"] == k
            continue
        f = data.frame(k, sex)
        t0 = time.monotonic()
        kept = {"metric": k, "sex": sex, "mode": "primary"}
        if k == 6636:
            # Check the common signal before sharing the waist/height test.
            ratio = data.frame(31, sex)
            for name in f.__dataclass_fields__:
                if name != "value":
                    assert np.array_equal(getattr(f, name), getattr(ratio, name)), name
            np.testing.assert_allclose(
                f.value, 64 + 12 * (sex - 1) - 20 / ratio.value, atol=1.0e-10, rtol=0
            )
            kept.update(n=len(f), deaths=int(f.died.sum()), shared=31)
        else:
            kept.update(search(f, seed=SEED + 2 * k + sex, save_search=True))
        if "model" in kept:
            t = kept["winning"]["month"]
            cap, observed = limits(f)
            use = cap >= t
            ix = observed >= t
            kept["source_count"] = len(np.unique(f.wave[ix]))
            kept["clinical"] = int(f.clinical[ix].sum())
            kept["insufficient"] = int((~f.delayed & ~use).sum())
            kept["lost"] = int((use & ~ix).sum())
            kept["earlier_excluded"] = int(
                (~use & f.died & (f.time <= t + 1.0e-10) & ~f.delayed).sum()
            )
            kept["age_span"] = [int(np.floor(f.age[ix].min())), int(np.floor(f.age[ix].max()))]
        temp = target.with_suffix(".part")
        write_json(temp, kept)
        temp.replace(target)
        item = kept.get("winning") or {}
        print(
            f"{sex} {j}/{len(rows)} · {k} · {kept.get('tested', 'shared')} months · {item.get('month', '–')} · {kept.get('p', '–')} · {round(time.monotonic() - t0, 1)}s · {round(time.monotonic() - start)}s",
            flush=True,
        )


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("folder", type=Path)
    cli.add_argument("--sex", type=int, choices=(1, 2))
    cli.add_argument("--metrics", nargs="+", type=int)
    cli.add_argument("--shard", type=int, default=0)
    cli.add_argument("--shards", type=int, default=1)
    args = cli.parse_args()
    analyse(args.folder, [args.sex] if args.sex else [1, 2], args.metrics, args.shard, args.shards)
