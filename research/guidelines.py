"""Current screening register. Leave the clock's records and analytical inputs intact."""

from collections import Counter
from types import SimpleNamespace

from lwc.files import EVIDENCE, ROOT, read_json
from paper.research import catalogue
from paper.study import dataset

from . import accessible, archive
from .intake import availability

PHASE = "https://protocol.bryanjohnson.com/"
MANUAL = "https://mes-global.com/wp-content/uploads/2023/09/WHO5thEdition-1.pdf#page=262"
ROUTE = "Cervical mucus sampling"
BOOK = "https://web.archive.org/web/20260716133014/https://www.diamandis.com/longevity-full-book"
CCTA = "https://www.journalofcardiovascularct.com/article/S1934-5925(24)00341-1/fulltext"
MOUTH = "https://pubmed.ncbi.nlm.nih.gov/23745964/"
CANCER = "https://assets.galleri.com/statics/Downloads/PA_Discussion-Guide_Oct2026.pdf#page=2"
NEW = {
    7564: (
        "Cervical mucus volume",
        "µL",
        "Volume of endocervical mucus collected by aspiration during the fertile window.",
    ),
    7565: (
        "Cervical mucus thread length",
        "cm",
        "Distance a strand of fresh cervical mucus stretches before breaking (spinnbarkeit).",
    ),
    7566: (
        "Maximum coronary artery diameter stenosis",
        "%",
        "Greatest percentage narrowing of a coronary artery relative to its reference diameter on CT angiography.",
    ),
    7567: (
        "Low-attenuation coronary plaque volume",
        "mm³",
        "Volume of the low-attenuation component of coronary plaque on CT angiography, a quantitative reading of soft plaque.",
    ),
    7568: (
        "Salivary Porphyromonas gingivalis load",
        "copies/mL",
        "Quantity of P. gingivalis DNA in saliva by quantitative PCR, a specific example of an oral pathogen measurement.",
    ),
}


def discoveries(c):
    c["routes"][ROUTE] = dict(
        route=ROUTE,
        allow=False,
        definition="A home observation of discharge cannot supply a measured volume or the length of a thread from a collected specimen. Both need standardized sampling and an examination of fresh mucus.",
        reference=MANUAL,
    )
    scan = "Coronary CT angiography"
    saliva = "Salivary bacterial quantification"
    for route, description, source in (
        (
            scan,
            "A contrast CT scanner, a coronary imaging team and plaque analysis software are needed to return this reading.",
            CCTA,
        ),
        (
            saliva,
            "A lab must quantify the specified bacterium in saliva by calibrated PCR. A dental check or a positive microbial screen cannot give that number.",
            MOUTH,
        ),
    ):
        c["routes"][route] = dict(
            route=route, allow=False, definition=description, reference=source
        )
    for i, (k, (name, unit, definition)) in enumerate(NEW.items()):
        raw = 10184 + i
        assert raw not in c["raw"] and k not in c["metrics"]
        choice = dict(
            entry=8312 + i,
            raw=raw,
            name=name,
            unit=unit,
            definition=definition,
            decision="retain",
            metric=k,
        )
        c["raw"][raw] = dict(
            raw=raw,
            name=name,
            domain="Cycle and fertility",
            kind="Clinical examination",
            specimen="Cervical mucus",
            unit=unit,
            origin="Later candidate",
            parent=162,
            urls=[PHASE, MANUAL],
            choices=[choice],
        )
        gates = {j: dict(c["metrics"][151]["decisions"][j]) for j in range(2, 7)}
        gates[6].update(
            reason="Ovarian hormones affect the amount and physical properties of cervical mucus. A deliberate change in this particular reading is uncertain.",
            uncertain=True,
        )
        gates[7] = dict(route=ROUTE, allow=False)
        if k >= 7566:
            oral = k == 7568
            lab = saliva if oral else scan
            z = c["raw"][raw]
            z.pop("parent")
            z.update(
                domain="Sensory and oral" if oral else "Cardiovascular",
                specimen="Saliva" if oral else "In vivo",
                kind="Laboratory result" if oral else "Imaging",
                urls=[BOOK, MOUTH if oral else CCTA],
                discovery="Source 73, chapter 4, Oral Pathogen Test"
                if oral
                else "Source 73, chapter 4, CCTA with AI overlay",
            )
            gates[6] = dict(gate="change", allow=k != 7566, uncertain=True)
            if k == 7566:
                gates[6].update(
                    code="stenosis",
                    reason="Preserving the lumen or reducing soft plaque does not ordinarily reverse an established narrowing. Revascularization is a procedure for selected patients.",
                    source="https://www.jacc.org/doi/10.1016/j.jcmg.2018.04.015",
                )
                del gates[7]
            elif k == 7567:
                gates[6].update(
                    code="plaque_composition",
                    reason="Serial coronary scans show reductions in low-attenuation plaque under intensive lipid treatment. This component can change without reversing the narrowing.",
                    source="https://pubmed.ncbi.nlm.nih.gov/27659880/",
                )
            else:
                gates[6].update(
                    code="organism",
                    reason="Periodontal treatment can change carriage of this organism. The size of the change in salivary concentration is less certain.",
                    source="https://pubmed.ncbi.nlm.nih.gov/22647427/",
                )
            if 7 in gates:
                gates[7] = dict(route=lab, allow=False)
        c["metrics"][k] = {**choice, "exit": max(gates), "decisions": gates}
    assert 10189 not in c["raw"]
    c["raw"][10189] = dict(
        raw=10189,
        name="Blood multi-cancer early detection signal (Galleri)",
        domain="Cancer screening",
        origin="Later candidate",
        kind="Laboratory result",
        specimen="Blood",
        discovery="Source 73, chapter 4, Blood Biomarkers, Grail & Toxins",
        urls=[BOOK, CANCER],
        choices=[],
        resolution=dict(
            raw=10189,
            review="Inventory",
            resolution="Category",
            note="The report gives a category, cancer signal detected or not detected, without a numerical magnitude. A predicted site of origin is also a category.",
        ),
    )


