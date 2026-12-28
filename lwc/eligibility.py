"""Intersect each sex’s Step 13 list with repeatability before learning anything jointly."""

from .files import RESULTS, ROOT, read_json, sha256, write_json
from .inputs import REPLACED, bill, panel_ids
from .medical import connected
from .reconstruct import masking_domains
from .splits import sample

SCREEN = ROOT / "research" / "results" / "screening.json"
REPEATS = ROOT / "studies" / "variation" / "step14.jsonl"


def projection():
    from studies.variation import prediction_report, step14

    data = step14.load(REPEATS)
    reliable = step14.selected(data)
    if read_json(REPEATS.with_name("retained-14.json")) != prediction_report.retained(data):
        raise ValueError("Published Step 14 list differs from the repeatability decisions")
    source = read_json(SCREEN)["tests"]
    if {t["metric"] for t in source if t["pass13"]} != {r["metric"] for r in data["rows"]}:
        raise ValueError("Repeatability must cover the full Step 13 union")
    seen = set()
    tests = []
    for r in source:
        key = (r["metric"], r["sex"])
        if key in seen or r["pass13"] and not r["predicts"]:
            raise ValueError(f"Invalid screening record {key}")
        seen.add(key)
        # A pooled pass can remove a test from either list, never add a
        # measurement to a sex in which the association did not qualify.
        tests.append(
            {
                "metric": key[0],
                "sex": key[1],
                "pass13": r["pass13"],
                "pass": r["pass13"] and key[0] in reliable,
            }
        )
    return tests


def build():
    tests = projection()
    frame, x, _ = sample("development", joint=True)
    # A later or isolated examination can pass the single-test screen without
    # providing simultaneous measurements for estimating the joint model.
    for row in tests:
        if row["pass"]:
            k = row["metric"]
            n = int(x.loc[frame.sex.eq(row["sex"]), k].count()) if k in x else 0
            row.update(observed=n, separate=n < 2)
    overlap = connected(tests, frame, x)
    for part in overlap:
        sex = part["sex"]
        part["unpaired"] = [
            r["metric"] for r in tests if r["sex"] == sex and r["pass"] and r["observed"] < 2
        ]
        part["equivalent"] = [
            [k, rep]
            for k, (rep, _) in REPLACED.items()
            if rep in part["main"]
            and any(t["sex"] == sex and t["metric"] == k and t["pass"] for t in tests)
        ]
        print(
            sex,
            len(part["main"]),
            "joint candidates",
            part["separate"],
            part["unpaired"],
            part["equivalent"],
            flush=True,
        )
        assert panel_ids(tests, sex) == part["main"]
        masking_domains(part["main"])
    write_json(
        RESULTS / "eligibility.json",
        dict(screen=sha256(SCREEN), repeatability=sha256(REPEATS), tests=tests, overlap=overlap),
    )


def checked_gate():
    """Check the exact frozen register before training and again at release."""
    gate = read_json(RESULTS / "eligibility.json")
    if sha256(SCREEN) != gate["screen"]:
        raise ValueError("Screen and joint input register differ")
    if sha256(REPEATS) != gate.get("repeatability"):
        raise ValueError("Step 14 and joint input register differ")
    rows = projection()
    if [r["sex"] for r in gate["overlap"]] != [1, 2]:
        raise ValueError("Missing or duplicate model population")
    for source, row in zip(rows, gate["tests"], strict=True):
        if not source.items() <= row.items():
            raise ValueError("A joint candidate differs from the Step 13 and 14 decisions")
    for part in gate["overlap"]:
        if panel_ids(gate["tests"], part["sex"]) != part["main"]:
            raise ValueError("The eligible set differs from the measured network")
    return gate


