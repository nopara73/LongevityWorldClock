"""Numerical inputs to each clock calculation. Keep release labels out of these keys."""

from . import curvature, inputs, preparation, train
from .dependencies import array, definitions, digest, method, runtime, table
from .files import EVIDENCE, RESULTS, ROOT, read_json
from .source import WAVES
from .splits import folds, partition

SIDES = (1, 2)
COLUMNS = "sex wave age exam_age weight".split()
ENDPOINT = "entry_months months dead".split()
DESIGN = "stratum psu".split()


def data(frame, names):
    return table(frame[[c for c in names if c in frame]])


def result(label, s=None):
    suffix = "-" + train.name(s) if s is not None else ""
    return read_json(RESULTS / (label + suffix + ".json"))


def identities(tests, s):
    return sorted(t["metric"] for t in tests if t["pass"] and t["sex"] == s)


def specifications(keys, specs):
    return [
        [k, specs[k], [[field, inputs.FIELDS[field][1]] for field in inputs.ingredients(k)]]
        for k in keys
    ]


def algorithms():
    """Methods which actually consume each projection, including shared numerical helpers."""
    base = ("lwc/rank", "lwc/incidence", "lwc/balance")
    geometry = (
        "lwc/age:quantiles",
        "lwc/shapes",
        "lwc/reconstruct:pairwise project near complete mfa age_basis fit_trends detrend Geometry predict",
    )
    sets = ("lwc/inputs:bill ingredients",)
    losses = (
        "lwc/accelerate",
        "lwc/risk_loss.c",
        "lwc/fit:bounds conditional_loss quadratic solve contrasts Learner.build",
        "lwc/train:prepare",
        *geometry,
        *base,
    )
    nonlinear = (*losses, "lwc/fit:Learner.smooth")
    score = (
        "lwc/score:formula input_limits contribution evaluate score",
        "lwc/inputs:compute lorentz conut report_troponin FI_BOUNDS",
        *sets,
    )
    frozen = (*geometry, "lwc/audit:Model", "lwc/train:serialize", "lwc/rank:weights")
    scale = (
        *frozen,
        *score,
        "lwc/reference_map",
        "lwc/reference_draws",
        "lwc/reference_ci",
        "lwc/years",
        "lwc/reference_checks",
    )
    stages = {
        "entry": ("lwc/medical:connected", "lwc/eligibility:build", "lwc/inputs:panel_ids"),
        "adjustment": ("lwc/balance", "lwc/incidence", "lwc/train:freeze_adjustment"),
        "tuning": (*nonlinear, "lwc/fit:Learner.linear", "lwc/train:tune_one tune"),
        "geometry": (
            *geometry,
            "lwc/train:diagnostics recover_diagnostics",
            "lwc/reconstruct:hidden_edges masking_domains",
            "lwc/rank:weights",
        ),
        "search": (*nonlinear, *sets, "lwc/fit:Learner.search", "lwc/train:develop_one"),
        "selection": (
            *losses,
            *sets,
            "lwc/fit:Learner.linear BUDGET_TARGET",
            "lwc/train:summarize serialize finalize select replay_path",
        ),
        "linear": (*losses, "lwc/fit:Learner.linear", "lwc/controls:controls run"),
        "curves": (
            *nonlinear,
            "lwc/train:serialize",
            "lwc/curvature:zones comparisons menu tune_fold validate choose raw describe refit run BANDS",
        ),
        "audit": (
            *frozen,
            *base,
            *score,
            "lwc/audit:extent apply audit",
            "lwc/tails",
            "lwc/curvature:describe raw",
            "lwc/observations:agreement",
            "lwc/masking",
            "lwc/uncertainty",
            "lwc/reconstruct:masking_domains",
        ),
        "participation": (
            *frozen,
            *nonlinear,
            *sets,
            "lwc/participation",
            "lwc/reference_checks:measured_subset",
        ),
        "reference": (
            *scale,
            "lwc/reference:study scored_frame distribution compare_scales READINGS describe smoothing_comparison build",
        ),
        "example": (*score, "lwc/reference:worked_profile refresh"),
        "survival": (
            *base,
            *frozen,
            "lwc/reference:check_all_pairs scored_frame check_survival survival_checks",
        ),
        "interpretation": (
            *frozen,
            "lwc/interpretation",
            "lwc/reference:distribution scored_frame",
            "lwc/reference_ci:multipliers RESAMPLES",
            "lwc/years",
        ),
        "age": (*base, *frozen, "lwc/age_checks"),
    }
    return {step: digest([runtime(), method(*modules)]) for step, modules in stages.items()}


