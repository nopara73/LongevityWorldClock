"""Comparability is a property of a quantity, source and procedure.

Only the explicit sets below can share a column. For a calculation take
the intersection over *all* leaves, including non-candidate readings.
"""

from functools import lru_cache

from ..inputs import FI_BOUNDS

CONTINUOUS = tuple("ABCDEFGHIJ")
HISTORY = ("I-1971", "II-1976", "III")
CBC = {100, 101, 102, 106, 107, 108, 967, 971, 972, 973, 974, 994, 1022, 1033, 1040, 1049}
CHEM = {
    109,
    110,
    111,
    112,
    113,
    114,
    115,
    119,
    120,
    121,
    122,
    123,
    124,
    125,
    792,
    850,
    864,
    958,
    965,
    1235,
    "refrigerated_iron",
    "refrigerated_cholesterol",
}

# Protocol-specific aliases are intentionally separate from primary quantities.
# The trial summaries themselves have independent validity rules in measure.py.
PARENTS = {
    27: (19, 26),
    31: (20, 26),
    32: (20, 21),
    36: (7221, 26),
    83: (81, 82),
    93: (96, 97),
    96: (95, 94),
    103: (101, 102),
    104: (100, 102),
    105: (100, 101),
    118: (1239, 1253),
    129: (127, 128),
    231: (19, 26, "resistance"),
    232: (19, 231),
    234: (19, 232),
    236: ("ecf", "icf"),
    221: ("resistance", "reactance"),
    508: (506, 507),
    526: (19, 26),
    545: (691, 558),
    779: (111, 113, 114),
    1055: (107, 1033),
    1226: (95, 94),
    1229: (96, 97),
    1230: (95, 94, 97),
    1276: (1275, 1277),
    2489: (98, 1222),
    2719: (97,),
    6603: (85, 951),
    6610: (120, 107),
    6615: tuple(FI_BOUNDS),
    6623: (1830, 156, 1827, 1829),
    6626: (97, 85),
    6628: (28, 474),
    6629: (81, 1599),
    6636: (20, 26),
    6637: (20, 26),
    6638: (20, 27, 26),
    6639: (20, 19, 26),
    6640: (20, 27, 97, 94),
    6641: (53, 19),
    6644: (85, 951),
    6645: (85, 951),
    6669: (974, 972),
    6670: (107, 972),
    6671: (107, 974, 972),
    6702: (7221,),
    6705: ("timed_ml", "timed_min", "timed_uc", 109),
    6888: (138, 1104, 123),
    7048: (20, 29),
    7052: (20, 19),
    7074: (53, 7191),
    7075: (120, 119),
    7076: (109, 117),
    7077: (97, 27, 125, 20),
    7079: (20, 97),
    7080: (97, 94),
    7081: (7080,),
    7082: (27, 85, 97, 94),
    7083: (6626, 27),
    7084: (6626, 20),
    7085: (6626, 31),
    7086: (96, 94),
    7087: (138, 1104),
    7088: (21, 26),
    7113: (6466, 6465),
    7149: (973, 972),
    7150: (974, 973, 972),
    7152: (123, 972),
    7153: (1125, 123),
    7154: (123, 124),
    7194: (232, 26),
    7195: (232, 231),
    7219: (231, 26),
    7221: (19, 6636),
    7222: (972, 973),
    7235: (115, 123),
    7414: (7, 8),
    7482: (123, 19, 26),
    7483: (123, 972, 95),
    7569: (123, 19, 26),
}


def ingredients(wave, k):
    if k == 27 and (
        wave in {"Hidaka-1993", "Kitano-2013", "Birmingham-CKD"} or wave.startswith("HealthABC-")
    ):
        return ()
    if k == 1426 and wave in (*CONTINUOUS, "III"):
        return (132, 101, "rbc_folate_source")
    if k in (967, 971, 972, 973, 974) and wave in ("II-1976", *CONTINUOUS):
        return (
            108,
            {967: "basophils_pct", 971: 994, 972: 1022, 973: 1040, 974: "neutrophils_pct"}[k],
        )
    if k == 128 and wave == "J":
        return (127, "uibc")
    if k == 85:
        return (953, "fast_hours")
    if k == 951:
        return (961, "fast_hours")
    if k == 97 and wave != "CRELES-2005":
        return ("panel_tg", "fast_hours")
    return PARENTS.get(k, ())


@lru_cache
def leaves(wave, k):
    inputs = ingredients(wave, k)
    return frozenset().union(*(leaves(wave, i) for i in inputs)) if inputs else frozenset([k])


