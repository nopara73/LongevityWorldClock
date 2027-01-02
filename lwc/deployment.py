"""After selection, refit the reconstruction on exactly the final equations' inputs."""

import argparse
from pathlib import Path

import numpy as np

from studies.reconstruction.clock import Reconstruction
from studies.reconstruction.database import materialize
from studies.reconstruction.export import export_fit
from studies.reconstruction.unified import ingredients, scope
from studies.variation.step14 import INPUT_IDS

from .combined_study import save
from .files import read_json
from .inputs import bill
from .production import recorded


def restrict(p, v, fit):
    """Drop ineligible columns before deciding membership, missingness or ranks."""
    keys = [k for k, b in zip(fit["metrics"], fit["coefficients"], strict=True) if b > 0]
    if not keys or not np.isfinite(fit["coefficients"]).all() or min(fit["coefficients"]) < 0:
        raise ValueError("Invalid equation")
    allowed = {INPUT_IDS[name] for name in bill(keys)}
    if not set(ingredients(keys)) <= allowed:
        raise ValueError("Unapproved reconstruction input")
    values = v.loc[:, scope(keys)]
    if not p.index.equals(values.index):
        raise ValueError("Misaligned observations")
    keep = values[list(allowed)].notna().any(axis=1)
    return p.loc[keep], values.loc[keep], keys


def projection(fit):
    """Do not recalibrate, recompute discounts or renormalize after freezing."""
    active = np.flatnonzero(np.asarray(fit["coefficients"]) > 0)

    def cut(v):
        return np.asarray(v)[active].tolist()

    return {
        **{
            k: cut(fit[k])
            for k in (
                "metrics",
                "coefficients",
                "multipliers",
                "stability",
                "base_coefficients",
                "individual_coefficients",
            )
        },
        "discount": cut(1 / (np.asarray(fit["overlap"]) ** 2).sum(1)),
        "constraint": {"score_weights": cut(fit["constraint"]["score_weights"])},
        "spread": {"factors": cut(fit["spread"]["factors"])},
    }


def panel(db, out, sex):
    fit = read_json(out / f"calibration-{sex}.json")
    p, v, keys = recorded(db, sex)
    if keys != fit["metrics"]:
        raise ValueError("Selection changed")
    return restrict(p, v, fit)


def build(db, selection, out, sex):
    out.mkdir(exist_ok=True, parents=True)
    path = out / f"calibration-{sex}.json"
    if path.exists():
        raise ValueError("Use a fresh deployment directory")
    path.write_bytes((selection / path.name).read_bytes())
    fit = read_json(path)
    save(out / f"fit-{sex}.json", projection(fit))
    p, v, keys = panel(db, out, sex)
    print("Permitted", sex, len(keys), len(v.columns), len(p), flush=True)
    engine = Reconstruction.fit(p, v, keys, out / f"mixture-{sex}.npz")
    if engine.model.columns != ingredients(keys):
        raise ValueError("Mismatch in reconstructed inputs")
    summary, coverage = materialize(p, v, keys, out / f"private-{sex}", reconstruction=engine)
    summary.to_csv(out / f"people-{sex}.csv", index=False)
    coverage.to_csv(out / f"grid-{sex}.csv", index=False)
    export_fit(p, v, keys, out, sex)
    print("Deployment reconstruction ready", sex, flush=True)


def check(db, out, sex, stage):
    from studies.reconstruction.scoring import predict_panel

    from .clock_results import reference_panel, reveal_panel, validate_panel
    from .visit_audit import run
    from .visit_scores import prepare

    p, v, keys = panel(db, out, sex)
    fit = read_json(out / f"fit-{sex}.json")
    if fit != projection(read_json(out / f"calibration-{sex}.json")) or fit["metrics"] != keys:
        raise ValueError("Changed selection weights")
    if stage == "visits":
        reference_panel(p, v, keys, out, sex)
        prepare(out, sex, p, v, keys, {k: fit[k] for k in ("metrics", "base_coefficients")})
        run(db, out, sex, panel=(p, v, keys))
    elif stage == "results":
        validate_panel(p, v, keys, out, sex, deployed=True)
        for sample in ("masked", "offline"):
            reveal_panel(p, v, keys, out, sex, sample)
    else:
        for sample in ("later", "audit") if stage == "test" else ("masked", "offline"):
            predict_panel(p, v, keys, out, sex, sample)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("db", type=Path)
    parser.add_argument("selection", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("sex", type=int, choices=[1, 2])
    parser.add_argument(
        "stage", choices=["build", "test", "masks", "visits", "results"], nargs="?", default="build"
    )
    args = parser.parse_args()
    if args.stage == "build":
        build(args.db, args.selection, args.out, args.sex)
    else:
        check(args.db, args.out, args.sex, args.stage)
