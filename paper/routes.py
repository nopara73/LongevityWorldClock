"""Evidence for the means of obtaining a measurement and for method choices."""

from collections import defaultdict

from lwc.files import lines
from lwc.score import evaluate

from .study import SIDES, fixed, interval


def caption(name):
    return name.replace("|", "&#124;").replace("[", "&#91;").replace("]", "&#93;")


def report(study, c, link):
    by_route = defaultdict(list)
    for k, row in c["metrics"].items():
        if (vote := row["decisions"].get(7)) is not None:
            by_route[vote["route"]].append(k)
    family_routes = defaultdict(list)
    for k, row in c["raw"].items():
        name = row.get("family", {}).get("batch", {}).get("access")
        if name:
            family_routes[name].append(k)
    if (set(by_route) | set(family_routes)) != c["routes"].keys():
        raise ValueError("The access appendix lost a route")

    def badge(row):
        if row.get("borderline"):
            return "Close call · retained"
        if row.get("unverified"):
            return "Broad access unverified"
        return "Retained" if row["allow"] else "Excluded"

    items = list(c["routes"].values())
    out = [
        "# How could someone obtain the exact reading?",
        "The same equipment can give several readings. A field test can estimate fitness without measuring gas exchange. These judgments concern the complete procedure and the number a person actually receives.",
        "We compared access in most countries to routine bloodwork. A borderline pass requires a credible way to do the whole test. We removed readings where we couldn’t establish broad access. A local provider may still offer them. Protocol references describe how a measurement is made. They do not establish how common that service is worldwide.",
        f"{link('r7', 'All decisions')} · [Back to Step 8](access.md)",
    ]
    for title in ("Close call · retained", "Broad access unverified", "Retained", "Excluded"):
        entries = sorted(
            (r for r in items if badge(r) == title), key=lambda r: r["route"].casefold()
        )
        if not entries:
            continue
        n = sum(len(by_route[r["route"]]) for r in entries)
        families = sum(len(family_routes[r["route"]]) for r in entries)
        subtotal = f"{n:,} measurements" + (f" and {families} grouped families" if families else "")
        out += [f"## {title} · {subtotal}"]
        rows = ["| Procedure | Basis for the decision | Measurements |", "|---|---|---|"]
        for r in entries:
            name = r["route"]
            title_link = (
                f"[{caption(name)}]({r['reference']})" if r.get("reference") else caption(name)
            )
            tests = sorted(by_route[name], key=lambda k: c["metrics"][k]["name"].casefold())
            refs = " · ".join(link(f"test/{k}", caption(c["metrics"][k]["name"])) for k in tests)
            refs = " · ".join(
                [
                    ref
                    for ref in [
                        refs,
                        *[
                            link(f"entry/{k}", caption(c["raw"][k]["name"]) + " (family)")
                            for k in family_routes[name]
                        ],
                    ]
                    if ref
                ]
            )
            note = r["definition"] + (" " + r["borderline"] if r.get("borderline") else "")
            rows.append(f"| {title_link} | {caption(note)} | {refs} |")
        out.append("\n".join(rows))
    return "\n\n".join(out)


def estimates(c, link, screening, eligible=None, *, extra=()):
    groups = [*lines("estimators"), *extra]
    total = sum(len(g["estimates"]) for g in groups)
    out = [
        "# Same name, different estimates",
        f"These {total} readings belong to {len(groups)} groups. Equivalent readings share a screening decision. Follow a measurement to see its definition, evidence and reason for stopping.",
        f"The last two columns show where each measurement first failed or whether it passed through Step {21 if hasattr(screening, 'last') else 14 if eligible is not None else 13}.",
        "[How we decided what to count](filters.md) · [Measurements compared in the same people](methods.md)",
    ]

    def result(k, sex):
        item = c["metrics"][k]
        for i in range(2, 10):
            if i in item["decisions"] and not item["decisions"][i]["allow"]:
                return f"Step {i + 1}"
        for i in range(11, getattr(screening, "last", 13) + 1):
            if k not in screening.set(i, sex):
                return f"Step {i}"
        if eligible is not None and k not in eligible[SIDES[sex - 1]]:
            return "Step 21" if hasattr(screening, "last") else "Step 14"
        return "Passed"

    for group in groups:
        out.append("## " + group["quantity"])
        table = ["| Measurement | What distinguishes it | Men | Women |", "|---|---|---|---|"]
        for row in group["estimates"]:
            k = row["metric"]
            if k in c.get("aliases", {}):
                canonical = c["aliases"][k]
                raw_id = next(
                    i
                    for i, r in c["raw"].items()
                    if any(v.get("previous") == k for v in r["choices"])
                )
                label = link(f"entry/{raw_id}", caption(c["raw"][raw_id]["name"]))
                target = link(f"test/{canonical}", caption(c["metrics"][canonical]["name"]))
                table.append(
                    f"| {label} | {caption(row['basis'])}. Counted with {target} at Step 2. | Grouped | Grouped |"
                )
                continue
            label = link(f"test/{k}", caption(c["metrics"][k]["name"]))
            table.append(f"| {label} | {caption(row['basis'])} | {result(k, 1)} | {result(k, 2)} |")
        out.append("\n".join(table))
    return "\n\n".join(out)


