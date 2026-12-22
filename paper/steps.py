"""Canonical public chapters shared by the README, the reader and the paper."""

from lwc.catalogue import CRITERIA

# The key is the number of the first step in each group, as in a Markdown list.
GROUPS = {
    1: "What qualifies as a biomarker?",
    3: "What makes a worthwhile target?",
    7: "What makes a credible target?",
    9: "What makes an aging biomarker?",
    13: "How do we build the clock?",
}

# Title, chapter, short navigation label. Lists in the data use zero-based positions.
CHAPTERS = [
    ("Inventory all the ways a human being can be measured", "inventory", "Inventory"),
    ("Decide what qualifies as a biomarker", "filters", "Definitions"),
    ("Eliminate measurements that require chronological age", "age-dependency", "Age input"),
    ("Eliminate measurements of behavior", "behavior", "Behavior"),
    ("Eliminate practically immutable measurements", "modifiability", "Modifiability"),
    ("Eliminate inaccessible measurements", "access", "Access"),
    ("Require recognition in guidelines or recommendations", "recognition", "Recognition"),
    ("Require a dedicated systematic review or meta-analysis", "reviews", "Reviews"),
    ("Acquire sufficient age and mortality data", "surveys", "Data"),
    ("Require a consistent age-related trend", "trajectories", "Age trend"),
    ("Require that trend to be unambiguously unfavorable", "direction", "Direction"),
    ("Require mortality prediction among peers", "screen", "Mortality"),
    ("Select sparse panels and tune each biomarker curve", "model", "Choosing a panel"),
    ("Check the predictions on held-out people", "performance", "Testing the clock"),
    (
        "Convert scores to years using age-informed reference distributions",
        "years",
        "Reading the clock",
    ),
]
STEPS = [(name, page) for name, page, _ in CHAPTERS]
TITLES = {page: name for name, page in STEPS}
STEP_FOR = {i: i + 1 for i in range(len(CRITERIA))}
FILTERS = tuple(label for _, _, label in CHAPTERS[: len(CRITERIA)])


def navigation():
    steps = []
    for i, (name, page, tab) in enumerate(CHAPTERS):
        view = {
            "inventory": "inventory",
            "model": "joint",
            "performance": "results",
            "years": "years",
        }.get(page, f"r{i}")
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
