"""The current equations, worked examples and checks shared by all publications."""

import numpy as np

from lwc.combined import HERE, SEL, SIDES, eligible, grid, instrument, observations, score
from lwc.files import ROOT, read_json, sha256
from research.selection import guide

from .steps import STEPS

STAGES = STEPS[:14] + [
    ("Compare ways to combine the mortality curves", "model"),
    ("Estimate the contributions of missing readings", "missing"),
    ("Put the mortality curves on a common scale", "groups"),
    ("Discount information the curves share", "ranking"),
    ("Find how few readings keep 95% of the gain over chance", "panel"),
    ("Estimate uncertainty from missing readings", "risk-curves"),
    ("Test the equations on people held out of training", "performance"),
    ("Convert the mortality score to years", "years"),
]
METHODS = [
    (1, "Simple average"),
    (12, "Average of observed scores only"),
    (4, "Root mean square"),
    (10, "Average rarity of adverse scores"),
    (3, "Overlap discount alone"),
    (15, "Calibration alone"),
    (16, "Calibration and overlap discount"),
    (2, "Cox regression"),
    (6, "Principal components + Cox"),
    (7, "Multiple factor analysis + Cox"),
    (8, "Elastic net Cox"),
    (9, "Ridge Cox"),
    (11, "Lasso Cox"),
    (14, "Joint pairwise weights"),
    (13, "Jointly refitted curves, same panel"),
    (5, "Prior clock, different panel"),
]
EXAMPLE = dict(
    sbp=122,
    dbp=76,
    pulse=67,
    height=178,
    hip=99,
    arm=32,
    thigh=54,
    triceps=14,
    grip=50,
    other_grip=40,
    fev1=3.5,
    fvc=4.5,
    pef=505,
    response=250,
    a1c=5.4,
    albumin=4.3,
    alp=76,
    b12=410,
    bili=0.6,
    bun=16,
    c_peptide=0.7,
    chloride=103,
    creatinine=0.92,
    crp=1.2,
    ferritin=91,
    folate=26,
    fpg=92,
    ggt=24,
    glucose=104,
    hb=14.8,
    hct=44,
    hcy=10,
    hdl=53,
    insulin=9,
    iron=90,
    lymph_pct=30,
    lymphocytes=1.8,
    phosphorus=3.5,
    platelets=248,
    potassium=4.2,
    rbc=4.9,
    rdw=13.3,
    serum_tg=133,
    tg=115,
    tibc=300,
    total_protein=7,
    urate=5.8,
    urine_albumin=6,
    urine_creatinine=125,
    vitd=72,
    wbc=6,
)
FEMALE = dict(
    arm=28,
    thigh=51,
    grip=31,
    triceps=20,
    fev1=2.65,
    fvc=3.3,
    pef=385,
    creatinine=0.74,
    hb=13.4,
    hct=40,
    rbc=4.46,
    ferritin=52,
    height=165,
    hip=98,
)
DERIVATIONS = {
    118: "100 × urine albumin / urine creatinine",
    129: "100 × serum iron / total iron-binding capacity",
    6628: "Arm circumference − π × triceps skinfold / 10",
    7074: "Best effort of each hand, added together",
    7088: "Hip in cm / (height in metres)¹·⁵ − 18",
    2719: "Fasting triglycerides / 5, below 400 mg/dL only",
}


def example(model):
    values = EXAMPLE if model["side"] == "men" else EXAMPLE | FEMALE
    return {k: values[k] for k in model["fields"]}


def band(v):
    return f"{v['c']:.4f} ({v['lo']:.4f}–{v['hi']:.4f})"


def number(x):
    return f"{float(x):.5g}"


