"""Shared screening chapters and the archived clock chapters. See composition.STAGES for the current clock."""

# The key is the number of the first step in each group, as in a Markdown list.
GROUPS = {
    1: "What qualifies as a biomarker?",
    3: "What makes a worthwhile target?",
    9: "What makes a credible target?",
    11: "What makes a longevity biomarker?",
    15: "How do we build the clock?",
}

CLOCK_GROUPS = {**{k: v for k, v in GROUPS.items() if k < 15}, 16: GROUPS[15]}

# Title, chapter, short navigation label. Lists in the data use zero-based positions.
CHAPTERS = [
    ("Inventory all the ways a human being can be measured", "inventory", "Inventory"),
    ("Decide what qualifies as a biomarker", "filters", "Definitions"),
    ("Eliminate measurements that require chronological age", "age-dependency", "Age input"),
    ("Eliminate measurements of personal history", "personal-history", "Personal history"),
    ("Eliminate measurements of progression", "progression", "Progression"),
    ("Eliminate measurements of volition", "behavior", "Volition"),
    ("Eliminate practically immutable measurements", "modifiability", "Modifiability"),
    ("Eliminate inaccessible measurements", "access", "Access"),
    ("Require a recommended use", "recognition", "Recommended use"),
    ("Require a dedicated systematic review or meta-analysis", "reviews", "Reviews"),
    ("Acquire age and mortality data", "surveys", "Data"),
    ("Require predictive value for mortality", "screen", "Mortality"),
    ("Exclude conflicts with recommendations", "direction", "Medical evidence"),
    ("Eliminate unreliable measurements", "repeatability", "Repeatability"),
    ("Count the readings behind each biomarker", "model", "Inputs"),
    ("Estimate missing measurements and check the estimates", "missing", "Missing readings"),
    ("Group biomarkers that carry similar information", "groups", "Shared information"),
    ("Fit a score that ranks mortality risk", "ranking", "Fitting the score"),
    ("Find how few readings keep 95% of the gain over chance", "panel", "Panel size"),
    ("Check for U-shaped curves and plateaus", "risk-curves", "Risk curves"),
    ("Test the equations on people held out of training", "performance", "Testing the clock"),
    ("Convert the mortality score to years", "years", "Reading the clock"),
]
STEPS = [(name, page) for name, page, _ in CHAPTERS]
TITLES = {page: name for name, page in STEPS}
NUMBER = {page: i for i, (_, page) in enumerate(STEPS, 1)}
# Keep the archived comparison and its reader in their original order.
SCREEN_STEPS = STEPS[:11] + [("Acquire repeatability data", "repeatability"), *STEPS[11:13]]
FILTERS = tuple(label for _, _, label in CHAPTERS[: NUMBER["repeatability"]])
STEP_FOR = {i: i + 1 for i in range(len(FILTERS))}
VIEWS = {
    "inventory": "inventory",
    "repeatability": f"step-{NUMBER['repeatability']}",
    "model": "joint",
    "missing": "gaps",
    "groups": "groups",
    "ranking": "fit",
    "panel": "panel",
    "risk-curves": "bends",
    "performance": "results",
    "years": "years",
}


def navigation():
    steps = []
    for i, (name, page, tab) in enumerate(CHAPTERS):
        view = VIEWS.get(page, f"r{i}")
        steps.append(
            dict(
                title=name,
                page=page,
                label=tab,
                view=view,
                filters=[i] if i in STEP_FOR else [],
                group=GROUPS.get(i + 1),
            )
        )
    return steps
