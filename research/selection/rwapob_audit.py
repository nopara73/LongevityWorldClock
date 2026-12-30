"""Private replay of the RW-apoB source search and linked-data check. Aggregate output only."""

import gzip
import re
from io import BytesIO
from zipfile import ZipFile

import pandas as pd
import pyreadstat
from openpyxl import load_workbook

from lwc.files import check, sha256
from lwc.source import MANIFEST, RAW, fixed, mortality
from research import archive

from .corpus import ACTIVE
from .intake import check_archive
from .reviewer import read


def recommendations(data):
    rec = data["recommendation"]
    folder = archive.root / "extended-78"
    check_archive(folder)
    source = (folder / rec["file"]).read_text("utf8").splitlines()[rec["line"] - 1]
    assert source.startswith("L62:") and rec["passage"] in source.replace("【1†", "").replace(
        "】", ""
    )
    target = folder / rec["protocol_copy"]
    assert sha256(target) == rec["sha256"]
    assert target.read_text("utf8").splitlines()[0] == data["sources"]["calculator"]
    review = data["review"]
    assert sha256(archive.root.parent / review["supplement"]) == review["sha256"]
    texts = []
    for doc, f, raw, idx in archive.library(archive.contents()):
        if doc in ACTIVE:
            assert sha256(raw) == f["sha256"] and sha256(idx) == f["search_sha256"]
            texts.append((doc, idx))
    for f in read("archive.json")["files"]:
        texts.append((f["doc"], folder / f.get("search", f["name"])))
    assert {doc for doc, _ in texts} == ACTIVE
    # Return search leads, not an automatic classification of a recommendation.
    apo = r"apo(?:lipoprotein)?\W*b\b"
    lp = r"(?:lipoprotein|lp)\s*\(a\)"
    query = re.compile(
        rf"(?:\br\W*w|weighted|ldl)\W*{apo}|{apo}\W*(?:weighted|ldl)|non\W*{lp}|"
        rf"Rehman|ehaf1124|s12944-024-02307-6|{apo}.{{0,110}}{lp}|{lp}.{{0,110}}{apo}",
        re.I,
    )
    leads = {doc for doc, path in texts if query.search(" ".join(path.read_text("utf8").split()))}
    print(len(ACTIVE), "sources checked. Inspect matches in", sorted(leads))


def dictionaries():
    """Find candidate laboratory fields, including files outside the fitted panel."""
    pattern = re.compile(
        r"apo[\s._-]?(?:lipo|b|a|protei)|lp[. _-]?\(?a\)?\b|lipoprotein[a]?\s*\(?[ab]\)?\b|"
        r"\b(?:ABP|LPP|LPA|LBXLPA|LBXAP[BO])\b|lipo[\s._-]?a\b|risk.weighted",
        re.I,
    )
    hits = set()

    def scan(strings):
        if any(v and pattern.search(str(v)) for v in strings):
            hits.add(name)

    for name, spec in MANIFEST.items():
        path = RAW / name
        if path.suffix not in (
            ".xpt",
            ".sas",
            ".xlsx",
            ".csv",
            ".gz",
            ".zip",
        ) and not name.endswith(".labels.txt"):
            continue
        check(path, spec)
        if path.suffix == ".xpt":
            _, meta = pyreadstat.read_xport(str(path), encoding="latin1", metadataonly=True)
            scan([*meta.column_names, *meta.column_labels])
        elif path.suffix == ".xlsx":
            book = load_workbook(path, read_only=True)
            for sheet in book:
                scan(
                    v
                    for row in sheet.iter_rows(max_row=10, values_only=True)
                    for v in row
                    if isinstance(v, str)
                )
            book.close()
        elif name.startswith("CRELES"):
            with ZipFile(path) as z:
                for file in z.namelist():
                    if file.endswith(".dta") and not file.startswith("__"):
                        with pd.read_stata(BytesIO(z.read(file)), iterator=True) as reader:
                            labels = reader.variable_labels()
                            scan([*labels, *labels.values()])
        elif path.suffix == ".gz":
            with gzip.open(path, "rt", encoding="utf8") as stream:
                scan(stream if "d_labitems" in name else [next(stream)])
        elif path.suffix != ".zip":
            with path.open(encoding="latin1") as stream:
                scan(
                    [next(stream)]
                    if path.suffix == ".csv" and not ("def" in name or "code" in name)
                    else stream
                )
    print("Laboratory field leads", sorted(hits))
    return hits


def overlap(expected):
    for name in ("III_lab.sas", "III_lab.dat", "NHANES_III_MORT_2019_PUBLIC.dat"):
        check(RAW / name, MANIFEST[name])
    fields = expected["fields"]
    d = fixed("III_lab", "HSAGEIR MXPAXTMR HSSEX SDPPHASE " + " ".join(fields))
    valid = (
        d[fields].replace(dict(zip(fields, expected["missing"], strict=True)), float("nan")).notna()
    )
    assert valid.groupby(d.SDPPHASE).sum().values.tolist() == expected["by_phase"]
    both = valid.ABP & valid.LPP
    assert both.sum() == expected["both_apob_and_lpa"] == 0
    follow = d.join(mortality("III"), validate="1:1")
    age = (d.MXPAXTMR // 12).where(d.MXPAXTMR.between(216, 1100), d.HSAGEIR)
    keep = d.HSAGEIR.ge(20) & age.between(20, 79) & follow.dead.notna() & follow.months.notna()
    for sex, label in enumerate(("men", "women"), 1):
        rows = keep & d.HSSEX.eq(sex)
        counts = [int(test[rows].sum()) for test in (valid.ABP, valid.LPP, both)]
        assert counts == expected["linked_20_to_79"][label]
        print(label, "ApoB, Lp(a), both", counts)


if __name__ == "__main__":
    data = read("rwapob.json")
    recommendations(data)
    assert dictionaries() == set(data["linkage"]["field_leads"])
    overlap(data["linkage"]["nhanes_iii"])
