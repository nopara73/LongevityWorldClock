"""Trace the published ApoB calculations from their lab inputs to their first exclusion."""

from paper.metadata import BASE

from .corpus import ACTIVE, profiles, unlinked
from .reviewer import read

FORMULA = {
    2026: "11.65 × TG + 0.215 × Lp(a) + 0.736 × ApoB",
    2024: "(20 × ApoB + 6 × Lp(a)) / 20",
}


def protocol(row):
    year = row["year"]
    tg, factor = row.get("tg"), row.get("mass_factor")
    assert (year == 2026) == (tg in (97, 1235))
    assert tg in (None, 97, 1235)
    name = f"Risk-weighted ApoB ({year}"
    inputs = []
    if tg:
        inputs.append((tg, "TG", "mmol/L"))
        if tg == 97:
            name += ", fasting"
    if factor:
        name += f", Lp(a) mass × {factor}"
    inputs.append((99, "Lp(a) mass", "mg/dL") if factor else (99, "Lp(a)", "nmol/L"))
    inputs.append((98, "ApoB", "mg/dL"))
    unit = row.get("unit", "mg/dL")
    expression = row.get("formula", FORMULA[year])
    if factor:
        expression = expression.replace("Lp(a)", f"({factor} × Lp(a) mass)")
    text = f"{expression}. Use " + ", ".join(f"{label} in {u}" for _, label, u in inputs) + "."
    if tg:
        text += " TG means " + (
            "fasting triglycerides." if tg == 97 else "triglycerides without a fasting requirement."
        )
    if factor:
        text += f" The factor {factor} approximates nmol/L. This can change the ordering compared with a particle assay."
    if "formula" not in row:
        text += " The result is an ApoB-equivalent score in mg/dL."
        if year == 2024:
            text += " The authors assume 20 nmol/L of ApoB per mg/dL. Triglycerides play no part."
    elif unit == "nmol/L":
        text += " Report in nmol/L."
    else:
        text += " Use a positive denominator."
    return row.get("name", name + ")"), unit, text, inputs


