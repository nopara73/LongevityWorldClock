"""Numerical inputs. Values are observed imprecision, never desirable error limits."""

from dataclasses import dataclass

import numpy as np

CDC = "https://wwwn.cdc.gov/nchs/data/nhanes/public/2013/labmethods/"
SOURCES = {
    "morning": (
        "NHANES 2009–10, exam spot sample and home first morning void requested within 10 days. Different protocols, order and days.",
        "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/ALB_CR_F.htm",
    ),
    "urine_creatinine": (
        "NHANES 2013–14 urine creatinine, §19. Control CVs of 4.5, 1.6, 1.7 and 1.8 percent.",
        CDC + "ALB_CR_H_MET_URINE_CREATINE.pdf",
    ),
    "gravity": (
        "Palm Abbe digital refractometer. Total QC SD at 1.0093 and 1.0180. A device proxy for the ATAGO method used by NHANES.",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC5574504/",
    ),
    "transferrin": (
        "Kone Progress. Within-batch CV in three serum pools, 30 determinations. Historical instrument proxy, excludes between-run variation.",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC2547779/",
    ),
    "thigh": (
        "Mid-thigh girth, Table 3.2.1. Same-observer error in duplicate measurements of 16 handball players. Site and population are proxies.",
        "https://researchonline.ljmu.ac.uk/id/eprint/4955/1/263953.pdf#page=93",
    ),
    "ogtt": (
        "Mooy et al., Table 2. Biological component of two-hour glucose variation in 555 older adults without known diabetes.",
        "https://research.vu.nl/ws/files/2897566/9201.pdf#page=6",
    ),
    "coagulation": (
        "Aarsand et al., EuBIVAS Table 1. PT in seconds, 92 adults. Pooled mean individual CV and analytical CV.",
        "https://doi.org/10.1093/clinchem/hvab100",
    ),
    "inr_bv": (
        "EFLM record 3891, INR in 43 healthy women aged 50 or younger. Subgroup estimate excluded from pooled analysis, used here as a proxy.",
        "https://biologicalvariation.eu/bv_specifications/3891",
    ),
    "apo": (
        "NHANES III Phase 1. Rate immunonephelometry for ApoA-I. Midpoint and endpoints of reported assay CV range.",
        "https://pubmed.ncbi.nlm.nih.gov/7923772/",
    ),
    "homa": (
        "EuBIVAS. HOMA-IR from concurrent draws in 90 adults over ten weeks.",
        "https://pubmed.ncbi.nlm.nih.gov/38987271/",
    ),
    "esr": (
        "Westergren ESR, 52 adults, six months. Median within-subject variance and SD from duplicates. Transfer across ESR methods is uncertain.",
        "https://pubmed.ncbi.nlm.nih.gov/8761533/",
    ),
    "ecg": (
        "Framingham, repeat caliper reads of 81 tracings. PR lead II, QRS V6 and QT V5. Single-lead approximation to pooled protocols.",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC4010803/",
    ),
    "tkk": (
        "Calibrated weights, Table 1. Median SD of differences across three digital TKK devices. Fixed winning trial. Bilateral sum assumes independent hand errors.",
        "https://pubmed.ncbi.nlm.nih.gov/27294996/",
    ),
    "attempt": (
        "NHANES 2011–14 strength trials. Valid first trials on both hands vs protocol maxima. Both hands required for this diagnostic.",
        "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/MGX_H.htm",
    ),
    "albumin_review": (
        "2025 systematic review. No studies of albumin or ACR eligible for the meta-analysis. First-morning CV from the legacy compilation is exploratory.",
        "https://pubmed.ncbi.nlm.nih.gov/39515634/",
    ),
    "repeat": (
        "NHANES III, Series 11 3A. Second exam, laboratory and additional analytes. Nonrandom MEC repeats.",
        "https://wwwn.cdc.gov/nchs/nhanes/nhanes3/datafiles.aspx",
    ),
    "chem": (
        "NHANES 1999–2002. NCHS report 21, tables 2–3. Sex-specific CVw after subtracting method variance. One CVa per assay.",
        "https://www.cdc.gov/nchs/data/nhsr/nhsr021.pdf",
    ),
    "cbc": (
        "NHANES 1999–2002. NCHS report 54, tables 1–2. Segmented neutrophils for the neutrophil count. Analyzer indices approximate reconstructed ratios.",
        "https://www.cdc.gov/nchs/data/nhsr/nhsr054.pdf",
    ),
    "legacy": (
        "Ricós et al., 2014 compilation, Annex I. Within-person column only. Historical pooled estimates.",
        "https://westgard.com/clia-a-quality/quality-requirements/biodatabase1.html",
    ),
    "peptide": (
        "NHANES 2003–04 C-peptide, p. 14. Control SD / mean by level.",
        "https://wwwn.cdc.gov/nchs/data/nhanes/public/2003/labmethods/l10am_c_met_cpeptide.pdf",
    ),
    "glucose": (
        "NHANES 2013–14, glycohemoglobin manual §19. Lot-level QC for glycohemoglobin, fasting plasma and 2-hour glucose.",
        "https://wwwn.cdc.gov/nchs/data/nhanes/public/2013/labmethods/GHB_H_MET_GLYCOHEMOGLOBIN.pdf",
    ),
    "spot": (
        "NHANES 2013–14, urine albumin QC, §20.",
        "https://wwwn.cdc.gov/nchs/data/nhanes/public/2013/labmethods/ALB_CR_H_MET_ALBUMIN.pdf",
    ),
    "home": (
        "NHANES 2009–10 urine albumin QC, §20. Six lots in the same cycle as the home sample. CVs describe the assay, excluding collection and transport.",
        "https://wwwn.cdc.gov/nchs/data/nhanes/public/2009/labmethods/ALB_CR_F_met_albumin.pdf",
    ),
    "metabolic": (
        "Twelve adults studied on twelve fasting days. Within-person biological CV after subtracting assay variance.",
        "https://pubmed.ncbi.nlm.nih.gov/10102917/",
    ),
    "insulin": (
        "EuBIVAS insulin, Table 1. Pooled analytical CV, female within-person CV.",
        "https://doi.org/10.1515/cclm-2020-1490",
    ),
    "pth": (
        "Serum PTH in 20 adults, ten weekly draws. Table 2 identifies the sex-specific within-person CV and pooled analytical CV.",
        "https://www.biochemia-medica.com/assets/images/upload/xml_tif/bm-29-3-030702.pdf",
    ),
    "a1c": (
        "Glycohemoglobin biological variation, HPLC arm.",
        "https://pubmed.ncbi.nlm.nih.gov/23732479/",
    ),
    "water": (
        "Benozzi et al., Table 3. 20 women, 1 h, no parallel time control. Internal QC for HDL and CRP.",
        "https://www.biochemia-medica.com/assets/images/upload/xml_tif/BM28_1_010702.pdf",
    ),
    "meal": (
        "Lima-Oliveira et al., Table 2. 17 adults, light meal, paired pre/post summaries.",
        "https://doi.org/10.3343/alm.2012.32.4.250",
    ),
    "breakfast": (
        "Andean breakfast. 20 adults, serum medians, Table 3. Table 2 for magnesium imprecision.",
        "https://www.biochemia-medica.com/en/journal/29/2/10.11613/BM.2019.020702",
    ),
    "posture": (
        "19 adults. Supine, sitting and standing, fixed order. Table 1, reported median paired biases.",
        "https://www.scielo.br/j/rbhh/a/VhfvZPnntz98JfgLqVmWpDS/",
    ),
    "inr": (
        "PT reported as INR, Table 1. Internal analytical CV for INR, meal contrast inconclusive.",
        "https://doi.org/10.11613/BM.2014.036",
    ),
    "tape": (
        "Ulijaszek & Kerr, tables 4 and 5. Intra- and inter-observer technical error, converted to cm for girths and mm for skinfolds. Mixed populations.",
        "https://doi.org/10.1017/S0007114599001348",
    ),
}

