"""Usable recommendation texts and exact Step 9 decisions.

The source acquisition manifest is an archive. A file such as a publisher's
preview does not establish access to the relevant chapter.
"""

import json
from pathlib import Path

HERE = Path(__file__).parent
EXCLUDED = frozenset({13})
SCOPED = {
    25: "Author manuscript only",
    26: "Guideline Central recommendations and AHA highlights only",
    45: "WHO main chapters only",
    83: "Consensus text and tables only",
}
ACTIVE = frozenset(range(1, 101)) - EXCLUDED

# Recheck every citation of the unavailable chapter, including negative decisions.
# A field-test validation can substantiate a proxy, never the recommended use.
RECHECK = {}


def register(keys, doc, locator, kind, note, basis=None):
    for k in keys:
        assert k not in RECHECK and doc in ACTIVE
        RECHECK[k] = (doc, locator, kind, note, basis)


DIRECT = "Direct recommendation"
PROXY = "Established proxy"
ABSENT = "No supported use"
TAPE = "The Tape Measure"
FOLD = "Calipers"
ARM = "CG32, table 1, anthropometric monitoring"
SPORT = "Section 3.4.3.2, recommendation 18"
FIT = "Assessment of physical fitness, muscular strength and appendices 2–6"
for k, what in [(28, "mid-arm circumference"), (474, "triceps skinfold thickness")]:
    register(
        [k],
        96,
        ARM,
        DIRECT,
        f"NICE advises measuring {what} monthly in adults receiving nutrition support when weight is hard to obtain or interpret.",
    )
register(
    [21, 32],
    70,
    "Episode 471, 15:16–15:35",
    DIRECT,
    "Land recommends measuring the hips and waist and dividing waist by hip circumference to assess fat distribution in adults. The hip measurement has a use as an input.",
)
register(
    [30],
    79,
    "Measuring muscle quantity, anthropometry",
    DIRECT,
    "EWGSOP2 allows calf circumference as a proxy for muscle mass in older adults when other methods are unavailable.",
)
register(
    [29],
    99,
    TAPE,
    DIRECT,
    "McDonald suggests tracking thigh girth in women assessing changes in body fat. Use the same site each time.",
)
for k, site in [
    (447, "a fold above the iliac crest in men"),
    (449, "the thigh fold in women"),
    (6684, "the abdominal fold in men"),
]:
    register(
        [k],
        99,
        FOLD,
        DIRECT,
        f"McDonald suggests tracking {site} to monitor changes in body fat. This use does not require a body fat percentage equation.",
    )
register(
    [6700],
    99,
    FOLD,
    PROXY,
    "McDonald recommends tracking subcutaneous fat with calipers. The Carter and Ackland six-site sum measures this in adult athletes without converting thickness to percentage fat.",
)
register(
    [7214],
    99,
    FOLD,
    PROXY,
    "McDonald recommends monitoring body fat with calipers. Changes in this eight-site sum have been compared with changes in DXA fat percentage in adult wheelchair athletes.",
)
for k, label in [
    (39, "Distance covered in 12 minutes"),
    (6679, "Time to cover 1.5 miles"),
    (6681, "Recovery pulse after the YMCA step test"),
]:
    register(
        [k],
        16,
        "Clinical recommendations, assessment of cardiorespiratory fitness in adults, item 1",
        PROXY,
        f"The AHA allows field tests to assess aerobic fitness in adults. {label} is a validated estimate for that purpose.",
    )
for k, movement in [(52, "leg press"), (6478, "bench press")]:
    register(
        [k],
        15,
        SPORT,
        PROXY,
        f"The German guidance supports measuring strength during adult sports examinations. The heaviest successful {movement} directly tests maximal dynamic strength in that movement.",
        "https://pubmed.ncbi.nlm.nih.gov/32681399/",
    )
register(
    [58],
    91,
    FIT,
    PROXY,
    "China’s fitness guide tests repeated upper-body effort in adult men with push-ups. Strict pull-ups test repeated upper-body work against body weight using the pulling muscles. The two counts have different norms.",
)
register(
    [61],
    91,
    FIT,
    PROXY,
    "China’s fitness guide uses repeated upper-body work to assess muscular fitness. Repeated curls against a fixed load test this capacity in older adults. They also involve aerobic effort.",
)
register(
    [7055],
    96,
    ARM,
    PROXY,
    "NICE advises assessing muscle and fat during nutrition support. The mid-arm estimate has been compared with muscle-plus-bone cross-section on radiographs. It is more informative for a single assessment than a small change.",
)
register(
    [7056],
    96,
    ARM,
    PROXY,
    "NICE advises assessing muscle and fat during nutrition support. This standardized estimate of regional fat uses the same mid-arm and triceps readings and has adult reference data.",
)
register(
    [25, 7225, 7092],
    99,
    TAPE,
    ABSENT,
    "McDonald describes tracking a target muscle or a thigh measurement. We found no use for this specific landmark or evidence that its girth alone estimates the relevant tissue.",
)
register(
    [438, 6682, 6683, 6685, 7212, 7213],
    99,
    FOLD,
    ABSENT,
    "The caliper advice identifies other sites. Use in a multisite sum does not establish this fold alone as a recommended indicator of body fat.",
)
register(
    [57, 59],
    15,
    SPORT,
    ABSENT,
    "The recommendation covers muscle strength. Time to fatigue during a sustained hold measures endurance. We found no corresponding recommendation for this capacity under this protocol.",
)
register(
    [6523, 6526],
    91,
    FIT,
    ABSENT,
    "The adult guidance uses different timed movements. We could not establish the specific school-test protocol as an adult proxy under its prescribed cadence or support conditions.",
)
register(
    [6641, 7061, 7426],
    15,
    SPORT,
    ABSENT,
    "The guide supports testing maximal strength. Dividing by body mass also changes the result when mass alone changes. We found no use for strength per kilogram or basis for treating it as absolute strength.",
)
register(
    [7047, 7049, 7051],
    99,
    TAPE,
    ABSENT,
    "The advice concerns changes in girth. We found no adult assessment that calls for this height normalization or verifies the ratio as a proxy.",
)
register(
    [7117],
    15,
    "Exercise testing",
    ABSENT,
    "An exercise assessment or a resting pressure or pulse check does not require their resting product. We found no recommended use for that product.",
)
DROPPED = {k for k, (_, _, kind, *_) in RECHECK.items() if kind == ABSENT}


def revise(r):
    if r.get("doc") not in EXCLUDED:
        return r
    doc, locator, kind, note, basis = RECHECK[r["metric"]]
    result = dict(
        metric=r["metric"],
        doc=doc,
        allow=kind != ABSENT,
        match=kind,
        locator=locator,
        target=locator,
        note=note,
    )
    if kind == PROXY:
        result["basis"] = basis or r["basis"]
    return result


def library():
    records = json.loads((HERE / "source-access.json").read_text("utf8"))
    docs = [d for d in records if d["doc"] in ACTIVE]
    assert len(docs) == len(ACTIVE) and {d["doc"] for d in docs} == ACTIVE
    assert {d["doc"] for d in docs if d["access"] != "main"} == set(SCOPED)
    assert all(d["files"] and d["access"] in ("main", "partial") for d in docs)
    return docs
