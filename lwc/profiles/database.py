"""Build the private, protocol-qualified measurement store without replacing a release."""

from pathlib import Path

import numpy as np
import pandas as pd

from .. import measure
from ..clinical import boston
from ..cohorts import independent_exams
from ..files import DATA, ROOT, check, fetch, read_json, sha256, write_json
from ..inpatient import external as sensitivity
from ..legacy import historical
from ..preparation import RECEIPT, specification
from ..reference import exact_older_ages
from ..source import CACHE, WAVES, linked_wave
from ..splits import folds, partition
from .protocols import CONTINUOUS, compatible, leaves
from .sources import VID, enforce, external, extras, nhanes

HERE = Path(__file__).parent
PREP = (
    *(
        f"lwc/profiles/{n}"
        for n in (
            "coverage.json",
            "bridges.py",
            "protocols.py",
            "sources.py",
            "database.py",
            "retests.py",
        )
    ),
    "research/resolution.py",
    "lwc/reference.py",
    "lwc/splits.py",
    "studies/variation/files.py",
    "studies/variation/pairs.py",
    "studies/variation/grip.py",
)
COVERAGE = read_json(HERE / "coverage.json")
# A new study release is a review event even if it has the same number of fields.
REVIEWED = "890a2d6f4dbc01b8ae044f5877e35b3b911696fdd8dd7be05ad22e0b1fa5c59e"


def verify_inputs(supplement):
    receipt = read_json(RECEIPT)
    if specification() != receipt["preparation"] or receipt["preparation"]["measures"] != REVIEWED:
        raise ValueError("Measurement methods, sources or identities changed. Review scope first.")
    check(supplement, VID)
    fetch(offline=True, workers=1)
    for name, h in receipt["private"].items():
        check(CACHE / name, {"sha256": h})


def examinations():
    for wave in WAVES:
        last = 89 if wave == "III" else 84 if wave in "ABCD" else 79
        yield linked_wave(wave, 18, last), last
    for raw in historical():
        yield raw, 79
    for raw in independent_exams():
        yield raw, 79


class AllReadings:
    def __contains__(self, key):
        return True


def extract(raw, last):
    """Run the shared measurement graph, retaining the same survey eligibility."""
    wave = raw.wave.iloc[0]
    frame, x, w, _ = measure.measure(raw, AllReadings(), ages=(18 if wave in WAVES else 20, last))
    extra = extras(raw, wave)
    # Use the sampling weight of the protocol that provided each extra reading.
    weight = {}
    for k in extra:
        source = {"panel_tg": 97, 1830: 156, 1827: 156, 1829: 156, 7191: 53}.get(k, k)
        weight[k] = measure.design_weight(raw, wave, source)
    wt = pd.DataFrame(weight, index=raw.index)
    extra = extra.where(wt.gt(0))
    wt = wt.where(extra.notna())
    for z in (extra, wt):
        z.index = wave + "-" + raw.index.astype(int).astype(str)
    return frame, x.join(extra, validate="1:1"), w.join(wt, validate="1:1"), set(x.columns)


def verify_baseline(frame, x, w, standard, frozen):
    wave = frame.wave.iloc[0]
    p, base, weights = frozen
    if wave not in COVERAGE:
        raise ValueError(f"New wave {wave} needs review")
    rows = frame.index[frame.age.between(20, 79)]
    if not p.index[p.wave.eq(wave)].equals(rows):
        raise ValueError(f"Examination keys differ for {wave}")
    cols = {k for k in standard if x.loc[rows, k].notna().any()}
    if cols != set(COVERAGE[wave]):
        raise ValueError(f"Review {wave} inventory {cols.symmetric_difference(COVERAGE[wave])}")
    pd.testing.assert_frame_equal(
        p.loc[rows, ["age", "sex", "exam_age"]],
        frame.loc[rows, ["age", "sex", "exam_age"]],
        check_dtype=False,
        check_exact=True,
    )
    for expected, actual in ((base, x), (weights, w)):
        pd.testing.assert_frame_equal(
            expected.loc[rows],
            actual.reindex(index=rows, columns=expected.columns),
            check_exact=True,
            check_dtype=False,
        )


