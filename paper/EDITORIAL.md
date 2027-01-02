# Ten checks for the paper

Apply the relevant checks to the changed passage and anything it affects. For wording alone, review the text in context. For layout changes, inspect affected pages, including any reflow. Read the whole PDF for a full editorial review or a change that affects the whole paper.

1. **Purpose.** A page delivers what its heading promises. A contents page locates material. A results page reports evidence.
2. **Sequence.** Establish the problem and the decision rule before showing what passed. Explain a change of population or method when it happens.
3. **Definitions.** Define a term or symbol at first use. Use one name for each quantity throughout.
4. **Accounting.** Identify what each number counts, who qualified and why totals change. Separate measurements, formula terms, people, deaths and pairs.
5. **Evidence.** Give each table or figure a reason to appear. Label units, groups and uncertainty. State the finding it supports.
6. **Provenance.** Distinguish observed readings, estimates and illustrations. Say which data selected the model and which tested it.
7. **Comparability.** Identify the shared people and pairs in a direct comparison. Flag differences in coverage that could explain a gap.
8. **Interpretation.** Put the decisive limitation next to the claim. Separate mortality ranking, reference years, individual change and causation.
9. **Continuity.** Follow each example through the calculation. Check the arithmetic, cross-references, bookmarks and links against the released data.
10. **Economy.** Delete sentences that repeat a heading, narrate the document or add no evidence. Keep revision history and implementation details in the linked record.

## Writing for the reader

Write every edition as a standalone scientific investigation. Assume the reader has never seen a previous edition. Keep development history and comparisons between releases in release notes or archived provenance. Explain prior knowledge, reused evaluation data and any other limits on interpretation where they matter.

From the README, let a curious reader follow the investigation from the inventory to a person's age without reading code. Open with the problem that motivates the investigation. Each step should answer a question the previous step made the reader want to ask. Make clear why the question matters before explaining how we tackled it. Show the evidence and use real examples for hard ideas. End on the finding. Let a direct link to the next step handle the transition. Skip closing questions. Follow the [Painful losses rule](../AGENTS.md#painful-losses) and link the evidence in each filtering chapter. After the losses and next-step link, end Step 9 with all recommendation sources grouped by topic and Step 11 with the databases and their roles. Keep the structure flexible, the technical details separate and the links covered by release tests.

## README contract

The README is generated. Edit [the generator](text.py) and verify its output. GitHub Actions regenerates it on each release. Keep the following order and add no other sections.

1. The first line must be `# Longevity World Clock (LWC)`.
2. The next paragraph must read `Status: Seeking Feedback · Download Paper (PDF, v2026-12-20.3) · Open Calculator · Interactive Guide`, replacing the example version with the current UTC CalVer. Link the entire download phrase to that release's PDF and `Open Calculator` to the live [GitHub Pages calculator](https://nopara73.github.io/LongevityWorldClock/). Link Interactive Guide to the release reader. Keep all 15 counts, chapter explanations and retained lists on the same screening.
3. Follow the status line with `## Abstract` and the paper’s full abstract. Generate both from the same source in [paper/text.py](text.py). Keep the wording, emphasis and paragraph breaks identical, with the text grouped into a few compact paragraphs. Preserve the author’s abstract verbatim unless the author explicitly requests a change. Keep generated results out of it. Do not add a separate introduction.
4. Show the men's and women's **biological age in years** formulas, in that order, generated from the exact scoring files as GitHub display math. List only base readings inside each equation, once per reading, grouped by equipment in calculator order. Keep derived measurements and their calculations in the linked specifications. Sum over every positive-weight curve in table order inside the sex-specific conversion to years. List auxiliary readings separately in the specification. A unitless mortality score alone is never a clock formula. Fail the release if the matching years scale is missing or the conversion is omitted. Use only the sex and distinct input count in each heading, for example `Men · 15 inputs`. Link the heading to the units, curves, coefficients and year scale. Report holdout coverage in the paper's validation results and the linked specifications. Never omit a term to make the display shorter.
5. Follow the formulas with `## Steps to reproduce`. Use the five approved unnumbered H3 headings in [the step list](steps.py). Number the 23 linked chapters continuously across the groups, starting their lists at 1, 3, 9, 11 and 16. Only Steps 1–15 have descriptions. Step 9 reads “We excluded measurements with no documented recommendation for their use.” Step 10 reads “We want well-researched biomarkers. We use the existence of a dedicated systematic review or meta-analysis as a proxy for that.” Every step description must include the current count. Generate and link it to that release’s individual inventory or retained measurements. For sex-specific filters, count a measurement once if it qualifies for either sex. Step 12 checks repeat data with both sexes pooled. Step 15 reports the positive weights from Step 20 and reads “If your health hasn’t changed, your biological age shouldn’t either.” before its linked count. Check every description against its evidence. Give each step its own Markdown page. Use these numbers throughout the publication and keep historical workbook numbers internal.
6. End with `## Opportunities for individualization` immediately after Step 23. Preserve the approved copy in [paper/text.py](text.py) and check that the three links open Steps 8, 9 and 11.

When the current screening stops at Step 13, pin the status line, abstract, equations and subsequent steps to the published clock. Under “Steps to reproduce”, link to the separately versioned screening paper and reader, and identify which screening produced the equations. Use the current reader, titles, descriptions and counts for Steps 1–13. Show each supported conflict with the actual recommendation. Distinguish silence from affirmative support. Report both independent readings and their agreement.

No badges, introductory boilerplate, hand-edited equations, installation section or changelog in the README. Keep instructions in linked pages.
