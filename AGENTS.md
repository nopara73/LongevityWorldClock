# Longevity World Clock

## Match the work to the request

Start with the question or requested change. Read only the relevant source and guidance. Reuse passing checks and existing work while their inputs and scope still match. Expand the work when a dependency, failure or material uncertainty warrants it.

- **Discussion.** Answer directly. Look up facts as needed. A question or suggestion alone doesn't start an investigation, edit or rerun.
- **Writing.** Apply the [writing guidelines](paper/EDITORIAL.md#writing-for-the-reader) to the changed passage. Check it in context and verify affected claims and links. Edit generated material at its source. For the README, edit [paper/text.py](paper/text.py) and check the affected output against the [README contract](paper/EDITORIAL.md#readme-contract). Preserve approved copy, including the abstract and clock comparison, unless explicitly asked to change it.
- **Layout.** Inspect pages affected by layout or reflow using the [editorial checks](paper/EDITORIAL.md). Reserve whole-paper review for whole-paper changes or a requested review.
- **Code.** Run focused tests for changed behavior and affected callers. Add regression coverage for bugs. Skip local full builds and suites already covered by Actions unless needed to resolve a specific risk.
- **Research.** Follow the [research rules](docs/research-rules.md) for inventory, screening, analysis and scoring. [Rerun only affected steps](docs/reproduce.md#rerun-a-changed-step). Trace changed inputs and methods through dependent results and claims. Leave unaffected studies alone.

While [the screening study](research/scope.json) is active, change and publish Steps 12 and 13 independently. Keep the existing clock, calculator and Steps 14–21 pinned to their own screening until the author asks to resume. Use the [scoped checks](research/reproduce.md).

## Step 13 reviewer

For fresh judgments, use the lightest general-purpose model in the newest available generation that can perform the task, at its lowest reasoning setting. [Freeze the model, prompt and settings](docs/research-rules.md). Freeze the survival descriptions and question about the direction of change before running two independent, tool-free passes. Each request covers one biomarker, with separate verdicts and reasons for the eligible sexes. Only “Yes” in the first pass qualifies. Report the repeat’s agreement and every difference. Reproduce the decisions by replaying the recorded inputs and answers. Never silently switch models or substitute the authoring agent’s opinion.

## Publication

Keep person-level data, local paths and credentials out of Git. Use synthetic examples. Never transmit or store a visitor's measurements.

In the usual checkout, commit only intended changes with a short message, push directly to `master` and verify the remote commit. Preserve concurrent work. The [release workflow](.github/workflows/paper.yml) handles full checks, UTC versioning, GitHub contributor attribution, generation and byte-for-byte Pages verification. Leave generated release files and the byline to Actions. Verify the run before reporting [publication](docs/publication.md).
