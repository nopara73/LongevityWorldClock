"""Reconcile public catalogue metadata with the original 8,900 labeled seeds.
The label screen is for discovery only. It does not adjudicate measurement identity.
Input files and their digests are in provenance/comparison-sources.json.
"""

import csv
import json
import re
import sys
import unicodedata
from collections import Counter
from hashlib import sha256
from pathlib import Path

from lxml import html


def normalize(s):
    """Fold case, accents, subscripts, spaces and punctuation. Do not map units."""
    return "".join(c for c in unicodedata.normalize("NFKD", s.casefold()) if c.isalnum())


def table(root, name):
    return csv.DictReader((root / name).read_text("utf-8-sig").splitlines(), delimiter="\t")


def text(node):
    return " ".join(node.text_content().split())


def collect(root):
    nh = []
    uk = []
    for letter in "ABCDEFGHIJPL":
        doc = html.parse(str(root / f"nhanes{letter}"), html.HTMLParser(encoding="utf-8"))
        for tr in doc.xpath("//tr"):
            fields = [text(t) for t in tr.xpath("./td")]
            if len(fields) == 8 and fields[6] in {"Examination", "Laboratory"}:
                nh.append([letter, fields[0], fields[1], fields[6], fields[3]])
    for t in table(root, "ukfields"):
        if t["value_type"] in {"11", "31"}:
            uk.append([t["main_category"], t["field_id"], t["title"]])
    ph = []
    for tr in html.parse(str(root / "phenx"), html.HTMLParser(encoding="utf-8")).xpath(
        "//tr[.//input and .//label]"
    ):
        ph.append([tr.xpath(".//input")[0].get("value"), text(tr.xpath(".//label")[0])])
    ml = []
    for a in html.parse(str(root / "medline"), html.HTMLParser(encoding="utf-8")).xpath(
        "//a[@href]"
    ):
        if re.fullmatch(r"https?://(www\.)?medlineplus.gov/lab-tests/[^/]+/?", a.get("href")):
            ml.append([a.get("href"), text(a)])
    return {"NHANES": (nh, 2), "UK Biobank": (uk, 2), "PhenX": (ph, 1), "MedlinePlus": (ml, 1)}


def scope(root):
    """Recompute the family sizes that have downloadable countable fields."""
    fam = {
        r["raw"]: r["family"]
        for r in map(json.loads, Path("evidence/inventory.jsonl").read_text("utf8").splitlines())
        if "family" in r
    }
    samples = [{r[1] for r in json.loads((root / f).read_bytes())} for f in ("cdcChem", "cdcPool")]
    with (root / "pgsdata").open("r", encoding="utf-8-sig", newline="") as infile:
        pgs = {r["Polygenic Score (PGS) ID"] for r in csv.DictReader(infile)}
    expression = html.parse(str(root / "gencode"))
    genes = {text(tr[0]): text(tr[1]) for tr in expression.xpath("//tr[td]") if len(tr) > 1}
    counts = {100003: len(pgs), 100028: len(samples[0]), 100029: len(samples[1])}
    for i, key in enumerate(
        ["Protein-coding genes", "Long non-coding RNA genes", "Small non-coding RNA genes"], 100006
    ):
        counts[i] = int(genes[key])
    cat = Counter(
        int(t["main_category"])
        for t in table(root, "ukfields")
        if t["value_type"] in {"11", "31"}
        and t["field_id"] not in {"24602", "24603", "24604", "24605"}
    )
    for k, v in fam.items():
        if "uk" in v:
            counts[k] = cat[v["uk"]]
    for file, pattern, k in [
        ("dbsnp", r"Total RS Count:\s*([0-9,]+)", 100001),
        ("lipidmaps", r"contains ([0-9,]+) unique lipid", 100012),
        ("olink", r"Proteins\s*~([0-9,]+)", 100009),
    ]:
        body = text(html.parse(str(root / file)).getroot())
        counts[k] = int(re.search(pattern, body).group(1).replace(",", ""))
    for key, count in counts.items():
        if isinstance(fam[key]["count"], int) and count != fam[key]["count"]:
            raise ValueError(f"Family {key} differs from snapshot ({count})")
    return {
        "inventory": {str(k): v for k, v in sorted(counts.items())},
        "combined_chemical_labels": len(set.union(*samples)),
    }


def report(root):
    seeds = Path("evidence/inventory.jsonl").read_text("utf8").splitlines()
    pool = {normalize(x["name"]) for x in map(json.loads, seeds) if x["raw"] <= 8906}
    comparisons = {}
    for name, (rows, col) in collect(root).items():
        names = {normalize(row[col]) for row in rows} - {""}
        comparisons[name] = dict(
            rows=len(rows), labels=len(names), matches=len(names & pool), other=len(names - pool)
        )
    return comparisons


if __name__ == "__main__":
    root = Path(sys.argv[1])
    index = Path("provenance/comparison-sources.json")
    if index.exists():
        record = json.loads(index.read_text("utf8"))
        for doc in record["documents"]:
            if sha256((root / doc["key"]).read_bytes()).hexdigest() != doc["sha256"]:
                raise ValueError("Snapshot changed " + doc["key"])
        if scope(root) != record["families"]:
            raise ValueError("Family sizes changed")
        if report(root) != record["comparisons"]:
            raise ValueError("Label counts changed")
    print(json.dumps(report(root), indent=2))