def methods(study, c, link):
    rows = [
        "# When do two tests measure the same thing?",
        "Two instruments can target one quantity and give different results on the same person. We kept one place in the screen for each quantity. The selected procedure still had to pass every later test on its own terms.",
        "A participant can have both a pulse count and a resting electrocardiogram. Entering them twice would give resting heart rate two opportunities to pass the mortality test. We checked how closely the readings agreed before deciding whether to combine them. We combined seated pulse counts in beats per minute across [different counting intervals](assays.md). A 15-second count changes by four beats per minute for each beat counted. A 30-second count changes by two.",
        "[Definition rule](filters.md) · [Separate estimates](estimates.md) · "
        + link("r1/merged", "All names and methods combined in Step 2"),
        "## How closely did the readings agree?",
        "We checked overlap in development participants before using survival comparisons. Each row compares the second reading minus the first on the same people, in the first reading’s units. These unweighted differences describe observed variation. The middle 95% describes how much the two readings differed within individuals. A high correlation can coexist with a systematic offset.",
    ]
    pulse = next(r for r in study.methods if (r["first"], r["second"]) == (9, 558))
    if all("pulse" in study[s]["example"] for s in SIDES):
        summary = []
        for side, group in zip(SIDES, pulse["sex"], strict=True):
            demo = study[side]
            start = demo["example"]["pulse"]
            alternate = start + group["quantiles"][1]
            changed = evaluate(demo["formula"], {**demo["example"], "pulse": alternate})
            if changed["extrapolated"]:
                raise ValueError("Check the paired pulse illustration")
            summary.append(
                f"| {side.title()} | {start:g} | {alternate:g} | {demo['demo']['years']:.1f} | {demo['scale'](changed['score']):.1f} |"
            )
        rows.extend(
            [
                f"Among {pulse['total']['paired']:,} people with both measurements, the median absolute difference was "
                f"{pulse['total']['median_absolute']:g} beats per minute. The pulse and ECG were taken at different points in the exam. "
                "Part of that gap may reflect the person’s heart rate changing between readings.",
                "Take the [two fictional profiles](examples.md). Change just the pulse by the median **signed** difference for that sex (ECG minus pulse). The answers below show what that one substitution would do in the calculator.",
                "\n".join(
                    [
                        "| Example | Pulse (beats/min) | Substitute (beats/min) | Original years | Years after substitution |",
                        "|---|---:|---:|---:|---:|",
                        *summary,
                    ]
                ),
                "These are examples of sensitivity to the input. The difference varies between people, so adding or subtracting a fixed offset cannot make the methods interchangeable.",
            ]
        )
    for context, title in [
        (False, "Methods of measuring a common target"),
        (True, "Separate estimates and sampling conditions"),
    ]:
        rows.append("### " + title)
        t = [
            "| Readings | Group | First | Second | Both | Median (middle 95%) | Correlation |",
            "|---|---|---:|---:|---:|---:|---:|",
        ]
        for q in study.methods:
            if q["context"] != context:
                continue
            for sex, a in zip(SIDES, q["sex"], strict=True):
                delta = "—"
                if a.get("quantiles"):
                    lo, mid, hi = a["quantiles"]
                    delta = f"{mid:.3g} ({lo:.3g}, {hi:.3g})"
                t.append(
                    f"| {link('test/' + str(q['first']), q['label'])} | {sex.title()} | {a['first']:,} | {a['second']:,} | {a['paired']:,} | {delta} | {fixed(a.get('correlation'))} |"
                )
        rows.append("\n".join(t))
    rows.extend(
        [
            "The alternative ratio expressions are shown after undoing logarithms and unit changes. The automated pressure rows are the same cuff readings reused in the general mean. The zero difference checks the identity. It tells us nothing about agreement between devices. Mean beat interval in milliseconds becomes 60,000 divided by the interval. Dashes indicate that no estimate is available. Readings made in different people cannot demonstrate agreement.",
            "## Survival rankings in paired records",
            "In each row we compared the two protocols on the same pairs of people, matched by sex, study wave and age in completed years. The C-index is the share of weighted comparisons where the person who died first had the higher value, with half credit for ties. We fixed this direction for both methods. We used neither the winning method nor the size of the difference to decide which reading to keep. Intervals cover sampling error only.",
        ]
    )
    t = [
        "| Measures | Group | People | Deaths | Pairs | First C | Second C | Second minus first (95% CI) |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for q in study.methods:
        for side, a in zip(SIDES, q["sex"], strict=True):
            z = a.get("comparison")
            if not z or not z["pairs"]:
                continue
            t.append(
                f"| {q['label']} | {side.title()} | {z['n']:,} | {z['deaths']:,} | {z['pairs']:,} | {interval(z['estimates']['primary'])} | {interval(z['estimates']['other'])} | {interval(z['deltas']['other-primary'], 'diff')} |"
            )
    rows.append("\n".join(t))

    def test(k, name):
        return link(f"test/{k}", name)

    rows.extend(
        [
            "## Similar names, different quantities",
            f"A blood sample can change the question. {test(12, 'A fingertip reading')} estimates arterial oxygen saturation. "
            f"The {test(1631, 'blood gas entry')} leaves the [specimen type](https://github.com/MIT-LCP/mimic-code/blob/main/mimic-iv/concepts_postgres/measurement/bg.sql) in a separate field. A venous sample would answer a different question. We kept that general label separate and used only pulse oximetry for the fingertip result.",
            f"{test(114, 'Serum total CO₂')} includes dissolved carbon dioxide and carbonic acid as well as bicarbonate. "
            f"The {test(1610, 'blood gas calculation')} estimates [bicarbonate alone](https://www.ncbi.nlm.nih.gov/books/NBK308/).",
            f"Units can distinguish two targets. {test(1324, 'Alpha-linolenic acid in micromoles per litre')} can stay constant while "
            f"{test(1325, 'its percentage of fatty acids')} changes. The [serum concentration](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/FAS_G.htm) and [weight percentage](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/FAR_L.htm) use different denominators.",
            f"The short label ‘kidney parenchyma’ omits the side. "
            f"[Field 21161](https://biobank.ndph.ox.ac.uk/crystal/field.cgi?id=21161) measures {test(1536, 'parenchymal volume in the left kidney')}. "
            f"[Field 21160](https://biobank.ndph.ox.ac.uk/crystal/field.cgi?id=21160) records {test(1537, 'total parenchymal volume')}.",
            "## Which procedures share an identity?",
            "The linked names preserve the source records. The decision explains which method proceeded. Absence of a paired comparison above leaves agreement unverified.",
        ]
    )
    t = ["| Quantity | Other procedures or expressions | Decision |", "|---|---|"]
    groups = [(k, r["methods"]) for k, r in c["metrics"].items() if "methods" in r]
    if (
        len(groups) != study.screen["targets_with_methods"]
        or sum(len(m["former"]) for k, m in groups) != study.screen["grouped_methods"]
    ):
        raise ValueError("The method appendix lost a decision")
    for k, group in sorted(groups, key=lambda x: x[1]["quantity"].casefold()):
        others = " · ".join(
            link("entry/" + str(m["raw"]), caption(c["retired"][m["metric"]]["name"]))
            for m in group["former"]
        )
        decision = caption(group["policy"])
        if group.get("reference"):
            decision += f" [Source]({group['reference']})"
        t.append(
            f"| {link('test/' + str(k), caption(group['quantity']))} | {others} | {decision} |"
        )
    rows.append("\n".join(t))
    return "\n\n".join(rows)
