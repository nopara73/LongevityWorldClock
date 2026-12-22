"""One set of publication calculations for the paper, equations and examples."""

import math
from statistics import median

from lwc.files import RESULTS, ROOT, lines, read_json
from lwc.names import LABELS as LABELS
from lwc.score import contribution, evaluate, formula
from lwc.years import scale_for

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
                label = "US · previous samples" if key in previous else "US · added samples"
            count = groups.setdefault(label, {s: dict(n=0, share=0.0) for s in SIDES})[side]
            count["n"] += row["n"]
            count["share"] += row["share"]
        if not math.isclose(sum(v[side]["share"] for v in groups.values()), 1):
            raise ValueError(f"Check training pair weights for {side}")
    return groups


class Study:
    def __init__(self):
        self.sides = SIDES
        self.screen = dataset("screen")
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
        self.survey_count = len(
            set().union(*(self.participation[v]["sources"]["development"] for v in SIDES))
        )
        self.linked = sum(t["linked"] for t in self.coverage["waves"])
        self.deaths = sum(t["deaths"] for t in self.coverage["waves"])
        self.screening = dataset("screening")
        self.phases = dataset("phases")
        self.supplement = dataset("supplement")
        self.tuning = dataset("tuning")
        self.reference = dataset("reference")
        self.comparison = read_json(ROOT / "provenance" / "access-comparison.json")
        self.changes = read_json(ROOT / "provenance" / "screening-revision.json")
        self.behavior = self.changes["study"]
        self.revision = read_json(ROOT / "provenance" / "revision-comparison.json")
        self.exposures = self.changes["behavior"]["dose"]
        if (
            self.revision["prior"] != self.behavior["edition"]
            or self.revision["prior_lock"] != self.behavior["lock"]
        ):
            raise ValueError("The screening and score comparisons refer to different releases")
        self.phase = {(i["sex"], i["metric"]): i for i in self.phases["rows"]}
        self.survivors = [
            *self.screen["rounds"],
            *(self.phases["summary"][f"r{i}"]["either"] for i in range(8, 11)),
            self.screening["summary"]["either"],
        ]
        self.new_reviews = sorted(set(self.screen["ids"]) - set(self.behavior["reviewed"]))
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

    def n_inputs(self, side):
        return len(self[side]["formula"]["fields"])

    def __getitem__(self, side):
        return self.data[side]
