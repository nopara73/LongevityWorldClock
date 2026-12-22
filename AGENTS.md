# Longevity World Clock

## README contract

The README is generated. Edit [the generator](paper/text.py) and verify its output. GitHub Actions regenerates it on each release. Keep the following order and add no other sections.

1. The first line must be `# Longevity World Clock (LWC)`.
2. The next paragraph must read `Status: Seeking Feedback · Download Paper (PDF, v2026-12-20.3) · Open Calculator`, replacing the example version with the current UTC CalVer. Link the entire download phrase to that release's PDF and `Open Calculator` to the live [GitHub Pages calculator](https://nopara73.github.io/LongevityWorldClock/).
3. Follow the status line with `## Abstract` and the paper’s full abstract. Generate both from the same source in [paper/text.py](paper/text.py). Keep the wording, emphasis and paragraph breaks identical, with the text grouped into a few compact paragraphs. Preserve the author’s abstract verbatim unless the author explicitly requests a change. Keep generated results out of it. Do not add a separate introduction.
4. Show the men's and women's **biological age in years** formulas, in that order, generated from the exact scoring files as GitHub display math. Spell out each measurement inside the equation. Give derived measurements their full names and keep their calculations in the linked specifications. Each must be one complete equation with the sum of every fitted term inside its sex-specific conversion to years. A unitless mortality score alone is never a clock formula. Fail the release if the matching years scale is missing or the conversion is omitted. Use only the sex and distinct input count in each heading, for example `Men · 15 inputs`. Link the heading to the units, curves, coefficients and year scale. Report holdout coverage in the paper's validation results and the linked specifications. Never omit a term to make the display shorter.
5. End with `## Steps to reproduce`. Use the five approved unnumbered H3 headings in [the step list](paper/steps.py). Number the 20 linked chapters continuously across the groups, starting their lists at 1, 3, 7, 9 and 13. Only Steps 1–6 have descriptions. Generate their counts and link the counts for Steps 3–6 to each step’s retained measurements in the same release. Give each step its own Markdown page. Use these numbers throughout the publication and keep historical workbook numbers internal.

Run the filters in the published order. After inventory and definitions, check age dependency, behavior, modifiability, access, recognition and dedicated reviews in sequence. Require an explicit decision for every measurement that reaches each filter. Then check data, age trend, unfavorable direction and mortality separately by sex before panel selection, validation and conversion to years. When the order changes, reassess newly reached measurements, keep the old decisions available and regenerate all counts.

No badges, introductory boilerplate, hand-edited equations, installation section or changelog in the README. Keep instructions in linked pages.

## Writing for the reader

From the README, let a curious reader follow the investigation from the inventory to a person's age without reading code. Open with the problem that motivates the investigation. Each step should answer a question the previous step made the reader want to ask. Make clear why the question matters before explaining how we tackled it. Show the evidence and use real examples for hard ideas. End on the finding. Let a direct link to the next step handle the transition. Skip closing questions. Include a short, evidence-linked list of notable losses at the end of each filtering chapter. Keep the structure flexible, the technical details separate and the reader's path checked against each release.

Review the rendered paper against the [ten editorial checks](paper/EDITORIAL.md). Preserve the author's abstract and the published clock comparison unless explicitly asked to revise them.

## Inventory and numbers

Add every measurement discovered at any stage to the starting inventory, including splits, proxies, variants, ingredients and rejected ideas. Keep the original wording and parents. Link alternate names to their decisions, screen genuinely new measurements from the start and run `python -m lwc.backfill --write` before reproduction. Keep bulk catalogue imports in searchable families with traceable members. Retain distinct protocols and exceptions individually. Backfilling a name must never count an archived member twice.

Generate current numbers from the released evidence and results wherever they appear. Check the README, paper, calculator, reader and appendices against those records before publishing. Fail the release on disagreement. Label historical comparisons with their edition.

## Scientific integrity

- Use the two recorded sex strata independently. Chronological age can define research comparisons and help estimate associations during training. Never supply age, a birthday, an age-derived estimate, survival information or an auxiliary assay to the personal scoring function.
- A public score requires every listed input. Count every distinct underlying measurement once, including composite ingredients. State uncertainty and measured overlap next to estimates that use reconstructed values.
- Preserve development, internal holdout and later waves. A change prompted by a holdout result is further research. Disclose the change, preserve the original result and obtain an independent evaluation before claiming confirmation.
- Keep the evidence ledger, raw-source hashes and model lock complete. No person-level data, local paths or credentials in version control. Use synthetic examples.
- A mortality rank is unitless. Keep it distinct from the agreed [reference years](docs/years.md). The scale starts at 18 and projects from 80 upward without a cap. Show the projection and its uncertainty. Neither quantity gives event probability, lifespan, years gained or a treatment recommendation.
- Run `python -m pytest` and `ruff check lwc paper tests` before releasing. Changes to study inputs or numerical methods require a fresh [reproduction](docs/reproduce.md). Review all PDF pages after layout changes.
- The [release workflow](.github/workflows/paper.yml) owns versions and author attribution. Use contributor data from GitHub, including new contributions to master. Do not set a personal byline manually.
- Publish the verified HTML calculator from the same release to GitHub Pages. Keep the hosted and downloadable files byte-identical. Never transmit or store a visitor's measurements.
