"""One public sequence. Old workbook identifiers remain stable for archived links."""

# Reader heading, chapter, short tab, filters applied here (historical keys).
CHAPTERS = [
    ("Inventory all the ways a human being can be measured", "inventory", "Inventory", (0,)),
    ("Decide what qualifies as a biomarker", "filters", "Definitions", (1,)),
    ("Check guidelines and recommendations", "recognition", "Recommendations", (2,)),
    (
        "Keep practical, studied measurements people can change",
        "access",
        "Practical tests",
        (3, 4, 5, 6, 7),
    ),
    (
        "Check age trends and compare mortality among peers",
        "surveys",
        "Age and survival",
        (8, 9, 10, 11),
    ),
    ("Select sparse panels and tune each biomarker curve", "model", "Choosing a panel", ()),
    ("Check the predictions on held-out people", "performance", "Testing the clock", ()),
    (
        "Convert scores to years using age-informed reference distributions",
        "years",
        "Reading the clock",
        (),
    ),
]
STEPS = [(name, page) for name, page, _, _ in CHAPTERS]
TITLES = {page: name for name, page in STEPS}
STEP_FOR = {k: i for i, (*_, filters) in enumerate(CHAPTERS, 1) for k in filters}
FILTERS = (
    "Inventory",
    "Definition",
    "Recognition",
    "Age input",
    "Behavior",
    "Access",
    "Review evidence",
    "Modifiability",
    "Data",
    "Age trend",
    "Direction",
    "Mortality",
)


def navigation():
    steps = []
    for name, page, tab, keys in CHAPTERS:
        view = (
            ("inventory" if keys[0] == 0 else f"r{keys[0]}")
            if keys
            else {"model": "joint", "performance": "results", "years": "years"}[page]
        )
        steps.append(dict(title=name, page=page, label=tab, view=view, filters=keys))
    return steps
