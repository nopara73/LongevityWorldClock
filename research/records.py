"""Shared access to the two screening decisions and their diagnostic comparisons."""

from collections import Counter
from copy import copy

from lwc.display import NAMES, name_catalogue
from lwc.files import RESULTS, read_json
from paper.metadata import BASE, CALCULATOR

from . import guidelines
from .context import names
from .intake import availability
from .medical import VERDICTS, batches
from .results import DATA, SHARED, ident, months

SEX = {1: "Men", 2: "Women"}
STAGES = {11: "available", 12: "predictive", 13: "consistent"}
FLAGS = {12: "predicts", 13: "pass13"}
PDF = "Mortality-and-medical-evidence.pdf"
HTML = "Mortality-and-medical-evidence.html"


def fixed(value, n=2, *, signed=False):
    if value is None:
        return "—"
    if abs(value) < 0.5 * 10 ** (-n):
        return "0" if signed else f"{0:.{n}f}"
    return format(value, ("+" if signed else "") + f".{n}f").replace("-", "−")


def percent(value, n=2):
    return fixed(100 * value, n) + "%" if value is not None else "—"


def probability(v):
    if v is None:
        return "—"
    # Do not print a borderline failure as exactly the passing threshold.
    return f"{v:.5f}" if v < 0.001 or abs(v - 0.05) < 0.00005 else f"{v:.4f}"


def verdict(r, step):
    if not r:
        return "No records"
    if step == 13 and not r["predicts"]:
        return "—"
    if r.get("p") is None:
        return "Insufficient"
    if step == 13:
        return VERDICTS[r["judgment"]]
    return "Pass" if r[FLAGS[step]] else "Drop"


def signed(value, n=2):
    return fixed(value, n, signed=True)


def interval(b, n=2):
    return f"{signed(b['lo'], n)} to {signed(b['hi'], n)}"


def why_no_estimate(t):
    if t["n"] == 0:
        return "No linked readings in the development sample."
    if t["delayed"] == t["n"]:
        return "Every examination preceded entry into follow-up."
    if t["tested"]:
        return t["unsupported"]
    if t["unavailable"]:
        return "No month supported a test. " + max(t["unavailable"], key=t["unavailable"].get) + "."
    return "No common full month of potential follow-up."


def release_tag(info):
    return "screening-" + info["version"]


def released():
    """Join the screened quantities to the fitted panel, after the source audit."""
    from lwc.eligibility import checked_gate
    from lwc.inputs import REPLACED
    from lwc.trace import sex_record
    from studies.variation import step14

    info = read_json(DATA.parent / "release.json")
    e = Evidence(info, info["clock"])
    # The screen is unchanged. Show it with this clock's measurement labels,
    # keeping a link back to the exact, permanent screening edition.
    e.url = f"{CALCULATOR}screening/?s={e.tag}"
    eligible = checked_gate()
    e.repeats = step14.load()
    repeats = {r["metric"]: r for r in e.repeats["rows"]}
    separate = {(r["metric"], r["sex"]) for r in eligible["tests"] if r.get("separate")}
    panels = {
        side: read_json(RESULTS / f"path-primary-{side}.json")["panels"]
        for side in ("men", "women")
    }
    for r in e.early.availability:
        k = r["metric"]
        rec = e.early.catalogue["metrics"][k]
        for available in r["by_sex"]:
            sex = available["sex"]
            side = SEX[sex].lower()
            t = e.rows.get((k, sex))
            if (k, sex) in separate:
                t = {**t, "separate": True}
            a = e.reviews.get((k, sex))
            evidence = None
            if a:
                b = e.repeat[k, sex]
                evidence = dict(
                    description=a["description"],
                    primary=a["judgment"],
                    repeat=b["judgment"],
                    second=b["reason"],
                )
            d = sex_record(k, available, t, evidence, repeats.get(k), panels[side])
            if d["exit"] == "joint":
                d["replace"] = REPLACED[k][0]
            rec[side] = d
        exits = [rec[side]["exit"] for side in panels]
        rec["exit"] = max(exits) if all(isinstance(v, int) for v in exits) else None
    return e


