"""Step 13 evidence. Only passages from the Step 9 register may supply a direction.

Keep the measurement-use record separate from the extracts below. Source numbers
are the document IDs in evidence/documents.jsonl, never search-result positions.
"""

import json
from functools import lru_cache
from pathlib import Path

from .accessible import ACTIVE, revise

HERE = Path(__file__).parent


def records(name, key):
    rows = [
        json.loads(line)
        for line in (HERE.parent / "evidence" / name).read_text("utf8").splitlines()
    ]
    table = {r[key]: r for r in rows}
    if len(table) != len(rows):
        raise ValueError(name)
    return table


DOCUMENTS = {k: v for k, v in records("documents.jsonl", "doc").items() if k in ACTIVE}
MEASURE = {k: revise(v) for k, v in records("recognition.jsonl", "metric").items()}
WEIGHT = (
    "https://www.wcrf.org/research-policy/evidence-for-our-recommendations/be-a-healthy-weight/"
)
BRAIN = "https://pmc.ncbi.nlm.nih.gov/articles/PMC12173843/"
RATIO = MEASURE[31]["ref"]
BP = MEASURE[7414]["ref"].split("#")[0]
ADA = "https://diabetesjournals.org/care/article/49/Supplement_1/S132/163927/"
ACR = (
    "https://diabetesjournals.org/care/article-pdf/49/Supplement_1/S246/848818/dc26s011.pdf#page=4"
)


# Paraphrases with the population and locator. 'compare' identifies an actual
# direction to check, never the decision on any fitted curve.
def extract(doc, section, summary, url=None, *, compare=True):
    return dict(
        doc=doc, locator=section, text=summary, url=url or DOCUMENTS[doc]["url"], compare=compare
    )


def context(doc, section, summary, url=None):
    return extract(doc, section, summary, url, compare=False)


