"""Step 2 corrections to the original catalogue, before any active filter.

Keep the raw proposal, its old IDs and the published evidence for replay. Only
the canonical measurement proceeds to Step 3, on its own complete protocol.
"""

# Old measurement -> (raw inventory entry, proposal, canonical measurement, reason).
MERGES = {
    2719: (
        9134,
        3208,
        97,
        "Estimated VLDL cholesterol equals fasting triglycerides divided by five in mg/dL. "
        "The estimate requires triglycerides below 400 mg/dL. We screened fasting "
        "triglycerides once across the full range.",
    ),
    7055: (
        8893,
        7647,
        6628,
        "Uncorrected arm muscle area equals mid-arm muscle circumference squared "
        "divided by 4π. A larger circumference always gives a larger area.",
    ),
    7090: (
        8928,
        7683,
        81,
        "The FEV₁ quotient divides FEV₁ in litres by 0.50 in men and 0.40 in women. "
        "We screen the sexes separately, so the ordering stays the same.",
    ),
}


def group(catalogue):
    """Apply the same identities to the decision ledger and the interactive guide."""
    metrics = catalogue["metrics"]
    aliases = {}
    for old, (raw, entry, target, reason) in MERGES.items():
        original = metrics.pop(old)
        source = catalogue["raw"][raw]
        (proposal,) = source["choices"]
        assert target in metrics and target not in MERGES
        assert (original["raw"], original["entry"]) == (raw, entry)
        assert (proposal["metric"], proposal["entry"], proposal["decision"]) == (
            old,
            entry,
            "retain",
        )
        aliases[old] = target
        proposal.update(decision="alias", metric=target, previous=old)
        source["resolution"] = dict(metrics=[target], note=reason)
    catalogue["aliases"] = aliases
    assert not any(
        choice.get("metric") in aliases
        for row in catalogue["raw"].values()
        for choice in row["choices"]
    )


def active(rows):
    return [r for r in rows if r["metric"] not in MERGES]
