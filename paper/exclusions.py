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
            7191,
            "Weaker hand’s best grip",
            "The smaller of two hand maxima differs from grip by side, dominance or asymmetry. Both hands still contribute to the combined result.",
        ),
        Example(
            59,
            "Dead hang time",
            "One climbing review covers the bar test among 63 tests. A dedicated pooled analysis used narrow climbing edges. Neither establishes a review devoted to the ordinary bar hang.",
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
    return examples[:7]


HEADINGS = {
    "model": "Readings represented by another measurement",
    "panel": "Finalists left out of the shorter equations",
}


def exclusions(cat):
    """Reject stale examples at build time, including a change in just one sex."""
    chapters = {}
    examples = {**EXAMPLES, "panel": panel_examples(cat)}
    for step, (_, slug) in enumerate(STEPS, 1):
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


def markdown(block, link):
    lines = ["## " + block["title"], ""]
    for item in block["rows"]:
        name = link(item["path"], item["name"])
        group = f" ({item['group'].lower()})" if item["group"] else ""
        lines.append(f"- {name}{group} — {item['reason']}")
    return "\n".join(lines)
