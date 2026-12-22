"""Describe the purchases behind Step 6 and the final equations."""

from collections import Counter

from lwc.consumer import cost


def pricing(c):
    routes = c["routes"]
    counted = Counter(
        m["decisions"][5]["route"] for m in c["metrics"].values() if 5 in m["decisions"]
    )
    if set(counted) != routes.keys():
        raise ValueError("Unaccounted purchase path")
    return {
        "tested": sum(counted.values()),
        "routes": len(counted),
        "unavailable": sum(n for k, n in counted.items() if not routes[k]["available"]),
        "uncertain": sum(n for k, n in counted.items() if routes[k].get("uncertain")),
        "close_pass": sum(
            n for k, n in counted.items() if routes[k]["allow"] and routes[k].get("uncertain")
        ),
        "choices": [
            dict(
                **q,
                retained=sum(
                    n
                    for k, n in counted.items()
                    if routes[k]["available"] and routes[k]["total"] <= q["total"]
                ),
            )
            for q in c["visit"]["options"]
        ],
    }


def report(study, c, link):
    m, v, quotes = c["metrics"], c["visit"], c["quotes"]
    p = pricing(c)

    def route(k):
        return c["routes"][m[k]["decisions"][5]["route"]]

    def sources(items):
        out = []
        paid = set()
        for key in items:
            q = quotes[key]
            name = q["product"].replace("|", "&#124;")
            out.append(f"[{name}]({q['source']}) ${q['price']:.2f}")
            if q.get("fee") and q["provider"] not in paid:
                out.append(f"[Order fee]({q['service']}) ${q['fee']:.2f}")
            paid.add(q["provider"])
        return " + ".join(out)

    def price(k):
        return f"${route(k)['total']:.2f}"

    def test(k, title):
        return link("test/" + str(k), title)

    offers = ["| Provider | Contents | Total | Measurements that fit |", "|---|---|---:|---:|"]
    for q in sorted(p["choices"], key=lambda x: x["total"]):
        offers.append(
            f"| {q['provider']} | {sources(q['items'])} | ${q['total']:.2f} | {q['retained']:,} |"
        )
    passes = study.screen["rounds"][5]
    declined = p["tested"] - passes - p["unavailable"]
    if p["tested"] != study.screen["rounds"][4] or not any(
        x["total"] == v["benchmark"] and x["retained"] == passes for x in p["choices"]
    ):
        raise ValueError("Cost sensitivity table disagrees with Step 6")
    examples = [
        (53, "Grip strength"),
        (52, "Leg press maximum"),
        (7182, "Leg press power per kg"),
        (117, "Cystatin C"),
        (570, "Cardiac troponin T"),
        (966, "Two-hour glucose"),
        (221, "Whole-body phase angle"),
        (36, "Fat-free mass index"),
        (6615, "Laboratory Frailty Index"),
        (81, "FEV₁ and peak flow"),
        (82, "Forced vital capacity"),
        (75, "Sleep regularity"),
        (37, "Whole-body bone density"),
        (6692, "Direct VO₂max"),
        (1801, "Mean attachment loss"),
    ]
    cases = []
    for k, title in examples:
        r = route(k)
        result = "Kept" if r["allow"] else "Excluded"
        detail = r["definition"]
        foot = r.get("caution", "")
        evidence = f" [Details]({r['reference']})" if r.get("reference") else ""
        quote = sources(r["items"])
        caption = "Total" if r["available"] else "Related offer"
        cases.extend(
            [
                f"**{test(k, title)} · {result.lower()}** — {detail} {foot}{evidence}".strip(),
                f"{caption} · {quote}"
                + (
                    f" = {price(k)}"
                    if len(r["items"]) > 1 or quotes[r["items"][0]].get("fee")
                    else ""
                ),
            ]
        )
    baskets = []
    for s in study.sides:
        terms = study[s]["formula"]["terms"]
        basket = sorted({key for t in terms for key in route(t["metric"])["items"]})
        if not all(route(t["metric"])["allow"] for t in terms):
            raise ValueError("A published term has no consumer route")
        # No double charging the same kit, collection or panel.
        labs = [k for k in basket if quotes[k]["provider"] == "Own Your Labs"]
        gear = [k for k in basket if k not in labs]
        baskets.extend(
            [
                f"### {s.title()} · ${cost(basket, quotes):.2f}",
                f"Lab order · ${cost(labs, quotes):.2f} — {sources(labs)}",
                f"Equipment · ${cost(gear, quotes):.2f} — {sources(gear)}",
            ]
        )
    borderline = link("step-6/uncertain", f"{p['uncertain']:,} decisions as borderline")
    return "\n\n".join(
        [
            "# How much does a measurement cost?",
            f"One blood draw can give dozens of numbers. A separate blood draw can also cost more than all of them together. We used the price of one visit for a blood count, comprehensive metabolic panel and lipids. All prices are US dollars, checked on {v['date']}.",
            "\n".join(offers),
            f"The middle price, **${v['benchmark']:.2f}**, set the budget per measurement. The last column changes only the budget and keeps the same availability decisions. Only the middle row was used to continue the study.",
            "The HealthLabs bundle also includes a urine test and a thyroid test. For Own Your Labs the draw is included. Its order charge comes from a [public checkout report](https://clearledgerhealth.com/providers/own-your-labs/). We counted required fees once per provider for the same visit.",
            "## What had to be available",
            "We looked for a purchase that returned the specific number or every ingredient to calculate it. A widely sold meter, ordinary gym or direct lab order could qualify. A specialized service in a few cities, a research instrument or an appointment with no assurance of the result did not. A partial price documents what we found, without treating missing items as free.",
            f"We checked {p['tested']:,} candidates using {p['routes']:,} distinct purchases or protocols. {p['unavailable']:,} lacked a verified, widely available way to get the result and {declined:,} others were over budget. **{link('step-6/kept', f'{passes:,} passed')}.** We marked {borderline}, including {p['close_pass']:,} passes. These counts describe the limits of this search. We did not test every postal code or make purchases.",
            "Lab networks have state, age, specimen and scheduling restrictions. A gym may require a local ID. We priced equipment in full, assuming access to basic household items and a phone where specified. Shipping, local taxes, travel, insurance and time off work can change the comparison. The instruments in an epidemiological study and the retail alternatives can disagree.",
            "For example, the InBody 770 scan we priced in [Minnesota](https://aervita.com/inbody-scan/) has cheaper alternatives. The [University of Rhode Island](https://web.uri.edu/chhp/body-composition-testing/) offers the same model to the public. The [locator](https://inbodyusa.com/support/nearest-testing-location/) includes other models, so we flagged local access to phase angle as uncertain.",
            "## What the complete panels would cost",
            "The budget applies to each candidate separately, so the complete clock can cost more. Here is one example per formula. A single lab order covers several tests. The [urine test](https://www.labcorp.com/tests/140285/albumin-creatinine-ratio-random-urine-whe) reports albumin and creatinine separately as well as their ratio. One meter supplies both breathing measurements. We count each purchase once and assume you start without the equipment.",
            *baskets,
            "## Decisions behind the cutoff",
            *cases,
            f"{link('step-6', 'Search every candidate and price')} · [Return to the access decision](access.md)",
        ]
    )
