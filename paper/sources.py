"""Describe how the same test can draw on different populations, including coverage gaps."""

from lwc.files import ROOT, read_json

from .layout import SB, TEAL, L, R
from .study import SIDES, interval, signed


def sources(study, link):
    search = read_json(ROOT / "provenance" / "search-window.json")
    supp = read_json(ROOT / "evidence" / "external.json")
    w = study.participation["women"]
    esr = w["candidates"]["135"]
    change = w["changes"]["135"]["measured"]["deltas"]["with-without"]
    lines = [
        "# Which studies could we use?",
        "A young adult can stand up from a chair five times in a few seconds. "
        "What is typical at 25? Does a slower time at 70 predict earlier death? "
        "A [Chilean reference study](" + supp["911"]["source"] + ") helps with the first question. "
        "Two Costa Rican studies followed people after the test and help with the second. "
        "The participants never have to be the same across the two questions.",
        "For the survival comparison, though, we need each person’s own reading and follow-up. "
        "We never attach one study’s deaths to another study’s measurements. "
        "Two people enter a pair only within the same sample, sex and age in years at examination.",
        f"{link('surveys', 'See enrollment and follow-up')} · {link('test/911', 'Trace the chair test through the study')}",
        "## From examinations to comparable pairs",
        f"**{study.survey_count} samples supplied training records.** Each had its own internal "
        "test group. We used two later US waves to check a change of period. The last row "
        "has age information only. Counts in the first two columns cover ages 20–79. "
        "The remaining columns count people and comparable pairs in the joint training set "
        "after eligibility and the test split.",
    ]
    rows = [
        "| Sample | Examined | Linked | Men | Pairs | Women | Pairs |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for src in study.cohorts:

        def total(key, src=src):
            return sum(r[key] for r in study.coverage["waves"] if r["wave"] in src["waves"])

        counts = []
        for side in SIDES:
            train = study.participation[side]["sources"]["development"]
            counts.extend(
                f"{sum(train.get(j, {}).get(key, 0) for j in src['waves']):,}"
                for key in ("n", "pairs")
            )
        rows.append(
            f"| {src['title']} · {src['period']} | {total('examined'):,} | {total('linked'):,} | "
            + " | ".join(counts)
            + " |"
        )
    lines += [
        "\n".join(rows),
        "Some measurements come from a separate subsample. A person can count for one test "
        "and be missing for another. An age profile alone cannot supply a survival comparison. "
        "We also used published age summaries for "
        + ", ".join(
            f"[{study.names[int(k)]}]({doc['source']})"
            for k, doc in supp.items()
            if int(k) in study.names
        )
        + ".",
        "## What changed",
        "**Version v2026-12-21.12 ended with 56 measurements. This edition has "
        f"{study.screening['summary']['either']}.** The five-rise test "
        "entered and the laboratory frailty index left. Counting each measurement once also "
        "hides three tests that passed in women for the first time after passing only in men. "
        "[See the changes by sex and why some curves changed for the same people](model-decisions.md#why-the-total-stayed-at-56).",
        "Version v2026-12-21.12 restricted the combination search to nine US survey samples. "
        "That decision excluded erythrocyte sedimentation rate. We reopened the search to every "
        "eligible sample and repeated the earlier filters. This is an exploratory revision.",
        "The new samples supplied about half the weight in the training comparisons. Most of "
        "that came from NHANES I and II. Each percentage below is the share of total pair weight "
        "within that sex. A person can appear in several pairs.",
        "\n".join(
            [
                "| Training data | Men | Pair weight | Women | Pair weight |",
                "|---|---:|---:|---:|---:|",
            ]
            + [
                f"| {label} | {v['men']['n']:,} | {v['men']['share']:.1%} | "
                f"{v['women']['n']:,} | {v['women']['share']:.1%} |"
                for label, v in study.training_mix.items()
            ]
        ),
        f"**Grip.** In women, the adjusted p-value for best grip was {w['protocols']['us_grip']['q']:.4f} using US grip data "
        f"and {study.single[2, 53]['q']:.4f} including Costa Rica. The US test allows more attempts. "
        "Having a common unit does not make the procedures identical.",
        f"**Five fast chair rises.** Only Costa Rica supplied survival follow-up. In women the C-index was "
        f"{interval(study.single[2, 911])}. After removing times under three seconds it was "
        f"{interval(w['protocols']['fast_chair'])}. The test entered the panel search in women. "
        "The selected equation omitted it.",
        f"**Sedimentation rate (ESR).** All {esr['n']:,} women with training readings came from NHANES I. "
        f"Only blood albumin ({esr['bridges']['123']:,}) and systolic pressure ({esr['bridges']['7']:,}) "
        "overlapped directly among the candidates in that search. The formula uses ESR, but we "
        "cannot check its joint behavior with most of the other readings. We removed ESR from "
        "the fitted panel and from estimation, then refitted the other terms at fixed settings. "
        "On test pairs with measured ESR, keeping it changed concordance by "
        f"{change['diff']:+.3f} (95% interval {change['lo']:+.3f} to {change['hi']:+.3f}). "
        "Both scores still rely on estimated inputs.",
        f"{link('joint/men', 'Trace all men’s candidates')} · {link('joint/women', 'Trace all women’s candidates')}",
        "## How much does each country influence the result?",
        "We kept the study weights within samples. Large surveys with many comparable pairs "
        "therefore carry more of the result. We checked the same fitted equations again, "
        "giving each country a third of the weight. A small sample can then move the answer a long way.",
    ]
    rows = [
        "| Internal test | Country | Pair weight | Pairs | C (95% interval) |",
        "|---|---|---:|---:|---:|",
    ]
    for side in SIDES:
        b = study.participation[side]["balanced"]["audit"]
        for country in sorted(b["countries"], key=b["shares"].get, reverse=True):
            rec = b["countries"][country]
            rows.append(
                f"| {side.title()} | {country} | {b['shares'][country]:.1%} | {rec['pairs']:,} | {interval(rec['estimates']['small'])} |"
            )
    lines.append("\n".join(rows))
    for side in SIDES:
        eq = study.participation[side]["balanced"]["audit"]["overall"]["small"]
        lines.append(
            f"**{side.title()}** · C {eq['original']:.4f} under study weighting and {eq['equal']:.4f} under equal country weighting (standard error {eq['se']:.3f})."
        )
    lines += [
        "All rows allow estimates for missing inputs. The samples differ in ages, measured tests, "
        "follow-up and participants. These differences can change C. Every country also contributed "
        "training data, so this comparison cannot establish performance in a new country.",
        "## Did the additional countries change the fitted equations?",
        "Changing the test weights leaves the fit untouched. Here we changed the training "
        "records instead. We kept the selected tests and smoothing settings fixed and refitted "
        "the equations using only the 11 US training samples. We rebuilt the correlations and "
        "estimates of missing tests in those records too. Each row compares the two fits on "
        "the same internal test pairs.",
    ]
    rows = [
        "| Sex | Test group | People | Pairs | US fit | Three-country fit | Change in C (95% interval) |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for side in SIDES:
        tests = study.participation[side]["refit_us"]["tests"]
        for key, label in (("pooled", "All"), ("complete", "All readings measured")):
            row = tests[key]
            if not row["pairs"]:
                continue
            est = row["estimates"]
            rows.append(
                f"| {side.title()} | {label} | {row['n']:,} | {row['pairs']:,} | {est['us']['c']:.4f} | "
                f"{est['all']['c']:.4f} | {interval(row['deltas']['all-us'], 'diff', 4)} |"
            )
    jp = study.participation["men"]["refit_us"]["tests"]["Japan"]
    lines += [
        "\\n".join(rows),
        "The intervals include zero. This isolates a change of fit after panel selection. "
        "The countries had already influenced which tests we chose. A new selection using only "
        "US data could choose a different set.",
        f"**Japan illustrates the limit.** Both Japanese studies provided useful candidate tests, "
        f"but none of the {jp['n']:,} men in their internal test samples had a single term of the "
        "final equation measured. That row tests estimates based on other readings. "
        "We cannot tell how the calculator would perform in those men given every input.",
        "We also hid the Costa Rican chair test when estimating missing readings for the three-country fit. "
        "That way both fits could use the same information about each person. "
        f"{link('robust/men', 'Inspect the men’s comparisons')} · {link('robust/women', 'Inspect the women’s comparisons')}",
        "## What the source files allow",
    ]
    for src in study.cohorts:
        lines.extend(
            [
                f"### {src['title']} · {src['country']}, {src['period']}",
                src["details"] + " " + src["caveat"],
                src["access"]
                + " · "
                + " · ".join(f"[{key}]({url})" for key, url in src["links"].items()),
            ]
        )
    lines += [
        "## Where the search stopped",
        f"The latest search recorded {len(search['queries'])} result batches across six services. "
        f"We inspected file structures for {len(search['files'])} journal supplements. "
        "The same paper or cohort can appear more than once. Searches cannot establish that a dataset does not exist.",
        "\n".join(
            ["| Catalogue | Records within the service |", "|---|---:|"]
            + [f"| {n} | {count:,} |" for n, count in search["counts"].items()]
        ),
        "- [CURES, India](https://doi.org/10.1371/journal.pone.0197376) gives an age field that agrees with age at follow-up. We couldn’t verify age at the exam for matching.\n"
        "- [Golestan, Iran](https://doi.org/10.1371/journal.pone.0126779) reports cardiovascular deaths in the available supplement. We need death from any cause.\n"
        "- The [Kenyan dataset](https://doi.org/10.7910/DVN/SEXUNG) restricts access to anthropometry. The [Hong Kong record](https://doi.org/10.48668/NZET9U) gave a citation. The [Beijing archive](https://doi.org/10.5061/dryad.bq0rm) required sign-in. We could not establish a usable measurement and mortality pair from these records.\n"
        "- For verbal fluency, older US adults named animals aloud for one minute. A [three-minute spoken task](https://osf.io/sh34n/) without word times and a [typed task](https://osf.io/yc625/) could not supply the corresponding young-adult reading.",
        "[Back to age profiles](surveys.md) · [Search records and file list](../provenance/search-window.json) · [Technical appendix](reproduce.md)",
    ]
    return "\n\n".join(lines) + "\n"


def source_map(doc, s):
    y = doc.begin(
        "Methods    /    Sources",
        "Which studies contributed to fitting?",
        "A study could contribute a single useful test. We required a way to link that test to "
        "the person’s own survival, even when a different study supplied the age profile.",
    )
    y = doc.para(
        y,
        "Each row below represents a distinct sample. We used participants with at least one "
        "eligible candidate in their sex. There are no comparisons between samples. For example, "
        "a participant in Japan could only be compared with someone in the same Japanese study.",
    )
    y = doc.table_title(y + 10, "Observations used to fit the joint equations")
    names = {
        "Continuous NHANES": "NHANES",
        "CRELES, original cohort": "CRELES · Original",
        "CRELES, retirement cohort": "CRELES · Retirement",
        "NHANES I and NHEFS": "NHANES I",
    }
    rows = []
    for src in s.cohorts:
        for wave in src["waves"]:
            if wave not in s.participation["men"]["sources"]["development"]:
                continue
            label = names.get(src["title"], src["title"])
            date = src["period"]
            if len(wave) == 1:
                yr = 1999 + 2 * (ord(wave) - 65)
                date = f"{yr}–{(yr + 1) % 100:02d}"
            n = []
            for side in SIDES:
                r = s.participation[side]["sources"]["development"][wave]
                n.extend([f"{r[k]:,}" for k in ("n", "deaths", "pairs")])
            rows.append([label, date, *n])
    y = doc.table(
        y - 4,
        ["Study", "Exam", "Men", "Deaths", "Pairs", "Women", "Deaths", "Pairs"],
        rows,
        [116, 68, 53, 49, 65, 55, 49, 65],
        right=[2, 3, 4, 5, 6, 7],
        rh=15.5,
        fs=8.4,
        hs=7.95,
    )
    y = doc.note(
        y + 12,
        "Deaths and unweighted comparable pairs follow the participant count for each sex. "
        "NHANES is a US program. CRELES followed two Costa Rican cohorts. Nomura and Hidaka are Japanese cohorts. "
        "The two later US surveys are excluded here.",
    )
    old = s.training_mix["US · previous samples"]
    foreign = [
        sum(
            row[side]["share"]
            for label, row in s.training_mix.items()
            if not label.startswith("US ·")
        )
        for side in SIDES
    ]
    y = doc.para(
        y + 6,
        f"The six samples added in this revision supplied {1 - old['men']['share']:.1%} of training "
        f"pair weight in men and {1 - old['women']['share']:.1%} in women. Most came from NHANES I and II. "
        f"Costa Rica and Japan together supplied {foreign[0]:.1%} in men and {foreign[1]:.1%} in women.",
    )
    y = doc.heading(y + 9, "What the files let us compare")
    y = doc.para(
        y,
        "In NHANES II, 9,252 mortality records matched the examination tapes. Two lacked usable dates. "
        "In Hidaka, a disability code also marked living participants. Counting every endpoint as death "
        "would have added 122 deaths in the source file. We counted only recorded deaths.",
    )
    y = doc.para(
        y + 5,
        "Nomura reported a different total follow-up from the sum in its supplement. We used individual "
        "durations and omitted four rows with conflicting identifiers. We used unit weights in Japan. "
        "In Costa Rica we used the survey weights and treated health areas as clusters where the original "
        "sampling units were unavailable.",
    )
    y = doc.note(
        y + 6,
        "The US reference for converting scores to years is a separate choice. It covers NHANES III and "
        "1999–2018 so that changing country composition with age does not determine the scale.",
    )
    doc.text(
        L,
        y + 7,
        "Protocols, exclusions and source files",
        SB,
        8.65,
        TEAL,
        url=doc.source("docs/cohorts.md"),
    )
    doc.jump(R, y + 7, "country_results", "Results by country", "right")


def country_results(doc, s):
    y = doc.begin(
        "Further results    /    Study mix",
        "How much do the new studies change?",
        "Fifteen samples entered the fit. In the internal test the US surveys still supplied "
        "about 95% of the pair weight. Results varied most in the smaller samples.",
    )
    y = doc.table_title(y + 4, "Internal test, by country, estimating missing readings")
    rows = []
    for side in SIDES:
        b = s.participation[side]["balanced"]["audit"]
        for c in sorted(b["countries"], key=b["shares"].get, reverse=True):
            r = b["countries"][c]
            rows.append(
                [
                    side.title(),
                    c,
                    *[f"{r[k]:,}" for k in ("n", "deaths", "pairs")],
                    f"{b['shares'][c]:.1%}",
                    interval(r["estimates"]["small"]),
                ]
            )
    y = doc.table(
        y - 4,
        ["Sex", "Country", "People", "Deaths", "Pairs", "Weight", "C (95% CI)"],
        rows,
        [52, 86, 58, 53, 57, 55, 159],
        right=[2, 3, 4, 5, 6],
        rh=18,
        fs=8.6,
        hs=8.0,
    )
    y = doc.note(
        y + 13,
        "Weight is the fraction of total pair weight. Ages, protocols, follow-up and missing tests differ. "
        "In Japan we estimated every selected term for every man from other tests.",
    )
    y = doc.heading(y + 9, "What if each country counted equally?")
    for side in SIDES:
        b = s.participation[side]["balanced"]["audit"]["overall"]["small"]
        y = doc.para(
            y,
            f"{side.title()}   /   C changed from {b['original']:.4f} to {b['equal']:.4f} "
            f"(paired difference {signed(b['difference'], 4)}, standard error {b['difference_se']:.3f}).",
        )
    deltas = [s.participation[v]["refit_us"]["tests"]["pooled"]["deltas"]["all-us"] for v in SIDES]
    y = doc.para(
        y + 4,
        "We also refitted the selected panels with US records alone, keeping the tuning fixed. "
        "On the same internal test pairs, training in three countries changed C by "
        f"{interval(deltas[0], 'diff', 4)} in men and {interval(deltas[1], 'diff', 4)} in women "
        "(95% intervals). This comparison holds the choice of measurements fixed.",
        size=10.9,
        lead=13.1,
    )
    y = doc.heading(y + 10, "Tests the previous fit could never select")
    y = doc.para(
        y,
        "Only NHANES I had erythrocyte sedimentation rate (ESR). Only Costa Rica linked five fast chair rises "
        "to deaths. We removed each in turn from fitting and reconstruction. We refitted the rest of the full "
        "panel and compared scores on pairs with the named test measured.",
    )
    y = doc.table_title(y + 10, "Full model with and without the measurement")
    rows = []
    for side in SIDES:
        for key, v in s.participation[side]["changes"].items():
            t = v["measured"]
            rows.append(
                [
                    side.title(),
                    {"135": "ESR", "911": "Chair rises"}[key],
                    f"{t['n']:,}",
                    f"{t['pairs']:,}",
                    *[f"{t['estimates'][name]['c']:.3f}" for name in ("without", "with")],
                    interval(t["deltas"]["with-without"], "diff"),
                ]
            )
    y = doc.table(
        y - 4,
        ["Sex", "Term", "People", "Pairs", "Without", "With", "Change (95% CI)"],
        rows,
        [55, 67, 56, 57, 57, 45, 183],
        right=[2, 3, 4, 5, 6],
        rh=18,
        fs=8.6,
        hs=8,
    )
    y = doc.note(
        y + 12,
        "Other tests could still require estimates. Each interval includes zero. A change in "
        "the full model does not measure a change in the smaller equation.",
    )
    y = doc.para(
        y + 5,
        "Only ESR entered a selected equation, in women. Among the women’s joint candidates, "
        "only serum albumin and systolic pressure overlapped directly with ESR. A modern cohort measuring "
        "the complete panel would test the assumption that the estimated relationships carry over.",
    )
    doc.text(L, y + 10, "Which tests overlapped", SB, 8.7, TEAL, url=doc.source("docs/cohorts.md"))
    doc.jump(R, y + 10, "direct", "Measured subsets", "right")
