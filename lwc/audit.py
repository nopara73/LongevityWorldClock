"""Apply a frozen formula once to internal and later participants.

All transformations, estimates of missing variables, hyperparameters and
coefficients come from development. Ages and outcomes define evaluation pairs.
"""

from dataclasses import dataclass

import numpy as np
import pandas as pd

from .files import RESULTS, read_json, write_json
from .lock import verify
from .masking import metrics, stress
from .observations import agreement, readings
from .score import formula
from .shapes import Training
from .splits import partition, sample
from .tails import tail_audit
from .train import FAMILIES, development, name, pick, serialize
from .uncertainty import summarize


@dataclass
class Model:
    family: str
    sex: int
    shape: Training
    panels: dict
    train: pd.DataFrame

    @classmethod
    def frozen(cls, sex, family):
        report = read_json(RESULTS / f"path-{family}-{name(sex)}.json")
        panels = report["panels"]
        f, x = development()
        f = f[f.sex.eq(sex)]
        keys = panels["full"]["ids"]
        f, x = pick(f, x.loc[f.index], keys, family == "common")
        if len(f) != report["train"]["n"]:
            raise ValueError("Discrepancy in development population")
        shape = Training.fit(f, x, keys)
        if family == "primary":
            curves = read_json(RESULTS / f"curvature-{name(sex)}.json")
            if curves["ids"] != panels["small"]["ids"] or curves["sex"] != sex:
                raise ValueError("Curves do not match the selected panel")
            panels["shared"] = panels["small"]
            panels["small"] = dict(panels["shared"], beta=curves["beta"])
        if family != "sensitivity":
            control = next(
                v
                for v in read_json(RESULTS / "controls.json")["results"]
                if v["family"] == family and v["sex"] == sex
            )
            if control["ids"] != panels["small"]["ids"]:
                raise ValueError("Input mismatch for linear comparators")
            for k in ("plain", "linear"):
                panels["small"][k] = control[k]["beta"]
            form = formula(name(sex), family)
            panel = panels["small"]
            if form["terms"] != serialize(shape, panel["ids"], panel["beta"]):
                raise ArithmeticError("Frozen coefficients differ from the public equation")
            for item in form["terms"]:
                feature = shape.features[keys.index(item["metric"])]
                if not np.allclose(feature.basis.knots, item["knots"], rtol=1.0e-9, atol=1.0e-9):
                    raise ArithmeticError("Knot reconstruction mismatch")
                if not np.allclose(
                    [feature.scale, feature.center], [item["scale"], item["center"]]
                ):
                    raise ArithmeticError("Standardization mismatch")
        return cls(family, sex, shape, panels, f)

    def index(self, part):
        return [self.shape.keys.index(k) for k in self.panels[part]["ids"]]

    def scores(self, t, part="small"):
        m = self.panels[part]
        ix = self.index(part)
        return dict(
            smooth=t.smooth[:, self.shape.indices(ix)] @ m["beta"],
            linear=t.linear[:, ix] @ m["linear"],
            plain=t.plain[:, ix] @ m["plain"],
        )

    def evaluate(self, t):
        small = self.scores(t)
        full = self.scores(t, "full")
        result = dict(
            small=small["smooth"],
            full=full["smooth"],
            linear=small["linear"],
            plain=small["plain"],
            full_linear=full["linear"],
            full_plain=full["plain"],
        )
        if "shared" in self.panels:
            result["shared"] = self.scores(t, "shared")["smooth"]
        return result


def extent(model, t, raw):
    bills = {}
    for key in ("small", "full"):
        m = model.panels[key]
        sub = t.observed[:, model.index(key)]
        count = sub.sum(axis=1)
        bills[key] = dict(
            n=len(raw),
            terms=len(m["ids"]),
            fields=len(m["fields"]),
            complete=int(sub.all(axis=1).sum()),
            unmeasured=int((count == 0).sum()),
            missing_fraction=float(1.0 - sub.mean()),
            raw_missing_fraction=float(raw[m["fields"]].isna().to_numpy().mean()),
            per_term=dict(zip(m["ids"], sub.sum(axis=0).astype(int).tolist(), strict=True)),
        )
    return bills