def decision(k, doc, kind, target, locator, note, ref):
    return dict(
        metric=k,
        doc=doc,
        match=kind,
        allow=True,
        target=target,
        locator=locator,
        note=note,
        ref=ref,
    )


def assessments(c):
    """Match advice to an actual protocol before considering the review evidence."""
    source = c["docs"][70]["url"]
    changes = {
        149: (
            decision(
                149,
                71,
                "Direct recommendation",
                "Ovulation timing",
                "How do you identify ovulation",
                "Johnson’s protocol tells menstruating adults to monitor the rise in basal temperature to help identify ovulation.",
                PHASE,
            ),
            False,
            "32499153",
            "The review compares temperature before exercise across phases. We found no dedicated synthesis of the shift in basal temperature relative to the pre-ovulatory baseline.",
        ),
        151: (
            decision(
                151,
                71,
                "Established proxy",
                "Ovulation timing",
                "How do you identify ovulation",
                "The protocol uses the sustained basal temperature rise to infer when ovulation occurred. The rise usually follows ovulation, so the estimate is approximate.",
                PHASE,
            ),
            True,
            "41580499",
            "A review of ovulation tracking assessed the timing of estimated ovulation against reference dates.",
        ),
        2489: (
            decision(
                2489,
                70,
                "Direct recommendation",
                "Ratio of ApoB to ApoA-I",
                "Ranking 100 Health Biomarkers, 57:36–57:45",
                "Siim Land includes the ApoB to ApoA ratio in the assessment of metabolic and cardiovascular health. We interpreted ApoA as the conventional ApoA-I denominator and checked the audio because the transcript repeats ApoB.",
                source,
            ),
            True,
            "16629854",
            "A meta-analysis pooled the ratio itself in relation to coronary risk.",
        ),
    }
    for k, (rec, passed, pmid, why) in changes.items():
        m = c["metrics"][k]
        assert m["exit"] == 8 and not m["decisions"][8]["allow"]
        m["decisions"][8] = rec
        m["decisions"][9] = dict(
            metric=k, allow=passed, reference=f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", note=why
        )
        m["exit"] = 9 if not passed else (10 if k == 151 else 11)
    c["metrics"][1098]["decisions"][8].update(
        locator="Recommended Lab Tests for Longevity, men’s list",
        note="The list recommends luteinizing hormone for men. This establishes a use in adults. It does not establish that the same advice applies to women.",
    )
    for doc in accessible.EXCLUDED:
        del c["docs"][doc]
    for doc, scope in accessible.SCOPED.items():
        c["docs"][doc]["source"] += " (" + scope + ")"
    for m in c["metrics"].values():
        r = m["decisions"].get(8)
        if not r:
            continue
        updated = accessible.revise(r)
        m["decisions"][8] = updated
        if updated.get("doc"):
            assert updated["doc"] in c["docs"]
        if r["allow"] and not updated["allow"]:
            m["decisions"] = {i: v for i, v in m["decisions"].items() if i <= 8}
            for key in ("men", "women", "availability"):
                m.pop(key, None)
            m["exit"] = 8
    linked = availability()
    m = c["metrics"][151]
    linked.append(
        dict(
            metric=151,
            name=m["name"],
            unit=m["unit"],
            status="No matched data",
            by_sex=[
                dict(
                    metric=151,
                    sex=sex,
                    available=False,
                    total=0,
                    individual_only=0,
                    development=0,
                    audit=0,
                    later=0,
                    waves={},
                )
                for sex in (1, 2)
            ],
            source="https://pubmed.ncbi.nlm.nih.gov/41968388/",
            note="We found research on ovulation timing, but no acquired records linking an individual estimate of the day of ovulation to dated mortality follow-up. Menstrual history alone cannot supply the date.",
        )
    )
    for record in linked:
        k = record["metric"]
        m = c["metrics"][k]
        m["availability"] = record
        for row, side in zip(record["by_sex"], ("men", "women"), strict=True):
            if k in (151, 2489):
                m[side] = {"exit": 11 if row["available"] else 10}
            assert row["available"] == (m[side]["exit"] != 10)
    return linked


