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
            116,
            "Estimated kidney filtration (CKD-EPI)",
            "Age changes the estimate even when the blood results stay fixed.",
        ),
        Example(
            50, "Apple Watch VO₂max", "The watch uses the wearer’s age to estimate aerobic fitness."
        ),
        Example(
            33,
            "Body fat percentage from a smart scale",
            "We couldn’t establish that the scale estimates in our sources work without age.",
        ),
        Example(
            15,
            "Time in heart rate zones",
            "The recorded protocol allowed zones based on an age-predicted maximum.",
        ),
    ],
    "behavior": [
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
            "People chose their own routes and pace. The timed walk on a fixed course passed.",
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
            6692,
            "Directly measured VO₂max",
            "The test requires gas analysis during maximal exercise.",
        ),
        Example(
            689, "Pulse wave velocity", "The protocol requires specialized arterial recordings."
        ),
        Example(
            36,
            "Fat-free mass index (FFMI)",
            "The study equation needs the raw electrical resistance at 50 kHz. A scale’s muscle estimate won’t supply it.",
        ),
        Example(37, "Whole-body bone density", "The specified measurement requires a DXA scan."),
        Example(
            77,
            "Deep sleep duration",
            "We required recorded brain signals to identify stage N3. A watch provides a different estimate.",
        ),
        Example(
            1285, "White blood cell telomere length", "The protocol needs a specialized DNA assay."
        ),
        Example(
            570,
            "High-sensitivity cardiac troponin T",
            "We classified the assay as a specialist test even though the sample is blood.",
        ),
    ],
    "recognition": [
        Example(
            6669,
            "Neutrophil-to-lymphocyte ratio",
            "Our sources recognized the two cell counts individually. We found no match for their ratio.",
        ),
        Example(
            7153,
            "CRP-to-albumin ratio",
            "Both blood tests qualified separately. The combination had no matching recommendation in our search.",
        ),
        Example(
            7089,
            "Grip strength asymmetry",
            "The sources assessed strength. We found no match for the gap between hands.",
        ),
        Example(23, "Chest circumference", "Guidance on abdominal size didn’t cover chest size."),
        Example(
            41,
            "Running ground contact time",
            "Guidance on fitness and walking didn’t single out this aspect of running technique.",
        ),
        Example(
            843,
            "Rheumatoid factor",
            "It appeared in a cited paper’s title. We found no assessment in the recommendations themselves.",
        ),
    ],
    "reviews": [
        Example(
            56,
            "Push-up count",
            "A military review discussed injury risk. We couldn’t verify a dedicated review or pooled analysis of the count.",
        ),
        Example(
            58,
            "Pull-up count",
            "A review of climbing tests listed studies of pull-ups without a dedicated analysis.",
        ),
        Example(
            59,
            "Dead hang time",
            "The reviews we found covered climbing holds or bent-arm hangs. Our test used straight arms on a bar.",
        ),
        Example(
            6625,
            "Waist-to-calf ratio",
            "We found it in one study within a broader review of obesity and muscle loss.",
        ),
        Example(
            6693,
            "VO₂max calculated from the Cooper run",
            "The reviews we found assessed running distance. We couldn’t verify one dedicated to this conversion.",
        ),
        Example(
            6687,
            "Three-word delayed recall",
            "Reviews of dementia screens assessed the combined score. We found no separate analysis of this item.",
        ),
    ],
    "surveys": [
        Example(
            6462,
            "Heart rate variability (RMSSD)",
            "We found resting ECGs across ages but couldn’t link this reading to usable survival records.",
        ),
        Example(
            39,
            "Cooper 12-minute run distance",
            "We couldn’t obtain usable follow-up linked to individual distances.",
        ),
        Example(
            934,
            "Single-leg balance time",
            "One age study timed up to 60 seconds. A test capped at 10 seconds can’t distinguish a 15-second stand from a 50-second one.",
        ),
        Example(
            52,
            "Leg press maximum",
            "The competition records we checked reported squats, bench presses and deadlifts. They contained no leg press result.",
        ),
        Example(
            6688,
            "Back squat maximum",
            "The reference group consisted of competitive powerlifters, selected for the very ability being tested.",
        ),
        Example(
            948,
            "Vertical jump height",
            "The Norwegian fitness data supplied jump heights. We lacked usable mortality follow-up for this test.",
        ),
        Example(
            6458,
            "Trail Making Test B",
            "We had completion times for alternating numbers and letters, but no suitable mortality linkage.",
        ),
        Example(
            64,
            "Usual walking speed",
            "The timed 20-foot walk started at age 50. The younger group walked on a treadmill.",
        ),
    ],
    "trajectories": [
        Example(
            8,
            "Diastolic blood pressure",
            "The midlife rise gave way to a fall even among people who lived another 15 years.",
        ),
        Example(
            27,
            "Body mass index",
            "The median flattened in midlife and then fell, including among long-term survivors.",
        ),
        Example(951, "Fasting insulin", "The late decline persisted among survivors."),
        Example(
            1224,
            "Directly measured LDL cholesterol",
            "The curve levelled off and turned down. We assessed calculated LDL separately.",
        ),
        Example(
            6615,
            "Laboratory Frailty Index",
            "The fitted median stayed flat even though individuals had different numbers of deficits.",
        ),
        Example(
            98,
            "Apolipoprotein B",
            "The late decline persisted in men. The curve in women levelled off and passed.",
            "men",
        ),
        Example(
            97,
            "Fasting triglycerides",
            "The downturn persisted among male survivors. Women’s readings rose to a plateau.",
            "men",
        ),
        Example(130, "Vitamin D", "The women’s curve changed direction repeatedly.", "women"),
    ],
    "direction": [
        Example(
            9,
            "Resting heart rate",
            "The younger groups had faster pulses. Treating that as the target would reward a faster resting pulse.",
        ),
        Example(
            71,
            "Sleep duration",
            "Both short and long sleep can signal trouble. A single direction would reward one extreme.",
        ),
        Example(
            109,
            "Blood creatinine",
            "A lower reading can reflect better kidney filtration or less muscle.",
        ),
        Example(
            138,
            "Total testosterone",
            "The age-related decline alone couldn’t establish that higher levels are better throughout the observed range.",
        ),
        Example(30, "Calf circumference", "A larger calf could reflect muscle, fat or fluid."),
        Example(
            1517,
            "Serum cotinine",
            "Matching the younger group would reward higher nicotine exposure.",
        ),
        Example(
            130,
            "Vitamin D",
            "The younger men had lower levels. We had no basis for treating that lower level as the goal.",
            "men",
        ),
        Example(
            95,
            "Total cholesterol",
            "A decline can reflect changes in very different cholesterol fractions.",
            "women",
        ),
    ],
    "screen": [
        Example(
            6656,
            "Heart rate recovery at about 110 seconds",
            "In women, C reached {women_c} with only {women_deaths} deaths. The adjusted p-value was {women_q}.",
        ),
        Example(
            17,
            "Heart rate recovery at about 50 seconds",
            "C was {men_c} in men and {women_c} in women, based on {men_deaths} and {women_deaths} deaths respectively.",
        ),
        Example(
            165,
            "Visual reaction time",
            "C was {men_c} in men and {women_c} in women. Neither passed after adjustment.",
        ),
        Example(
            73,
            "Time awake after falling asleep",
            "C was {men_c} in men and {women_c} in women. Both estimates were inconclusive.",
        ),
        Example(
            911,
            "Five fast chair rises",
            "The result missed the cutoff in men (adjusted p = {men_q}). It passed in women.",
            "men",
        ),
        Example(
            2145,
            "Blood mercury",
            "C was {men_c}. Deaths tended to occur in the opposite order to the one we predicted.",
            "men",
        ),
        Example(
            7074,
            "Combined grip strength",
            "The sum of both hand maxima fell short (adjusted p = {women_q}). The strongest single grip passed.",
            "women",
        ),
        Example(
            93,
            "Calculated LDL cholesterol (Friedewald)",
            "C was {women_c}, close to chance. Men’s readings had already fallen out at the age-trend check.",
            "women",
        ),
    ],
    "model": [
        Example(
            528,
            "First systolic pressure reading",
            "The visit average represents the cuff readings in the model.",
        ),
        Example(
            953,
            "Plasma glucose regardless of fasting",
            "We kept the fasting result from the same draw when the fast was verified.",
        ),
        Example(
            6636,
            "Relative fat mass",
            "Within each sex, it ranks people in the same order as waist divided by height.",
        ),
        Example(
            6637,
            "Body roundness index",
            "It gives the same ordering as waist divided by height too.",
        ),
        Example(
            6645,
            "QUICKI insulin sensitivity index",
            "It reverses the ordering of HOMA-IR. We kept HOMA-IR.",
            "women",
        ),
        Example(
            7081,
            "Atherogenic index of plasma",
            "We kept the triglyceride-to-HDL ratio. Taking its logarithm leaves the ranking intact.",
            "women",
        ),
    ],
    "panel": [
        Example(
            53,
            "Best grip strength",
            "It passed the mortality screen with C = {men_c} in men and {women_c} in women.",
        ),
        Example(
            117, "Cystatin C", "Its individual C-index was {men_c} in men and {women_c} in women."
        ),
        Example(
            31,
            "Waist-to-height ratio",
            "Both shorter equations use waist and thigh measurements. Neither asks for height.",
        ),
        Example(
            1512,
            "Blood lead",
            "It predicted mortality in both groups but neither shorter equation uses it.",
        ),
        Example(
            2125,
            "Blood cadmium",
            "It ranked deaths well on its own (C = {men_c}). Only the women’s equation kept it.",
            "men",
        ),
        Example(
            85,
            "Fasting glucose",
            "The men’s equation uses HbA1c. The women’s equation uses fasting glucose.",
            "men",
        ),
        Example(
            87,
            "HbA1c",
            "It passed individually (C = {women_c}). Only the men’s equation kept it.",
            "women",
        ),
        Example(
            98,
            "Apolipoprotein B",
            "Women’s readings passed the mortality test (C = {women_c}). Men’s readings had already failed the age-trend check.",
            "women",
        ),
    ],
}

HEADINGS = {
    "model": "Readings represented by another measurement",
    "panel": "Finalists left out of the shorter equations",
}


def exclusions(cat):
    """Reject stale examples at build time, including a change in just one sex."""
    chapters = {}
    for step, (_, slug) in enumerate(STEPS, 1):
        if slug not in EXAMPLES:
            continue
        rows = []
        for example in EXAMPLES[slug]:
            key = example.key
            values = {}
            path = f"test/{key}"
            label = ""
            if example.rating:
                path = f"entry/{key}"
                valid = step == 2 and any(
                    item["decision"] == "rating" for item in cat["raw"][key]["choices"]
                )
            elif step < 9:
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
                        values[s + "_c"] = f"{stats['c']:.3f}"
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
        chapters[slug] = dict(title=HEADINGS.get(slug, "Notable exclusions"), rows=rows)
    return chapters


def markdown(block, link):
    lines = ["## " + block["title"], ""]
    for item in block["rows"]:
        name = link(item["path"], item["name"])
        group = f" ({item['group'].lower()})" if item["group"] else ""
        lines.append(f"- {name}{group} — {item['reason']}")
    return "\n".join(lines)