def apply(sex, models, split, universe, raw, values, signs):
    main = models["primary"]
    selector = partition(universe).eq(split) & universe.sex.eq(sex) & universe.dead.notna()
    valid = values[main.shape.keys].notna().any(axis=1)
    frame = universe[selector & valid].copy()
    x = values.loc[frame.index]
    source = raw.loc[frame.index]
    if len(main.train.index.intersection(frame.index)):
        raise ValueError("Development data in evaluation")
    t = main.shape.transform(x)
    pred = main.evaluate(t)
    mean = main.shape.transform(x, mode="mean")
    alt = main.shape.transform(x, mode="adjusted")
    pred["marginal"] = main.scores(mean)["smooth"]
    pred["age_correlations"] = main.scores(alt)["smooth"]
    other = models["sensitivity"]
    if main.shape.keys != other.shape.keys:
        raise ValueError("Missingness sensitivity uses different variables")
    pred["unprotected"] = other.scores(t)["smooth"]
    pred["unprotected_full"] = other.scores(t, "full")["smooth"]
    result = dict(
        partition=split,
        excluded_no_inputs=int((selector & ~valid).sum()),
        coverage=extent(main, t, source),
        all=summarize(frame, universe, pred),
    )
    result["sensitivity_coverage"] = extent(other, t, source)
    idx = main.index("small")
    complete = t.observed[:, idx].all(axis=1)
    supported = complete & ~t.outside[:, idx].any(axis=1)
    result["verified"] = agreement(formula(name(sex)), x, source, pred["small"])
    if result["verified"]["verified"] != supported.sum():
        raise ValueError("Incorrect public support boundary")
    subset = {k: pred[k] for k in ("small", "shared", "full", "linear", "plain")}
    result["measured"] = summarize(frame, universe, subset, mask=complete)
    result["in_support"] = summarize(frame, universe, subset, mask=supported)
    result["unweighted"] = summarize(frame, universe, subset, weighted=False)
    tail = np.zeros(len(x), dtype=bool)
    for j in idx:
        a, b = main.shape.features[j].basis.knots[[0, -1]]
        tail |= (t.raw_z[:, j] < a) | (t.raw_z[:, j] > b)
    result["tail_pairs"] = summarize(frame, universe, subset, tail=tail)
    result["measured_tail_pairs"] = summarize(frame, universe, subset, mask=complete, tail=tail)
    result["people_with_tail"] = int(tail.sum())
    result["extremes"] = tail_audit(main, frame, universe, t, pred)
    result["landmark"] = {}
    for m in (24, 60):
        result["landmark"][str(m)] = summarize(
            frame, universe, subset, mask=frame.months.gt(m).to_numpy()
        )
    result["age"] = {
        str(a): summarize(frame, universe, subset, mask=frame.age.between(a, a + 19).to_numpy())
        for a in (20, 40, 60)
    }
    result["period"] = {
        c: summarize(frame, universe, subset, mask=frame.wave.eq(c).to_numpy())
        for c in frame.wave.unique()
    }
    result["one_test"] = metrics(main, frame, universe, t, signs)
    routes = read_json(RESULTS / f"path-primary-{name(sex)}.json")
    budget_rows = []
    for step in routes["development_path"]:
        cols = [main.shape.keys.index(j) for j in step["ids"]]
        score = t.smooth[:, main.shape.indices(cols)] @ step["beta"]
        real = t.observed[:, cols].all(axis=1)
        safe = real & ~t.outside[:, cols].any(axis=1)
        both = dict(small=score, full=pred["full"])
        if step["budget"] == routes["thresholds"]["90"]:
            result["matched_ninety"] = summarize(
                frame, universe, {"small": pred["small"], "ninety": score}, mask=complete & real
            )
        budget_rows.append(
            dict(
                budget=step["budget"],
                n_fields=len(step["fields"]),
                fraction_missing=float(1 - t.observed[:, cols].mean()),
                n_supported=int(safe.sum()),
                all=summarize(frame, universe, both),
                measured=summarize(frame, universe, both, mask=real),
            )
        )
    result["budgets"] = budget_rows
    result["masked"] = stress(main, frame, universe, t, pred["small"])
    # Common-family estimates are evaluated only where all of its tests were measured.
    core = models["common"]
    obs = x[core.shape.keys].notna().all(axis=1).to_numpy()
    base = core.shape.transform(x)
    core_scores = core.evaluate(base)
    core_scores["primary"] = pred["small"]
    core_scores["primary_full"] = pred["full"]
    result["common"] = summarize(frame, universe, core_scores, mask=obs)
    result["both_measured"] = summarize(frame, universe, core_scores, mask=obs & supported)
    ck = core.index("small")
    core_ready = base.observed[:, ck].all(axis=1) & ~base.outside[:, ck].any(axis=1)
    result["common_verified"] = agreement(
        formula(name(sex), "common"), x, source, core_scores["small"]
    )
    result["common_small"] = summarize(
        frame, universe, {k: core_scores[k] for k in ("small", "linear", "plain")}, mask=core_ready
    )
    return result


def audit(sex):
    verify()
    universe, x, _ = sample("coverage", joint=True)
    raw = readings(universe, x)
    models = {family: Model.frozen(sex, family) for family in FAMILIES}
    tests = read_json(RESULTS / "screening.json")["tests"]
    signs = {r["metric"]: r["sign"] for r in tests if r["sex"] == sex}
    result = {}
    for split in ("audit", "later"):
        out = apply(sex, models, split, universe, raw, x, signs)
        print(
            sex,
            split,
            out["all"]["n"],
            out["measured"]["n"],
            out["all"]["estimates"]["small"]["c"],
            flush=True,
        )
        result[split] = out
    write_json(RESULTS / f"audit-{name(sex)}.json", result)


if __name__ == "__main__":
    for s in (1, 2):
        audit(s)
