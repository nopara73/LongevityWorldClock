"""Editorial examples drawn from the recorded exits, shared by the chapters and reader."""

from typing import NamedTuple

from .steps import STEPS
from .study import SIDES


class Example(NamedTuple):
    key: int
    name: str
    reason: str
    side: str | None = None
    rating: bool = False


# Familiar targets, alternatives that met different fates and instructive near misses.
# An example in the later steps applies to both sexes unless explicitly restricted.
EXAMPLES = {
    "filters": [
        Example(
            8324,
            "Fried frailty phenotype",
            "Weak grip is measured, but the score also asks people how often they feel exhausted.",
            rating=True,
        ),
        Example(
            8667,
            "Apparent age in a photograph",
            "The result depends on the ages observers assign to a face.",
            rating=True,
        ),
        Example(
            8342,
            "Depression symptoms (PHQ-9)",
            "A precise sum still depends on how often someone says they experienced each symptom.",
            rating=True,
        ),
        Example(
            8683,
            "UCLA Loneliness Scale",
            "It asks how isolated someone feels. Two people with the same social contacts can answer differently.",
            rating=True,
        ),
        Example(
            8216,
            "Comfortable breath hold (BOLT)",
            "The timer stops at the first urge to breathe, which the participant judges.",
            rating=True,
        ),
        Example(
            8388,
            "Duke treadmill score",
            "Two people with the same exercise time and ECG can report different amounts of chest pain.",
            rating=True,
        ),
        Example(
            8393,
            "Perceived exertion (Borg scale)",
            "The participant rates how hard the exercise feels.",
            rating=True,
        ),
        Example(
            8407,
            "Self-rated health (EQ VAS)",
            "The person chooses where to put their health on a 0–100 scale.",
            rating=True,
        ),
        Example(8666, "Subjective age", "The number records how old someone feels.", rating=True),
        Example(
            8796,
            "Pittsburgh Sleep Quality Index",
            "The total incorporates the sleeper’s own rating of sleep quality.",
            rating=True,
        ),
        Example(
            6851,
            "Sitting–rising test",
            "An observer can deduct points for a partial loss of balance.",
        ),
        Example(
            6616,
            "Berg Balance Scale",
            "The examiner grades how safely the person performs the tasks.",
        ),
    ],
    "age-dependency": [
        Example(
            6564,
            "Klemera–Doubal biological age",
            "The implementation we examined combines the estimate from blood tests with the person’s actual age.",
        ),
        Example(
            6587,
            "WHOOP Age",
            "We couldn’t verify that the proprietary calculation works without a birthday.",
        ),
        Example(
            6661,
            "Oura Sleep Score",
            "The published list of inputs didn’t let us rule out an age-dependent calculation.",
        ),
        Example(
            34,
            "Muscle mass from a smart scale",
            "The scale estimates muscle from impedance. Its documentation didn’t establish that the estimate is independent of age.",
        ),
        Example(
            6608,
            "FIB-4 liver fibrosis index",
            "Age multiplies the AST blood test result in the numerator.",
        ),
        Example(
            6613,
            "FRAX fracture risk",
            "Even with a bone scan, the ten-year risk calculation uses age.",
        ),
        Example(
            1618,
            "FEV₁ as a percentage of predicted",
            "The expected lung volume depends on age. The volume in litres passed.",
        ),
        Example(
            882,
            "Full-scale IQ (WAIS-5)",
            "The test converts raw performance to a score relative to people of the same age.",
        ),
        Example(
            6562,
            "Blood PhenoAge",
            "Age contributes to the score alongside nine blood measurements.",
        ),
        Example(
            6574,
            "GrimAge",
            "The original formula combines DNA methylation estimates with chronological age.",
        ),
        Example(
            6657,
            "Six-minute walk as a percentage of predicted distance",
            "The reference distance depends on age. The measured distance survived this check.",
        ),
        Example(
            654,
            "Final exercise bike workload in UK Biobank",
            "Age helped determine the workload the rider was assigned.",
        ),
        Example(
            6922,
            "Annual change in CKD-EPI filtration estimate",
            "Both estimates use age. Subtracting them does not remove its effect.",
        ),
        Example(
            15,
            "Time in heart rate zones",
            "The recorded protocol allowed zones based on an age-predicted maximum.",
        ),
    ],
    "personal-history": [
        Example(
            6827,
            "Father’s age at death",
            "It records a relative’s lifespan. Two people in identical health can have different family histories.",
        ),
        Example(
            6832,
            "Age at menopause",
            "It dates a past event. A hormone measurement today answers a different question.",
        ),
        Example(
            6950,
            "Age at first heart attack",
            "A recovery can change current heart function while leaving this date fixed.",
        ),
        Example(
            7560,
            "Years spent exercising",
            "Time spent training stays on the record even after a person loses the fitness they gained.",
        ),
        Example(
            7559,
            "Time since quitting smoking",
            "Two nonsmokers with the same lung function can have quit decades apart.",
        ),
        Example(
            162,
            "Decayed, missing and filled teeth",
            "The total includes past tooth loss and fillings alongside active decay.",
        ),
        Example(
            6886,
            "Recent antibiotic use",
            "The count includes completed courses even when the infection has cleared.",
        ),
        Example(
            7044,
            "Smoking pack-years",
            "The same current lung function can follow very different amounts of smoking.",
        ),
        Example(6830, "Birth weight", "The reading describes the person at birth."),
        Example(
            6953, "Previous operations", "The count stays on the record after a complete recovery."
        ),
        Example(
            6835,
            "Falls in the past year",
            "A fall remains in the count even after someone has regained their balance.",
        ),
        Example(6707, "Life’s Essential 8", "The total depends on when a former smoker quit."),
    ],
    "progression": [
        Example(
            6915,
            "Annual loss of grip strength",
            "A person who held steady at 40 kgf and one who fell from 50 to 40 kgf have the same grip today.",
        ),
        Example(
            7561,
            "Seven-night change in heart rate variability",
            "Reversing the nights reverses the change. It leaves the average unchanged.",
        ),
        Example(
            7562,
            "Change in mean home systolic pressure",
            "The calculation subtracts an earlier average. A week of readings used to estimate current pressure would qualify.",
        ),
        Example(
            6917,
            "Annual decline in aerobic fitness",
            "The result measures fitness lost between tests, even if current capacity is still high.",
        ),
        Example(
            6921,
            "Change in cognitive test score",
            "It takes two examinations to calculate the decline. The current score passed.",
        ),
        Example(
            78,
            "Overnight wrist temperature deviation",
            "An identical temperature gives different results depending on each wearer’s earlier baseline.",
        ),
        Example(
            7549,
            "Vitamin D response to supplementation",
            "A small rise from a high starting value can end at the same level as a large rise from a low one.",
        ),
        Example(
            7522, "Change in body weight", "The difference between weighings measures gain or loss."
        ),
        Example(
            7523,
            "Average weekly weight change",
            "Dividing the difference by elapsed time gives the rate of change.",
        ),
        Example(
            7524,
            "Change in body mass index",
            "Two people at the same BMI can have opposite changes.",
        ),
        Example(
            6916,
            "Annual decline in lung function",
            "The result measures the loss in forced expiratory volume between tests.",
        ),
        Example(6914, "Telomere attrition", "The rate of shortening depends on two examinations."),
    ],
    "behavior": [
        Example(
            75,
            "Sleep Regularity Index",
            "A weekend alarm can make sleep and wake times match across days by cutting sleep short.",
        ),
        Example(
            71,
            "Sleep duration",
            "Someone who cuts an eight-hour night short with an alarm can sleep longer simply by switching it off.",
        ),
        Example(
            6480,
            "Night-to-night variation in sleep duration",
            "Shortening the longer nights to match the shorter ones can eliminate the variation.",
        ),
        Example(
            7066,
            "Sleep midpoint variability",
            "With a steady sleep onset, a fixed wake-up time can bring the midpoints into line.",
        ),
        Example(
            6481,
            "Sleep onset variability",
            "Someone who falls asleep promptly can reduce the variation by giving up voluntary late nights.",
        ),
        Example(
            73,
            "Wake after sleep onset",
            "Getting up instead of going back to sleep ends the count at that awakening. The intervening wakeful minutes disappear.",
        ),
        Example(
            7285,
            "Fraction of monitored time asleep",
            "Even with the same recording time, dropping an early alarm can increase the minutes spent asleep.",
        ),
        Example(
            72,
            "Time to fall asleep",
            "Going to bed later can shorten the wait without changing when sleep begins.",
        ),
        Example(
            7132,
            "Day–night activity contrast",
            "Moving a workout to a quieter part of the day can alter the contrast without changing fitness.",
        ),
        Example(
            7163,
            "XGBAge from an activity monitor",
            "Changing a daily schedule changes the movement pattern used to estimate age.",
        ),
        Example(
            1488,
            "24-hour urinary sodium",
            "A brief change in salt intake can alter the amount excreted. We assessed blood sodium separately.",
        ),
        Example(
            799,
            "Blood alcohol",
            "Abstaining before a test can change the reading without reversing any underlying damage.",
        ),
        Example(
            6833,
            "Current medication count",
            "The count reflects what a person takes. Taking fewer medicines needn’t mean better health.",
        ),
        Example(
            6865,
            "Slowing over a 400-metre walk",
            "Starting more slowly can reduce the difference between early and late laps.",
        ),
        Example(
            42,
            "Vertical oscillation while running",
            "Runners can change how much they bounce by changing technique.",
        ),
        Example(
            64,
            "Usual walking speed",
            "Timing a 20-foot or 20-metre course does not change the instruction to walk at a comfortable pace.",
        ),
        Example(
            63,
            "Timed Up and Go at normal pace",
            "The separate fast up-and-go test has a different goal.",
        ),
        Example(
            6538,
            "Short Physical Performance Battery",
            "The total includes a usual-pace walk. We assessed rapid chair rises separately.",
        ),
        Example(
            1849,
            "Time to enter the first digit during a hearing test",
            "Participants were never instructed to respond quickly.",
        ),
        Example(
            1517,
            "Serum cotinine",
            "Abstaining from smoking can lower it before health improves. The test also picks up secondhand smoke.",
        ),
        Example(
            11,
            "Awake respiratory rate",
            "Someone can slow their breathing during the count. We kept the rate measured during sleep.",
        ),
        Example(
            74,
            "Sleep efficiency",
            "Spending less time awake in bed can raise this percentage with exactly the same sleep.",
        ),
        Example(
            6550,
            "Running stride length",
            "A change of technique can alter stride length at a given speed.",
        ),
        Example(
            6547,
            "Estimated six-minute walk distance",
            "The watch infers the distance from everyday activity. We kept the distance walked during the actual test.",
        ),
        Example(
            67,
            "Daily step count",
            "Counts how much someone walked that day, including trips of any length or pace.",
        ),
        Example(
            69,
            "Sedentary time",
            "Records time spent inactive. Someone with excellent fitness can spend a day sitting.",
        ),
        Example(
            43,
            "Running power",
            "The device recorded the effort the runner chose during an ordinary run.",
        ),
        Example(
            7197,
            "Everyday walking speed",
            "People chose the pace and route. We also removed walks at usual pace on a fixed course.",
        ),
        Example(
            6624,
            "Protein intake per kilogram",
            "Dividing by body weight still measures what someone ate.",
        ),
        Example(
            6675,
            "Healthy Eating Index 2015",
            "The score grades food choices against dietary guidelines.",
        ),
    ],
    "modifiability": [
        Example(
            544,
            "Coronary artery calcium",
            "An intervention can lower cardiovascular risk while the calcium score continues to rise.",
        ),
        Example(
            512,
            "Ankle–brachial pressure index",
            "Training can help someone walk farther while the pressure ratio at rest barely changes.",
        ),
        Example(
            6801,
            "APOE ε4 copies",
            "The inherited count stays fixed even if the person reduces their risk of dementia.",
        ),
        Example(
            1290,
            "Hippocampal volume",
            "Some trials reported growth, but exercise trials taken together didn’t show reliable enlargement.",
        ),
        Example(
            6677,
            "Plasma phosphorylated tau 217",
            "Some specialist treatments can change it. We found no comparable everyday route.",
        ),
        Example(
            6825,
            "Clonal blood cell mutations",
            "Reducing a clone’s associated health risks doesn’t remove the mutation from blood cells.",
        ),
        Example(
            2376,
            "PCB-153",
            "It accumulates in fat and clears slowly. Cutting exposure changes future intake much faster than the stored amount.",
        ),
        Example(
            6623,
            "Unaided hearing threshold",
            "A hearing aid amplifies sound. It cannot raise the ear’s sensitivity when tested without the aid.",
        ),
        Example(
            1770,
            "Presenting distance vision",
            "New glasses can improve the chart result through optical correction alone.",
        ),
        Example(
            1651,
            "Range of near focus",
            "Reading glasses can compensate for the loss of focusing range without restoring it.",
        ),
        Example(
            99,
            "Lipoprotein(a)",
            "Largely inherited. The concentration can change, but everyday habits usually have little effect.",
        ),
        Example(
            6723,
            "Genetic risk score for coronary artery disease",
            "A person’s risk can change while the inherited score stays fixed.",
        ),
        Example(
            26,
            "Adult height",
            "A change in posture can shift the reading without changing bone length.",
        ),
        Example(
            431,
            "Shoulder width",
            "The scan measures the skeleton. Building shoulder muscle can change the outline while leaving this span unchanged.",
        ),
        Example(
            161,
            "Natural tooth count",
            "An implant can restore chewing without increasing the number of natural teeth.",
        ),
    ],
    "access": [
        Example(
            6476,
            "Directly measured peak oxygen uptake",
            "A treadmill gives the workload. Measuring oxygen uptake requires a calibrated gas analyzer.",
        ),
        Example(
            924,
            "Lactate threshold",
            "The protocol calls for blood samples at successive exercise intensities.",
        ),
        Example(675, "NT-proBNP", "Access often depends on an evaluation for heart failure."),
        Example(
            80,
            "Apnea–hypopnea index",
            "Counting breathing events per hour of sleep requires scored breathing and sleep recordings.",
        ),
        Example(
            7279,
            "Forced vital capacity after a bronchodilator",
            "A home spirometer covers the basic test. The repeat requires medication, supervision and a timed wait.",
        ),
        Example(
            1268,
            "Liver stiffness",
            "The exact value requires transient elastography. An ordinary ultrasound doesn’t supply it.",
        ),
        Example(
            815,
            "IGF-1",
            "We couldn’t establish routine access to this growth-factor assay outside endocrine evaluations.",
        ),
        Example(
            6893,
            "GDF-15",
            "The concentration requires a dedicated protein assay that routine panels rarely provide.",
        ),
        Example(
            6570,
            "Horvath methylation age",
            "The estimate requires methylation readings at specific DNA sites.",
        ),
        Example(
            6904,
            "Gut microbial diversity",
            "The Shannon index needs a microbial abundance profile. A routine stool test doesn’t supply one.",
        ),
        Example(
            6901,
            "Microplastics in blood",
            "The lab has to identify polymers and control contamination during collection and analysis.",
        ),
        Example(
            931,
            "Pinch strength",
            "A standard grip dynamometer can’t isolate finger pinch. The separate gauge is mainly available in hand therapy.",
        ),
        Example(
            6582,
            "DunedinPACE",
            "A routine blood draw supplies the sample. Reading the DNA methylation pattern requires a specialized assay.",
        ),
        Example(
            1512,
            "Blood lead",
            "Blood lead testing often depends on a recognized exposure risk or access to a specialist laboratory.",
        ),
        Example(
            2125,
            "Blood cadmium",
            "We couldn’t establish that local providers in most countries routinely offer this trace-metal assay.",
        ),
        Example(
            117,
            "Cystatin C",
            "Some laboratories offer it. We couldn’t establish routine access in most countries.",
        ),
        Example(
            570,
            "High-sensitivity troponin T",
            "The requested cardiac assay is mainly available through acute care. Some hospitals use a different assay.",
        ),
        Example(689, "Pulse wave velocity", "The protocol needs specialized arterial recordings."),
        Example(37, "Whole-body bone density", "This result requires a DXA scan."),
        Example(
            1771,
            "Mean gum attachment loss",
            "A routine dental visit rarely yields measurements at all the specified sites.",
        ),
        Example(
            1285,
            "White blood cell telomere length",
            "The exact assay requires specialized DNA testing.",
        ),
        Example(
            7182,
            "Leg press power per kilogram",
            "A standard gym can provide the weight lifted but usually cannot measure the velocity of the lift.",
        ),
    ],
    "recognition": [
        Example(
            6641,
            "Grip strength per kilogram",
            "Grip tests measure strength. The ratio can rise when a person loses weight without getting stronger. We found no recommendation for this adjustment.",
        ),
        Example(
            7061,
            "Leg press per kilogram",
            "The maximum load qualified. Dividing by body weight changes what the test measures.",
        ),
        Example(
            57,
            "Plank hold time",
            "The guidance supports testing strength. A timed hold tests endurance.",
        ),
        Example(
            59,
            "Dead hang time",
            "Hanging from a bar measures how long you can sustain a load. The grip recommendation concerns maximum force.",
        ),
        Example(
            438,
            "Subscapular skinfold",
            "We found advice for other sites and evidence for sums that include this fold. Neither establishes a use for this site on its own.",
        ),
        Example(
            76,
            "REM sleep duration",
            "Advice to measure sleep and wake times doesn’t establish a use for minutes in REM sleep.",
        ),
        Example(
            77,
            "Deep sleep duration",
            "We found no recommendation to track the number of minutes an adult spends in stage N3.",
        ),
        Example(
            7478,
            "Overnight respiratory rate",
            "Counting breaths during an acute asthma assessment is a different protocol from averaging them overnight.",
        ),
        Example(
            6671,
            "Systemic immune-inflammation index",
            "The blood count supplies all three ingredients. We found no recommendation to use this particular combination.",
        ),
        Example(
            999,
            "Fibrinogen",
            "The sources discuss cardiovascular risk without recommending this plasma test for that purpose.",
        ),
        Example(
            48,
            "Fixed-distance rowing time",
            "The entry allowed any distance. Evidence for a 2,000 m endurance test doesn’t extend to a sprint.",
        ),
        Example(
            6512,
            "Maximum breath hold after inhalation",
            "Holding the breath doesn’t measure how fast air leaves the lungs during a forced expiration.",
        ),
        Example(
            6929,
            "Visit-to-visit HbA1c variability",
            "Variation over months is different from the glucose fluctuations recorded by a continuous monitor.",
        ),
        Example(
            6644,
            "HOMA estimate of beta-cell function",
            "Recommendations to estimate insulin resistance don’t establish a use for the separate estimate of insulin secretion.",
        ),
        Example(
            6669,
            "Neutrophil-to-lymphocyte ratio",
            "Recommendations for a blood count don’t establish a use for the ratio.",
        ),
        Example(
            7153,
            "CRP-to-albumin ratio",
            "We could verify uses of both ingredients separately. We found no qualifying use for the ratio.",
        ),
        Example(
            7089,
            "Grip strength asymmetry",
            "Guidance on low strength doesn’t establish how to use the gap between hands.",
        ),
        Example(
            7202,
            "Chest expansion",
            "Advice to track muscle size with a tape doesn’t cover the change in chest girth between inhaling and exhaling.",
        ),
        Example(
            961,
            "Insulin without a verified fast",
            "An arbitrary draw can’t substitute for a fasting sample or a specified challenge.",
        ),
        Example(
            843,
            "Rheumatoid factor",
            "An assay interference note gave no reason to measure rheumatoid factor itself.",
        ),
    ],
    "reviews": [
        Example(
            18,
            "Systolic pressure change three minutes after standing",
            "The reviews combined readings taken at different times after standing.",
        ),
        Example(
            674,
            "Nighttime pressure dip in mmHg",
            "The reviews assessed percentage drops, ratios or categories. An absolute drop depends on starting pressure.",
        ),
        Example(
            90,
            "Time below 70 mg/dL on a glucose monitor",
            "The review reported this outcome descriptively. We couldn’t verify a dedicated synthesis.",
        ),
        Example(
            1599,
            "Air exhaled in six seconds (FEV₆)",
            "The review evaluated a ratio using this volume. It didn’t assess the volume on its own.",
        ),
        Example(
            6658,
            "Lung age",
            "The review asked whether feedback helped people quit smoking. It didn’t assess the age estimate itself.",
        ),
        Example(
            6642,
            "Grip strength divided by BMI",
            "The ratio appeared alongside other strength measures without a separate synthesis.",
        ),
        Example(
            6460,
            "Median reaction time on the vigilance test",
            "The sleep-loss review pooled several measures of speed. We couldn’t isolate the median from this ten-minute test.",
        ),
        Example(
            7191,
            "Weaker hand’s best grip",
            "The smaller of two hand maxima differs from grip by side, dominance or asymmetry. Both hands still contribute to the combined result.",
        ),
        Example(
            56,
            "Push-up count",
            "We found push-ups within a review of military injuries, without a dedicated analysis of the test.",
        ),
        Example(
            58,
            "Pull-up count",
            "A climbing review listed studies of pull-ups without a dedicated synthesis.",
        ),
        Example(
            6693,
            "VO₂max calculated from the Cooper run",
            "We found reviews of running distance but couldn’t verify one dedicated to the conversion.",
        ),
        Example(
            6687,
            "Three-word delayed recall",
            "Reviews of dementia screens assessed the combined score. We found no dedicated analysis of this item.",
        ),
    ],
    "surveys": [
        Example(
            6478,
            "Bench press maximum",
            "The Aerobics Center study reported grouped results. Individual loads and follow-up require research approval.",
        ),
        Example(
            89,
            "Time in the glucose target range",
            "CGMacros has continuous readings without mortality follow-up. A single blood draw can’t supply time in range.",
        ),
        Example(
            6555,
            "24-hour mean systolic pressure",
            "We couldn’t obtain a linked ambulatory series. Clinic measurements miss sleep and much of the day.",
        ),
        Example(
            6553,
            "Home systolic pressure",
            "The available measurements came from examination rooms. We needed a series taken at home.",
        ),
        Example(
            2655,
            "Calculated remnant cholesterol",
            "We needed directly measured LDL. Substituting the available calculated LDL would have reproduced a triglyceride-based estimate.",
        ),
        Example(
            885,
            "Montreal Cognitive Assessment",
            "The records with this score lacked survival times. The linked Houston study used a different cognitive test.",
        ),
        Example(
            6676,
            "Chair stands in 30 seconds",
            "We had follow-up for the time to complete five stands. That doesn’t tell us how many a person completed in 30 seconds.",
        ),
        Example(
            22,
            "Neck circumference",
            "The US Army survey measured neck size but supplied no linked survival times.",
        ),
        Example(
            1101,
            "Prolactin",
            "Only men had a linked result. Their readings still had to qualify for the survival analysis.",
            side="women",
        ),
        Example(
            39,
            "Cooper 12-minute run distance",
            "We couldn’t obtain individual follow-up linked to the distances.",
        ),
        Example(
            934,
            "Single-leg balance time",
            "A ten-second pass or fail cannot distinguish a 15-second stand from a 50-second one.",
        ),
        Example(
            52,
            "Leg press maximum",
            "The Cooper Center records require research approval. We couldn’t get individual loads together with follow-up.",
        ),
        Example(
            6688,
            "Back squat maximum",
            "We found lifting results and a mortality study using a different leg exercise. Neither supplied the required link.",
        ),
        Example(
            948,
            "Vertical jump height",
            "The Norwegian performance study reported jump heights without usable individual mortality follow-up.",
        ),
        Example(
            6458,
            "Trail Making Test B",
            "The records we found for alternating numbers and letters lacked matching survival times.",
        ),
        Example(
            17,
            "One-minute heart rate recovery",
            "The US treadmill test measured the drop about 50 seconds after a submaximal stage. That cannot supply a drop from peak at 60 seconds.",
        ),
        Example(
            23,
            "Chest circumference",
            "The Union Army examinations recorded chest girth at rest. We couldn’t obtain the individual records with follow-up.",
        ),
    ],
    "screen": [
        Example(
            6860,
            "Fast walking speed",
            "We had just {men_pairs} pairs of men and {women_pairs} pairs of women.",
        ),
        Example(
            911,
            "Five fast chair rises",
            "We got {men_c} right in men and {women_c} in women. Neither result gave us much confidence.",
        ),
        Example(
            6462,
            "Resting heart rate variability (RMSSD)",
            "We could test the prediction on only {men_pairs} pairs of men. In women we couldn’t learn the curve in one group and test it in another.",
        ),
        Example(
            93,
            "LDL cholesterol",
            "We got {men_c} right in men and {women_c} in women, close to the 50% we’d expect by chance.",
        ),
        Example(
            138,
            "Total testosterone",
            "Predictions were barely above chance in men ({men_c}) and women ({women_c}).",
        ),
        Example(
            7074,
            "Combined grip strength",
            "Adding up the best effort from each hand worked in men. In women the evidence was too weak.",
            "women",
        ),
        Example(
            98,
            "Apolipoprotein B",
            "We got {men_c} right in men and {women_c} in women. Neither result passed the second test.",
        ),
        Example(
            884,
            "Mini-Mental State Examination",
            "This test of memory and thinking scored {men_c} in men on just {men_pairs} pairs. In women the adjusted p-value was {women_q}, just above our cutoff of 0.05.",
        ),
    ],
    "direction": [
        Example(
            19,
            "Body weight",
            "Losing muscle and losing fat can look the same on a scale.",
        ),
        Example(
            36,
            "Fat-free mass index",
            "People at both extremes tended to die earlier. We couldn’t justify giving someone a worse score for having more lean mass.",
        ),
        Example(
            110,
            "Blood urea nitrogen",
            "High values can signal impaired kidney function. Only the association with low values was clear.",
        ),
        Example(
            545,
            "Rate-corrected QT interval",
            "Our predictions favored shorter intervals, even though an unusually short interval on an ECG can also be a warning sign.",
        ),
        Example(
            27,
            "Body mass index",
            "We found a clear pattern at high BMI only. We needed evidence at both ends.",
            "women",
        ),
        Example(
            8,
            "Diastolic blood pressure",
            "The whole curve predicted mortality. When we checked low and high readings separately, neither result was clear.",
            "women",
        ),
    ],
    "model": [
        Example(
            6636,
            "Relative fat mass",
            "Within each sex this gives the same ranking as waist divided by height.",
        ),
    ],
}


