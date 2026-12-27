"""Review the proposed screening step without changing the published handoff."""

import json
from copy import deepcopy
from math import isclose, sqrt

import numpy as np
from scipy.stats import t

from lwc.display import named_rows
from lwc.screen import FDR
from research.results import SHARED

from .curves import HERE
from .first_pass import TESTS, select

SNAPSHOT = HERE / "first-pass.jsonl"
SEX = {1: "Men", 2: "Women"}
STATUS = {"retain": "Retain", "exclude": "Exclude", "untested": "Untested"}
TITLE = "Exclude measurements with poor short-term repeatability"


def repeat_gap(k):
    if k in (53, 7074):
        return "Grip trials were in one visit."
    if k == 966:
        return "The second file lacks the required glucose-challenge timing field."
    if k in (973, 974, 1040):
        return "The automated differential does not isolate this cell type. Selected manual smears are outside the original protocol."
    if k == 1275:
        return "No paired first-morning specimens with this protocol."
    if k in (545, 682, 690, 691, 692):
        return "The released repeat files lack the corresponding electrocardiogram fields."
    if k == 1454:
        return "The repeat file reports saturation but lacks a transferrin concentration."
    return "No matching second-exam measurement in the linked sample."


def reason(r):
    if r["decision"] == "untested":
        return repeat_gap(r["metric"]) if "n" not in r else "Insufficient support for inference."
    if r["decision"] == "exclude":
        return "Short-term disagreement exceeds stable differences after correction for multiple tests."
    if r["rank"]["agreement"] < 0.5:
        return "Estimated agreement is below half. The adjusted test is inconclusive."
    return "Estimated stable variation is at least as large as short-term disagreement."


def keys(rows):
    return {(r["metric"], r["sex"]): r for r in rows}


def boundaries(rows, scale="rank"):
    """Invert the entire BH family at once as the agreement boundary varies."""
    result = {}
    for sex in (1, 2):
        unique = {r["key"]: r for r in rows if r["sex"] == sex}
        tested = [r for r in unique.values() if (r.get(scale) or {}).get("p") is not None]
        if not tested:
            continue
        # Column j gives the boundary where p_i first clears alpha*j/m.
        # It applies only when at least j members clear the same threshold.
        rank = np.arange(1, len(tested) + 1)
        limits = FDR * rank / len(unique)
        z = np.arctanh([r[scale]["agreement"] for r in tested])
        se = np.array([r[scale]["se_z"] for r in tested])
        df = np.array([r["n"] - 1 for r in tested])
        entry = np.tanh(z[:, None] - se[:, None] * t.ppf(limits, df[:, None]))
        needed = np.sort(entry, axis=0).diagonal()
        first = np.maximum(entry, needed).min(axis=1)
        for r, value in zip(tested, first, strict=True):
            result[r["key"], sex] = float(value)
    return result


