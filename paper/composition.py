"""The current equations, worked examples and checks shared by all publications."""

import numpy as np

from lwc.combined import HERE, SEL, SIDES, eligible, grid, instrument, observations, score
from lwc.files import ROOT, read_json, sha256
from research.selection import guide

from .steps import SCREEN_STEPS

STAGES = SCREEN_STEPS + [
    ("Eliminate biomarkers that undermine clock repeatability", "finalists"),
    ("Compare ways to combine the mortality curves", "model"),
    ("Estimate the contributions of missing readings", "missing"),
    ("Put the mortality curves on a common scale", "groups"),
    ("Discount information the curves share", "ranking"),
    ("Optimize the clock for repeatability", "stability"),
    ("Distribute influence across biomarkers", "influence"),
    ("Estimate uncertainty from missing readings", "risk-curves"),
    ("Test the equations on people held out of training", "performance"),
    ("Convert the mortality score to years", "years"),
]
METHODS = [
    (1, "Simple average"),
    (12, "Average of observed scores only"),
    (4, "Root mean square"),
    (3, "Overlap discount alone"),
    (15, "Calibration alone"),
    (17, "Calibration and overlap discount"),
    (18, "Individual repeatability weights"),
    (19, "Repeatability in years"),
    (16, "Distributed influence"),
]
EXAMPLE = dict(
    sbp=122,
    sodium=140,
    bicarb=25,
    calcium=9.4,
    alt=22,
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
    tg=115,  # Used only when replaying the archived women’s comparator.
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
}


def example(model):
    values = EXAMPLE if model["side"] == "men" else EXAMPLE | FEMALE
    return {k: values[k] for k in model["fields"]}


def band(v):
    return f"{v['c']:.4f} ({v['lo']:.4f}–{v['hi']:.4f})"


def number(x):
    return f"{float(x):.5g}"


