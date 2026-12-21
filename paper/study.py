"""One set of publication calculations for the paper, equations and examples."""

import math
from statistics import median

from lwc.files import RESULTS, ROOT, read_json
from lwc.score import contribution, evaluate, formula
from lwc.years import scale_for

SIDES = ("men", "women")
# GitHub math argument, chart/table label, and unit. Keep the measured
# ingredients visible in ratios. The urine factor converts mg/L and mg/dL to mg/g.
LABELS = {
    7: (r"\text{Mean systolic blood pressure}", "Systolic pressure", "mmHg"),
    20: (r"\text{Waist circumference}", "Waist", "cm"),
    53: (r"\text{Handgrip strength}", "Hand grip", "kgf"),
    75: (r"\text{Sleep regularity index}", "Sleep regularity", "points"),
    81: (r"\text{Forced expiratory volume in one second}", "FEV1", "L"),
    84: (r"\text{Peak expiratory flow}", "Peak flow", "L/min"),
    85: (r"\text{Fasting plasma glucose}", "Fasting glucose", "mg/dL"),
    87: (r"\text{Glycated hemoglobin}", "HbA1c", "%"),
    106: (r"\text{Red cell distribution width}", "Red cell width, CV", "%"),
    117: (r"\text{Serum cystatin C}", "Cystatin C", "mg/L"),
    118: (
        r"100\,\frac{\text{Urine albumin}}{\text{Urine creatinine}}",
        "Urine albumin / creatinine",
        "mg/g",
    ),
    123: (r"\text{Serum albumin}", "Serum albumin", "g/dL"),
    1125: (r"\text{C-reactive protein}", "C-reactive protein", "mg/L"),
    1801: (r"\text{Mean gum attachment loss}", "Attachment loss", "mm"),
    6641: (
        r"\frac{\text{Handgrip strength}}{\text{Body mass}}",
        "Grip / mass",
        "kgf/kg",
    ),
    7048: (
        r"\frac{\text{Waist circumference}}{\text{Thigh circumference}}",
        "Waist / thigh",
        "ratio",
    ),
    7052: (
        r"\frac{\text{Waist circumference}}{\sqrt{\text{Body mass}}}",
        "Waist / square root of mass",
        "cm/√kg",
    ),
}
# Concise labels used only where a second line would make a chart too busy.
SHORT = {118: "Urine ACR", 106: "RDW", 7052: "Weight-adjusted waist", 1125: "CRP"}


def dataset(stem):
    return read_json(RESULTS / (stem + ".json"))


def term_name(k):
    return SHORT.get(k, LABELS[k][1])


def to_raw(term, z):
    v = term["scale"] * z + term["center"]
    return math.exp(v) if term["log"] else v


def grid(term, n=151, margin=0.75):
    a, b = term["knots"][0], term["knots"][-1]
    lo, hi = term["support"]
    if term["log"]:
        lo, hi = math.log(lo), math.log(hi)
    a = max(a - margin, (lo - term["center"]) / term["scale"])
    b = min(b + margin, (hi - term["center"]) / term["scale"])
    for j in range(n):
        z = a + (b - a) * j / (n - 1)
        x = min(max(to_raw(term, z), term["support"][0]), term["support"][1])
        yield z, x, contribution(term, x)


def value(x, digits=3):
    if x is None:
        return "—"
    if abs(x) < 1e-12:
        return "0"
    if 1e-3 <= abs(x) < 10000:
        dec = max(0, digits - 1 - int(math.floor(math.log10(abs(x)))))
        return f"{x:.{dec}f}".rstrip("0").rstrip(".") if dec else str(round(x))
    return f"{x:.{digits - 1}e}"


def fixed(v, n=3):
    if v is None:
        return "—"
    return f"{v:.{n}f}"


def signed(v, n=3):
    if v is not None and abs(v) < 0.5 * 10 ** (-n):
        return fixed(0.0, n)
    return f"{v:+.{n}f}".replace("-", "−") if v is not None else "—"


def interval(obj, key="c", n=3):
    if obj is None:
        return "—"
    fmt = signed if key == "diff" else fixed
    if obj["lo"] is None:
        return fmt(obj[key], n)
    return f"{fmt(obj[key], n)}  ({fmt(obj['lo'], n)}, {fmt(obj['hi'], n)})"


def hidden_summary(side):
    rows = dataset("hidden-" + side)
    results = {}
    for scheme in ("random", "block"):
        experiments = [r for r in rows if r["kind"] == scheme]
        totals = {"n": len(experiments)}
        for method in ("conditional", "psd", "zero"):
            errors = sorted(abs(r.get(method, 0.0) - r["observed"]) for r in experiments)
            totals[method] = dict(
                mae=sum(errors) / len(errors),
                median=median(errors),
                p90=errors[math.ceil(len(errors) * 0.9) - 1],
                rmse=math.sqrt(sum(y * y for y in errors) / len(errors)),
            )
        results[scheme] = totals
    return results


class Study:
    def __init__(self):
        self.sides = SIDES
        self.screen = dataset("screen")
        self.coverage = dataset("coverage")
        self.screening = dataset("screening")
        self.phases = dataset("phases")
        self.supplement = dataset("supplement")
        self.tuning = dataset("tuning")
        self.reference = dataset("reference")
        self.phase = {(i["sex"], i["metric"]): i for i in self.phases["rows"]}
        self.single = {(i["sex"], i["metric"]): i for i in self.screening["tests"]}
        self.names = {i["metric"]: i["name"] for i in dataset("availability")}
        self.data = {}
        for sex, side in enumerate(SIDES, 1):
            path = dataset("path-primary-" + side)
            checks = dataset("audit-" + side)
            examples = read_json(ROOT / "examples" / (side + ".json"))
            f = formula(side)
            if [i["metric"] for i in f["terms"]] != path["panels"]["small"]["ids"]:
                raise ValueError("Coefficient file does not correspond to selected terms")
            a = checks["audit"]
            scale = scale_for(side)
            demo = evaluate(f, examples)
            demo["years"] = scale(demo["score"])
            tune = next(
                r for r in self.tuning["results"] if r["sex"] == sex and r["family"] == "primary"
            )
            self.data[side] = dict(
                sex=sex,
                path=path,
                checks=checks,
                audit=a,
                later=checks["later"],
                common=dataset("path-common-" + side),
                formula=f,
                baseline=dataset("formula-shared-" + side),
                curves=dataset("curvature-" + side),
                example=examples,
                demo=demo,
                scale=scale,
                reference=self.reference[side],
                factors=dataset("factors-" + side),
                params=tune["smooth"]["setting"],
                hidden=hidden_summary(side),
            )
            for t in f["terms"]:
                if t["metric"] not in LABELS:
                    raise ValueError("Add a quantity label and protocol to the manuscript first")
            if (
                abs(
                    a["all"]["estimates"]["shared"]["c"]
                    - a["budgets"][path["chosen_budget"] - 1]["all"]["estimates"]["small"]["c"]
                )
                > 1e-9
            ):
                raise ValueError("Holdout estimates disagree")

    def __getitem__(self, side):
        return self.data[side]
