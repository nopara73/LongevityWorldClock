"""One set of publication calculations for the paper, equations and examples."""

import math
from statistics import median

from lwc.files import RESULTS, ROOT, lines, read_json, sha256
from lwc.score import contribution, evaluate, formula
from lwc.years import scale_for

from .labels import FIELDS
from .labels import LABELS as LABELS
from .steps import NUMBER

SIDES = ("men", "women")
# Concise labels used only where a second line would make a chart too busy.
SHORT = {135: "ESR", 118: "Urine ACR", 106: "RDW", 7052: "Weight-adjusted waist", 1125: "CRP"}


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


def ranking_summary(reference):
    """Explain rounding separately from reversals of the underlying ranking."""
    checks = [r for side in SIDES for r in reference[side]["all_pairs"].values()]
    if not all(
        r["changed"] == r["resolved_ties"] and r["max_resolved_gap"] < 1e-12 for r in checks
    ):
        raise ValueError("Check precision of the age ranking")
    pairs = sum(r["pairs"] for r in checks)
    resolved = sum(r["resolved_ties"] for r in checks)
    rounded = sum(r["rounded_ties"] for r in checks)
    note = ""
    if resolved:
        note = f" At 12 decimal places, conversion separated {resolved:,} tied " + (
            "pair." if resolved == 1 else "pairs."
        )
    return (
        f"Converting scores to years never reversed the order of the {pairs:,} pairs "
        f"in the two test samples.{note} Rounding ages to one decimal created {rounded:,} ties."
    )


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


def training_mix(participation, previous):
    """How much weight in the training comparisons came from each source group?"""
    groups = {}
    for side in SIDES:
        train = participation[side]["sources"]["development"]
        for key, row in train.items():
            label = row["country"]
            if label == "United States":
                label = "NHANES III & 1999–2014" if key in previous else "Other US studies"
            count = groups.setdefault(label, {s: dict(n=0, share=0.0) for s in SIDES})[side]
            count["n"] += row["n"]
            count["share"] += row["share"]
        if not math.isclose(sum(v[side]["share"] for v in groups.values()), 1):
            raise ValueError(f"Check training pair weights for {side}")
    return groups


def label_cohorts(cohorts, participation):
    """Distinguish screening cohorts from waves used to fit the published clocks."""
    development = [participation[side]["sources"]["development"] for side in SIDES]
    screened = {wave for groups in development for wave in groups}
    contributing = {w for groups in development for w, group in groups.items() if group["n"]}
    for row in cohorts:
        if screened.intersection(row["waves"]) and not contributing.intersection(row["waves"]):
            row["role"] = "Individual screening only"
    return contributing


