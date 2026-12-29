"""Supplement to the registered recommendation passages, shared by Steps 9 and 13."""

import json
from pathlib import Path

HERE = Path(__file__).parent
BHF = "https://www.bhf.org.uk/informationsupport/risk-factors/high-cholesterol/understanding-your-cholesterol-levels"


def rows(file):
    return [json.loads(s) for s in Path(file).read_text("utf8").splitlines()]


def profiles():
    return rows(HERE / "profiles.jsonl")


# Explicitly specify *where* the added passages apply. The goal for one
# ingredient of a composite never becomes a goal for the entire composite.
ALSO = {1229: 93, 1230: 93, 1224: 93, 1235: 97, 2719: 97, 6636: 33, 7088: 33}
SCALE = {
    95: "Multiply by 38.67 for mg/dL (about 140–200).",
    109: "Divide by 88.4 for mg/dL (men 0.735–1.097, women 0.701–0.962).",
    110: "Urea in mmol/L × 2.801 is BUN in mg/dL (10.36–18.21).",
    130: "Multiply by 2.496 for nmol/L (74.88–199.68).",
    132: "Multiply by 2.266 for nmol/L (29.46–61.18).",
    847: "Multiply by 0.331 for nmol/L (0.331–0.761).",
    102: "10¹²/L equals millions per µL.",
    126: "µg/L equals ng/mL.",
    136: "µIU/mL equals mIU/L.",
    6626: "The half-log scale 4.5 corresponds to 2 × 4.5 − ln(2) = 8.307 on the ln(TG × glucose / 2) scale.",
    7077: "European reference population. Do not extrapolate the target to Asian populations.",
    1125: "The same protein. Only quantified results can be compared to the high-sensitivity target.",
    6636: "Estimate of body fat as a percentage.",
    7088: "Proxy for body fat as a percentage.",
    1235: "The target page does not specify fasting. This series does not require a fast.",
    2719: "On this protocol only, estimated VLDL equals triglycerides divided by five. The equivalent interval is 14–16 mg/dL.",
}
DIRECTIONS = {
    94: (
        "Total cholesterol and HDL",
        "Aim for high HDL. The page defines healthy HDL as above 1 mmol/L in men and 1.2 in women (38.67 and 46.40 mg/dL). It does not prescribe unlimited increases.",
    ),
    96: (
        "Total cholesterol and non-HDL",
        "Aim for lower non-HDL. The adult healthy level is below 4 mmol/L (154.68 mg/dL).",
    ),
    1226: (
        "Total cholesterol to HDL ratio",
        "Keep the total cholesterol to HDL ratio as low as possible, taking the other tests into account.",
    ),
}
CONTEXT = {
    93: (
        "LDL",
        "Healthy level below 3 mmol/L for adults in general. The post-event reference requires clinical history.",
    ),
    95: (
        "Total cholesterol",
        "Healthy level below 5 mmol/L. The explicit aims on this page concern higher HDL and lower non-HDL.",
    ),
    97: ("Triglycerides", "The page distinguishes fasting and nonfasting reference levels."),
}


def extra(k):
    key = ALSO.get(k, k)
    for r in profiles():
        if r["metric"] != key or r["profile"] == "QUICKI":
            continue
        if r.get("diagnosis"):
            yield dict(
                doc=78,
                url=r["url"],
                locator=r["profile"],
                text="Diagnostic differentiation only.",
                compare=False,
            )
            continue
        target = r.get("both") or ", ".join(
            s + " " + r.get(s, "no target stated") for s in ("men", "women")
        )
        yield dict(
            doc=78,
            url=r["url"],
            locator=r["profile"] + " · optimal range",
            text=("Longevity Tools proposes " + target + ". " + SCALE.get(k, "")).strip(),
            compare=True,
        )
    if key in DIRECTIONS or key in CONTEXT:
        loc, advice = (DIRECTIONS | CONTEXT)[key]
        yield dict(doc=101, url=BHF, locator=loc, text=advice, compare=key in DIRECTIONS)