def validate(study, six):
    rows = study["rows"]
    ref = keys(six["rows"])
    if (
        study["screening"] != six["screening"]
        or study["screen_sha256"] != six["screen_sha256"]
        or len(keys(rows)) != len(rows)
        or keys(rows).keys() != ref.keys()
    ):
        raise ValueError("Step 14 must cover the same Step 13 survivors")
    seen = {}
    checked = deepcopy(rows)
    select(checked)
    breakpoints = boundaries(rows)
    for r, replay in zip(rows, checked, strict=True):
        k, sex = r["metric"], r["sex"]
        data = ref[k, sex]
        p = data["paired"] or {}
        if (
            r["key"] != SHARED.get(k, k)
            or r["name"] != data["name"]
            or r.get("n") != p.get("all_pairs")
            or r.get("first_n") != p.get("population")
            or r["decision"] != replay["decision"]
            or r["family"] != replay["family"]
            or not isclose(
                r.get("boundary") or 0, breakpoints.get((r["key"], sex), 0), abs_tol=1e-11
            )
            or (
                r["boundary"] is not None and (r["boundary"] <= 0.5) != (r["decision"] == "exclude")
            )
        ):
            raise ValueError(f"Recheck Step 14 for {k}, sex {sex}")
        for scale in TESTS:
            fit = r.get(scale)
            other = seen.setdefault((r["key"], sex, scale), fit)
            if other != fit:
                raise ValueError("Equivalent measurements must share the same test")
            if not fit:
                continue
            if not isclose(fit["agreement"], fit["stable"] / (fit["stable"] + fit["within"])):
                raise ValueError("Inconsistent components")
            if fit["p"] is None:
                continue
            if (
                not isclose(fit["q"], replay[scale]["q"], abs_tol=1e-14)
                or fit["exclude"] != replay[scale]["exclude"]
                or not (fit["lo"] <= fit["agreement"] <= fit["hi"])
            ):
                raise ValueError("Recheck uncertainty and multiplicity")
    audit = study["audit"]
    if (
        audit["tests"] != sum(r["decision"] != "untested" for r in rows)
        or audit["maximum_error"] >= 1e-9
    ):
        raise ValueError("Incomplete independent repeatability check")
    all_tests = keys(rows)
    for sex in (1, 2):
        r = ref[114, sex]
        a = audit["bicarbonate"][str(sex)]
        if (
            r["paired"]["median_raw"] != a["median_absolute_change"]
            or not a["min_replicate"]
            <= all_tests[114, sex]["rank"]["agreement"]
            <= a["max_replicate"]
        ):
            raise ValueError("Bicarbonate units or pairing changed")
        match = a["matched"]
        for k, label in ((114, "bicarbonate"), (111, "sodium")):
            order = all_tests[k, sex]["order"]
            if (
                match["comparable"] + match["ties"] != sum(order.values())
                or match["ties"] < order["tied"]
                or not match["reversed_both"] <= match[label] <= order["reversed"]
                or match["comparable"] - match[label] > order["unchanged"]
            ):
                raise ValueError("Matched comparisons do not reconcile with the complete sample")
    json.dumps(study, allow_nan=False)