def validate(model, perf, calibration, comparison):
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
    active = [t["metric"] for t in terms if t["final_coefficient"] > 0]
    assert perf["metrics"] == active
    assert model["fields"] == model["score_fields"] == bill(active)
    assert model["ignored_fields"] == sorted(set(bill(ids)) - set(bill(active)))
    assert model["training"] == calibration["training"] == sum(perf["waves"].values())
    assert sum(f["people"] for f in calibration["folds"]) == model["training"]
    counts = [t["calibration_pairs"] for t in terms]
    assert counts == calibration["calibration_pairs"]
    for n, pairs in zip(model["measured"], counts, strict=True):
        assert 0 < pairs <= n * (n - 1) // 2
    for fold in calibration["folds"]:
        assert all(
            0 < used <= total for used, total in zip(fold["calibration_pairs"], counts, strict=True)
        )
    for row in [calibration, *calibration["folds"]]:
        mat = np.asarray(row["overlap"])
        n = np.asarray(row["overlap_counts"])
        assert np.array_equal(n, n.T) and n.min() >= 0
        assert mat.shape == n.shape == (len(ids), len(ids))
        shares = 1 / (mat * mat).sum(1)
        assert [r["metric"] for r in row["retests"]] == ids
        rs = np.asarray([r["all"]["r"] for r in row["retests"]], float)
        positive = np.maximum(0, np.where(np.isfinite(rs), rs, np.nanmedian(rs)))
        np.testing.assert_allclose(positive, row["repeatability"])
        np.testing.assert_allclose(positive.mean(), row["scale_r"])
        np.testing.assert_allclose(
            row.get("individual_coefficients", row["coefficients"]),
            shares * np.asarray(row["multipliers"]) / shares.sum() * positive / positive.mean(),
        )
        np.testing.assert_allclose(
            row["base_coefficients"], shares * np.array(row["multipliers"]) / shares.sum()
        )
    factors = np.asarray(calibration["stability"])
    assert np.isfinite(factors).all() and factors.min() >= 0
    np.testing.assert_allclose(factors.mean(), 1)
    bounds = calibration["constraint"]
    assert bounds["achieved"] >= bounds["target"]
    assert bounds["optimized"] <= bounds["original"]
    np.testing.assert_array_equal(factors, [t["stability_factor"] for t in terms])
    spread = calibration["spread"]
    final = np.asarray(spread["factors"])
    assert np.isfinite(final).all() and final.min() >= 0 and not final[factors == 0].any()
    np.testing.assert_allclose(final.mean(), 1)
    assert spread["before"]["c_index"] == bounds["achieved"]
    assert bounds["target"] == bounds["score_constraint"]["achieved"]
    assert bounds["spread"] >= bounds["spread_target"]
    for field, benchmark in (("rms_years", "optimized"), ("between_years", "spread")):
        np.testing.assert_allclose(spread["before"][field], bounds[benchmark], rtol=0, atol=1e-8)
    assert spread["after"]["signed_gap"] >= spread["before"]["signed_gap"]
    assert spread["after"]["rms_years"] <= spread["before"]["rms_years"]
    assert spread["after"]["between_years"] >= spread["before"]["between_years"]
    assert spread["after"]["objective"] <= spread["before"]["objective"]
    np.testing.assert_array_equal(final, [t["spread_factor"] for t in terms])
    np.testing.assert_array_equal(spread["measured_gaps"], [t["mean_gap"] for t in terms])
    assert np.all(np.array(spread["measured"]) >= model["measured"])
    np.testing.assert_array_equal(spread["measured"], [t["gap_count"] for t in terms])
    for phase, f in (("before", factors), ("after", final)):
        influence = np.asarray(spread["measured_gaps"]) * f / spread[phase]["rms_gap"]
        np.testing.assert_allclose(influence, [t["influence_" + phase] for t in terms])
        np.testing.assert_allclose(influence @ influence, spread[phase]["objective"])
    np.testing.assert_allclose(
        calibration["coefficients"], np.asarray(calibration["base_coefficients"]) * final
    )
    np.testing.assert_array_equal(
        calibration["coefficients"], [t["final_coefficient"] for t in terms]
    )
    assert model["score_fields"] == bill(t["metric"] for t in terms if t["final_coefficient"] > 0)
    np.testing.assert_allclose(model["overlap"], calibration["overlap"])
    fit = model["reconstruction"]
    from studies.reconstruction.unified import ingredients as latent
    from studies.variation.step14 import INPUT_IDS

    assert fit["columns"] == latent(active) == [INPUT_IDS[k] for k in fit["fields"]]
    assert set(fit["fields"]) <= set(model["fields"])
    assert len(fit["probability"]) == (3 if sex == 1 else 5)
    np.testing.assert_allclose(sum(fit["probability"]), 1)
    np.linalg.cholesky(np.array(fit["covariance"]))
    assert fit["steps"] == 16 and fit["nodes"] == 128
    for key in ("overlap",):
        r = np.array(model[key])
        assert r.shape == (len(ids), len(ids)) and np.isfinite(r).all()
        np.testing.assert_allclose(r, r.T, atol=1e-9)
        np.testing.assert_allclose(np.diag(r), 1)
    d = 1 / (r * r).sum(1)
    for i, (t, w) in enumerate(zip(terms, eligible(side), strict=True)):
        assert all(t[k] == v for k, v in w.items()) and t["multiplier"] > 0
        k = t["metric"]
        assert list(t["inputs"]) == list(ingredients(k))
        np.testing.assert_allclose(
            [t["discount"], t["final_coefficient"]],
            [d[i], d[i] * t["multiplier"] * t["spread_factor"] / d.sum()],
            rtol=1e-8,
        )
        x, y = grid(k, sex)
        np.testing.assert_allclose(t["x"], x)
        np.testing.assert_allclose(t["y"], y * t["final_coefficient"])
        assert np.all(np.diff(x) > 0)
    for key in ("audit", "later"):
        a, b = perf[key], comparison[key]
        assert all(a[k] == b[k] for k in ("n", "deaths", "pairs"))
        for method, label in [
            (16, "score"),
            (19, "year_stability"),
            (1, "mean"),
            (15, "calibrated"),
        ]:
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
        self.direct = [t for t in self.terms if t["final_coefficient"] > 0]
        self.direct_fields = self.model["score_fields"]
        self.formula = dict(terms=self.direct, fields=self.direct_fields)
        self.visits = read_json(HERE / f"visits-{side}.json")
        assert self.visits["metrics"] == [t["metric"] for t in self.direct]
        self.perf = read_json(HERE / f"performance-{side}.json")
        calibration = read_json(HERE / f"calibration-{side}.json")
        self.constraint = calibration["constraint"]
        self.spread = calibration["spread"]
        self.comparison = comparison
        self.overlap_counts = np.asarray(calibration["overlap_counts"])
        validate(self.model, self.perf, calibration, comparison)
        self.terms_by_id = {t["metric"]: t for t in self.terms}
        self.values = example(self.model)
        self.x = observations(self.model, self.values)
        self.full = score(self.model, self.values)
        self.spot = score(self.model, {"urine_albumin": 15.0})
        assert self.full["sd"] == 0 and self.full["known"] == len(self.direct)
        self.ref = self.model["reference"]

    def effect(self, k, x):
        t = self.terms_by_id[k]
        return np.interp(x, t["x"], t["y"])

    def raw(self, k, x):
        return np.interp(x, *grid(k, SIDES.index(self.side) + 1))

    def contribution(self, k, result):
        return result["contributions"][list(self.terms_by_id).index(k)]


class Study:
    def __init__(self):
        self.selection = read_json(SEL / "results.json")
        self.early = guide.current()
        self.finalists = read_json(HERE / "finalists.json")
        self.step15 = self.finalists["repeatability"]
        self.survivors = [*self.early.survivors, self.step15["count"][2]]
        self.screen = self.early.screen
        self.dna_scale = self.early.dna_scale
        comparison = read_json(HERE / "comparison.json")
        for name in ("results.json", "curves.jsonl"):
            assert sha256(SEL / name) == comparison["source"][name]
        self.m, self.w = self.clocks = [Clock(s, comparison[s]) for s in SIDES]
        self.offline = [
            x for x in read_json(HERE / "masking.json")["coverage"] if x["sample"] == "offline"
        ]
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
        return {"formula": self.clocks[SIDES.index(side)].formula}

    def methods(self):
        for i, name in METHODS:
            yield [name] + [
                f"{c.comparison[k]['models'][str(i)][0]:.4f}"
                for k in ("audit", "later")
                for c in self.clocks
            ]
