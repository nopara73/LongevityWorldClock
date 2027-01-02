"""Publish the verified selection, fixed-curve scores, reader and age scales as one release."""

import json
import os
import re
from collections import Counter
from copy import copy
from datetime import UTC, datetime
from xml.etree import ElementTree

from lwc import update
from lwc.files import ROOT, sha256
from research import articles, browser
from research.records import HTML as SUPPLEMENT
from research.results import SHARED, summarize
from research.selection import atlas, collect, guide, report
from research.selection.corpus import ACTIVE

from . import build, chapters, clocks, ledger, metadata, sources, text
from .combined_chapters import chapters as last_steps
from .combined_details import appendices
from .composition import STAGES, Study
from .metadata import BASE, RESEARCH, TOOL


def step12_evidence(archive, selection):
    """Use the corrected families for both the grip example and every table.

    The original supplement keeps its own observations, counts and corrections.
    """
    e = copy(archive)
    e.rows = {pair: row for pair, row in collect.tests().items() if row["retested"]}
    e.primary = list(e.rows.values())
    e.study = summarize(e.primary)
    linked = e.set(11)
    e.order = [k for k in archive.order if k in linked]
    e.estimate = Counter(r["sex"] for r in e.primary if r["metric"] not in SHARED)
    e.url = guide.SITE
    e.mortality_step = 13
    for step in (11, 12):
        pairs = {(k, sex) for sex in (1, 2) for k in e.set(step, sex)}
        if pairs != set(map(tuple, selection["steps"][str(step + 1)]["pairs"])):
            raise ValueError(f"Step {step + 1} differs between the paper and selection")
    return e


def current_screen(evidence, s):
    e = step12_evidence(evidence, s.selection)
    counts = s.selection["steps"]["13"]["count"]
    body = articles.screening(e, current=True)
    body = body.replace("../research/decisions.md", "../research/selection/decisions.md")
    start = body.index("#### Scoring uncertain estimates")
    grip = s.m.terms_by_id[53]
    return (
        body[:start]
        + f"""#### Turning the association into a score

A single observation at the end of a long gap can make an extreme reading look attractive. That matters if we plan to use this curve to score a person.

We let the slope vary smoothly between readings. We measure each loss relative to the smallest fitted loss within the measured range. Then we combine that difference with uncertainty about the fitted loss relative to the average. A poorly supported advantage gets less credit.

A grip test measures capacity. Once the best score is reached, we stop penalizing stronger performances. For men, the [grip curve]({guide.SITE}#m53) levels off at {grip["minimum"][0]:.1f} kgf. A man who manages 60 kgf receives the same score as one who manages 50 kgf. This plateau is a scoring decision. It doesn’t tell us that strength above that point has no value.

We apply the same rule to the better end of each capacity test. For the other biomarkers, the relationship can turn once. We allow extrapolation beyond the readings we measured, but an extrapolated point cannot set the minimum.

[How we calculate uncertainty](../research/selection/methods.md#why-a-curve-bends-or-flattens) · [All fitted curves]({guide.SITE}#step-13/kept)

"""
        + f"""### Painful losses

- **[Fasting triglycerides]({guide.SITE}#m97)** missed the cutoff in both sexes. In women the adjusted p-value was {e.rows[97, 2]["q"]:.4f}. The [routine serum measurement]({guide.SITE}#m1235) used a different protocol and passed in women.
- **[Lipid accumulation product]({guide.SITE}#m7079)** adds waist information to triglycerides. Even with that information, the adjusted p-value in women was {e.rows[7079, 2]["q"]:.4f}.
- **[Reaction time variability]({guide.SITE}#m7479)** came close in both groups. The adjusted p-values were {e.rows[7479, 1]["q"]:.4f} in men and {e.rows[7479, 2]["q"]:.4f} in women.
- **[Combined grip strength]({guide.SITE}#m7074)** passed only in men. [Maximum grip]({guide.SITE}#m53) passed in both sexes.
- **[CONUT score]({guide.SITE}#m7483)** had too little usable evidence for a test in either sex.

A missed cutoff doesn’t establish that a biomarker is unimportant. [Explore the results]({guide.SITE}#step-13/kept).

**[{counts[2]} biomarkers]({guide.SITE}#step-13/kept) remain**, {counts[0]} for men and {counts[1]} for women.

[Next → Exclude conflicts with recommendations](direction.md)
"""
    )


