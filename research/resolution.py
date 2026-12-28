"""Assay reporting limits at the Step 12 winning month.

A numerical fill is one reported category. Retain it for continuity with
the registered association test. Never let a fill alone define a cutoff
or an exact comparison. Also trace fills through derived readings.
"""

import numpy as np

III = "https://wwwn.cdc.gov/Nchs/data/nhanes3/1a/lab-acc.pdf"
PUBLIC = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/"


def url(stem):
    if stem.startswith("#"):
        return III + stem
    year = 1999 if "_" not in stem else 1999 + 2 * (ord(stem[-1]) - ord("A"))
    return f"{PUBLIC}{year}/DataFiles/{stem}.htm"


# Measurement, wave(s), reporting code in harmonized units, source.
# A question mark marks a conservative screen for a possible reporting
# floor. Do not infer a detection limit from ties alone.
RULES = {
    1125: [
        ("III", 2.1, "#page=84"),
        ("A", 0.1, "LAB11"),
        ("B", 0.1, "L11_B"),
        ("C", 0.1, "L11_C"),
        ("D", 0.1, "CRP_D"),
    ],
    1239: [
        ("III", 0.4, "#page=96"),
        ("A", 0.2, "?LAB16"),
        ("B", 0.2, "?L16_B"),
        ("C", 0.2, "L16_C"),
        ("D", 0.21, "ALB_CR_D"),
        ("E", 0.21, "?ALB_CR_E"),
        ("F", 0.21, "?ALB_CR_F"),
    ],
    1275: [("F", 0.21, "?ALB_CR_F")],
    951: [
        ("III", 1.76, "#page=95"),
        ("A", 1.77, "?LAB10AM"),
        ("B", 0.71, "?L10AM_B"),
        ("C", 0.71, "L10AM_C"),
        ("D", 1, "?GLU_D"),
    ],
    847: [
        ("III", 0.021, "#page=94"),
        ("A", 0.021, "?LAB10AM"),
        ("B", 0.021, "?L10AM_B"),
        ("C", 0.021, "L10AM_C"),
    ],
    848: [("III", 0.1, "#page=84")],
    126: [
        ("III", 2, "#page=78"),
        ("A", 3, "?LAB06"),
        ("B", 3, "?L06_B"),
        ("C", 2, "L06TFR_C"),
        ("D", 2, "FERTIN_D"),
    ],
    125: [
        ("A", 3, "?LAB18"),
        ("B", 4, "?L40_B"),
        ("C", 3, "?L40_C"),
        ("D", 4, "BIOPRO_D"),
        ("E", 4, "?BIOPRO_E"),
        ("F", 4, "?BIOPRO_F"),
    ],
    136: [
        ("III", 0, "?#page=131"),
        ("A", 0.01, "?LAB18T4"),
        ("B", 0.04, "?L40T4_B"),
        ("F", 0.035, "?THYROD_F"),
        ("G", 0.035, "?THYROD_G"),
    ],
    138: [("G", 0.25, "?TST_G")],
    139: [("H", 2.117, "TST_H")],
    506: [
        ("B", 0.1, "?L11PSA_B"),
        ("C", 0.1, "L11PSA_C"),
        ("D", 0.07, "PSA_D"),
        ("E", 0.07, "PSA_E"),
        ("F", 0.07, "PSA_F"),
    ],
    1099: [("C", 6, "L11_C"), ("D", 6.36, "PTH_D")],
    1208: [("D", 1.41, "AL_IGE_D")],
    "urine creatinine": [("III", 7.9, "#page=96")],
}
INGREDIENTS = {118: [1239, "urine creatinine"], 1276: [1275], 6603: [951], 7077: [125], 6888: [138]}


def crp_lab(study, sex, use, same, reported):
    """Recover the original lab. A matching concentration at another lab is a separate result."""
    from lwc.cohorts import PRE, _stata

    sub, _ = study.records(1125)
    index = sub.index[sub.sex.eq(sex)][use][same]
    lab = _stata(PRE, "DS9_Biomarkers")
    lab.index = PRE + "-" + lab.index.astype(int).astype(str)
    lab = lab.loc[index]
    np.testing.assert_allclose(lab.pcraju.to_numpy(float), reported[same], rtol=0, atol=1e-8)
    return lab.pcrhsjd.to_numpy(float)


def resolution(study, k, sex, frame, use):
    """Return which values can independently locate numerical thresholds."""
    wave = frame.wave[use]
    x = frame.value[use]
    quant = np.ones(len(x), bool)
    groups = []
    for ingredient in INGREDIENTS.get(k, [k]):
        if ingredient not in RULES:
            continue
        if ingredient == k:
            v = x
        else:
            sub, _ = study.records(k)
            index = sub.index[sub.sex.eq(sex)][use]
            key = 1239 if ingredient == "urine creatinine" else ingredient
            v = study.values[key].reindex(index).to_numpy(float)
            if ingredient == "urine creatinine":
                v = 100 * v / x
        for label, code, doc in RULES[ingredient]:
            same = wave == label
            if not same.any():
                continue
            if not np.isfinite(v[same]).all():
                raise ValueError(f"Missing input {ingredient} for {k}/{sex} in {label}")
            flagged = same & np.isclose(v, code, atol=1e-8, rtol=0)
            if not flagged.any():
                continue
            quant[flagged] = False
            groups.append(
                dict(
                    input=ingredient,
                    wave=label,
                    code=code,
                    count=int(flagged.sum()),
                    possible=doc.startswith("?"),
                    source=url(doc.lstrip("?")),
                )
            )
    same = wave == "CRELES-2005"
    if k == 1125 and same.any():
        # Marked heaping close to the lowest value in one of the two labs.
        # Treat only these original HSJD readings as uncertain. The same
        # numbers can also come from a different, more sensitive assay.
        original = crp_lab(study, sex, use, same, x)
        for code in (2.98, 3.08, 3.2):
            flags = np.isclose(original, code, atol=1e-8, rtol=0)
            if flags.any():
                quant[np.flatnonzero(same)[flags]] = False
                groups.append(
                    dict(
                        input=k,
                        wave="CRELES-2005",
                        laboratory="HSJD",
                        code=code,
                        count=int(flags.sum()),
                        possible=True,
                        source="https://populationsciences.berkeley.edu/wp-content/uploads/2025/03/Codebook_w1.pdf#page=271",
                    )
                )
    if not quant.any():
        raise ValueError(f"No quantified readings for {k}/{sex}")
    # A floor cannot be inferred from tied results alone. Restrict numerical
    # contrasts when the coded group is below all the quantified readings.
    minimum = float(x[quant].min())
    restricted = minimum if minimum > x.min() else None
    return quant, dict(groups=groups, flagged=int((~quant).sum()), minimum=restricted)