def validate(model, perf, budget, comparison):
    side = model["side"]
    sex = SIDES.index(side) + 1
    from lwc.combined import scale
    from lwc.inputs import bill, ingredients

    scale(model)
    terms = model["terms"]
    calibrated = eligible(side)
    ids = [t["metric"] for t in calibrated]
    for term, recorded in zip(terms, calibrated, strict=True):
        assert all(term[k] == v for k, v in recorded.items())
    assert list(model["fields"]) == list(bill(ids))
    assert sorted(budget["order"]) == sorted(model["fields"])
    assert model["training"] == budget["training"] == sum(perf["waves"].values())
    assert sum(f["people"] for f in budget["folds"]) == model["training"]
    assert all(sorted(f["order"]) == sorted(model["fields"]) for f in budget["folds"])
    counts = [t["calibration_pairs"] for t in terms]
    assert counts == budget["calibration_pairs"]
    for n, pairs in zip(model["measured"], counts, strict=True):
        assert 0 < pairs <= n * (n - 1) // 2
    for fold in budget["folds"]:
        assert all(
            0 < used <= total for used, total in zip(fold["calibration_pairs"], counts, strict=True)
        )
    avg = np.average(
        [f["c"] for f in budget["folds"]], axis=0, weights=[f["mass"] for f in budget["folds"]]
    )
    np.testing.assert_allclose(avg, budget["c"])
    for k, v in budget["targets"].items():
        assert int(np.flatnonzero(avg >= 0.5 + (avg[-1] - 0.5) * int(k) / 100)[0]) + 1 == v
    assert budget["max_multiplier_diff"] < 2e-6
    for key in ("correlation", "overlap"):
        r = np.array(model[key])
        assert r.shape == (len(ids), len(ids)) and np.isfinite(r).all()
        np.testing.assert_allclose(r, r.T, atol=1e-9)
        np.testing.assert_allclose(np.diag(r), 1)
    np.linalg.cholesky(np.array(model["correlation"]))
    d = 1 / (r * r).sum(1)
    for i, (t, w) in enumerate(zip(terms, eligible(side), strict=True)):
        assert all(t[k] == v for k, v in w.items()) and t["multiplier"] > 0
        k = t["metric"]
        assert list(t["inputs"]) == list(ingredients(k))
        np.testing.assert_allclose(
            [t["discount"], t["final_coefficient"]],
            [d[i], d[i] * t["multiplier"] / d.sum()],
            rtol=1e-8,
        )
        x, y = grid(k, sex)
        np.testing.assert_allclose(t["x"], x)
        np.testing.assert_allclose(t["y"], y * t["final_coefficient"])
        assert np.all(np.diff(x) > 0)
    for key in ("audit", "later"):
        a, b = perf[key], comparison[key]
        assert all(a[k] == b[k] for k in ("n", "deaths", "pairs"))
        for method, label in [(16, "score"), (1, "mean"), (15, "calibrated")]:
            np.testing.assert_allclose(
                b["models"][str(method)][:3],
                [a["estimates"][label][j] for j in ("c", "lo", "hi")],
                atol=1e-10,
            )
        assert set(b["models"]) == {str(i) for i, _ in METHODS}
        delta = a["deltas"]["score-calibrated"]
        np.testing.assert_allclose(b["vs_calibrated"], [delta[k] for k in ("diff", "lo", "hi")])
    for p in model["reference"]["worked"]:
        assert abs(18 + sum(p["fractions"]) + p["tail"] - p["years"]) < 0.05
    assert model["reference"]["max_error"] < 0.05


class Clock:
    def __init__(self, side, comparison):
        self.side = side
        self.sexes = side.title()
        self.model = instrument(side)
        self.terms = self.model["terms"]
        self.fields = self.model["fields"]
        self.perf = read_json(HERE / f"performance-{side}.json")
        self.budget = read_json(HERE / f"budget-{side}.json")
        self.comparison = comparison
        validate(self.model, self.perf, self.budget, comparison)
        self.terms_by_id = {t["metric"]: t for t in self.terms}
        self.values = example(self.model)
        self.x = observations(self.model, self.values)
        self.full = score(self.model, self.values)
        self.hand = score(self.model, {"grip": self.values["grip"]})
        self.short = score(
            self.model,
            {k: self.values[k] for k in self.budget["order"][: self.budget["targets"]["95"]]},
        )
        assert self.full["sd"] == 0 and self.full["known"] == len(self.terms)
        self.ref = self.model["reference"]

    def effect(self, k, x):
        t = self.terms_by_id[k]
        return np.interp(x, t["x"], t["y"])

    def raw(self, k, x):
        return self.effect(k, x) / self.terms_by_id[k]["final_coefficient"]

    def contribution(self, k, result):
        return result["contributions"][list(self.terms_by_id).index(k)]


class Study:
    def __init__(self):
        self.selection = read_json(SEL / "results.json")
        self.early = guide.current()
        self.survivors = self.early.survivors
        self.screen = self.early.screen
        self.dna_scale = self.early.dna_scale
        comparison = read_json(HERE / "comparison.json")
        for name in ("results.json", "curves.jsonl"):
            assert sha256(SEL / name) == comparison["source"][name]
        self.m, self.w = self.clocks = [Clock(s, comparison[s]) for s in SIDES]
        self.masks = [
            x for x in read_json(HERE / "masking.json")["coverage"] if x["sample"] == "combined"
        ]
        waves = set().union(*(c.perf["waves"] for c in self.clocks))
        sources = read_json(ROOT / "evidence/cohort_notes.json")["sources"]
        rows = [r for r in sources if waves.intersection(r["waves"])]
        assert waves <= set().union(*(r["waves"] for r in rows))
        self.fitting_waves = len(waves)
        self.country_count = len({r["country"] for r in rows})
        self.survey_count = sum(
            len(waves.intersection(r["waves"])) if r["title"] == "Continuous NHANES" else 1
            for r in rows
        )

    def __getitem__(self, side):
        return {"formula": self.clocks[SIDES.index(side)].model}

    def methods(self):
        for i, name in METHODS:
            yield [name] + [
                f"{c.comparison[k]['models'][str(i)][0]:.4f}"
                for k in ("audit", "later")
                for c in self.clocks
            ]