def pages(info, s, old, data):
    files = {
        "paper/release.json": json.dumps(info, indent=2, ensure_ascii=False) + "\n",
        "CITATION.cff": metadata.citation(info),
        "README.md": text.readme(info, s, guide_site=guide.SITE, steps_list=STAGES),
        "docs/clocks.md": clocks.comparison_notes(s),
        **guide.chapters(info["version"]),
        "docs/cohorts.md": sources.current_sources(old, s),
        "docs/criteria.md": ledger.criteria(s.early, selection=True, finalists=s.finalists),
        "docs/screen.md": current_screen(old.evidence.for_clock(info["version"]), s),
        **chapters.selection_chapters(s.selection, guide.SITE, len(ACTIVE)),
        **last_steps(s),
        **appendices(s, data),
        **{"research/selection/" + k: v for k, v in report.report(data).items()},
    }
    n = s.step15["count"][2]
    line = f"15. [{STAGES[14][0]}](docs/finalists.md)<br>If your health hasn’t changed, your biological age shouldn’t either. [{n} biomarkers]({guide.SITE}#step-15/kept) remain."
    assert (
        line in files["README.md"].splitlines() and "(stability.md)" in files["docs/finalists.md"]
    )
    assert (
        f"{s.finalists['count'][2]} biomarkers]({guide.SITE}#step-21/kept) remain."
        in files["README.md"]
    )
    assert files["docs/stability.md"].startswith("# " + STAGES[19][0])
    for path, body in files.items():
        if path.endswith(".svg"):
            ElementTree.fromstring(body)
        if path.endswith(".md"):
            for target in re.findall(r"\]\(([^)\s]+)\)", body):
                if target.startswith(("https://", "#", "http://")):
                    continue
                dest = ((ROOT / path).parent / target.split("#", 1)[0]).resolve()
                if not dest.is_file() and dest.relative_to(ROOT).as_posix() not in files:
                    raise ValueError((path, target))
    return files


def with_finalists(data, s):
    """Project the weights into the reader without changing the pre-fit evidence."""
    import copy as copier

    from lwc.inputs import ingredients

    rows = copier.deepcopy(data["items"])
    kept, zero, spread_zero = [], [], []
    for r in rows:
        for i, (a, c) in enumerate(zip(r["sexes"], s.clocks, strict=True), 1):
            if a["stage"] != 15:
                continue
            t = c.terms_by_id[r["k"]]
            a["coefficient"] = t["final_coefficient"]
            if t["stability_factor"]:
                a["influence"] = [t["influence_before"], t["influence_after"]]
            a["uses"] = bool(set(ingredients(r["k"])) & set(c.direct_fields))
            if t["stability_factor"] == 0:
                zero.append([r["k"], i])
            elif a["coefficient"] == 0:
                spread_zero.append([r["k"], i])
                a["stage"] = 21
            else:
                kept.append([r["k"], i])
                a["stage"] = 22
    if (
        sorted(kept) != s.finalists["pairs"]
        or sorted(zero) != s.step15["zero"]
        or sorted(spread_zero) != s.finalists["spread_zero"]
    ):
        raise ValueError("Reader and exact score terms differ")
    counts = s.step15["count"]
    guide_data = dict(
        data["guide"],
        steps=[*data["guide"]["steps"], [*STAGES[14], counts[2], None]],
        influence=STAGES[20],
    )
    return dict(
        data,
        guide=guide_data,
        items=rows,
        counts=[*data["counts"], counts, s.finalists["count"]],
        chapters=STAGES[15:],
    )


def reader(folder, info, data):
    data = dict(data, version=info["version"])
    atlas.render(folder, data)
    path = folder / "index.html"
    body = path.read_text("utf8").replace(
        BASE + "/blob/master/", BASE + "/blob/" + info["version"] + "/"
    )
    path.unlink()
    (folder / RESEARCH).write_text(body, "utf8", newline="\n")


def render(folder, info, s, old, files, data):
    from . import active_paper, calculator

    prev = os.environ.get("SOURCE_DATE_EPOCH")
    try:
        os.environ["SOURCE_DATE_EPOCH"] = str(
            int(datetime.fromisoformat(info["date"]).replace(tzinfo=UTC).timestamp())
        )
        paper_inputs = copy(old)
        paper_inputs.evidence = step12_evidence(old.evidence, s.selection)
        pdf, n = active_paper.render(folder, info, s, paper_inputs, files)
    finally:
        if prev is None:
            os.environ.pop("SOURCE_DATE_EPOCH")
        else:
            os.environ["SOURCE_DATE_EPOCH"] = prev
    build.verify_pdf(pdf, info, files, expected_pages=n)
    calculator.render(folder, info, s)
    reader(folder, info, with_finalists(data, s))
    supplement = browser.build(old.evidence.for_clock(info["version"]))
    (folder / SUPPLEMENT).write_text(supplement, "utf8", newline="\n")
    names = [pdf.name, TOOL, RESEARCH, SUPPLEMENT]
    sums = "".join(f"{sha256(folder / name)}  {name}\n" for name in names)
    (folder / build.CHECKSUMS).write_text(sums, "utf8", newline="\n")
    print(sums)


def publish(args):
    from research.selection.verify import verify
    from research.verify import full_check

    from . import combined_lock

    update.verify()
    full_check()
    combined_lock.verify()
    info = build.identify(args.release, args.preview)
    metadata.validate(info)
    s, old = Study(), build.Study()
    data = atlas.dataset()
    files = pages(info, s, old, data)
    verify(files)
    out = build.OUT / "preview" if args.preview else build.OUT
    if not args.preview and not args.release:
        drift = [
            p
            for p, v in files.items()
            if not (ROOT / p).exists() or (ROOT / p).read_bytes() != v.encode("utf8")
        ]
        if drift:
            raise ValueError(f"Unpublished outputs {drift}")
    render(out / "pdf", info, s, old, files, data)
    if args.preview or args.release:
        build.save_text(out / "text" if args.preview else ROOT, files)
        (out / "generated.txt").write_text(
            "".join(name + "\n" for name in sorted(files)), "utf8", newline="\n"
        )