def participants(frame, d, last):
    wave = frame.wave.iloc[0]
    keep = frame.age.between(20, 79)
    # Preserve the release's edge-age domain, excluding privacy bins. No
    # outcome restriction on measurement storage or distribution diagnostics.
    if wave in WAVES:
        edge = exact_older_ages(d, d.age.lt(20) | (d.age.ge(79) & (last >= 80)), last)
        edge.index = wave + "-" + d.index.astype(int).astype(str)
        keep = keep | edge.loc[frame.index]
    cols = ["wave", "sex", "age", "exam_age", "stratum", "psu", "weight"]
    for k in (
        "design1",
        "design2",
        "unit1",
        "unit2",
        "hdl_stratum",
        "reported_bmi_only",
        "RVSTRTA1",
        "REVPSU1",
        "SWSP1",
    ):
        if k in frame:
            cols.append(k)
    people = frame.loc[keep, cols].copy()
    people["partition"] = partition(people).where(people.age.between(20, 79), "reference")
    people["fold"] = folds(people)
    people["source"] = wave
    for col in ("SDPPHASE", "site", "crp_lab"):
        if col in d:
            v = d[col].copy()
            v.index = wave + "-" + d.index.astype(int).astype(str)
            people[col] = v.reindex(people.index)
            if col != "crp_lab":
                people["source"] = wave + "/" + col + "-" + people[col].astype(int).astype(str)
    return people


def scale(people, k):
    """Label each row before any cross-source comparison, imputation or reshaping."""
    wave = people.wave.iloc[0]
    if wave in CONTINUOUS:
        return pd.Series(compatible(wave, k), index=people.index)
    if wave == "CRELES-2005" and k in (1125, 7153):
        return wave + "/" + people.crp_lab
    return people.source


def save_tables(folder, wave, people, before, after, weights):
    if people.index.has_duplicates or not after.notna().equals(weights.gt(0)):
        raise ValueError(f"Misaligned measurements in {wave}")
    if not np.isfinite(after.fillna(0).to_numpy()).all():
        raise ValueError("Non-finite measurement")
    for name, frame in [
        ("people", people),
        ("before", before),
        ("qualified", after),
        ("weights", weights),
    ]:
        frame.rename(columns=str).to_parquet(folder / f"{wave}.{name}.parquet")


def prepare_wave(folder, d, last, supplement, frozen):
    wave = d.wave.iloc[0]
    if wave in WAVES:
        change, routes = nhanes(d, supplement)
    else:
        change = external(d)
        routes = {}
    frame, before, weights, standard = extract(d, last)
    verify_baseline(frame, before, weights, standard, frozen)
    people = participants(frame, change.values, last)
    if wave in WAVES or change.events:
        current, after, wt, _ = extract(change.values, last)
        if not current.index.equals(frame.index):
            raise ValueError("Adjustments changed the examination sample")
    else:
        after, wt = before.copy(), weights.copy()
    if set(after) - set(before) != ({131} if wave == "H" else set()):
        raise ValueError("Unexpected new source measurement")
    enforce(wave, after, d)
    columns = sorted(set(before) | set(after), key=str)
    before, after, wt = [
        a.reindex(index=people.index, columns=columns) for a in (before, after, wt)
    ]
    wt = wt.where(after.notna())
    save_tables(folder, wave, people, before, after, wt)
    flags = pd.DataFrame(change.caution, index=d.index)
    flags.index = wave + "-" + d.index.astype(int).astype(str)
    flags.loc[people.index].to_parquet(folder / f"{wave}.flags.parquet")
    write_json(
        folder / f"{wave}.json",
        dict(fields={str(k): v for k, v in routes.items()}, actions=change.events),
    )
    return len(people)


def key(name):
    return int(name) if name.isdecimal() else name


def read_table(folder, wave, name):
    return pd.read_parquet(folder / f"{wave}.{name}.parquet").rename(columns=key)


def additional(folder, frozen):
    """First individual assays may have a different time origin. Never join to admission."""
    actual = boston(landmarks=True)
    frozen_landmarks = measure.landmarks()
    check_rows = actual.loc[actual.metric.isin(frozen_landmarks.metric)].reset_index(drop=True)
    pd.testing.assert_frame_equal(
        check_rows, frozen_landmarks.reset_index(drop=True), check_exact=True
    )
    if actual.duplicated(["uid", "metric"]).any():
        raise ValueError("Duplicate assay landmark")
    actual.drop(columns="months").to_parquet(folder / "individual.parquet", index=False)
    people = frozen[0]
    people = people.loc[people.first_grip.notna(), ["wave", "first_exam_age", "first_grip"]]
    people.to_parquet(folder / "prior-grip.parquet")
    for name, age, sex, _, _, values in sensitivity():
        if name != "Mayo-PBC" or set(values) != {95, 122, 123, 1235}:
            raise ValueError("Unreviewed sensitivity panel")
        pd.DataFrame({str(k): v for k, v in values.items()}).assign(age=age, sex=sex).to_parquet(
            folder / f"{name}.parquet", index=False
        )


