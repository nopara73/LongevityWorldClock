"""Carry the published screening decisions into joint development without re-screening."""

from .files import RESULTS, ROOT, read_json, sha256, write_json
from .inputs import REPLACED, panel_ids
from .medical import connected
from .reconstruct import masking_domains
from .splits import sample

SCREEN = ROOT / "research" / "results" / "screening.json"


def projection():
    source = read_json(SCREEN)["tests"]
    seen = set()
    tests = []
    for r in source:
        key = (r["metric"], r["sex"])
        if key in seen or r["pass13"] and not r["predicts"]:
            raise ValueError(f"Invalid screening record {key}")
        seen.add(key)
        tests.append({"metric": key[0], "sex": key[1], "pass": r["pass13"]})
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
        RESULTS / "eligibility.json", dict(screen=sha256(SCREEN), tests=tests, overlap=overlap)
    )


def verify():
    gate = read_json(RESULTS / "eligibility.json")
    if sha256(SCREEN) != gate["screen"]:
        raise ValueError("Screen and joint input register differ")
    rows = projection()
    for source, row in zip(rows, gate["tests"], strict=True):
        if not source.items() <= row.items():
            raise ValueError("A joint candidate differs from the primary Step 13 decision")
    for part in gate["overlap"]:
        sex = part["sex"]
        masking_domains(part["main"])
        if panel_ids(gate["tests"], sex) != part["main"]:
            raise ValueError("The eligible set differs from the measured network")
        for family in ("primary", "sensitivity", "common"):
            name = "men" if sex == 1 else "women"
            panels = read_json(RESULTS / f"path-{family}-{name}.json")["panels"]
            expected = part["main"]
            if family == "common":
                from .train import COMMON

                expected = [k for k in expected if k in COMMON]
            if panels["full"]["ids"] != expected or not set(panels["small"]["ids"]) <= set(
                expected
            ):
                raise ValueError("Training used the wrong candidate set")


if __name__ == "__main__":
    build()