def panel_examples(cat):
    examples = []
    for k in (
        53,
        7074,
        884,
        31,
        135,
        7,
        8,
        9,
        27,
        87,
        1125,
        98,
        81,
        82,
        85,
        118,
        106,
        20,
        100,
        6603,
        123,
    ):
        record = cat["metrics"].get(k, {})
        omitted = [s for s in SIDES if record.get(s, {}).get("exit") == "selection"]
        if not omitted:
            continue
        label = record["name"]
        note = (
            "Used alone, it got "
            + " and ".join(
                "{"
                + s
                + "_c} right across {"
                + s
                + "_pairs} pairs"
                + (" in " + s if len(omitted) > 1 else "")
                for s in omitted
            )
            + "."
        )
        examples.append(Example(k, label, note, None if len(omitted) == 2 else omitted[0]))
    return examples


HEADINGS = {
    "model": "Readings represented by another measurement",
    "panel": "Finalists left out of the shorter equations",
}


def exclusions(cat, *, through=None):
    """Reject stale examples at build time, including a change in just one sex."""
    chapters = {}
    examples = dict(EXAMPLES)
    if through is None:
        examples["panel"] = panel_examples(cat)
    for step, (_, slug) in enumerate(STEPS, 1):
        if through is not None and step > through:
            break
        if slug not in examples:
            continue
        rows = []
        for example in examples[slug]:
            key = example.key
            values = {}
            path = f"test/{key}"
            label = ""
            if example.rating:
                path = f"entry/{key}"
                valid = step == 2 and any(
                    item["decision"] == "rating" for item in cat["raw"][key]["choices"]
                )
            elif step < 11:
                valid = cat["metrics"][key]["exit"] == step - 1
            else:
                record = cat["metrics"][key]
                exit_code = {"model": "joint", "panel": "selection"}.get(slug, step - 1)
                exits = [s for s in SIDES if record.get(s, {}).get("exit") == exit_code]
                valid = exits == ([example.side] if example.side else list(SIDES))
                if example.side:
                    path += "/" + example.side
                label = example.side.title() if example.side else "Both sexes"
                for s in exits:
                    if stats := record[s].get("mortality"):
                        values[s + "_pairs"] = f"{stats['pairs']:,}"
                        values[s + "_c"] = (
                            f"{stats['c']:.1%}" if stats.get("c") is not None else "unavailable"
                        )
                        values[s + "_q"] = f"{stats['q']:.4f}"
                        values[s + "_deaths"] = f"{stats['deaths']:,}"
            if not valid:
                raise ValueError(f"Recheck Step {step} exclusion for {example.name} ({path})")
            rows.append(
                dict(
                    path=path,
                    name=example.name,
                    reason=example.reason.format(**values),
                    group=label,
                )
            )
        chapters[slug] = dict(title=HEADINGS.get(slug, "Painful losses"), rows=rows)
    return chapters