# Measurement ID: CVw men, CVw women, CVa. Chemistry glucose corresponds
# to routine serum; the separately timed plasma measurements have their own controls.
CHEM = {
    119: (18.2, 22.9, 4.0),
    120: (16, 14.8, 3.1),
    95: (6.8, 6.9, 1.5),
    123: (3.22, 3.7, 1.3),
    121: (8.1, 8.1, 2.1),
    114: (5.3, 4.9, 3.9),
    122: (20, 18.5, 6),
    110: (18.2, 17.4, 2.7),
    115: (2.2, 2.4, 1.1),
    113: (1.6, 1.8, 0.8),
    109: (5.6, 8.1, 4.6),
    126: (17.9, 28.8, 3.2),
    132: (20.3, 22.4, 5.4),
    125: (15, 17.5, 3),
    958: (7.1, 7.8, 1.5),
    960: (10.8, 13.8, 4),
    127: (31.5, 32.1, 3.8),
    965: (9.5, 8.2, 2.7),
    850: (10.3, 8.8, 1.7),
    112: (5.1, 5.9, 1.5),
    124: (3.1, 3.4, 1.3),
    111: (1, 1, 0.8),
    128: (9.1, 8.9, 4.2),
    864: (8.7, 9.9, 1.2),
    131: (14.2, 15.1, 2.9),
    130: (11.6, 11, 8.2),
}
CBC = {
    101: (2.49, 3.22, 1.7),
    100: (2.46, 3.15, 1.1),
    972: (15.25, 15.21, 3.6),
    1022: (15.13, 15.29, 2.9),
    104: (None, None, 1.9),
    103: (0.31, 0.37, 0.7),
    105: (None, None, 2),
    973: (16.96, 16.88, 5.8),
    1040: (13.13, 13.9, 5.4),
    107: (8.26, 8.50, 3.1),
    102: (2.53, 3.45, 1.5),
    106: (0.85, 1.14, 1.2),
    974: (22.86, 21.54, 2.6),
    108: (15.09, 15.12, 2.1),
}
# Analytical CV by control level. Repeated levels retained as separate lots.
QC = {
    1454: ("transferrin", [(None, 5.4), (None, 3.2), (None, 2.0)]),
    87: (
        "glucose",
        [
            (9.9178, 0.4),
            (5.1018, 0.4),
            (10.0298, 0.8),
            (5.2002, 1.3),
            (11.6298, 0.5),
            (11.5306, 1.1),
        ],
    ),
    85: (
        "glucose",
        [
            (83.6, 1.6),
            (279.6, 1.3),
            (83.5, 1.4),
            (278.7, 1),
            (83.3, 1.3),
            (276.9, 0.9),
            (83.3, 1.3),
            (276.9, 1.1),
            (85.5, 0.9),
            (296.1, 1.2),
        ],
    ),
    966: (
        "glucose",
        [
            (279, 1.2),
            (83.4, 1.6),
            (278, 1),
            (83.4, 1.3),
            (277.1, 1.1),
            (83.4, 1.5),
            (296.1, 1.3),
            (85.5, 0.9),
        ],
    ),
    847: (
        "peptide",
        [
            (0.549, 100 * 0.033 / 0.549),
            (2.116, 100 * 0.134 / 2.116),
            (4.802, 100 * 0.222 / 4.802),
            (1.487, 100 * 0.105 / 1.487),
        ],
    ),
    1239: ("spot", [(17.833, 3.2), (2.624, 5.6), (9.326, 3.6), (3.047, 5.8)]),
}
LEGACY = {
    94: 7.3,
    104: 1.4,
    105: 1.06,
    1125: 42.2,
    1222: 6.5,
    1275: 36,
    133: 3.6,
    1454: 3,
    142: 0.4,
}
OTHER_B = {
    97: ("metabolic", 21),
    966: ("ogtt", 16.6),
    1064: ("coagulation", 2.6),
    7234: ("inr_bv", 2.6),
    6603: ("homa", 26.7),
    85: ("metabolic", 4.8),
    847: ("metabolic", 24),
    87: ("a1c", 1.17),
    951: ("insulin", 25.3),
}
OTHER_A = {
    97: ("chem", 1.9),
    1064: ("coagulation", 1.7),
    94: ("water", 2.8),
    1125: ("water", 1.3),
    951: ("insulin", 3.1),
    7234: ("inr", 1.3),
    133: ("breakfast", 1.3),
}
TAPE = {
    20: (1.3, 2.34),
    21: (1.3, 2.8),
    28: (0.26, 0.37),
    30: (0.31, 0.29),
    447: (1.16, 2.28),
    474: (0.84, 1.06),
}


