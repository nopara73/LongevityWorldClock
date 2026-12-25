"""Study dates, eligibility, follow-up and survey design for Steps 12 and 13.

All limits apply to deaths AND nondeaths. A recorded exit is never used as
that person's potential follow-up. A death cannot get a short wave admitted.
"""

from dataclasses import dataclass
from functools import lru_cache

import numpy as np
import pandas as pd

from lwc.clinical import single_exam
from lwc.cohorts import _stata
from lwc.files import EVIDENCE, read_json
from lwc.legacy import nhefs
from lwc.measure import landmarks
from lwc.screen import design, seen_rows
from lwc.second import _linkage
from lwc.source import RAW
from lwc.splits import mortality_records, sample

from .intake import add_ratio, availability

# Nominal time from the last survey year to December 2019. The public-use
# file masks dates. Use conservative whole-wave limits from development only.
MASKED = {"III": 285, "A": 226, "B": 201, "C": 177, "D": 154, "E": 130, "F": 105, "G": 81, "H": 58}
# Last complete month supported by the source's observation schedule.
LIMITS = {
    "Hidaka-1993": 146,
    "Nomura-2014": 96,
    "Goiania-2008": 108,
    "Flanders-HD": 30,
    "MUSIC-2003": 46,
    "Houston-ADMDC": 1,
    "Shinshu-IMPACT": 28,
    "Kitano-2013": 35,
    "Utano-PD": 77,
    "Boston-MIMIC": 11,
    "Swiss-CAP": 0,
    "Wuhan": 0,
}

DAYS = 365.25 / 12


@lru_cache(maxsize=1)
def dates():
    """Return potential follow-up keyed to exam IDs. No individual dates are exported."""
    parts = []

    def store(wave, index, limit):
        ix = wave + "-" + index.astype(int).astype(str)
        parts.append(pd.DataFrame(dict(limit=np.asarray(limit)), index=ix))

    r = _stata("survival", "DS All-CRELES")
    r = r.loc[r.participant.eq(1)]
    if not r.moexit.eq(725).all() or not r.moentry.eq(r.mointerv1).all():
        raise ValueError("CRELES registry end or time origin changed")
    for retired, wave in enumerate(["CRELES-2005", "CRELES-2010"]):
        g = r[r.cohort_rc.eq(retired) & r.participant.eq(1)]
        z = g.moexit - g.moentry
        store(wave, g.index, z)

    f = nhefs()
    months = 12 * (93 - f.NEXAMYR) + 7 - f.NEXAMMO
    store("I-1971", f.index, months)
    m = _linkage()
    months = 12 * (92 - m.exam_year) + 12 - m.exam_month
    store("II-1976", m.index, months)

    # Mixed Excel dates and Swedish text (May and October).
    b = pd.read_excel(RAW / "Birmingham.xlsx", engine="calamine")
    b = b[b.sLG1M_tertiles.notna()].reset_index(drop=True)
    s = (
        b.VisitDate.astype(str)
        .str.lower()
        .str.replace("-maj-", "-may-")
        .str.replace("-okt-", "-oct-")
    )
    visit = pd.to_datetime(b.VisitDate, errors="coerce").fillna(
        pd.to_datetime(s, format="%d-%b-%y", errors="coerce")
    )
    if visit.isna().any() or not visit.between("2011-02-01", "2014-09-30").all():
        raise ValueError("Birmingham visit dates cannot be parsed")
    z = (pd.Timestamp("2017-01-31") - visit).dt.days / DAYS
    store("Birmingham-CKD", b.index, z)
    # Health ABC contact dates are days since 1960. Only visits at or
    # after substudy entry can contribute to this time-from-exam analysis.
    h = pd.read_csv(RAW / "HealthABC.csv", encoding_errors="replace", low_memory=False).set_index(
        "habcid"
    )
    ee = h.dob + (h.dob_eedate * 365.25).round()
    for j in (1, 2, 3):
        visit = ee - (h.days2ee if j == 1 else h.ee_cvdate)
        end = (pd.Timestamp("2004-12-31") - pd.Timestamp("1960-01-01")).days
        store(f"HealthABC-EE{j}", h.index, (end - visit) / DAYS)
    return pd.concat(parts, verify_integrity=True)