def freeze(result, audit, six, path=SNAPSHOT):
    meta = {k: v for k, v in result.items() if k != "rows"}
    meta.update(audit=audit, screen_sha256=six["screen_sha256"])
    breaks = boundaries(result["rows"])
    rows = [dict(r, boundary=breaks.get((r["key"], r["sex"]))) for r in result["rows"]]
    validate(dict(**meta, rows=rows), six)
    path.write_text(
        "".join(
            json.dumps(item, ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n"
            for item in [meta, *rows]
        ),
        encoding="utf8",
        newline="\n",
    )


def counts(rows):
    men, women = [{r["metric"] for r in rows if r["sex"] == sex} for sex in (1, 2)]
    return [len(group) for group in (men, women, men & women, men | women)]


def groups(rows):
    return {
        "entered": rows,
        "tested": [r for r in rows if r["decision"] != "untested"],
        "below": [r for r in rows if (r.get("rank") or {}).get("agreement", 1) < 0.5],
        **{d: [r for r in rows if r["decision"] == d] for d in STATUS},
        "kept": [r for r in rows if r["decision"] != "exclude"],
    }


def reversal(r):
    order = r.get("order", {})
    n = order.get("reversed", 0) + order.get("unchanged", 0)
    return 100 * order["reversed"] / n if n else None


def record(r):
    entry = dict(
        id=r["metric"],
        sex=SEX[r["sex"]],
        measurement=r["name"],
        tested_id=r["key"],
        tested_unit=r["unit"],
        decision=r["decision"],
        reason=reason(r),
        family=r["family"],
        first_excluding_boundary=r["boundary"],
    )
    for k in (
        "n",
        "days",
        "first_day",
        "last_day",
        "age",
        "age_terms",
        "same",
        "movement",
        "raw_shift",
        "rank_shift",
    ):
        entry[k] = r.get(k)
    for name in TESTS:
        for field in ("agreement", "lo", "hi", "p", "q", "stable", "within", "se_z", "exclude"):
            entry[f"{name}_{field}"] = (r.get(name) or {}).get(field)
    for name in ("near", "later"):
        for field in ("n", "agreement"):
            entry[f"{name}_{field}"] = r.get(name, {}).get(field)
    for key in ("reversed", "unchanged", "tied"):
        entry[f"same_age_{key}"] = r.get("order", {}).get(key)
    entry["same_age_reversed_pct"] = reversal(r)
    for key in ("first_n", "first_age", "first_sd", "return_rank", "return_sd", "composition_gap"):
        entry[key] = r.get(key)
    return entry


def link(r, study):
    return f"https://nopara73.github.io/LongevityWorldClock/screening/{study['screening']}/#test/{r['metric']}/{SEX[r['sex']].lower()}"


def probability(x):
    return f"{x:.4g}"


def table(study):
    out = [
        "# Earlier Step 14 · First-pass decisions",
        "",
        f"[{TITLE}](first-pass.md) · [Statistical method](protocol.md) · [Six estimates](table.md)",
        "",
        "Each link opens the archived Step 13 evidence. Agreement is the estimated share of single-reading variation that persists across visits after allowing for age. The 95% intervals apply to individual estimates. Only the adjusted one-sided test (q) selects exclusions.",
        "",
        "The last column counts reversals among people of the same completed age whose readings differed at both visits. Ties are omitted. The original units and the shift-corrected ranks are checks only. Untested measurements stay eligible.",
        "",
        "| Biomarker | Sex | Decision | People | Agreement (95% interval) | p | q | Raw | Shift removed | Reversed |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in sorted(named_rows(study["rows"]), key=lambda r: (r["name"].casefold(), r["sex"])):
        first = [f"[{r['name']}]({link(r, study)})", SEX[r["sex"]], STATUS[r["decision"]]]
        if r["decision"] == "untested":
            rest = ["—"] * 7
        else:
            x = r["rank"]
            rest = [
                str(r["n"]),
                f"{x['agreement']:.3f} ({x['lo']:.3f}–{x['hi']:.3f})",
                probability(x["p"]),
                probability(x["q"]),
                f"{r['raw']['agreement']:.3f}",
                f"{r['centered']['agreement']:.3f}",
                f"{reversal(r):.1f}%" if reversal(r) is not None else "—",
            ]
        out.append("| " + " | ".join(first + rest) + " |")
    return "\n".join(out) + "\n"


def summary(study):
    """This account is specific to the exploratory release. Reject a changed outcome."""
    rows = named_rows(study["rows"])
    subsets = groups(rows)
    lookup = keys(rows)
    if set(keys(subsets["exclude"])) != {(114, 1)} or set(keys(subsets["below"])) != {
        (k, s) for k in (111, 114, 115, 7235) for s in (1, 2)
    }:
        raise ValueError("Review every low estimate and exclusion before rewriting the study")
    men, women = lookup[114, 1], lookup[114, 2]
    x, y = men["rank"], women["rank"]
    audit = study["audit"]["bicarbonate"]
    contrast = audit["difference"]
    paired = [audit[str(s)]["matched"] for s in (1, 2)]
    iron = lookup[127, 1]
    full = counts(subsets["kept"])
    result = [
        f"# {TITLE}",
        "",
        "**Earlier Step 14 · First pass**",
        "",
        "If two people take the same test again a few days later, how much of the difference between them will still be there?",
        "",
        f"We found {study['available']} people in the development sample who returned for a [second NHANES III exam](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/datafiles.aspx) after {study['first_day']} to {study['last_day']} days. Half came back within {study['median_days']:g} days. We compared each person's two readings with the differences between people of the same sex, allowing for age.",
        "",
        "We propose excluding a measurement when short-term disagreement accounts for more variation in a single rank than stable differences between people. That makes **50% agreement** the dividing line. We require evidence after adjusting for multiple tests within each sex (q ≤ 0.05). A missing or inconclusive test leaves the measurement eligible.",
        "",
        "The rule concerns a single reading. The two visits cannot tell us how much of a change came from the person, the instrument, sample handling or preparation. Mortality and clock scores play no part in this decision.",
        "",
        "| Requirement | Men | Women | Both | Either |",
        "|---|---:|---:|---:|---:|",
    ]
    for key, label in [
        (
            "entered",
            "[13 · Medical direction](https://github.com/nopara73/LongevityWorldClock/blob/screening-v2026-12-26.3/research/retained-13.md)",
        ),
        ("tested", "With a comparable repeat"),
        ("untested", "Without a comparable repeat"),
        ("exclude", "Excluded at Step 14"),
        ("kept", "[14 · Short-term repeatability](first-pass-decisions.md)"),
    ]:
        result.append("| " + label + " | " + " | ".join(map(str, counts(subsets[key]))) + " |")
    result.extend(
        [
            "",
            "“Either” counts each biomarker once. The two middle coverage rows describe the starting list. Untested biomarkers stay on the list provisionally.",
            "",
            "### Painful losses",
            "",
            f"**[Bicarbonate in men]({link(men, study)})** was the only exclusion. We found an association with survival and no conflicting recommendation. The problem appeared when the same men returned. The group median was {audit['1']['median_first']:g} mmol/L at the first exam and {audit['1']['median_second']:g} mmol/L at the second. Within individuals, the median absolute change was {audit['1']['median_absolute_change']:g} mmol/L.",
            "",
            f"The {men['n']} men with both readings gave us {sum(men['order'].values()):,} comparisons between men of the same completed age. We set aside {men['order']['tied']} comparisons with a tie at either visit. In **{men['order']['reversed']} of the remaining {men['order']['reversed'] + men['order']['unchanged']} comparisons ({reversal(men):.1f}%)**, the man with the higher first reading had the lower second reading. Each man can appear in several comparisons. The statistical test counts people.",
            "",
            f"The estimated standard deviation from short-term disagreement was {sqrt(x['within']):.1f} percentile points, compared with {sqrt(x['stable']):.1f} for stable differences. Stable differences accounted for {100 * x['agreement']:.1f}% of the combined variance. Even after removing the average shift between visits, that share was only {100 * men['centered']['agreement']:.1f}%.",
            "",
            "### What came close?",
            "",
            f"Four biomarkers fell below half in both sexes. Each row uses {men['n']} men and {women['n']} women. A lower agreement estimate means less of the variation persisted. The adjusted p-values (q) come from separate tests in men and women.",
            "",
            "| Biomarker | Men | q | Women | q | Exclude in |",
            "|---|---:|---:|---:|---:|---|",
        ]
    )
    for k in (114, 111, 115, 7235):
        a, b = lookup[k, 1], lookup[k, 2]
        result.append(
            f"| {a['name']} | {a['rank']['agreement']:.3f} | {probability(a['rank']['q'])} | {b['rank']['agreement']:.3f} | {probability(b['rank']['q'])} | {'Men' if a['decision'] == 'exclude' else 'Neither'} |"
        )
    result.extend(
        [
            "",
            f"For [women's bicarbonate]({link(women, study)}), the one-sided p-value was {probability(y['p'])} before allowing for {women['family']} tests. The adjusted value was {y['q']:.3f}. This leaves the evidence inconclusive. The exploratory difference in agreement between men and women was {contrast['estimate']:.3f} (95% interval {contrast['lo']:.3f} to {contrast['hi']:.3f}). The two decisions provide little evidence that repeatability differs by sex.",
            "",
            f"[Serum iron]({link(iron, study)}) illustrates why the size of the change alone is a poor filter. Men's ranks moved by {iron['movement']:.1f} percentile points on average, yet stable differences still accounted for {100 * iron['rank']['agreement']:.1f}% of the variation. For [sodium]({link(lookup[111, 1], study)}), that share was {100 * lookup[111, 1]['rank']['agreement']:.1f}%.",
            "",
            "### How often did two people switch places?",
            "",
            "We compared bicarbonate and sodium in the same people. We counted a pair only if both tests put the two people in a strict order at both visits. This removes a different number of ties from the single-test comparisons above.",
            "",
            "| Sex | Comparable pairs | Bicarbonate reversed | Sodium reversed |",
            "|---|---:|---:|---:|",
            *[
                f"| {SEX[sex]} | {u['comparable']:,} | {u['bicarbonate']} ({u['bicarbonate'] / u['comparable']:.1%}) | {u['sodium']} ({u['sodium'] / u['comparable']:.1%}) |"
                for sex, u in enumerate(paired, 1)
            ],
            "",
            f"The two tests reversed order almost equally often. The proposed rule also cares how far someone moves. In men, the 90th percentile of absolute rank movement was {paired[0]['bicarbonate_p90']:.1f} points for bicarbonate and {paired[0]['sodium_p90']:.1f} for sodium. Squaring the changes gives larger movements more influence. If the only concern is how often two people switch places, this comparison gives little reason to treat the two tests differently.",
            "",
            "### What would change the result?",
            "",
            f"- **Measurement scale.** In the original units, bicarbonate would fall out in both sexes (men q = {probability(men['raw']['q'])}, women q = {probability(women['raw']['q'])}). A rare, large difference can have much more influence in mmol/L. Ranks are primary because we want to know how well a single result orders people.",
            f"- **Required agreement.** Varying the same requirement for everyone, the first three exclusions occur at {men['boundary']:.2%} for men's bicarbonate, {women['boundary']:.2%} for women's bicarbonate and {lookup[111, 1]['boundary']:.2%} for men's sodium. Each calculation uses the full correction for multiple tests.",
            f"- **Time between visits.** Men's bicarbonate agreement was {men['near']['agreement']:.3f} up to day {men['days']:g} and {men['later']['agreement']:.3f} after that. The corresponding estimates for women were {women['near']['agreement']:.3f} and {women['later']['agreement']:.3f}. The groups contain different people.",
            f"- **Who defines the percentiles?** Using all eligible first exams as the reference gave bicarbonate agreement of {audit['1']['first_exam_scale']:.3f} in men and {audit['2']['first_exam_scale']:.3f} in women. The original method uses both readings from the people who returned.",
            "",
            f"We also resampled people {audit['1']['draws']:,} times. The resulting 95% intervals for bicarbonate agreement were {audit['1']['rank_interval'][0]:.3f} to {audit['1']['rank_interval'][1]:.3f} in men and {audit['2']['rank_interval'][0]:.3f} to {audit['2']['rank_interval'][1]:.3f} in women. The intervals describe individual estimates. The exclusion test also accounts for the number of biomarkers examined.",
            "",
            "### Where evidence is missing",
            "",
            f"Of {len(study['rows'])} sex-specific decisions, {len(subsets['tested'])} had a comparable repeat and {len(subsets['untested'])} did not. The [repeat sample](https://wwwn.cdc.gov/nchs/data/nhanes3/3a/LABSE-acc.pdf#page=11) was nonrandom. For bicarbonate, returning men had a median age of {men['age']:.1f} years, compared with {men['first_age']:.1f} among all eligible men. People examined at the same site may also share sources of variation. These estimates may change in another population or under a different protocol.",
            "",
            "Repeated grip trials at the same visit cannot measure day-to-day disagreement. A spot urine sample and a first-morning specimen follow different protocols. The second examination files lack the timing field needed to verify the two-hour glucose challenge. These and the remaining gaps are listed below.",
            "",
            "| No comparable repeat | Biomarkers retained provisionally |",
            "|---|---|",
        ]
    )
    for label, sexes in [("Both sexes", {1, 2}), ("Men only", {1}), ("Women only", {2})]:
        missing = subsets["untested"]
        items = {
            r["name"]
            for r in missing
            if {v["sex"] for v in missing if v["metric"] == r["metric"]} == sexes
        }
        result.append(f"| {label} | {' · '.join(sorted(items, key=str.casefold))} |")
    result.extend(
        [
            "",
            "“Men only” and “Women only” refer to the sex-specific candidates that reached this step.",
            "",
            f"**{full[3]} biomarkers remain** in at least one sex. {full[0]} remain in men, {full[1]} in women and {full[2]} in both. The published [screening and equations](../../README.md) are unchanged by this exploratory result.",
            "",
            "[Every decision](first-pass-decisions.md) · [Statistical method](protocol.md) · [Six estimates](table.md) · [Evidence and reproduction](README.md)",
        ]
    )
    return "\n".join(result) + "\n"