def assemble(e):
    c = catalogue()
    discoveries(c)
    c["links"][c["docs"][73]["url"]] = dict(url=BOOK, note="Archived author’s text")
    linked = assessments(c)
    sc = dataset("screen")
    for attr in ("later_candidates", "raw", "inventory_rows"):
        sc[attr] += len(NEW) + 1
    for attr in ("expanded", "represented_seeds"):
        sc[attr] += len(NEW)
    sc["decisions"]["retain"] += len(NEW)
    individuals = [r for r in c["raw"].values() if "family" not in r]
    assert sc["raw"] == len(individuals)
    assert sc["expanded"] == sum(len(r["choices"]) for r in individuals)
    current = {k for k, m in c["metrics"].items() if m["exit"] != 1}
    totals = [len(individuals), len(current)]
    for j in range(2, 10):
        reached = {k for k, m in c["metrics"].items() if j in m["decisions"]}
        assert reached == current, (j, reached ^ current)
        current = {k for k in current if c["metrics"][k]["decisions"][j]["allow"]}
        totals.append(len(current))
    assert current == {r["metric"] for r in linked}
    assert {(r["metric"], v["sex"]) for r in linked for v in r["by_sex"] if v["available"]} == set(
        e.rows
    )
    sc["documents"] = len(c["docs"])
    sc["rounds"] = totals
    sc.pop("ids", None)
    cov = dataset("coverage")
    variants = read_json(ROOT / "provenance/comparison-sources.json")["families"]["inventory"][
        "100001"
    ]
    return SimpleNamespace(
        catalogue=c,
        screen=sc,
        methods=c["methods"],
        availability=linked,
        cohorts=read_json(EVIDENCE / "cohort_notes.json")["sources"],
        coverage=cov,
        linked=sum(r["linked"] for r in cov["waves"]),
        dna_scale=f"{(variants + 28_200_000) / 1e9:.1f} billion",
        sex_counts={f"r{i - 1}": e.count(i) for i in (11, 12, 13)},
    )


