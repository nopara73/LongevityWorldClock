"""Describe how the same test can draw on different populations, including coverage gaps."""

from lwc.files import ROOT, read_json

from .layout import SB, TEAL, L, R
from .study import SIDES, fixed, interval, signed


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
        f"The [previous screen](behavior-review.md) included {study.behavior['sex'][-1]['either']} measurements "
        "at this point. We removed measures of exposure and revised the tests for practical "
        "modifiability and availability. We also checked earlier surveys for new candidates. "
        f"**{study.screening['summary']['either']} measurements now pass in at least one sex.**",
        "Version v2026-12-21.12 restricted the combination search to nine US survey samples. "
        "That decision excluded erythrocyte sedimentation rate. We reopened the search to every "
        "eligible sample and repeated the earlier filters. This is an exploratory revision.",
        "The six samples added after v2026-12-21.12 supplied about half the training weight. Most of "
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
        "### Which tests were measured alongside ESR?",
        "NHANES I recorded serum albumin and systolic pressure alongside ESR. We excluded "
        "imputed albumin. Each row compares the three single-test rankings on the same internal "
        "test pairs. It cannot establish what ESR adds to the full panel.",
    ]
    rows = [
        "| Sex | People | Deaths | Pairs | ESR C | Albumin C | Systolic pressure C |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for side in SIDES:
        r = study.supplement["sedimentation"][side]["audit"]
        estimates = " | ".join(
            fixed(r["estimates"][k]["c"]) for k in ("sedimentation", "albumin", "systolic")
        )
        rows.append(
            f"| {side.title()} | {r['n']:,} | {r['deaths']:,} | {r['pairs']:,} | {estimates} |"
        )
    lines += [
        "\n".join(rows),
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
    japan = {side: study.participation[side]["refit_us"]["tests"]["Japan"] for side in SIDES}
    lines += [
        "\n".join(rows),
        "The intervals include zero. This isolates a change of fit after panel selection. "
        "The countries had already influenced which tests we chose. A new selection using only "
        "US data could choose a different set.",
        f"**Japan illustrates the limit.** Both surveys measured HbA1c, which neither equation uses. "
        f"We estimated every term for all {japan['men']['no_selected_term']:,} men in Japan and "
        f"{japan['women']['no_selected_term']:,} women in Hidaka. Nomura measured waist and pressure, "
        "which enter the women’s equation. Neither survey could test a complete equation.",
        "We also hid the Costa Rican chair test when estimating missing readings for the three-country fit. "
        "That way both fits could use the same information about each person. "
        f"{link('robust/men', 'Inspect the men’s comparisons')} · {link('robust/women', 'Inspect the women’s comparisons')}",
        "## Comparison with the earlier equations",
        f"The [earlier release](https://github.com/nopara73/LongevityWorldClock/releases/tag/{study.comparison['prior']}) "
        "restricted fitting to nine US samples. We repeated screening and refitted the equations "
        "with all eligible sources. The two studies had participants in common. Each row below "
        "uses identical people and pairs across versions. Each equation used its own frozen training estimates "
        "where needed.",
    ]
    rows = [
        "| Sex | Sample | People | Deaths | Pairs | Earlier C | Current C | Change in C (95% CI) |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for side in SIDES:
        for split, group, label in (
            ("audit", "all", "Internal, gaps estimated"),
            ("later", "all", "Later, gaps estimated"),
            ("audit", "both_measured", "Internal, both complete"),
        ):
            r = study.comparison[side][split][group]
            if not r["pairs"]:
                continue
            rows.append(
                f"| {side.title()} | {label} | {r['n']:,} | {r['deaths']:,} | {r['pairs']:,} | "
                f"{r['estimates']['prior']['c']:.4f} | {r['estimates']['current']['c']:.4f} | "
                f"{interval(r['deltas']['current-prior'], 'diff', 4)} |"
            )
    lines += [
        "\n".join(rows),
        "No woman or participant in the later surveys had every input for both equations. "
        "All four intervals in the comparisons with gaps include zero. Several parts of the "
        "study changed together, so no single cohort or biomarker explains the differences.",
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
        "- [College injury surveillance](https://www.ncaa.org/what-we-do/health-safety-and-performance/injury-surveillance-program/) records time lost to injury. [Access requires a request](https://www.datalyscenter.org/request-data/). We found no public linkage to all-cause mortality or comparable records covering adult ages.\n"
        "- For verbal fluency, older US adults named animals aloud for one minute. A [three-minute spoken task](https://osf.io/sh34n/) without word times and a [typed task](https://osf.io/yc625/) could not supply the corresponding young-adult reading.",
        "[Back to age profiles](surveys.md) · [Search records and file list](../provenance/search-window.json) · [Technical appendix](reproduce.md)",
    ]
    return "\n\n".join(lines) + "\n"


def source_map(doc, s):
    y = doc.begin(
        "Appendix   /   Study populations",
        "Development samples by survey",
        f"The {s.survey_count} samples contributed participants with at least one usable reading "
        "among the candidates for their sex. We formed pairs only within each study and survey wave.",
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
        "Counts of people, deaths and comparable pairs are unweighted. "
        "NHANES is a US program. CRELES followed two Costa Rican cohorts. Nomura and Hidaka are Japanese cohorts.",
    )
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
        f"US surveys supplied {1 - foreign[0]:.1%} of the training pair weight in men and "
        f"{1 - foreign[1]:.1%} in women. Costa Rica and Japan together supplied the remaining "
        f"{foreign[0]:.1%} and {foreign[1]:.1%}, respectively.",
    )
    y = doc.heading(y + 9, "Linkage and verification of mortality records")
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
        "Development excludes the internal test participants and both later US waves. The age "
        "reference (Step 20) also includes US test participants and ages 18–19.",
    )
    y = doc.heading(y + 10, "Original data sources")
    studies = {v["title"]: next(iter(v["links"].values())) for v in s.cohorts}
    for j, (label, source) in enumerate(
        (
            ("NHANES I", "NHANES I and NHEFS"),
            ("NHANES II", "NHANES II"),
            ("NHANES III", "NHANES III"),
            ("NHANES 1999–2018", "Continuous NHANES"),
            ("CRELES", "CRELES, original cohort"),
            ("Hidaka", "Hidaka"),
            ("Nomura", "Nomura"),
        )
    ):
        doc.text(
            L + [0, 72, 148, 227, 355, 416, 470][j], y, label, SB, 8.45, TEAL, url=studies[source]
        )
    y += 20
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
        "Appendix   /   Study populations",
        "Internal test results by country",
        "US surveys supplied about 95% of the pair weight in the internal test. All three "
        "countries contributed to training, so these estimates cannot establish performance "
        "in a new country.",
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
        "We estimated every term for all men in Japan and for women in Hidaka.",
    )
    y = doc.heading(y + 9, "Equal weight for each country")
    for side in SIDES:
        b = s.participation[side]["balanced"]["audit"]["overall"]["small"]
        y = doc.para(
            y,
            f"{side.title()}   /   C changed from {b['original']:.4f} to {b['equal']:.4f} "
            f"(paired difference {signed(b['difference'], 4)}, standard error {b['difference_se']:.3f}).",
        )
    deltas = [s.participation[v]["refit_us"]["tests"]["pooled"]["deltas"]["all-us"] for v in SIDES]
    y = doc.heading(y + 8, "Training on US records alone")
    y = doc.para(
        y,
        "We refitted the equations on US participants alone, keeping the inputs and smoothing fixed. "
        "On the same internal test pairs, training in three countries changed C by "
        f"{interval(deltas[0], 'diff', 4)} in men and {interval(deltas[1], 'diff', 4)} in women "
        "(95% intervals).",
        size=10.9,
        lead=13.1,
    )
    y = doc.heading(y + 10, "Measurements available in only one country")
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
        "Only ESR entered a selected equation, in women. Among the women’s candidates, just "
        "serum albumin and systolic pressure were measured alongside ESR. We had to estimate "
        "all its other correlations.",
    )
    doc.text(
        L,
        y + 10,
        "Tests measured alongside ESR",
        SB,
        8.7,
        TEAL,
        url=doc.source("docs/cohorts.md#which-tests-were-measured-alongside-esr"),
    )
    doc.jump(R, y + 10, "direct", "Measured subsets", "right")