def calendar(f):
    """Fix the same rule for the entire development population before fitting."""
    limits = dates().reindex(f.index)
    for wave, a in LIMITS.items():
        limits.loc[f.wave.eq(wave), :] = a
    for yr in range(1995, 2004):
        # Only collection year is released. End of year to start of June 2009.
        months = (2008 - yr) * 12 + 5
        limits.loc[f.wave.eq(f"Olmsted-{yr}"), :] = months
    for wave in MASKED:
        group = f.wave.eq(wave)
        limits.loc[group, :] = MASKED[wave]
    limits.loc[f.dead.isna(), :] = 0
    if not np.isfinite(limits).all().all() or (limits < 0).any().any():
        raise ValueError(
            "Missing or invalid source limit: "
            + str(f.loc[limits.isna().any(axis=1), "wave"].unique())
        )
    return np.floor(limits + 1e-10).astype(int)


@dataclass
class Frame:
    wave: np.ndarray
    age: np.ndarray
    value: np.ndarray
    time: np.ndarray
    died: np.ndarray
    delayed: np.ndarray
    limit: np.ndarray
    unit: np.ndarray
    stratum: np.ndarray
    clinical: np.ndarray

    def __len__(self):
        return len(self.value)


class Study:
    """Load development records and keep the original sampling units, never survey weights."""

    def __init__(self):
        self.people, self.values, self.weights = sample("development")
        add_ratio(self.people, self.values, self.weights)
        self.extra = landmarks()
        self.rows = seen_rows(availability())
        self.clinical = {
            wave
            for record in read_json(EVIDENCE / "cohort_notes.json")["sources"]
            if record["clinical"]
            for wave in record["waves"]
        }
        self.ends = calendar(self.people)
        alive = self.people[self.people.dead.eq(0)]
        bounds = alive.groupby("wave").months.min()
        if not all(bounds[k] == v for k, v in MASKED.items()):
            raise ValueError("Public-use wave coverage changed")
        if int(bounds["Houston-ADMDC"]) != 1:
            raise ValueError(
                "Houston has no published closing date. Check the development benchmark."
            )
        self._cache = {}

    def records(self, k):
        if k not in self._cache:
            # The old extraction function also returns weights. They are not used.
            f, v, _ = single_exam(self.people, self.values, self.weights, k, self.extra)
            design_frame = design(f, k)
            is_member = mortality_records(design_frame) & v.loc[design_frame.index, k].notna()
            sub = design_frame.loc[is_member].copy()
            sub["measured"] = v.loc[sub.index, k]
            ids = ["wave", "stratum", "psu"]
            units = design_frame.loc[
                design_frame.wave.isin(sub.wave.unique()), ids
            ].drop_duplicates()
            if units.isna().any().any():
                raise ValueError("Incomplete source design")
            groups = units.groupby(["wave", "stratum"], sort=False).ngroup().to_numpy()
            sub["unit"] = pd.MultiIndex.from_frame(units).get_indexer(
                pd.MultiIndex.from_frame(sub[ids])
            )
            if (sub.unit < 0).any():
                raise ValueError("No matching sampling unit")
            limits = self.ends.loc[sub.index].copy()
            # A fallback Health ABC year-one visit predates enrollment and
            # must never be assigned the time available after a later visit.
            change = ~sub.wave.eq(self.people.loc[sub.index, "wave"])
            if not sub.loc[change, "entry_months"].gt(0).all():
                raise ValueError("Recheck the time origin of an additional measurement")
            limits.loc[change] = 0
            if len(self._cache) >= 3:
                self._cache.pop(next(iter(self._cache)))
            self._cache[k] = (sub.join(limits), groups)
        return self._cache[k]

    def frame(self, k, sex):
        s, groups = self.records(k)
        f = s[s.sex.eq(sex)]
        if (
            not f.index.is_unique
            or not np.isfinite(f[["exam_age", "months", "measured"]]).all().all()
        ):
            raise ValueError("Invalid survival measurements")
        return Frame(
            f.wave.to_numpy(str),
            f.exam_age.to_numpy(float),
            f.measured.to_numpy(float),
            f.months.to_numpy(float),
            f.dead.to_numpy(bool),
            f.entry_months.fillna(0).gt(0).to_numpy(),
            f.limit.to_numpy(int),
            f.unit.to_numpy(int),
            groups,
            f.wave.isin(self.clinical).to_numpy(),
        )