adult_weight = extract(
    58,
    "Be a healthy weight, goals",
    "WCRF advises adults to avoid gains in weight or waist size and to stay toward the lower end of the healthy BMI range (18.5–24.9 kg/m²). The advice concerns adults at a healthy weight, not recovery from undernutrition.",
    WEIGHT,
)
waist = extract(
    31,
    "Healthy body weight, central adiposity",
    "The Brazilian hypertension guideline advises aiming for a waist below 102 cm in men and 88 cm in women.",
    BP,
)
half = extract(
    32,
    "NG246, 1.9.15",
    "NICE advises adults to keep waist circumference below half their height (ratio below 0.5).",
    RATIO,
)
blood_pressure = extract(
    31,
    "Recommendations for therapeutic targets",
    "For adults with hypertension, aim for blood pressure below 130/80 mmHg if tolerated. This addresses high readings.",
    BP,
)
strength = extract(
    17,
    "Exercise recommendations for older adults, falls",
    "Prescribe resistance training to improve strength and power in older adults at risk of falls. Maximal handgrip is a proxy for strength.",
)
lung = extract(
    95,
    "Long-term goals of asthma management and assessment of lung function",
    "In asthma, aim to improve or maintain personal best lung function. Assess FEV₁ and use peak flow when spirometry is unavailable. This concerns recovery from reduced function.",
)
glucose = context(
    33,
    "Glycemic goals, section 6, hypoglycemia treatment",
    "Treat low glucose during hypoglycemia in people with diabetes. A glucose challenge or an untimed survey draw does not document that clinical situation.",
    ADA,
)
nutrients = extract(
    8,
    "Micronutrients, commentary on recommendation 4",
    "ESPEN advises correcting micronutrient deficiencies in older people. It specifically discusses poor absorption of iron, vitamin B12 and calcium. The recommendation concerns deficiency, not maximizing blood levels.",
)
iron = context(
    7,
    "Ferritin guideline, table 1 and recommendation 2.1",
    "Ferritin below 15 ng/mL indicates depleted iron stores in otherwise healthy adults. Replenishing iron raises ferritin. This identifies the range and the response to treatment.",
)
bvit = context(
    96,
    "CG32, table 2, folate and B12",
    "NICE uses serum folate or B12 with a blood count to assess deficiency during nutrition support.",
)
lipid = "Comprehensive risk management, step 4C, dyslipidemia"
ldl = [
    extract(
        30,
        lipid,
        "For primary prevention, the Japan Atherosclerosis Society sets LDL cholesterol goals below 160, 140 and 120 mg/dL at low, moderate and high risk respectively.",
    ),
    extract(
        69,
        "Cholesterol blood panel and achieving targeted LDL-C and ApoB levels",
        "Stanfield favors lowering LDL cholesterol and gives a goal below 55 mg/dL. The goal concerns the concentration, regardless of how it was estimated.",
    ),
]
triglycerides = extract(
    30,
    "Chapter 3, section 1.5, lipid management targets for prevention",
    "The Japan Atherosclerosis Society gives treatment goals below 150 mg/dL fasting and below 175 mg/dL nonfasting. A sample without a verified fast cannot be assigned the fasting threshold.",
)
urine = extract(
    33,
    "Kidney disease, section 11, reducing albuminuria",
    "In adults with diabetes and a urine albumin-to-creatinine ratio of at least 300 mg/g, aim for a reduction of at least 30%. This applies to the ratio.",
    ACR,
)
steatosis = extract(
    36,
    "Management of MASLD, diet and exercise",
    "In adults with metabolic dysfunction-associated steatotic liver disease, use diet and exercise to reduce liver fat. An increased probability on a screening index does not diagnose disease.",
)
urine_testing = context(
    34,
    "Practice points 1.3.1.1 and 1.3.1.2",
    "The recommended urine albumin-to-creatinine ratio corrects for dilution. Albumin concentration alone is a different quantity.",
)
home_pressure = context(
    69,
    "Blood pressure below 120/80 at home",
    "Stanfield specifies home pressure. An office measurement cannot be compared directly to his home threshold.",
)
risk_points = context(
    25,
    "Life’s Essential 8, scoring table",
    "AHA assigns the most favorable adult score for blood pressure under 120/80, non-HDL below 130 mg/dL, normal blood glucose and BMI below 25. Scoring points alone does not direct treatment.",
    "https://pmc.ncbi.nlm.nih.gov/articles/PMC10503546/",
)
example_tests = context(
    70,
    "34:03–34:12, discussing PhenoAge",
    "Land illustrates following up a high creatinine or alkaline phosphatase result. The example supplies no range or general instruction for normal readings.",
)
hrv_monitoring = context(
    68,
    "Wearables, sentence beginning “Given the variety of devices available”",
    "The authors prioritize recording heart rate variability in longevity trials. They give no goal for changing a five-minute resting measurement in people with heart failure.",
)
evidence = {
    7: [blood_pressure, home_pressure, risk_points],
    8: [blood_pressure, home_pressure, risk_points],
    9: [
        context(
            71,
            "Sleep, heart rate before bed",
            "Advice about heart rate at bedtime does not specify a daytime resting pulse goal.",
        )
    ],
    **dict.fromkeys((13, 6462, 6463, 6465, 6466, 7113), [hrv_monitoring]),
    19: [adult_weight],
    20: [adult_weight, waist],
    27: [adult_weight, risk_points],
    31: [half],
    53: [strength],
    32: [
        extract(
            70,
            "Episode 471, 15:16–15:35",
            "Land favors a lower waist-to-hip ratio and advises keeping the waist narrower than the hips. He does not give a separate target for hip size.",
        )
    ],
    7074: [strength],
    6641: [strength],
    75: [
        extract(
            71,
            "Sleep, consistent bedtime",
            "Johnson recommends keeping bedtime consistent. The Sleep Regularity Index measures consistency of sleep and waking over successive days, including naps.",
        )
    ],
    81: [lung],
    84: [lung],
    85: [
        extract(
            41,
            "Brain health counseling, Life’s Simple 7",
            "The guideline describes promoting fasting glucose below 100 mg/dL in individualized prevention counseling for middle-aged and older adults.",
            BRAIN,
        )
    ],
    87: [
        extract(
            33,
            "Glycemic goals, recommendation 6.3a",
            "The ADA recommends HbA1c below 7% for many nonpregnant adults with diabetes, taking hypoglycemia risk into account.",
            ADA,
        )
    ],
    93: ldl,
    1224: ldl,
    1229: ldl,
    1230: ldl,
    97: [triglycerides],
    1235: [triglycerides],
    98: [
        extract(
            69,
            "Cholesterol blood panel and achieving targeted LDL-C and ApoB levels",
            "Stanfield recommends lowering ApoB and describes a level below 50 mg/dL as ideal.",
        )
    ],
    94: [
        extract(
            30,
            lipid,
            "The Japan Atherosclerosis Society lists HDL cholesterol of at least 40 mg/dL as a management goal across risk groups. It does not propose drug treatment for HDL alone.",
        )
    ],
    95: [
        extract(
            41,
            "Brain health counseling, Life’s Simple 7",
            "The Alzheimer’s Association recommends prevention counseling in middle-aged and older adults. The factors it describes promoting include untreated total cholesterol below 200 mg/dL.",
            BRAIN,
        ),
        context(
            69,
            "Guidelines on LDL-C levels",
            "Stanfield describes total cholesterol around 150 mg/dL as optimal. His explicit treatment goals concern LDL and ApoB. A different optimum alone does not prescribe a change.",
        ),
    ],
    96: [
        risk_points,
        extract(
            30,
            lipid,
            "Japanese primary prevention goals for non-HDL cholesterol are below 190, 170 and 150 mg/dL at low, moderate and high cardiovascular risk respectively.",
        ),
    ],
    112: [
        extract(
            34,
            "Figure 32",
            "KDIGO recommends action to bring high potassium down in chronic kidney disease when it exceeds 5.5 mmol/L.",
        )
    ],
    114: [
        extract(
            34,
            "Practice points 3.10.1–2",
            "In chronic kidney disease consider preventing clinically important acidosis, for example bicarbonate below 18 mmol/L. Avoid overshooting the laboratory upper limit during treatment. No such treatment or laboratory limit was recorded here.",
        )
    ],
    109: [example_tests],
    121: [example_tests],
    118: [urine],
    126: [nutrients, iron],
    130: [
        extract(
            70,
            "1:25:17–1:25:48, vitamin D",
            "Land recommends correcting low vitamin D levels, including with a supplement in winter when sunlight is inadequate. He cautions against excessively high levels but gives no upper threshold.",
        ),
        extract(
            100,
            "How much vitamin D do you need?",
            "McDonald advocates winter supplementation to raise low vitamin D status in athletes with limited sun exposure. He illustrates this with 20–30 ng/mL (50–75 nmol/L).",
        ),
    ],
    131: [nutrients, bvit],
    132: [nutrients, bvit],
    142: [
        extract(
            98,
            "Fluid intake",
            "McDonald suggests that trainees drink enough to keep urine clear. Specific gravity is a proxy for concentration.",
        )
    ],
    864: [
        extract(
            34,
            "Recommendation 3.14.1",
            "Offer urate lowering in chronic kidney disease with symptomatic hyperuricemia. This addresses elevated urate in that setting only.",
        )
    ],
    958: [
        glucose,
        context(
            70,
            "1:18:38–1:18:44, triglycerides",
            "Land favors normal glucose and triglycerides. No limits for random versus fasting blood sugar are specified.",
        ),
    ],
    966: [glucose],
    1239: [urine_testing],
    1275: [urine_testing],
    6636: [half],
    7077: [steatosis],
    7414: [
        context(
            31,
            "Section 5.6, isolated systolic hypertension",
            "A wide pulse pressure with high systolic pressure can prompt treatment, but the guideline gives no independent goal for the difference.",
            BP,
        )
    ],
}