def recommendation_records(c):
    return [(k, m, m["decisions"][8]) for k, m in c["metrics"].items() if 8 in m["decisions"]]


def additions(e):
    import json

    c = e.early.catalogue
    rows = []
    for i in range(10184, 10190):
        record = c["raw"][i]
        readings = [c["metrics"][v["metric"]] for v in record["choices"]]
        rows.append(
            json.dumps(
                dict(inventory=record, readings=readings), ensure_ascii=False, sort_keys=True
            )
        )
    return "\n".join(rows) + "\n"


def ledger(e):
    import json

    lines = []
    for k, m, d in recommendation_records(e.early.catalogue):
        item = dict(metric=k, name=m["name"], unit=m.get("unit"), step9=d)
        if d["allow"]:
            item["step10"] = m["decisions"][9]
            if item["step10"]["allow"]:
                item["step11"] = m["availability"]
        lines.append(json.dumps(item, ensure_ascii=False, sort_keys=True))
    return "\n".join(lines) + "\n"


def table(e):
    c = e.early.catalogue
    rows = recommendation_records(c)
    lines = [
        "# Recommended uses in adults",
        "",
        f"All {len(rows)} measurements that reached Step 9 are listed below. A use in a specified adult population qualifies. A source listed alongside an exclusion shows what we checked and where it fell short. [Search by measurement](%s#step-9) · [Source access](sources.md)"
        % e.url,
        "",
    ]
    for allow, title in [(True, "Recommended uses"), (False, "No applicable recommendation found")]:
        part = sorted(
            [(k, m, r) for k, m, r in rows if r["allow"] == allow],
            key=lambda a: a[1]["name"].casefold(),
        )
        lines.extend(
            [f"## {title} · {len(part)}", "", "| Measurement | Passage | Assessment |", "|---|---|"]
        )
        for k, m, r in part:
            d = c["docs"].get(r.get("doc"))
            url = r.get("ref") or (d and d["url"])
            ref = f"[{r['doc']} · {r['locator']}]({url})" if d else r.get("locator", "")
            extra = r.get("basis")
            via = (
                f" [Proxy evidence]({extra})"
                if isinstance(extra, str) and extra.startswith("https:")
                else ""
            )
            detail = " ".join([r["note"], r.get("access", "")]).strip()
            lines.append(
                f"| [{m['name']}]({e.url}#metric/{k}) | {ref} | {r['match']}. {detail}{via} |"
            )
        lines.append("")
    return "\n".join(lines)


def sources(e):
    archive.contents()  # Verify the permanent acquisition register and open copies.
    docs = accessible.library()
    assert {d["doc"] for d in docs} == set(e.early.catalogue["docs"])
    stats = Counter(d["access"] for d in docs)
    lines = [
        f"# The {len(docs)} recommendation sources",
        "",
        f"We used the main text for {stats['main']} sources. For {stats['partial']} we used only the parts specified below. A summary of changes, a table of contents or notes from a missing chapter cannot supply a recommendation.",
        "",
        "Source numbers are permanent. [The acquisition archive](source-access.json) includes excluded material for provenance. Only the sources and sections below count at Steps 9 and 13.",
        "",
        "[All measurement decisions](recommendations.md) · [Direction and passages](medical.md) · [Source files and checksums](source-access.json) · [Retrieval instructions](reproduce.md#source-library)",
        "",
        "| No. | Registered work | Access | Material and limits |",
        "|---:|---|---|---|",
    ]
    for d in docs:
        n = d["doc"]
        paths = []
        for f in d["files"]:
            where = f.get("copy") or f.get("text_copy") or f["url"]
            if where not in paths:
                paths.append(where)
        parts = " ".join(f"[{i}]({u})" for i, u in enumerate(paths, 1))
        lines.append(
            f"| {n} | [{e.early.catalogue['docs'][n]['source']}]({BOOK if n == 73 else d['url']}) | {d['access'].capitalize()} | {d['scope']} {parts} |"
        )
    return "\n".join(lines) + "\n"
