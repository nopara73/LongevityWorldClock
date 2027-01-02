"""Step 12. Require actual independent retests of the reading and every ingredient."""

from pathlib import Path
from types import SimpleNamespace

from lwc.display import NAMES
from lwc.inputs import DIRECT, FIELDS, ingredients
from lwc.measure import III_MISSING, design_weight, measure, survey_height
from lwc.source import linked_wave
from lwc.splits import partition
from research.context import names
from studies.variation import files, grip
from studies.variation.pairs import repeated
from studies.variation.step14 import HANDS, INPUT_IDS, gap

from .reviewer import read, write

# Some assays and two estimators have no calculator field.
ASSAYS = {138, 139, 848, 975, 994, 1096, 1098, 1100, 1101, 1104, 1208, 1224}
FORMULAS = {1229: [95, 94, 97], 6888: [138, 1104, 123]}
TITLE = "Acquire repeatability data"


def requirements(k):
    if k in DIRECT or k in ASSAYS:
        return []
    if k in FORMULAS:
        return FORMULAS[k]
    return [INPUT_IDS[f] for f in ingredients(k)]


def visits(ids, directory):
    files.verify(directory)
    raw = linked_wave("III", 18, 79)
    people, values, _, _ = measure(raw, ids)
    for key, x in (
        (INPUT_IDS["height"], survey_height(raw)),
        (INPUT_IDS["urine_creatinine"], raw.URP.where(raw.URP < III_MISSING["URP"])),
    ):
        if key in ids:
            x = x.where(design_weight(raw, "III", key).gt(0))
            x.index = "III-" + raw.index.astype(int).astype(str)
            values[key] = x.reindex(values.index)
    dev = people[partition(people).eq("development")]
    second, days = repeated(directory, SimpleNamespace(people=dev))
    assert second.index.is_unique and second.index.isin(dev.index).all()
    return values.loc[dev.index], second, days


def build(ids, directory=Path(".artifacts/variation"), external=Path(".artifacts/retests")):
    info = names()
    needs = {k: requirements(k) for k in ids}
    extra = {v for vs in needs.values() for v in vs} - ids
    first, second, days = visits(ids | extra, directory)
    cutoff = int(days.median())
    assert (days.min(), cutoff, days.max()) == (1, 16, 48)
    hands = grip.matching_hands(external)
    labels = {
        INPUT_IDS[f]: name
        for f, name in [
            ("timed_uc", "Timed urine creatinine"),
            ("timed_min", "Timed collection duration"),
            ("timed_ml", "Timed urine volume"),
            ("ecg_rate", "ECG heart rate"),
            ("height", "Standing height"),
            ("urine_creatinine", "Spot urine creatinine"),
            ("other_grip", "Other hand's best grip"),
        ]
    }
    for field, k in INPUT_IDS.items():
        if field in FIELDS and k in extra:
            labels.setdefault(k, FIELDS[field][0])
    rows = {}
    for k in sorted(ids | extra):
        name = labels.get(k) or NAMES.get(k) or info[k][0]
        inp = needs.get(k, [])
        if k in HANDS:
            n = sum(len(a) for a in hands.values())
            timing = dict(early=n, late=0, minimum_days=3, maximum_days=14)
        else:
            keys = [k] + inp
            a = first.reindex(index=second.index, columns=keys)
            b = second.reindex(columns=keys)
            t = days.reindex(second.index).loc[a.notna().all(axis=1) & b.notna().all(axis=1)]
            n = len(t)
            timing = dict(early=int((t <= cutoff).sum()), late=int((t > cutoff).sum()))
            if n:
                timing.update(minimum_days=int(t.min()), maximum_days=int(t.max()))
        rows[k] = dict(metric=k, name=name, inputs=inp, n=n, **timing)
        if not n:
            rows[k]["gap"] = gap(k)
    for row in rows.values():
        row["blocked_by"] = [v for v in row["inputs"] if not rows[v]["n"]]
        row["available"] = bool(row["n"] and not row["blocked_by"])
    result = dict(
        rows=[rows[k] for k in sorted(ids)],
        auxiliary=[rows[k] for k in sorted(extra)],
        split=cutoff,
        missing_days=int(days.isna().sum()),
        grip_sha256={k: grip.FILES[k][-1] for k in grip.SHORT},
    )
    validate(result, ids)
    return result


def validate(d, ids):
    assert {r["metric"] for r in d["rows"]} == ids
    rows = {r["metric"]: r for r in d["rows"] + d["auxiliary"]}
    assert len(rows) == len(d["rows"]) + len(d["auxiliary"])
    assert rows.keys() == ids | {j for k in ids for j in requirements(k)}
    for k, r in rows.items():
        assert r["inputs"] == (requirements(k) if k in ids else [])
        assert r["n"] == r["early"] + r["late"] and min(r["early"], r["late"]) >= 0
        assert r["blocked_by"] == [v for v in r["inputs"] if not rows[v]["n"]]
        assert r["available"] == bool(r["n"] and not r["blocked_by"])
        assert bool(r.get("gap")) == (r["n"] == 0)
        if r["n"]:
            assert 1 <= r["minimum_days"] <= r["maximum_days"] <= 48
    return {k for k in ids if rows[k]["available"]}


def available(ids):
    return validate(read("retests.json"), ids)


if __name__ == "__main__":
    from .collect import active, original

    data = build({r["metric"] for r in active(original())})
    write("retests.json", data)
    print(len(data["rows"]), len(data["auxiliary"]), sum(r["available"] for r in data["rows"]))