@dataclass(frozen=True)
class Scale:
    source: str
    unit: str
    magnitude: float


def scales(k, sex):
    """Biological and analytical scales plus alternative analytical calibrations."""
    bio = tech = None
    variants = {}
    for code, table in [("chem", CHEM), ("cbc", CBC)]:
        if k in table:
            bio_cv = table[k][sex - 1]
            if bio_cv is not None:
                bio = Scale(code, "CV%", bio_cv)
            tech = Scale(code, "CV%", table[k][2])
    if k in LEGACY:
        bio = Scale("legacy", "CV%", LEGACY[k])
    if k in OTHER_B:
        key, value = OTHER_B[k]
        bio = Scale(key, "CV%", value)
    if k in OTHER_A:
        key, value = OTHER_A[k]
        tech = Scale(key, "CV%", value)
    if k == 1099:
        bio = Scale("pth", "CV%", [18.5, 24.0][sex - 1])
        tech = Scale("pth", "CV%", 3.8)
    if k in QC or k == 1275:
        if k == 1275:
            key, cvs = "home", [5.4, 12, 5.1, 5.4, 4.4, 8]
        else:
            key, table = QC[k]
            cvs = [cv for mean, cv in table]
        tech = Scale(key, "CV%", float(np.median(cvs)))
        variants = {
            "lowest_lot": Scale(key, "CV%", min(cvs)),
            "highest_lot": Scale(key, "CV%", max(cvs)),
        }
    if k in TAPE:
        tech = Scale("tape", "SD", TAPE[k][0])
        variants = {"different_examiner": Scale("tape", "SD", TAPE[k][1])}
    if k == 29:
        tech = Scale("thigh", "SD", 0.38)
    if k == 142:
        tech = Scale("gravity", "SD", 0.000085)
        variants = {
            "low_control": Scale("gravity", "SD", 0.00009),
            "high_control": Scale("gravity", "SD", 0.00008),
        }
    if k == 1222:
        tech = Scale("apo", "CV%", (4.5 + 7.7) / 2)
        variants = {"lower_cv": Scale("apo", "CV%", 4.5), "higher_cv": Scale("apo", "CV%", 7.7)}
    if k == 135:
        bio = Scale("esr", "SD", np.sqrt([0.9, 8.6][sex - 1]))
        tech = Scale("esr", "SD", 0.6)
    if k in (682, 690, 691):
        same, other = {682: (7.8, 19.8), 690: (5.5, 10.6), 691: (11.5, 19.7)}[k]
        tech = Scale("ecg", "SD", same / np.sqrt(2))
        variants = {"other_reader_method": Scale("ecg", "SD", other / np.sqrt(2))}
    if k in (53, 7074):
        sd = float(np.median([0.60, 0.55, 0.65])) / np.sqrt(2)
        tech = Scale("tkk", "SD", sd if k == 53 else sd * np.sqrt(2))
        if k == 7074:
            variants = {"shared_device_error": Scale("tkk", "SD", sd * 2)}
    return bio, tech, variants
