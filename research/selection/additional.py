"""Apply the unchanged direction test to newly eligible sex-specific curves."""

import argparse
from pathlib import Path

from research.review import OPTIONS, digest

from .conflicts import checked_rules, decide
from .reviewer import intervals, packet, read, run_jobs, write

EXTRA = {(7080, 2): ("tg", "hdl")}


def new_request():
    link = "https://www.longevity-tools.com/calculation/TAG-HDL-ratio"
    facts, rules = [], []
    for line, label, upper in [
        (35, "Peter Attia", 1),
        (41, "Robert Lustig", 1.5),
        (51, "Longevity Tools", 1.5),
    ]:
        facts.append(
            dict(
                source=78,
                locator=f"TAG-HDL-ratio L{line}",
                url=link,
                fact=f"{label} proposes a triglyceride-to-HDL ratio below {upper} mg/mg.",
            )
        )
        rules.append(
            dict(
                ref=len(facts) - 1,
                kind="preference",
                mode="toward",
                lo=None,
                hi=upper,
                scope="Adult women. The proposed limit is not sex-specific.",
            )
        )
    # The Baneu cutoff for males is out of scope. JAS mentions the ratio
    # as a risk factor but does not specify a direction or a numerical boundary.
    r = dict(batch="additional", metric=7080, groups={"2": dict(facts=facts, rules=rules)})
    case = dict(heading="Fasting triglyceride-to-HDL cholesterol ratio", cases=[dict(unit="mg/mg")])
    return r, *packet(r, case)


def plan():
    from .atlas import curves

    cc = curves()
    r, request, _ = new_request()
    return dict(
        rule="G",
        primary=1,
        repeat=2,
        model=OPTIONS,
        register=digest(read("archive.json")),
        inputs=digest(read("input-lock.json")),
        facts=r,
        request=digest(request),
        comparisons=[
            dict(metric=k, sex=s, fit=digest(cc[k, s]), changes=intervals(cc[k, s]))
            for k, s in [(119, 2), (7080, 2)]
        ],
    )


def extend(audit, rules):
    locked = read("additional-lock.json")
    assert plan() == locked
    # The two independent readings of the female ALT recommendations already
    # exist for ALT as an ingredient. They had no access to this curve.
    extra = checked_rules([new_request()], "additional-")
    for row in locked["comparisons"]:
        pair = row["metric"], row["sex"]
        assert pair not in audit
        rr = rules["alt", 2] if pair == (119, 2) else extra[pair]
        audit[pair] = dict(
            rules=rr, first=decide(row["changes"], rr, 0), repeat=decide(row["changes"], rr, 1)
        )


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", type=Path)
    args = ap.parse_args()
    if args.live:
        assert read("additional-lock.json") == plan()
        run_jobs(args.live, [new_request()], "additional-")
    else:
        path = Path(__file__).with_name("additional-lock.json")
        if path.exists() and read(path.name) != plan():
            raise ValueError("Do not change archived requests.")
        write(path.name, plan())