def build(name, supplement, repeat, grip):
    from .retests import retests

    if not name.isidentifier():
        raise ValueError("Choose a new private run name")
    folder = DATA / "profiles" / name
    if folder.exists():
        raise FileExistsError(folder)
    verify_inputs(supplement)
    code = {name: sha256(ROOT / name) for name in PREP}
    folder.mkdir(parents=True)
    frozen = measure.load()
    counts = {}
    for d, last in examinations():
        wave = d.wave.iloc[0]
        if wave in counts:
            raise ValueError("Repeated source")
        counts[wave] = prepare_wave(folder, d, last, supplement, frozen)
        print("Checked", wave, counts[wave], flush=True)
    if counts.keys() != COVERAGE.keys():
        raise ValueError("Incomplete source inventory")
    additional(folder, frozen)
    del frozen
    retests(folder, repeat, grip)
    for path, digest in code.items():
        check(ROOT / path, {"sha256": digest})
    write_json(
        folder / "manifest.json",
        dict(
            review=REVIEWED,
            records=counts,
            code=code,
            supplement=VID,
            files={p.name: sha256(p) for p in sorted(folder.iterdir())},
        ),
    )
    return folder


def verify(folder):
    receipt = read_json(folder / "manifest.json")
    if (
        receipt["review"] != REVIEWED
        or receipt["records"].keys() != COVERAGE.keys()
        or set(receipt["code"]) != set(PREP)
        or receipt["supplement"] != VID
    ):
        raise ValueError("Unrecognized store")
    expected = {
        f"{wave}.{suffix}"
        for wave in COVERAGE
        for suffix in [
            "people.parquet",
            "before.parquet",
            "qualified.parquet",
            "weights.parquet",
            "flags.parquet",
            "json",
        ]
    }
    expected.update(
        [
            "individual.parquet",
            "prior-grip.parquet",
            "Mayo-PBC.parquet",
            "retests.json",
            "repeat.reported.parquet",
            "repeat.paired.parquet",
            "fixed-site-leg.parquet",
        ]
    )
    expected.update(
        f"grip.{name}.parquet"
        for name in ("young", "survivors", "controls", "exercise", "judo", "dominant")
    )
    if set(receipt["files"]) != expected:
        raise ValueError("Unverified wave")
    for name, h in receipt["files"].items():
        check(folder / name, {"sha256": h})
    for name, h in receipt["code"].items():
        check(ROOT / name, {"sha256": h})
    return receipt


def component_filter(folder, wave, values):
    flags = read_table(folder, wave, "flags")
    for k, prefix in [(130, "LBXVIDMS "), (132, "LBDFOTSI ")]:
        censored = (
            flags.loc[:, flags.columns.str.startswith(prefix)].any(axis=1)
            if len(flags.columns)
            else None
        )
        if censored is not None:
            for j in values:
                if k in leaves(wave, j):
                    values.loc[censored, j] = np.nan


def load(folder, keys, *, exact_components=False):
    """One column per (metric, compatible protocol). Original-scale rows are audit only."""
    verify(folder)
    wanted = set(keys)
    frames = []
    for wave in COVERAGE:
        p = read_table(folder, wave, "people")
        values = read_table(folder, wave, "qualified")
        if exact_components:
            component_filter(folder, wave, values)
        weights = read_table(folder, wave, "weights")
        block = {}
        for k in wanted.intersection(values):
            groups = scale(p, k)
            for label in groups.unique():
                value = values[k].where(groups.eq(label))
                if value.notna().any():
                    block[k, label] = value
        table = pd.DataFrame(block, index=p.index)
        w = pd.DataFrame(
            {pair: weights[pair[0]].where(v.notna()) for pair, v in block.items()}, index=p.index
        )
        for part in (table, w):
            part.columns = pd.MultiIndex.from_tuples(list(block), names=["metric", "protocol"])
        frames.append((p, table, w))
    people, x, wt = [pd.concat(items, verify_integrity=True) for items in zip(*frames, strict=True)]
    if not wanted or set(k for k, label in x) != wanted or not x.notna().equals(wt.gt(0)):
        raise ValueError("Unknown quantity or incomplete weight pairing")
    return people, x, wt