class Study:
    def __init__(self):
        self.sides = SIDES
        from lwc.eligibility import verify
        from research.records import released
        from studies.variation import prediction_report, step14

        verify()
        self.evidence = released()
        self.repeats = self.evidence.repeats
        self.retest = {r["metric"]: r for r in self.repeats["rows"]}
        if set(self.retest) != self.evidence.set(13, 1) | self.evidence.set(13, 2):
            raise ValueError("Step 14 must cover the union of both Step 13 lists")
        self.repeat_counts = prediction_report.counts(self.repeats["rows"])
        self.screen = self.evidence.early.screen
        self.catalogue = self.evidence.early.catalogue
        self.screen["ids"] = sorted(r["metric"] for r in self.evidence.early.availability)
        self.catalogue_additions = sum(
            r.get("origin") in ("Catalogue comparison", "Family review") and "family" not in r
            for r in lines("inventory")
        )
        access = lines("access")
        self.review_titles = read_json(ROOT / "provenance" / "review-titles.json")
        self.history = read_json(ROOT / "provenance" / "screen-history.json")
        if (
            len(access) != self.history["counts"]["behavior"]
            or sum(r["allow"] for r in access) != self.history["counts"]["access"]
        ):
            raise ValueError("Historic access totals disagree with the archived decisions")
        # Catalogue scale only. A genotype and a methylation fraction are different
        # readings even at the same locus. Neither count enters a screening denominator.
        self.catalogues = read_json(ROOT / "provenance" / "comparison-sources.json")
        self.variant_ids = self.catalogues["families"]["inventory"]["100001"]
        self.cpg_sites = 28_200_000  # Approximate hg19 count, inventory family 100005.
        self.dna_scale = f"{(self.variant_ids + self.cpg_sites) / 1e9:.1f} billion"
        self.source_count = len(read_json(ROOT / "evidence" / "files.json"))
        self.coverage = dataset("coverage")
        notes = read_json(ROOT / "evidence" / "cohort_notes.json")
        self.cohorts = notes["sources"]
        self.participation = dataset("participation")
        self.training_mix = training_mix(self.participation, notes["previous_fit"])
        # A study can contribute several matching strata. Only independent survey
        # cycles get their own count. Determine actual roles from participation.
        contributing = label_cohorts(self.cohorts, self.participation)
        fit_sources = [row for row in self.cohorts if contributing.intersection(row["waves"])]
        self.fitting_waves = len(contributing)
        self.fitting_studies = len(fit_sources)
        self.survey_count = sum(
            len(contributing.intersection(row["waves"]))
            if row["title"] == "Continuous NHANES"
            else 1
            for row in fit_sources
        )
        self.country_count = len({row["country"] for row in fit_sources})
        self.linked = sum(t["linked"] for t in self.coverage["waves"])
        self.deaths = sum(t["deaths"] for t in self.coverage["waves"])
        self.availability = self.evidence.early.availability
        self.screening = self.evidence.study
        kept = step14.selected(self.repeats)
        self.eligible = {s: self.evidence.set(13, i) & kept for i, s in enumerate(SIDES, 1)}
        a, b = (self.eligible[s] for s in SIDES)
        if kept != a | b or len(kept) != self.repeat_counts["retain"]:
            raise ValueError("Step 14 candidates and reader disagree")
        self.sex_counts = {
            **self.evidence.early.sex_counts,
            "r13": dict(men=len(a), women=len(b), both=len(a & b), either=len(kept)),
        }
        cited = {
            review["reference"]
            for m in self.catalogue["metrics"].values()
            if (review := m["decisions"].get(9)) and review.get("reference")
        }
        self.review_titles = {url: self.review_titles[url] for url in sorted(cited)}
        self.methods = dataset("methods")
        self.editions = read_json(ROOT / "provenance" / "edition-comparison.json")
        self.source_check = read_json(ROOT / "provenance" / "source-check.json")
        self.decision_history = read_json(ROOT / "provenance" / "decision-history.json")
        self.ecg = dataset("ecg")
        self.age_checks = dataset("age-checks")
        self.tuning = dataset("tuning")
        self.reference = dataset("reference")
        self.limits = dataset("interpretation")
        if self.limits["years_lock"] != sha256(RESULTS / "years-lock.json"):
            raise ValueError("Subgroup checks do not match the released equations and years")
        self.comparison = read_json(ROOT / "provenance" / "access-comparison.json")
        self.changes = read_json(ROOT / "provenance" / "screening-revision.json")
        self.behavior = self.changes["study"]
        self.revision = read_json(ROOT / "provenance" / "revision-comparison.json")
        from lwc.catalogue import POSITION

        # A quoted example may have left before the step that discusses it.
        self.first_exclusion = {
            k: r["exit"] + 1 for k, r in self.catalogue["metrics"].items() if r["exit"] is not None
        }
        pos = POSITION["behavior"]
        decisions = {
            k: m["decisions"][pos]
            for k, m in self.catalogue["metrics"].items()
            if pos in m["decisions"]
        }
        self.entered_volition = set(decisions)
        self.passed_volition = {k for k, v in decisions.items() if v["allow"]}
        self.incidental = sorted(
            k for k, v in decisions.items() if v.get("exposure") == "incidental"
        )
        self.exposures = sorted(k for k, v in decisions.items() if v.get("exposure") == "chosen")
        if any(not decisions[k]["allow"] for k in self.incidental) or any(
            decisions[k]["allow"] for k in self.exposures
        ):
            raise ValueError("Step 6 exposure views conflict with decisions")
        if (
            self.revision["prior"] != self.behavior["edition"]
            or self.revision["prior_lock"] != self.behavior["lock"]
        ):
            raise ValueError("The screening and score comparisons refer to different releases")
        self.survivors = [*self.screen["rounds"], *(r["either"] for r in self.sex_counts.values())]
        self.new_reviews = sorted(
            set(self.screen["ids"]) - set(self.editions["baseline"]["reviewed"])
        )
        self.single = {(i["sex"], i["metric"]): i for i in self.screening["tests"]}
        self.names = {k: m["name"] for k, m in self.catalogue["metrics"].items()}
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

    @property
    def highlights(self):
        """Keep the complete sex-specific losses one click away in the reader."""
        from research.records import probability, why_no_estimate

        blocks = {}
        for slug in ("screen", "direction", "panel"):
            step = NUMBER[slug]
            rows = []
            for sex, s in enumerate(SIDES, 1):
                term = {t["metric"] for t in self[s]["formula"]["terms"]}
                keys = self[s]["path"]["panels"]["full"]["ids"]
                if slug == "panel":
                    drop = set(keys) - term
                else:
                    drop = self.evidence.set(step - 1, sex) - self.evidence.set(step, sex)
                for k in sorted(drop, key=lambda k: self.names[k].casefold()):
                    t = self.single[sex, k]
                    if step == 12:
                        note = (
                            why_no_estimate(t)
                            if t["p"] is None
                            else f"After testing durations and biomarkers, q = {probability(t['q'])}."
                        )
                    elif step == 13:
                        note = t["decision"]
                    else:
                        from lwc.inputs import bill

                        extra = [
                            FIELDS[f][0] for f in bill([k]) if f not in self[s]["formula"]["fields"]
                        ]
                        note = (
                            (
                                "Outside the selected budget. Additional readings needed include "
                                + ", ".join(extra)
                                + "."
                            )
                            if extra
                            else "Available from the selected readings but absent from the panel."
                        )
                    rows.append(
                        dict(name=self.names[k], group=s.title(), reason=note, path=f"test/{k}/{s}")
                    )
            blocks[slug] = dict(
                title="Outside the selected panel" if slug == "panel" else "Painful losses",
                rows=rows,
            )
        return blocks

    def least_observed(self, side):
        """Fewest direct observations among terms used for personal scoring."""
        terms = self[side]["formula"]["terms"]
        source = self.participation[side]["candidates"]
        k = min((t["metric"] for t in terms), key=lambda k: (source[str(k)]["n"], k))
        return k, source[str(k)]["n"], self.single[self[side]["sex"], k]

    def n_inputs(self, side):
        return len(self[side]["formula"]["fields"])

    def __getitem__(self, side):
        return self.data[side]
