"""Screen the reported InBody estimates separately from raw impedance and user formulas."""

from research.guidelines import BOOK

from .corpus import profiles
from .reviewer import read


def estimates(c):
    register = read("inbody.json")
    fat = next(p for p in profiles() if p["metric"] == 33)
    models = register["models"]
    assert len({r["model"] for r in models}) == len(models)
    for model in models:
        yield record(c, register, fat, model)
        if "muscle" in model:
            # Source 73 explicitly names both outputs of this home scale.
            yield record(c, register, fat, model, muscle=True)


def record(c, register, fat, row, *, muscle=False):
    model = row["model"]
    output = row["muscle"] if muscle else row
    raw, k = output["raw"], output["metric"]
    assert raw not in c["raw"] and k not in c["metrics"]
    label, field, unit = (
        ("skeletal muscle mass", "Skeletal Muscle Mass (SMM)", "kg")
        if muscle
        else ("body fat percentage", "Percent Body Fat (PBF)", "%")
    )
    name = f"InBody {model} {label}"
    frequencies = ", ".join(map(str, row["khz"]))
    assert row["khz"] == sorted(set(row["khz"]))
    spec = row["spec"]
    definition = (
        f"Use the adult InBody {model} {field} reading in {unit} at the precision shown. "
        f"The device uses height, weight and impedance across both arms, both legs and the trunk "
        f"({frequencies} kHz). "
        + (
            "Skeletal muscle is only part of fat-free mass."
            if muscle
            else "This estimates the share of body weight that is fat. A triceps skinfold measures local thickness."
        )
    )
    item = dict(metric=k, raw=raw, name=name, unit=unit, definition=definition, decision="retain")
    home = model.startswith("Dial ")
    book = model == "Dial H20N"
    # Preserve the reader's family name in the inventory. Search maps each raw
    # name to its specific estimate, without counting a generic Dial a second time.
    device = f"InBody Dial (Home) · {model.removeprefix('Dial ')}" if home else f"InBody {model}"
    c["raw"][raw] = dict(
        raw=raw,
        name=f"{device} · {field}",
        domain="Body composition",
        origin="Source 73" if book else "Device report",
        urls=[spec, BOOK if book else register["technology"]],
        parents=[19, 26],
        # Internal segment readings belong to the impedance family. They are
        # not interchangeable with the survey arm/leg readings or user inputs.
        device_protocol=dict(model=model, field=field, khz=row["khz"], signal_family=100033),
        choices=[item],
    )
    gates = {}

    def gate(step, reason, source=spec, *, allow=True, **details):
        assert step == len(gates) + 3 and all(d["allow"] for d in gates.values())
        assert reason and source.startswith("https://")
        gates[step - 1] = dict(allow=allow, reason=reason, source=source, **details)

    m = c["metrics"][k] = dict(**item, decisions=gates)
    gate(
        3,
        "The published method estimates body composition without an age adjustment. "
        "We use the numerical estimate alone, without age-based comparisons.",
        row.get("age", spec),
        reference=register["technology"],
    )
    gate(4, "Only current body measurements are needed.")
    gate(5, "One scan suffices. We use the level, without any change since a previous scan.")
    gate(6, "The reading estimates body composition. A person cannot choose the result.")
    gate(7, "Changes in fat, muscle or hydration can change this estimate.")
    route = (
        f"The {model} home scale gives {field} in {unit}."
        if home
        else f"Ask a provider with the {model} for {field} in {unit} on the report."
    )
    gate(
        8,
        row.get("access_gap")
        or route
        + " No raw impedance export is needed. "
        "We kept this close call because a practical route exists. Availability varies by country.",
        row["access"],
        reference=spec,
        uncertain=True,
        allow="access_gap" not in row,
    )
    if gates[7]["allow"]:
        if book:
            gate(
                9,
                f"Diamandis describes using the H20N to monitor {label}.",
                BOOK,
                doc=73,
                locator="Measuring Muscle Mass / Whole-Body Composition",
            )
        else:
            gate(
                9,
                "The Abu Dhabi clinic standard calls for bioimpedance to assess body composition. "
                "The Longevity Tools profile identifies total body fat percentage as a target. "
                "Neither source endorses a particular device.",
                c["docs"][24]["url"],
                doc=24,
                locator="p. 20",
                ref=fat["url"],
            )
        if "reviewed" in output:
            gate(
                10,
                f"Table 2 reports {model} body fat percentage against a four-compartment "
                f"reference model ({output['reviewed']}). The review addresses measurement agreement.",
                register["review"],
            )
            m["availability"] = unlinked(item, output)
            m.update(men=dict(exit=10), women=dict(exit=10))
        else:
            gate(
                10,
                output["reason"],
                output.get("review", register["review"]),
                allow=False,
                reference=row.get("comparison"),
            )
    m["exit"] = 10 if "availability" in m else max(gates)
    assert ("availability" in m) == gates[max(gates)]["allow"]
    return dict(metric=k, raw=raw, name=name, loss=m["exit"] + 1)


def unlinked(item, output):
    """Keep study leads without turning published sample sizes into linked records."""
    return dict(
        metric=item["metric"],
        name=item["name"],
        unit=item["unit"],
        status="No matched data",
        source=output["source"],
        search=output["cohort"],
        note=output["reason"],
        by_sex=[
            dict(
                metric=item["metric"],
                sex=s,
                available=False,
                total=0,
                individual_only=0,
                development=0,
                development_deaths=0,
                audit=0,
                later=0,
                waves={},
            )
            for s in (1, 2)
        ],
    )