class Evidence:
    def __init__(self, info, clock):
        self.info = info
        self.clock = clock
        self.tag = release_tag(info)
        self.study = read_json(DATA / "screening.json")
        self.primary = self.study["tests"]
        self.rows = {ident(r): r for r in self.primary}
        self.register = {
            r["metric"]: {**r, "name": NAMES.get(r["metric"], r["name"])} for r in availability()
        }
        self.reviews, self.repeat = batches()
        self.agreement = self.study["agreement"]
        self.durations = months()
        self.grip = read_json(DATA / "grip.json")
        self.audit = read_json(DATA / "audit.json")
        self.calibration = read_json(DATA / "calibration.json")
        self.order = sorted({k[0] for k in self.rows}, key=lambda k: self.name(k).casefold())
        self.url = f"{CALCULATOR}screening/{self.tag}/"
        self.paper = self.url + "paper.pdf"
        self.download = f"{BASE}/releases/download/{self.tag}/"
        self.browse = f"{BASE}/blob/{self.tag}/"
        self.source = f"{BASE}/tree/{clock}"
        self.estimate = Counter(r["sex"] for r in self.primary if r["metric"] not in SHARED)

        self.early = guidelines.assemble(self)
        name_catalogue(self.early.catalogue)
        self.qualification = (
            "We used only passages we could read. "
            "[Source texts and scope](../research/sources.md) · "
            "[Every decision](../research/recommendations.md)"
        )

    def for_clock(self, version):
        """Publish a presentation copy without changing the screening identity."""
        current = copy(self)
        current.clock = version
        current.source = f"{BASE}/tree/{version}"
        current.browse = f"{BASE}/blob/{version}/"
        current.download = f"{BASE}/releases/download/{version}/"
        return current

    def name(self, k):
        return self.register[k]["name"].replace("|", "&#124;")

    def unit(self, k):
        return names()[SHARED.get(k, k)][1]

    def mark(self, k, label=None, sex=None):
        panel = f"/{SEX[sex].lower()}" if sex else ""
        return f"[{label or self.name(k)}]({self.url}#test/{k}{panel})"

    def both(self, k):
        return [self.rows.get((k, s)) for s in (1, 2)]

    def series(self, k, s):
        return self.durations[SHARED.get(k, k), s]

    def count(self, step):
        if 1 <= step < 11:
            return {"either": self.early.screen["rounds"][step - 1]}
        return self.study[STAGES[step]]

    def set(self, step, sex=None, rows=None):
        return {
            r["metric"]
            for r in (self.primary if rows is None else rows)
            if (sex is None or r["sex"] == sex) and (step == 11 or r[FLAGS[step]])
        }

    def table(self, step):
        flag = FLAGS[step]
        counts = self.count(step)
        lines = [
            f"# Step {step} · {counts['either']:,} biomarkers retained",
            "",
            f"{counts['men']} in men and {counts['women']} in women. {counts['both']} met the requirement in both groups. Each row links to the fitted curve, the follow-up search and any Step 13 decision.",
            "",
            f"[Explore these results]({self.url}#step-{step}/kept) · [See all decisions](decisions.md) · [Read Step {step}](../docs/{'screen' if step == 12 else 'direction'}.md)",
            "",
            "| Biomarker | Men | Women |",
            "|---|:---:|:---:|",
        ]
        for k in self.order:
            if k not in self.set(step):
                continue
            c = [
                self.mark(k, "Retained", s) if (r := self.rows.get((k, s))) and r[flag] else "—"
                for s in SEX
            ]
            lines.append(f"| {self.mark(k)} | " + " | ".join(c) + " |")
        return "\n".join(lines) + "\n"

    def decisions(self):
        head = [
            "# Survival and medical evidence",
            "",
            "A row represents one biomarker in one sex. Open its name to see the fitted curve, all follow-up windows, the uncertainty and its Step 13 judgment, if eligible. At Step 13 only **Opposed** was excluded. A matching direction on part of a curve and no applicable direction both passed. The [independent repeat](agreement.md) had no vote.",
            "",
            "The selected month gave the strongest statistical evidence. Partial R² measures the fraction of variation left after age that the smoothed curve explained. The monthly test used a simpler curve to select the follow-up duration. The p-value accounts for trying all months. The q-value also accounts for the other biomarkers in that sex.",
            "",
            "A dash at Step 13 means the measurement stopped at Step 12. **Insufficient** means there was no usable monthly test or no compatible shuffle. Relative fat mass shares a test with waist-to-height ratio. Their values can be calculated from one another within each sex.",
            "",
            f"[Browse the evidence]({self.url}) · [Retained at Step 12](retained-12.md) · [Retained at Step 13](retained-13.md) · [Medical judgments](medical.md) · [Methods](methods.md)",
        ]
        for s, sex in SEX.items():
            lines = [
                "",
                f"## {sex}",
                "",
                "| Biomarker | Month | People | Deaths by then | Partial R² | p | q | Step 12 | Step 13 |",
                "|---|---:|---:|---:|---:|---:|---:|---|---|",
            ]
            for k in self.order:
                r = self.rows.get((k, s))
                if not r:
                    continue
                w = r["winning"]
                values = (
                    f"{w['month']} | {w['n']:,} | {w['deaths']:,} | {percent(w['partial'], 3)}"
                    if w
                    else "— | — | — | —"
                )
                lines.append(
                    f"| {self.mark(k, sex=s)} | {values} | {probability(r['p'])} | {probability(r['q']) if r['p'] is not None else '—'} | {verdict(r, 12)} | {verdict(r, 13)} |"
                )
            head += lines
        return "\n".join(head) + "\n"

    def files(self):
        from .rms_report import table

        return {
            "rms.md": table(self),
            "decisions.md": self.decisions(),
            **{f"retained-{step}.md": self.table(step) for step in FLAGS},
        }