# Each run of letters is one exchangeable measurement protocol, not an
# assertion that populations or missingness are exchangeable. Singleton
# methods never gain a cross-cycle link through a shared name or unit.
SETS = [
    (
        {7, 8, 9, 528, 529},
        "ABCDEFGHIJ",
        "BPX seated manual trials and 30 s pulse. BPXO remains separate.",
    ),
    (
        {19, 26, 20, 28, 29, 30, 438, 474},
        "ABCDEFGHIJ",
        "BMX examination, fixed landmark and recorded units. Keep observer variation.",
    ),
    ({53, 7191}, "GH", "MGX, maximum of valid trials per hand, same six-trial protocol."),
    (
        {71, 73, 75, 6480, 6481, 7066},
        "GH",
        "Same minute classifier, quality mask and noon windows.",
    ),
    ({81, 82, 84, 1594, 1599}, "EFG", "SPX baseline forced maneuvers, grade A/B per volume."),
    (
        {866, 867, 868},
        "GH",
        "CFQ. Separate timed naming, three learning trials and completed delayed recall.",
    ),
    (
        {156, 1830, 1827, 1829},
        "ABC DEF GIJ",
        "Right ear by frequency. Eligibility varies with age and sampling.",
    ),
    (
        {6508},
        "ABC GHIJ",
        "Dentition chart generation and completion rule. No inference from missing chart.",
    ),
    (
        {235, "ecf", "icf", "resistance", "reactance"},
        "ABC",
        "BIX 50 kHz, valid Cole fit. Keep Valhalla separate.",
    ),
    (
        {87},
        "ABC D EF G HIJ",
        "GHB method eras. No withdrawn crossover. Investigated shift in 2007–10 remains unresolved.",
    ),
    (
        {94},
        "AB C D EFGH IJ",
        "Early mixed/precipitation and direct HDL, laboratory bias and released adjustments.",
    ),
    ({95}, "ABC D EFGH IJ", "Reference TC panel only. Keep refrigerated chemistry separate."),
    ({98}, "DEFGHI", "ApoB on Cobas scale via APOB_E and APOB_I."),
    (
        CBC | {"basophils_pct", "neutrophils_pct"},
        "ABC D E F G HIJ",
        "CBC_G flags drift and EDTA. G mixes instruments. CBC_H identifies the DxH transition. CBC_I/J report unchanged equipment, method and site.",
    ),
    (
        CHEM,
        "A B CD E FGHIJ",
        "Standard chemistry panel. Early lab changes kept apart. BIOPRO_J backward bridge where recommended.",
    ),
    (
        {111, 112, 113, 114, 115, 122, 124, 850, 958},
        "A B CD E FGHI J",
        "BIOPRO_J changed lab and platform without a recommended numerical bridge for this field. Keep J separate.",
    ),
    (
        {109},
        "ABC D EFGHIJ",
        "Creatinine standardized in A/D by reader, B/C need none, E released adjusted. Retain early rounding eras. J to DxC scale.",
    ),
    (
        {117, 570},
        "ABC",
        "Same three-cycle surplus specimen release. Respect subsample, comment code and reporting precision.",
    ),
    ({1239}, "ABC DEFGH IJ", "Spot albumin. Reporting precision and comment-code eras."),
    (
        {1253},
        "ABCDEFG HIJ",
        "Urine creatinine on enzymatic scale via ALB_CR_E. Separate later Cobas era.",
    ),
    (
        {"timed_uc", "timed_ml", "timed_min", 1587, 1588},
        "FG HIJ",
        "Complete timed intervals for clearance. Analyzer changed in H.",
    ),
    (
        {126},
        "AB C DEFIJ",
        "Ferritin. No percentile matching. C already mixes adjusted and native results. D–J paired bridges.",
    ),
    (
        {127, 128},
        "AB CD EFGHI J",
        "Frozen iron/TIBC when present. E–I use refrigerated iron only. J frozen uses UIBC.",
    ),
    ({130}, "BCDEFGHIJ", "CDC LC-MS/MS equivalent total. Resolve component flags before use."),
    ({131}, "ABCDGH", "VITB12_G paired calibration range. VITB12_H already adjusted."),
    (
        {132, "rbc_folate_source"},
        "ABCDEF GHIJ",
        "Bio-Rad to microbiological assay once. Later total from five forms excludes MeFox.",
    ),
    (
        {136, 137, 1112, 1113, 1215, 1216},
        "AB E FG",
        "Thyroid panel and subsample era. No extrapolation to historical assays.",
    ),
    (
        {138, 139, 1104},
        "G HI J",
        "Combined assay H/I. TST_H has conflicting intercept units. J surplus is distinct.",
    ),
    ({504}, "EF", "Only complexed PSA uses the PSA_F Centaur bridge."),
    (
        {506, 507},
        "BC DEF",
        "Exact free and total PSA. Keep the released percentage only for quantified components.",
    ),
    (
        {847, 848, 1098},
        "AB C J",
        "Hormone method and collection era. C-peptide requires an eight-hour fast.",
    ),
    (
        {953},
        "ABCDEFGHIJ",
        "Plasma only. GLU_D, GLU_E and GLU_I forward. No C311 correction on released I/J.",
    ),
    (
        {"fast_hours", "panel_tg"},
        "ABCDEFGHIJ",
        "Recorded fast and dedicated triglyceride panel. Subsample weights and elapsed minutes required.",
    ),
    ({960}, "ABCD", "Homocysteine IMx to AxSym only in A. B and D include publisher adjustments."),
    (
        {961},
        "ABCDEFGHIJ",
        "Insulin in µIU/mL via L10AM_C, GLU_D, GLU_G, INS_H. F already on Mercodia scale.",
    ),
    ({966}, "D EFGHI", "Challenge-specific OGTT_E and OGTT_I. D lacks individual timing."),
    ({987}, "ABC", "LAB11 bone ALP log spline on A only."),
    (
        {1125},
        "ABCDEF IJ",
        "Standard CRP and high-sensitivity CRP are separate. HSCRP_J bridge stops at 23 mg/L on DxC.",
    ),
]


def method(wave, k):
    if wave in CONTINUOUS:
        for keys, groups, note in reversed(SETS):
            if k in keys:
                for group in groups.split():
                    if wave in group:
                        return group, note
    return (
        wave,
        "Source-specific. No verified exchange across these collection, assay or test procedures.",
    )


def compatible(wave, k):
    """Same ingredient set with identical method memberships for a fixed formula."""
    if wave not in CONTINUOUS:
        return wave
    group = set(CONTINUOUS)
    for key in leaves(wave, k):
        group.intersection_update(method(wave, key)[0])
    return "".join(w for w in CONTINUOUS if w in group and leaves(w, k) == leaves(wave, k))