def upstream(tests, specs):
    """Material needed to check the decisions and code with no private data in CI."""
    approved = [identities(tests, s) for s in SIDES]
    return dict(
        methods=algorithms(),
        register=digest(
            [
                approved,
                [specifications(ids, specs) for ids in approved],
                [
                    [k, rep]
                    for k, (rep, _) in inputs.REPLACED.items()
                    if any(k in ids for ids in approved)
                ],
            ]
        ),
        settings=digest(
            [
                train.N_FOLDS,
                train.GRID,
                train.STRENGTHS,
                train.FAMILIES,
                sorted(train.COMMON),
                curvature.MULTIPLIERS,
            ]
        ),
        data=method(
            "lwc/splits",
            "lwc/observations:readings ecg_heart_rate",
            "lwc/reference:extra_ages exact_older_ages",
            "lwc/clinical:single_exam",
            "lwc/age:linkage",
        ),
        roles=digest(cohort_roles()),
        examples=digest([read_json(ROOT / "examples" / (train.name(s) + ".json")) for s in SIDES]),
    )


def design(frame):
    return table(frame[["wave", *DESIGN]].drop_duplicates().reset_index(drop=True))


def gate_key(frame, values, tests):
    replacements = {k: v[0] for k, v in inputs.REPLACED.items()}
    rows = []
    for s in SIDES:
        ids = identities(tests, s)
        rows.append(
            [
                s,
                [(k, replacements.get(k)) for k in ids],
                table(values.loc[frame.sex.eq(s)].reindex(columns=ids).notna()),
            ]
        )
    return rows


class Development:
    def __init__(self, tests):
        self.specs = definitions()
        self.tests = tests
        self.frame, self.values = train.development()
        self.blocks = {}

    def block(self, s, common):
        if (s, common) in self.blocks:
            return self.blocks[s, common]
        keys = inputs.panel_ids(self.tests, s)
        if common:
            keys = [k for k in keys if k in train.COMMON]
        ix = self.frame.sex.eq(s)
        f, x = train.pick(self.frame[ix], self.values[ix], keys, common)
        # Geometry is fitted on the eligible columns. No death order or choice
        # of smoothing parameter enters it.
        geometry = digest([s, specifications(keys, self.specs), data(f, COLUMNS), table(x)])
        endpoint = data(f, COLUMNS + ENDPOINT)
        self.blocks[s, common] = dict(geometry=geometry, followup=endpoint, folds=array(folds(f)))
        return self.blocks[s, common]

    def job(self, s, family):
        return [family, self.block(s, family == "common"), train.N_FOLDS]

    def selection(self, s, family):
        chosen = train.setting(s, family)
        return [self.job(s, family), [chosen[k]["setting"] for k in ("smooth", "linear", "plain")]]

    def control(self, s, family):
        panel = result("path-" + family, s)["panels"]["small"]
        return [self.job(s, family), panel["ids"], train.STRENGTHS]

    def curves(self, s):
        return [self.job(s, "primary"), curvature.menu(s), result("formula-shared", s)]


def evaluation(sex):
    """Quantities compared to the audit when checking coverage or age adjustment."""
    return {
        split: [
            sample["all"]["n"],
            sample["all"]["deaths"],
            sample["all"]["pairs"],
            sample["all"]["estimates"]["small"]["c"],
        ]
        for split, sample in result("audit", sex).items()
    }


def cohort_roles():
    notes = read_json(EVIDENCE / "cohort_notes.json")
    return [
        sorted(notes["previous_fit"]),
        sorted(
            (w, row["country"], row["clinical"]) for row in notes["sources"] for w in row["waves"]
        ),
    ]


def margin_inputs(s, keys):
    # The boundary surveys are read from raw records, outside the training table.
    # A changed unrelated download need not change the young or old reference.
    source = preparation.sources()
    return digest(
        [
            s,
            keys,
            method(
                *preparation.PROTOCOLS,
                "lwc/reference:extra_ages exact_older_ages",
                "lwc/years:FLOOR PROJECT_FROM",
            ),
            [
                (k, h)
                for k, h in source.items()
                if k.endswith(".xpt")
                or k.startswith(("III_", "NHANES_", "nh3ecg", "LDLcalc", "lab2"))
            ],
        ]
    )


def time_inputs(s):
    return result("age-adjustment")[str(s)]


def procedure(s, family, controls):
    side = result("path-" + family, s)
    panels = {}
    for key, v in side["panels"].items():
        panels[key] = {part: v[part] for part in ("ids", "beta", "linear", "plain")}
    if family != "sensitivity":
        item = next(c for c in controls if c["sex"] == s and c["family"] == family)
        for kind in ("linear", "plain"):
            panels["small"][kind] = item[kind]["beta"]
    if family == "primary":
        panels["shared"] = panels["small"]
        panels["small"] = dict(panels["small"], beta=result("curvature", s)["beta"])
    return panels


