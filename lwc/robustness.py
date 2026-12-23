"""Secondary screens. They never select predictors for the released clock."""

from .age import counts
from .files import EVIDENCE, RESULTS, read_json, write_json
from .inpatient import transfer
from .lock import verify
from .medical import adjudicate, expectations
from .screen import adjust, report_once, seen_rows
from .splits import sample


def reduced(rows, original, *, strict=False):
    result = adjudicate(rows, expectations(), strict=strict)
    previous = {(r["sex"], r["metric"]): r for r in original}
    return {
        "prediction": counts(rows, lambda r: r["predicts"]),
        "clinical": result["summary"],
        "tests": [
            dict(
                metric=t["metric"],
                sex=t["sex"],
                n=t["n"],
                pairs=t["pairs"],
                deaths=t["deaths"],
                c=t["c"],
                lo=t["lo"],
                hi=t["hi"],
                q=t["q"],
                shape=t["shape"],
                direction=t["direction"],
                predicts=t["predicts"],
                kept=t["pass"],
                changed=previous[t["sex"], t["metric"]]["pass"] != t["pass"],
            )
            for t in result["tests"]
        ],
    }


def run():
    verify()
    records = read_json(RESULTS / "screening.json")["tests"]
    rows = seen_rows(read_json(RESULTS / "availability.json"))
    omit = {
        wave
        for r in read_json(EVIDENCE / "cohort_notes.json")["sources"]
        if r["clinical"]
        for wave in r["waves"]
    }
    frame, x, w = sample()
    use = ~frame.wave.isin(omit)
    # Same family of hypotheses. A test observed only in clinics remains
    # in the correction, with p=1. Do not use secondary results to tune.
    # In particular the hospital-only later specimens vanish here.
    allkeys = [r["metric"] for r in rows]
    cols = sorted(set(allkeys))
    # A cohort absent from a test cannot change its curve. Keep identical
    # scores for unchanged inputs and reapply BH to the entire family.
    by_id = {(r["metric"], r["sex"]): r for r in records}
    data = frame[use], x.loc[use].reindex(columns=cols), w.loc[use].reindex(columns=cols)
    changed = [r for r in rows if omit.intersection(by_id[r["metric"], r["sex"]]["waves"])]
    updates = {(r["metric"], r["sex"]): r for r in report_once(*data, changed)}
    other = [updates.get(k, original.copy()) for k, original in by_id.items()]
    adjust(other)
    out = dict(
        omitted=sorted(omit),
        community=reduced(other, records),
        strict_turns=reduced(records, records, strict=True),
    )
    out["transfer"] = transfer(records)
    write_json(RESULTS / "robustness.json", out)


if __name__ == "__main__":
    run()