def record(c, register, row):
    links, rec = register["sources"], register["recommendation"]
    raw, k = row["raw"], row["metric"]
    assert raw not in c["raw"] and k not in c["metrics"]
    name, unit, definition, inputs = protocol(row)
    parents = [i for i, _, _ in inputs]
    mass = "mass_factor" in row
    paper = links[str(row["year"])]
    urls = [paper, links["2026_abstract" if row["year"] == 2026 else "2024_text"]]
    if mass:
        urls.append(links["chns"])
    if "source" in row:
        urls.append(links[row["source"]])
    item = dict(metric=k, raw=raw, name=name, unit=unit, definition=definition, decision="retain")
    c["raw"][raw] = dict(
        raw=raw,
        name=row.get("wording", name),
        domain="Lipids",
        origin="Source 78" if k == 7605 else "Later candidate",
        rwapob={key: row[key] for key in ("year", "tg", "mass_factor", "formula") if key in row},
        urls=urls,
        parents=parents,
        inputs=[
            dict(
                metric=i,
                name=label,
                unit=u,
                raw=2047 if mass and i == 99 else c["metrics"][i]["raw"],
            )
            for i, label, u in inputs
        ],
        choices=[item],
    )
    gates = {}
    m = c["metrics"][k] = dict(**item, decisions=gates)

    def gate(step, reason, source=paper, *, allow=True, **details):
        assert step == len(gates) + 3 and all(v["allow"] for v in gates.values())
        assert reason and source.startswith("https://")
        gates[step - 1] = dict(allow=allow, reason=reason, source=source, **details)

    gate(3, "The formula has no age term or age-specific coefficient.")
    gate(4, "The inputs come from the same blood draw. No personal history is needed.")
    gate(5, "A single set of concentrations suffices. No earlier value is required.")
    gate(6, "The laboratory measures a physiological state. The person cannot choose the result.")
    gate(
        7,
        "Diet and weight changes can alter ApoB. Even with Lp(a) held fixed, a change in ApoB can change this calculation.",
        links["change"],
    )
    # Check the actual report. Lp(a) stopped at Step 7 as a standalone candidate.
    assert all(c["metrics"][i]["decisions"][7]["allow"] for i in parents if i != 99)
    sample = "A fasting panel" if row.get("tg") == 97 else "A blood panel"
    route = (
        sample
        + " can report ApoB in mg/dL and "
        + ("Lp(a) mass in mg/dL." if mass else "Lp(a) in nmol/L.")
    )
    if row.get("tg"):
        route += " Multiply reported triglycerides in mg/dL by 0.01129 for mmol/L."
    gate(
        8,
        route
        + " The example report shows whole units. ApoB and Lp(a) may need separate orders. Local availability varies.",
        links["mass_panel" if mass else "panel"],
        reference=links["tg_units"] if row.get("tg") else links["lp_units"],
        uncertain=True,
    )

    if "formula" in row or mass or row["year"] == 2024:
        if "formula" in row:
            reason = "The registered recommendation covers the weighted sum. We found no advice to use this separate calculation."
        elif mass:
            reason = f"We found no recommendation to estimate the particle input from Lp(a) mass using a factor of {row['mass_factor']}. Individual particle sizes vary."
        else:
            reason = "The calculator linked by Longevity Tools uses triglycerides. We found no recommendation for the earlier two-input equation in the accessible sources."
        gate(
            9,
            reason,
            links["profile"],
            allow=False,
            reference=links["calculator"],
            ref=links["lp_units"] if mass else paper,
        )
    else:
        gate(
            9,
            "Longevity Tools recommends calculating risk-weighted ApoB for individual risk assessment. We applied this general advice to adults. Its calculator takes ApoB, Lp(a) in nmol/L and triglycerides without specifying fasting status.",
            links["profile"],
            doc=rec["doc"],
            locator=rec["locator"],
            reference=links["calculator"],
            passage=rec["passage"],
        )
        fasting = row["tg"] == 97
        reason = (
            "MESA used fasting samples. We could not verify a separate systematic review or pooled estimate restricted to the fasting protocol."
            if fasting
            else "Rehman and Björnson pooled coronary event associations for the three-input score by random-effects meta-analysis. The abstract and supplement identify the inputs and pooling, without restating the coefficients."
        )
        gate(10, reason, links["meta"], reference=links["meta_abstract"], allow=not fasting)
        if gates[9]["allow"]:
            a = register["linkage"]
            m["availability"] = unlinked(
                item, dict(source=links["2026"], cohort=a["cohort"], reason=a["note"])
            )
            m["availability"].update(
                reference=links["nhanes"],
                search_scope=a["search"],
                nhanes_iii=a["nhanes_iii"],
                evidence=f"{BASE}/blob/master/research/selection/sources.md#risk-weighted-apob",
            )
            m.update(men=dict(exit=10), women=dict(exit=10))
    m["exit"] = 10 if "availability" in m else max(gates)
    assert m["exit"] + 1 == row["loss"]
    assert gates[max(gates)]["allow"] == ("availability" in m)
    return dict(metric=k, raw=raw, name=name, loss=row["loss"])


def additions(c):
    data = read("rwapob.json")
    profile = next(p for p in profiles() if p["metric"] == 98)
    assert data["sources"]["profile"] == profile["url"]
    assert c["docs"].keys() == ACTIVE and data["recommendation"]["doc"] == 78
    assert any(v["metric"] == 99 and v["unit"] == "mg/dL" for v in c["raw"][2047]["choices"])
    records = [record(c, data, row) for row in data["estimates"] + data["related"]]
    aliases = []
    for row in data["equivalents"]:
        raw, k, name = row["raw"], row["metric"], row["name"]
        assert raw not in c["raw"] and k in c["metrics"]
        c["raw"][raw] = dict(
            raw=raw,
            name=name,
            domain="Lipids",
            origin="Later candidate",
            parents=[k],
            urls=[data["sources"][str(row["year"])]],
            resolution=dict(note=row["note"], metrics=[k]),
            choices=[dict(metric=k, raw=raw, name=name, decision="alias")],
        )
        aliases.append(c["raw"][raw])
    return records, aliases


def estimate_groups():
    """Extend the current Step 2 comparison without rewriting the earlier study's catalogue."""
    data = read("rwapob.json")
    weighted = []
    for row in data["estimates"]:
        if "mass_factor" in row:
            tg = "fasting triglycerides, " if row.get("tg") else ""
            basis = f"{row['year']} weights, {tg}Lp(a) in mg/dL multiplied by {row['mass_factor']} to estimate nmol/L"
        else:
            basis = row["basis"]
        weighted.append(dict(metric=row["metric"], basis=basis))
    residuals = [
        dict(metric=r["metric"], basis=protocol(r)[2])
        for r in data["related"]
        if r["year"] == 2026 and r["unit"] == "nmol/L"
    ]
    return [
        dict(quantity="Risk-weighted ApoB", estimates=weighted),
        dict(quantity="LDL-apoB by subtraction", estimates=residuals),
    ]
