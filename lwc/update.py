"""Incremental clock development in an isolated replica created by lwc.reproduce.

An integrity hash authenticates a particular file. A separate key describes the
calculation. Rebuild the locks even when all model outputs can be carried forward.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor

from . import (
    age_checks,
    audit,
    controls,
    curvature,
    eligibility,
    fingerprints,
    interpretation,
    lock,
    participation,
    preparation,
    reference,
    train,
)
from .dependencies import definitions, digest, method, optional, write_atomic
from .files import RESULTS, ROOT, read_json, sha256, write_json
from .fingerprints import SIDES, identities, result
from .preparation import RECEIPT
from .train import FAMILIES, name

BOTH = [(s, f) for s in SIDES for f in FAMILIES]
LINEAR = [(s, f) for s in SIDES for f in ("primary", "common")]


def outputs():
    return {p.name: sha256(p) for p in sorted(RESULTS.glob("*.json"))}


def signed(record):
    return dict(record, check=digest(record))


def valid(record):
    data = dict(record)
    return data.pop("check", None) == digest(data)


def previous():
    prior = optional(RECEIPT)
    return prior if valid(prior) else {}


def verify(*, publication=True):
    """Public verification needs the published receipts and equations, never participants."""
    from studies.variation import refresh

    refresh.verify()
    lock.verify()
    lock.verify_reference()
    eligibility.verify()
    record = previous()
    if not record or record.get("outputs") != outputs():
        raise ValueError(
            "Missing or changed clock outputs. Verify the candidate before publishing."
        )
    current = fingerprints.upstream(eligibility.projection(), definitions())
    if current != record["public"] or preparation.specification() != record["preparation"]:
        raise ValueError(
            "Numerical methods, protocols or effective candidates changed. Update the affected steps."
        )
    if record["repeatability"] != sha256(refresh.RECEIPT):
        raise ValueError("Repeatability receipt changed. Refresh provenance.")
    expected = {str(k) for k in result("screen")["ids"]}
    if set(record["availability"]) != expected:
        raise ValueError("Linkage evidence does not cover the full population.")
    if result("interpretation")["years_lock"] != sha256(RESULTS / "years-lock.json"):
        raise ValueError("Illustrations and years are from different releases.")
    if publication:
        comparison = ROOT / "provenance" / "scale-comparison.json"
        if (
            record.get("comparison_inputs") != comparison_key(record["stages"])
            or not comparison.is_file()
            or record.get("comparison") != sha256(comparison)
        ):
            raise ValueError("Check the paired edition comparison before publication.")
    print("Verified dependencies and output hashes through conversion to years.", flush=True)


def regroup(items):
    return {(r["sex"], r["family"]): r for r in items}


def selection_files(s, f):
    out = ["selection", f"path-{f}-{name(s)}"]
    if f == "primary":
        out.append(f"formula-shared-{name(s)}")
    if f == "common":
        out.append(f"formula-common-{name(s)}")
    return out


def rebind_gate(old, projected):
    """Only overlap and observed counts can transfer. Always publish the new decisions."""
    prior = {(r["sex"], r["metric"]): r for r in old["tests"] if r["pass"]}
    now = {(r["sex"], r["metric"]) for r in projected if r["pass"]}
    if now != set(prior):
        raise ValueError("Eligible identities differ")
    for r in projected:
        if r["pass"]:
            item = prior[r["sex"], r["metric"]]
            r.update(observed=item["observed"], separate=item["separate"])
    return dict(
        screen=sha256(eligibility.SCREEN),
        repeatability=sha256(eligibility.REPEATS),
        tests=projected,
        overlap=old["overlap"],
    )


def comparison_key(stages):
    """Check the paired edition comparison independently of the enclosing release locks."""
    from .compare_readings import repeat_data

    meta, tests = repeat_data(ROOT)
    sets = [
        (r["metric"], r["sex"], r["predicts"], r["pass13"])
        for r in read_json(eligibility.SCREEN)["tests"]
    ]
    primary = [k for k in stages if k.startswith("audit/")]
    return digest(
        [
            sorted(sets),
            sorted(tests.items()),
            meta,
            [stages[k] for k in sorted(primary)],
            [result("years", s) for s in SIDES],
            [result("formula-primary", s) for s in SIDES],
            [result("reference")[name(s)]["synthetic"] for s in SIDES],
            [identities(result("eligibility")["tests"], s) for s in SIDES],
            method("lwc/compare_readings", "lwc/compare_access:previous"),
        ]
    )


def refresh_comparison(prior, current):
    """Do not relabel old numerical comparisons as new evidence."""
    path = ROOT / "provenance" / "scale-comparison.json"
    if (
        not path.exists()
        or not prior.get("comparison")
        or current != prior.get("comparison_inputs")
    ):
        print("Check the release comparison separately. Its numerical inputs are not verified.")
        return None
    old = prior["outputs"]
    record = read_json(path)
    if (
        record["revised_lock"] != old["lock.json"]
        or record["revised_reference"] != old["years-lock.json"]
        or prior.get("comparison") != sha256(path)
    ):
        raise ValueError("The paired comparison does not describe the prior release")
    record.update(
        revised_lock=sha256(RESULTS / "lock.json"),
        revised_reference=sha256(RESULTS / "years-lock.json"),
        screening=read_json(ROOT / "research" / "release.json")["tag"],
    )
    write_json(path, record)
    return sha256(path)


def record_comparison(path):
    """Bind a fresh comparison only after compare_readings has verified both releases."""
    if path.resolve() != ROOT / "provenance" / "scale-comparison.json" or not RECEIPT.exists():
        return
    verify(publication=False)
    comparison = read_json(path)
    result_files = outputs()
    if (
        comparison["revised_lock"] != result_files["lock.json"]
        or comparison["revised_reference"] != result_files["years-lock.json"]
        or comparison["screening"] != read_json(ROOT / "research/release.json")["tag"]
    ):
        raise ValueError("Comparison is from a different fit or screening.")
    receipt = previous()
    receipt.pop("check")
    receipt.update(comparison_inputs=comparison_key(receipt["stages"]), comparison=sha256(path))
    write_atomic(RECEIPT, signed(receipt))


class Plan:
    """Check per-stage projections, including each actual downstream parameter choice."""

    def __init__(self, prior, workers):
        self.workers = workers
        self.prior = prior
        self.keys = {}
        self.methods = fingerprints.algorithms()
        self.log = {}
        self.margins = {}

    def reuse(self, stage, s, values, files, family=""):
        job = "/".join(filter(None, (stage, name(s) if s else "", family)))
        key = digest([self.methods[stage], s, family, values])
        self.keys[job] = key
        carry = key == self.prior.get("stages", {}).get(job) and preparation.matches(
            RESULTS, self.prior.get("outputs", {}), [f + ".json" for f in files]
        )
        self.log[job] = "reuse" if carry else "calculate"
        print(self.log[job], job, flush=True)
        return carry

    def gate(self):
        tests = eligibility.projection()
        frame, x = train.development()
        if self.reuse("entry", None, fingerprints.gate_key(frame, x, tests), ["eligibility"]):
            write_json(RESULTS / "eligibility.json", rebind_gate(result("eligibility"), tests))
        else:
            eligibility.build()
        register = eligibility.checked_gate()
        self.dev = fingerprints.Development(register["tests"])

    def training(self):
        from .accelerate import native

        backend = "native" if native() else "python"
        keep = {}
        for s in SIDES:
            endpoint = self.dev.block(s, False)["followup"]
            if self.reuse("adjustment", s, endpoint, ["age-adjustment"]):
                keep[str(s)] = result("age-adjustment")[str(s)]
        if len(keep) < 2:
            train.freeze_adjustment(keep)

        with ProcessPoolExecutor(max_workers=self.workers) as pool:
            keep = {}
            for s, f in BOTH:
                key = [self.dev.job(s, f), train.GRID, train.STRENGTHS, backend]
                if self.reuse("tuning", s, key, ["tuning"], f):
                    keep[s, f] = regroup(result("tuning")["results"])[s, f]
            if len(keep) < len(BOTH):
                train.tune(pool, keep)

            keep = {}
            paths = set()
            geometry = {
                s
                for s in SIDES
                if self.reuse(
                    "geometry",
                    s,
                    self.dev.block(s, False)["geometry"],
                    [f"hidden-{name(s)}", f"factors-{name(s)}"],
                )
            }
            for s, f in BOTH:
                job, settings = self.dev.selection(s, f)
                if self.reuse("search", s, [job, settings[0], backend], [f"path-{f}-{name(s)}"], f):
                    paths.add((s, f))
                    if f == "primary" and s not in geometry:
                        train.recover_diagnostics(s)
                if (
                    self.reuse("selection", s, [job, settings, backend], selection_files(s, f), f)
                    and (s, f) in paths
                ):
                    keep[s, f] = regroup(result("selection"))[s, f]
                else:
                    self.log[f"selection/{name(s)}/{f}"] = "calculate"
            if len(keep) < len(BOTH):
                train.select(pool, keep, paths, geometry)
        keep = {}
        for s, f in LINEAR:
            if self.reuse("linear", s, [self.dev.control(s, f), backend], ["controls"], f):
                keep[s, f] = regroup(result("controls")["results"])[s, f]
        if len(keep) < len(LINEAR):
            controls.run(self.workers, keep)
        pending = []
        for s in SIDES:
            files = [f"{k}-{name(s)}" for k in ("curvature", "formula-primary")]
            if not self.reuse("curves", s, [self.dev.curves(s), backend], files):
                pending.append(s)
            else:
                report = result("curvature", s)
                if report["baseline"] != curvature.BASELINE:
                    report["baseline"] = curvature.BASELINE
                    write_json(RESULTS / f"curvature-{name(s)}.json", report)
        if pending:
            curvature.run(self.workers, pending)
        eligibility.verify()
        write_json(RESULTS / "lock.json", lock.inputs())
        lock.verify()

    def validate(self):
        from .accelerate import native

        data = fingerprints.Validation(self.dev)
        self.data = data
        for s in SIDES:
            if not self.reuse("audit", s, data.audit(s), [f"audit-{name(s)}"]):
                audit.audit(s)
        for stage, filename, inputs, worker in (
            (
                "participation",
                "participation",
                lambda s: [data.participation(s), bool(native())],
                participation.run,
            ),
            ("age", "age-checks", data.age, age_checks.run),
        ):
            keep = {}
            for s in SIDES:
                if self.reuse(stage, s, inputs(s), [filename]):
                    keep[name(s)] = result(filename)[name(s)]
            if len(keep) < 2:
                worker(keep)

    def years(self):
        from .reproduce import candidate_examples

        candidate_examples(ROOT)
        data = self.data
        keep = {}
        examples = []
        checks = []
        for s in SIDES:
            side = name(s)
            margin = data.boundary(s, self.prior.get("margins", {}).get(str(s), {}))
            self.margins[str(s)] = margin
            files = ["reference", f"years-{side}", f"years-shared-{side}"]
            key = [data.population(s, margin), result("formula-shared", s)]
            same = self.reuse("reference", s, key, files)
            worked = self.reuse(
                "example", s, read_json(ROOT / "examples" / (side + ".json")), ["reference"]
            )
            survival = self.reuse("survival", s, data.survival(s, margin), ["reference"])
            if same:
                keep[side] = result("reference")[side]
                if not worked:
                    examples.append(s)
                if not survival:
                    checks.append(s)
        if len(keep) < 2 or checks or examples:
            reference.build(keep, examples=examples, checks=checks)
        else:
            ref = result("reference")
            if ref["comparator"] != curvature.BASELINE:
                ref["comparator"] = curvature.BASELINE
                write_json(RESULTS / "reference.json", ref)
            write_json(RESULTS / "years-lock.json", lock.reference_hashes())
        lock.verify_reference()
        keep = {}
        for s in SIDES:
            key = data.interpretation(s, self.margins[str(s)])
            if self.reuse("interpretation", s, key, ["interpretation"]):
                report = result("interpretation")
                keep[name(s)] = report[name(s)]
                if s == 2:
                    keep["pregnancy"] = report["pregnancy"]
        if len(keep) < 3:
            interpretation.run(keep)
        else:
            report = result("interpretation")
            report["years_lock"] = sha256(RESULTS / "years-lock.json")
            write_json(RESULTS / "interpretation.json", report)

    def finish(self, prep):
        from studies.variation import refresh

        base = {k: prep[k] for k in ("preparation", "private", "availability")}
        comparison_inputs = comparison_key(self.keys)
        comparison = refresh_comparison(self.prior, comparison_inputs)
        out = dict(
            **base,
            comparison_inputs=comparison_inputs,
            comparison=comparison,
            stages=self.keys,
            margins=self.margins,
            public=fingerprints.upstream(eligibility.projection(), self.dev.specs),
            outputs=outputs(),
            repeatability=sha256(refresh.RECEIPT),
        )
        write_atomic(RECEIPT, signed(out))
        verify(publication=False)

    def execute(self, prep):
        self.gate()
        self.training()
        self.validate()
        self.years()
        self.finish(prep)


def run(workers):
    # Deliberately unavailable as an in-place repair of a published lock.
    prior = read_json(ROOT / "reused.json")
    plan = Plan(prior, workers)
    plan.execute(read_json(ROOT / "prepared.json"))
    write_json(ROOT / "calculations.json", plan.log)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replica", type=int, metavar="WORKERS")
    arg = parser.parse_args()
    if arg.replica:
        run(arg.replica)
    else:
        verify()