def repeatability_losses(retest):
    """One pooled decision per biomarker, shared by the chapter and reader."""
    rows = []

    def add(decision, measurements, reason):
        links = []
        for key, name in measurements.items():
            if retest[key]["decision"] != decision:
                raise ValueError(f"Recheck Step 14 explanation for {name}")
            links.append(dict(path=f"test/{key}", name=name))
        rows.append(dict(**links[0], related=links[1:], group="", reason=reason))

    def gain(key, digits=1):
        return f"{retest[key]['pooled']['reduction']:.{digits}%}"

    glucose = retest[85]["pooled"]
    add(
        "insufficient",
        {85: "Fasting glucose"},
        f"The error fell by {gain(85)} in {glucose['n']:,} people. We still couldn’t rule out a "
        f"reduction of 50% or less. Hemoglobin A1c passed at {gain(87)}.",
    )
    platelet = retest[107]
    add(
        "insufficient",
        {107: "Platelet count"},
        f"The {gain(107)} reduction passed the test on its own. This was the only result "
        f"we lost when we corrected for multiple testing "
        f"(p rose from {platelet['pooled']['p']:.3f} to {platelet['q']:.3f}).",
    )
    add(
        "insufficient",
        {94: "HDL cholesterol", 1226: "Total-to-HDL cholesterol ratio"},
        f"HDL barely cleared the cutoff at {gain(94, 2)}. The ratio reached {gain(1226)}. "
        "Neither reduction was statistically distinguishable from 50%.",
    )
    add(
        "insufficient",
        {6638: "A Body Shape Index (ABSI)"},
        f"Waist circumference passed at {gain(20)}. Once we adjusted waist size for height "
        f"and BMI, the reduction fell to {gain(6638)} and no longer passed the statistical test.",
    )
    add(
        "insufficient",
        {6626: "Triglyceride–glucose index"},
        f"The index alone failed the statistical test at {gain(6626)}. "
        f"The version that multiplies it by waist circumference passed at {gain(7084)}.",
    )
    add(
        "insufficient",
        {1239: "Spot urine albumin"},
        f"The estimated reduction was {gain(1239)}. Even with {retest[1239]['pooled']['n']:,} "
        "repeat tests, we couldn’t establish that it exceeded 50%.",
    )
    add(
        "below",
        {118: "Urine albumin-to-creatinine ratio"},
        f"Dividing urine albumin by urine creatinine gave an error reduction of {gain(118, 2)}, "
        f"just {100 * (0.5 - retest[118]['pooled']['reduction']):.2f} percentage points short.",
    )
    add(
        "below",
        {7: "Systolic pressure", 8: "Diastolic pressure", 7414: "Pulse pressure"},
        f"Even with readings averaged at each visit, the error fell by only {gain(7)} for systolic "
        f"pressure and {gain(8)} for diastolic pressure. For pulse pressure the reduction was {gain(7414)}.",
    )
    pulse = retest[9]["pooled"]
    add(
        "below",
        {9: "Resting heart rate"},
        f"Knowing the previous pulse brought the average error down from "
        f"{pulse['population_mae']:.1f} to {pulse['personal_mae']:.1f} beats per minute, "
        f"a reduction of just {gain(9)}.",
    )
    add(
        "below",
        {958: "Serum glucose", 951: "Fasting insulin", 6603: "Insulin resistance (HOMA-IR)"},
        f"Serum glucose without a fasting requirement reached {gain(958)}. Fasting insulin "
        f"reached {gain(951)} and combining it with fasting glucose reached {gain(6603)}.",
    )
    add(
        "below",
        {1125: "C-reactive protein", 108: "White blood cell count", 972: "Lymphocyte count"},
        f"The error fell by {gain(1125)} for C-reactive protein and {gain(108)} for white cells. "
        f"Counting lymphocytes alone came closer at {gain(972)}.",
    )
    add(
        "below",
        {105: "Mean corpuscular hemoglobin concentration"},
        f"Hemoglobin in whole blood passed at {gain(100)}. Its concentration inside red cells "
        f"reached only {gain(105)}.",
    )
    add(
        "below",
        {130: "Vitamin D", 131: "Vitamin B12", 960: "Homocysteine"},
        f"Vitamin D came closest at {gain(130)}, followed by B12 at {gain(131)} "
        f"and homocysteine at {gain(960)}.",
    )
    add(
        "below",
        {127: "Serum iron", 129: "Transferrin saturation"},
        f"Ferritin passed at {gain(126)}. The previous serum iron reading cut the error by only "
        f"{gain(127)} and transferrin saturation by {gain(129)}.",
    )
    add(
        "below",
        {110: "Blood urea nitrogen"},
        f"Knowing the first result cut the error by {gain(110)}. Another kidney marker, "
        f"creatinine, passed at {gain(109)}.",
    )
    add(
        "below",
        {123: "Serum albumin", 124: "Total protein"},
        f"Albumin cut the error by {gain(123)}. Measuring all serum proteins together "
        f"did worse at {gain(124)}.",
    )
    add(
        "below",
        {115: "Calcium", 7235: "Albumin-adjusted calcium"},
        f"Calcium cut the error by just {gain(115)}. Adjusting for albumin reduced "
        f"that advantage to {gain(7235)}.",
    )
    add(
        "below",
        {111: "Sodium", 114: "Bicarbonate"},
        f"The population median was a better guess. Using the first reading increased the error by "
        f"{-retest[111]['pooled']['reduction']:.1%} for sodium and "
        f"{-retest[114]['pooled']['reduction']:.1%} for bicarbonate.",
    )
    add(
        "untested",
        {30: "Calf circumference"},
        "We needed two readings at the widest point of the calf. The available studies "
        "measured elsewhere on the calf or published only summary statistics.",
    )
    add(
        "untested",
        {966: "Two-hour glucose"},
        "At the repeat visit we couldn’t verify how long after the glucose drink the blood was drawn.",
    )
    add(
        "untested",
        {1275: "First-morning urine albumin"},
        "We had repeat spot samples, but couldn’t confirm two first-morning samples from the same person.",
    )
    add(
        "untested",
        {691: "QT interval", 545: "Corrected QT interval", 690: "QRS duration"},
        "The repeat visit files lacked the electrocardiogram readings needed to compare visits.",
    )
    add(
        "untested",
        {974: "Neutrophil count", 973: "Monocyte count"},
        "The automated blood count grouped these cells with others. We couldn’t recover separate counts.",
    )
    add(
        "untested",
        {133: "Magnesium", 135: "Erythrocyte sedimentation rate"},
        "We had no matching second test for either measurement.",
    )
    return dict(title="Painful losses", rows=rows)


def markdown(block, link):
    lines = ["## " + block["title"], ""]
    loss = block["title"] == "Painful losses"
    if loss:
        lines.extend(["| Measurement | Why it fell out |", "|---|---|"])
    for item in block["rows"]:
        name = link(item["path"], item["name"])
        for other in item.get("related", []):
            name += ", " + link(other["path"], other["name"])
        group = f" ({item['group'].lower()})" if item["group"] else ""
        if loss:
            group = "" if item["group"] == "Both sexes" else group
            lines.append(f"| {name}{group} | {item['reason']} |")
        else:
            lines.append(f"- {name}{group} — {item['reason']}")
    return "\n".join(lines)