class Validation:
    """Only instantiated after the candidate coefficients have been frozen."""

    def __init__(self, dev):
        from .measure import load
        from .observations import readings
        from .reference_draws import MASS, THIGH
        from .splits import joint_source, mortality_records

        self.dev = dev
        self.f, self.x, _ = joint_source(*load())
        self.all = self.f[mortality_records(self.f)]
        self.values = self.x.loc[self.all.index]
        self.part = partition(self.all)
        self.units = design(self.all)
        self.keys = {s: inputs.panel_ids(dev.tests, s) for s in SIDES}
        self.union = sorted({MASS, THIGH}.union(*self.keys.values()))
        self.raw = readings(self.all, self.values)
        self.controls = result("controls")["results"]
        self._margin = None
        self.testing = {}

    def holdout(self, s):
        if s in self.testing:
            return self.testing[s]
        ix = self.all.sex.eq(s) & self.part.ne("development")
        self.testing[s] = [
            data(self.all[ix], COLUMNS + ENDPOINT + DESIGN),
            array(self.part[ix]),
            table(self.values.loc[ix, self.keys[s]]),
            time_inputs(s),
        ]
        return self.testing[s]

    def audit(self, s):
        ix = self.all.sex.eq(s) & self.part.ne("development")
        path = result("path-primary", s)
        budgets = [
            [v["budget"], v["ids"], v["beta"], len(v["fields"])] for v in path["development_path"]
        ]
        models = {family: procedure(s, family, self.controls) for family in train.FAMILIES}
        fields = inputs.bill(self.keys[s])
        return [
            self.holdout(s),
            self.units,
            models,
            table(self.raw.loc[ix, fields]),
            path["thresholds"]["90"],
            budgets,
            [self.dev.block(s, c)["geometry"] for c in (True, False)],
        ]

    def participation(self, s):
        f = self.f[self.f.sex.eq(s)]
        final = result("curvature", s)
        approved = identities(self.dev.tests, s)
        models = procedure(s, "primary", self.controls)
        return [
            data(f, COLUMNS + ENDPOINT + DESIGN),
            table(self.x.loc[f.index].reindex(columns=approved)),
            sorted([k, inputs.REPLACED[k]] for k in approved if k in inputs.REPLACED),
            self.dev.job(s, "primary"),
            final["alpha"],
            [v["rho"] for v in final["settings"]],
            [models[k]["beta"] for k in ("small", "full")],
            final["ids"],
            train.setting(s, "primary")["smooth"]["setting"],
            time_inputs(s),
            evaluation(s),
            cohort_roles(),
        ]

    def age(self, s):
        return [
            self.holdout(s),
            self.dev.job(s, "primary"),
            evaluation(s),
            data(self.dev.frame[self.dev.frame.sex.eq(s)], ["wave", "age", "exam_age", *DESIGN]),
            result("curvature", s)["beta"],
            result("curvature", s)["ids"],
        ]

    def boundary(self, s, prior):
        """Refresh age-edge values if the raw surveys changed. Hash the resulting projection."""
        from .reference import extra_ages
        from .reference_draws import MASS, THIGH

        columns = sorted({MASS, THIGH}.union(self.keys[s]))
        ix = self.all.wave.isin(WAVES) & self.all.sex.eq(s)
        key = digest([margin_inputs(s, columns), array(self.all.index[ix])])
        if prior.get("inputs") == key and all(k in prior for k in ("values", "outcome", "units")):
            return prior
        if self._margin is None:
            self._margin = extra_ages(self.union)
        edge, values, height = self._margin
        take = edge.sex.eq(s)
        heights = height.loc[self.all.index[ix].append(edge.index[take])]
        return dict(
            inputs=key,
            values=digest(
                [
                    data(edge[take], COLUMNS + DESIGN),
                    table(values.loc[take, columns]),
                    table(heights.to_frame()),
                ]
            ),
            outcome=data(edge[take], ENDPOINT),
            units=design(edge),
        )

    def population(self, s, margin):
        from .reference_draws import MASS, THIGH, WAIST, WAIST_HEIGHT

        us = self.all.sex.eq(s) & self.all.wave.isin(WAVES)
        cols = sorted({MASS, THIGH}.union(self.keys[s]))
        limits = None
        if {MASS, WAIST, WAIST_HEIGHT} <= set(self.union):
            train_rows = self.dev.frame.sex.eq(s) & self.dev.values[self.keys[s]].notna().any(
                axis=1
            )
            limits = table(self.dev.values.loc[train_rows, [MASS, WAIST, WAIST_HEIGHT]])
        return [
            self.dev.block(s, False)["geometry"],
            result("formula-primary", s),
            limits,
            data(self.all[us], COLUMNS + DESIGN),
            array(self.part[us]),
            table(self.values.loc[us, cols]),
            margin["values"],
        ]

    def survival(self, s, margin):
        us = self.all.wave.isin(WAVES)
        return [
            self.holdout(s),
            evaluation(s),
            data(self.all[us & self.all.sex.eq(s)], ENDPOINT),
            design(self.all[us]),
            margin["outcome"],
            margin["units"],
        ]

    def interpretation(self, s, margin):
        from .interpretation import exam_status

        status = table(exam_status().to_frame()) if s == 2 else None
        return [self.population(s, margin), result("years", s), status]
