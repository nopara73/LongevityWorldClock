"""Compact, linked inventory and decision paths for the standalone guide."""


def paths(c):
    notes, ids = [], {}
    raw, metrics, grouped = {}, {}, {}
    # Backfill links identify a proposed definition, not the canonical metric.
    proposals = {v["entry"]: v for r in c["raw"].values() for v in r["choices"] if "entry" in v}

    def note(text, *urls):
        entry = (
            text or "",
            *dict.fromkeys(
                u for u in urls if isinstance(u, str) and u.startswith(("https://", "http://"))
            ),
        )
        if entry not in ids:
            ids[entry] = len(notes)
            notes.append(entry)
        return ids[entry]

    def decision(d):
        route = c["routes"].get(d.get("route"), {})
        doc = c["docs"].get(d.get("doc"), {})
        text = d.get("reason") or d.get("note") or route.get("definition")
        if route:
            text = route["route"] + " · " + text
        if doc and d.get("locator"):
            text = f"{text} ({doc['source']}, {d['locator']})"
        assert text, d
        return note(
            text,
            d.get("reference"),
            d.get("source"),
            route.get("reference"),
            doc.get("url"),
            d.get("ref"),
        )

    for k, m in c["metrics"].items():
        base = c["raw"][m["raw"]]
        stop = min(11, m["exit"] + 1)
        steps = [note(m.get("definition") or m["name"], *base.get("urls", []))]
        for j in range(2, min(m["exit"], 9) + 1):
            steps.append(decision(m["decisions"][j]))
        if stop == 2:
            steps[0] = decision(m["decisions"][1])
        if stop == 11:
            a = m["availability"]
            if m["exit"] == 10:
                steps.append(
                    note(a["note"], a.get("evidence"), a.get("source"), a.get("reference"))
                )
            else:
                steps.append(
                    note(
                        " · ".join(
                            f"{'Men' if row['sex'] == 1 else 'Women'} {row['development']:,} records, {row['development_deaths']:,} deaths"
                            for row in a["by_sex"]
                        )
                    )
                )
        assert len(steps) == stop - 1
        metrics[k] = [m["name"], m["raw"], steps, m.get("unit", "")]

    reports = {}
    for r in c["raw"].values():
        if protocol := r.get("device_protocol"):
            family = protocol["signal_family"]
            assert "family" in c["raw"][family]
            reports.setdefault(family, []).extend(v["metric"] for v in r["choices"])

    for i, r in c["raw"].items():
        f = r.get("family", {})
        res = r.get("resolution", {})
        back = r.get("backfill", {})
        references = [proposals[j] for ids_ in back.values() for j in ids_]
        related = [
            k
            for k in dict.fromkeys(
                [
                    *res.get("metrics", []),
                    *(r["parents"] if "inputs" in r else ()),
                    *reports.get(i, []),
                    *(v.get("metric") for v in references),
                ]
            )
            if k in metrics
        ]
        why = res.get("note", "")
        if f:
            why = f"{f['catalogue']} · {f['count']} {f['unit']}. {f['scope']} {f['why']}"
        elif any(v["decision"] == "rating" for v in r["choices"] + references):
            why = "This measurement depends on a personal rating. We excluded subjective assessments at Step 2."
        elif back:
            why = "Follow the linked measurements to see how each definition was assessed."
        raw[i] = [
            note(why, *r.get("urls", [])),
            related,
            f.get("stop_step"),
            f.get("samples"),
            res.get("resolution"),
            bool(back.get("proposal")),
            f.get("examples", []),
        ]

    for i, r in c["grouped"]["rows"].items():
        trail = r.get("reasonIds")
        reason = (
            decision(c["grouped"]["reasons"][trail[-1]])
            if trail
            else note(r.get("recovered") or "See the family decision.")
        )
        grouped[i] = [r["name"], r["group"], r["stop"], reason]
    return dict(notes=notes, records=raw, paths=metrics, grouped=grouped)