def verify_search(path, expected):
    """Check every candidate budget, even those absent from the published formula."""
    from .splits import N_FOLDS

    if path["panels"]["full"]["ids"] != expected:
        raise ValueError("Training used the wrong candidate set")
    allowed = set(expected)

    def check(panel):
        terms = panel["ids"]
        if not terms or len(set(terms)) != len(terms) or not set(terms) <= allowed:
            raise ValueError("Invalid or unscreened term in the panel search")
        if panel["fields"] != bill(terms):
            raise ValueError("A selected panel has undeclared formula inputs")

    for panel in path["panels"].values():
        check(panel)
    budgets = range(1, len(bill(expected)) + 1)
    if [r["budget"] for r in path["curve"]] != list(budgets):
        raise ValueError("Incomplete measurement budgets")
    for curve, final in zip(path["curve"], path["development_path"], strict=True):
        if len(curve["folds"]) != N_FOLDS:
            raise ValueError("A training fold is missing")
        for panel in [final, *curve["folds"]]:
            check(panel)
            if panel["budget"] != curve["budget"] or len(panel["fields"]) > curve["budget"]:
                raise ValueError("Panel does not respect its measurement budget")
    chosen = path["chosen_budget"]
    if (
        chosen not in budgets
        or path["panels"]["small"]["ids"] != path["development_path"][chosen - 1]["ids"]
    ):
        raise ValueError("Published terms differ from the selected budget")


def check_term(term):
    """Check the released coefficients independently of the training basis."""
    import math

    left, right = term["outward"]
    values = [left, right, term["taper"], term["scale"], *term["knots"], *term["heights"]]
    if (
        not all(map(math.isfinite, values))
        or len(term["knots"]) != len(term["heights"])
        or len(term["pieces"]) + 1 != len(term["knots"])
    ):
        raise ValueError("Incomplete term")
    if min(left, right) < 0 or term["taper"] <= 0 or term["scale"] <= 0:
        raise ValueError("Invalid tail or measurement scale")
    knots = term["knots"]
    slopes = [-left]
    for j, (a, b, c, d) in enumerate(term["pieces"]):
        width = knots[j + 1] - knots[j]
        last = ((a * width + b) * width + c) * width + d
        if (
            not all(map(math.isfinite, (a, b, c, d)))
            or width <= 0
            or abs(d - term["heights"][j]) > 1e-9
            or abs(last - term["heights"][j + 1]) > 1e-9
        ):
            raise ValueError("Discontinuous clock term")
        if abs(c - slopes[-1]) > 1e-9:
            raise ValueError("Discontinuous derivative")
        # A derivative is quadratic on each interval. Between its two
        # endpoints and any interior vertex it cannot change sign twice.
        if a and 0 < (z := -b / (3 * a)) < width:
            slopes.append((3 * a * z + 2 * b) * z + c)
        slopes.append((3 * a * width + 2 * b) * width + c)
    if abs(slopes[-1] - right) > 1e-9 or not all(map(math.isfinite, slopes)):
        raise ValueError("Invalid boundary derivative")
    rising = False
    for value in slopes:
        if value > 1e-10:
            rising = True
        elif value < -1e-10 and rising:
            raise ValueError(f"Term {term['metric']} turns back down")


def verify():
    gate = checked_gate()
    for part in gate["overlap"]:
        sex = part["sex"]
        masking_domains(part["main"])
        for family in ("primary", "sensitivity", "common"):
            name = "men" if sex == 1 else "women"
            path = read_json(RESULTS / f"path-{family}-{name}.json")
            panels = path["panels"]
            expected = part["main"]
            if family == "common":
                from .train import COMMON

                expected = [k for k in expected if k in COMMON]
            verify_search(path, expected)
            if family != "sensitivity":
                labels = ("primary", "shared") if family == "primary" else ("common",)
                for label in labels:
                    model = read_json(RESULTS / f"formula-{label}-{name}.json")
                    for term in model["terms"]:
                        check_term(term)
                    if [t["metric"] for t in model["terms"]] != panels["small"]["ids"] or model[
                        "fields"
                    ] != panels["small"]["fields"]:
                        raise ValueError(f"Unscreened formula inputs in {label} {name}")


if __name__ == "__main__":
    build()