# An assessment or risk marker need not be an intervention target. These scope
# notes keep ratios, proxies and sampling conditions explicit for both readings.
SCOPES = {
    (
        19,
    ): "Weight alone gives neither height nor body composition. Check whether the rising arm includes weight gain in adults already at healthy weights.",
    (
        21,
        28,
        29,
        30,
        438,
        447,
        474,
    ): "A limb or hip girth or a single skinfold does not uniquely specify abdominal fat, total fat or strength.",
    (
        32,
        6638,
        6639,
        7048,
        7052,
    ): "A different denominator or scaling changes the quantity. There is no unique conversion to waist divided by height.",
    (
        36,
        6628,
        7088,
    ): "The estimate measures mass or adiposity. It cannot be converted uniquely to a strength, body weight or waist target.",
    (
        82,
        83,
        1594,
        6629,
    ): "GINA tracks personal best FEV₁ or peak flow. This reading has no interchangeable goal for that volume or flow.",
    (
        100,
        101,
        102,
        103,
        104,
        105,
        106,
        107,
        108,
        972,
        973,
        974,
        1022,
        1040,
    ): "A count or index can identify a disorder. The survey does not establish its cause or a treatment indication.",
    (
        109,
        110,
    ): "A kidney evaluation uses this blood test. A filtration goal is not interchangeable with a goal for the concentration itself.",
    (
        111,
        113,
        115,
        133,
        850,
        7235,
    ): "Intake recommendations and monitoring during nutrition support do not prescribe a change in this serum concentration in the observed population.",
    (
        121,
        122,
        123,
        124,
        125,
        135,
        965,
        1125,
        960,
    ): "An abnormal result may prompt investigation. A recommendation to investigate a cause does not specify a change in this laboratory value.",
    (
        127,
        128,
        129,
        1454,
    ): "Iron stores, circulating iron and transport proteins have different interpretations. Treatment of confirmed iron deficiency cannot be inferred from this value alone.",
    (
        545,
        682,
        690,
        691,
        692,
    ): "Athlete screening flags ECG abnormalities for evaluation. It gives no direction for changing the measured electrical feature itself.",
    (
        847,
        951,
        6603,
        6626,
        7082,
        7083,
        7084,
        7085,
    ): "The test estimates secretion or insulin resistance. Glucose, weight and lipid goals do not specify a direction for the whole index or secretion measurement.",
    (1099,): "A test for causes of hypertension is not a treatment goal for parathyroid hormone.",
    (
        1064,
        7234,
    ): "Hospital records do not establish anticoagulation treatment or its indication. Drug-specific goals cannot be assigned.",
    (1222, 1226): "A target for one lipid does not set a target for this protein or ratio.",
    (
        6610,
        7075,
    ): "A liver disease evaluation uses this index. Its components can change for different reasons.",
    (
        6636,
    ): "This is an exact transformation of waist-to-height ratio within sex. A ratio of 0.5 equals 24% in men and 36% in women. Higher values mean a higher ratio.",
    (
        6640,
    ): "The visceral adiposity estimate combines body size with lipids. Neither a waist nor a lipid target specifies a target for this combination.",
    (6641,): "Strength relative to body mass can rise through greater strength or lower weight.",
    (
        7152,
        7482,
        7569,
        7483,
    ): "Screening for malnutrition differs from prescribing changes to this composite score.",
}


@lru_cache(None)
def passages(k):
    r = MEASURE[k]
    if not r["allow"]:
        raise ValueError("No Step 9 assessment")
    item = context(r["doc"], r["locator"], r["note"], r.get("ref"))
    note = next((v for keys, v in SCOPES.items() if k in keys), "")
    return dict(assessment=item, scope=note, additional=evidence.get(k, []))
