"""Step 11. Identify linked measurements in each sex, independent of test results."""

import numpy as np

from .catalogue import lookup, replay
from .files import RESULTS, write_json
from .names import RENAME, UNITS


def quantiles(y, w, probs):
    order = np.argsort(y, kind="stable")
    a = y[order]
    cw = np.cumsum(w[order])
    if not len(cw) or cw[-1] <= 0:
        raise ValueError("Empty distribution")
    t = np.asarray(probs) * cw[-1]
    i = np.searchsorted(cw, t)
    i = np.minimum(i, len(a) - 1)
    return np.where(
        abs(cw[i] - t) < 1.0e-10 * cw[-1], (a[i] + a[np.minimum(i + 1, len(a) - 1)]) / 2, a[i]
    )


def counts(rows, criterion):
    sets = [{r["metric"] for r in rows if r["sex"] == s and criterion(r)} for s in (1, 2)]
    return dict(
        men=len(sets[0]),
        women=len(sets[1]),
        either=len(sets[0] | sets[1]),
        both=len(sets[0] & sets[1]),
    )


def linkage(frame, x, w, primary, metrics, searches, extra=None):
    """Count availability in any partition. Do not inspect outcomes of held-out people."""
    from .clinical import single_exam
    from .splits import mortality_records, partition

    linked = mortality_records(frame) & frame.age.notna() & frame.sex.isin([1, 2])
    labels = partition(frame)
    out = []
    for k in sorted(metrics):
        spec = primary[k]
        detail = searches[k]
        chosen_frame, v, wt = single_exam(frame, x, w, k, extra)
        ok = linked & v[k].notna() & wt[k].gt(0) if k in v else linked & False
        shared = linked & x[k].notna() & w[k].gt(0) if k in x else linked & False
        if k == 27 and "reported_bmi_only" in frame:
            shared &= ~frame.reported_bmi_only.eq(True)
        by_sex = []
        for sex in (1, 2):
            chosen = ok & frame.sex.eq(sex)
            waves = chosen_frame.loc[chosen, "wave"].value_counts().sort_index().to_dict()
            size = labels[chosen].value_counts()
            by_sex.append(
                dict(
                    metric=k,
                    sex=sex,
                    available=bool(chosen.any()),
                    total=int(chosen.sum()),
                    individual_only=int((chosen & ~shared).sum()),
                    development=int(size.get("development", 0)),
                    development_deaths=int(
                        chosen_frame.loc[chosen & labels.eq("development"), "dead"].sum()
                    ),
                    audit=int(size.get("audit", 0)),
                    later=int(size.get("later", 0)),
                    waves=waves,
                )
            )
        out.append(
            dict(
                metric=k,
                name=RENAME.get(k, spec["name"]),
                unit=UNITS.get(k, spec["unit"]),
                status="Measured" if ok.any() else "No matched data",
                by_sex=by_sex,
                source=detail["source"],
                note=detail["detail"],
            )
        )
    return out


def run():
    from .measure import landmarks
    from .splits import sample

    primary, stages, _ = replay()
    rows = linkage(*sample("coverage"), primary, stages[-1], lookup("linkage"), landmarks())
    write_json(RESULTS / "availability.json", rows)
    print(counts([q for r in rows for q in r["by_sex"]], lambda q: q["available"]))
    return rows


if __name__ == "__main__":
    run()
