"""Check the names and arithmetic readers see, including newly eligible terms."""

import json
import subprocess

import pytest

from lwc.display import CATALOGUE_UNITS, ENTRY_NAMES, NAMES, name_catalogue
from lwc.files import ROOT, read_json
from lwc.inputs import DERIVED, compute, panel_ids
from lwc.score import input_limits
from paper.explorer import GROUPS, TIPS, calculation
from paper.labels import FIELDS, LABELS
from research.records import Evidence
from studies.variation import step14


def test_catalogue_names_keep_source_identity_and_test_protocol():
    info = read_json(ROOT / "research/release.json")
    e = Evidence(info, info["clock"])
    c = e.early.catalogue
    entries, metrics = c["raw"], c["metrics"]
    assert ENTRY_NAMES.keys() <= entries.keys()
    assert NAMES.keys() <= metrics.keys()
    for k, name in NAMES.items():
        assert metrics[k]["name"] == name
        if k in e.register:
            assert e.name(k) == name
    for k, unit in CATALOGUE_UNITS.items():
        assert metrics[k]["unit"] == unit
        assert k not in e.register
    before = {k: m.get("sourceName") for k, m in metrics.items()}
    name_catalogue(c)
    assert before == {k: m.get("sourceName") for k, m in metrics.items()}
    assert e.name(958) == FIELDS["glucose"][0] == LABELS[958][0] == "Random blood glucose"
    assert e.name(85) == FIELDS["fpg"][0] == "Fasting plasma glucose"
    assert "75 g" in e.name(966)
    assert metrics[958]["sourceName"] == "Glucose, refrigerated serum"
    assert entries[1288]["sourceName"] == metrics[958]["sourceName"]
    assert entries[1288]["choices"][0]["metric"] == 958
    assert entries[1282]["choices"][0]["decision"] == "alias"
    assert "No fast is required" in TIPS["glucose"]
    assert metrics[93]["name"] != metrics[1224]["name"]
    assert "Lorentz" in metrics[7482]["name"] and "BMI 22" in metrics[7569]["name"]
    for column in (0, 1):
        # A short chart label must still distinguish counts from percentages.
        for count, share in ((972, 1022), (973, 1040)):
            assert "count" in LABELS[count][column].lower()
            assert "percentage" in LABELS[share][column].lower()


def test_each_eligible_calculation_matches_the_research():
    """Check both variants even when only one enters a selected equation."""
    source = read_json(ROOT / "research/results/screening.json")
    retained = step14.selected(step14.load())
    tests = [{**t, "pass": t["pass13"] and t["metric"] in retained} for t in source["tests"]]
    profiles = read_json(ROOT / "examples/synthetic.json")
    fields = " ".join(GROUPS.values()).split()
    cases, answers = [], []
    for sex, side in enumerate(("men", "women"), 1):
        for k in panel_ids(tests, sex):
            spec = calculation(k, sex)
            for key in spec["fields"]:
                assert fields.count(key) == 1 and TIPS[key] and FIELDS[key]
            if k not in DERIVED:
                continue
            assert spec["expression"].format(*spec["fields"])
            for weight in (48, 90):
                example = dict(profiles[side], mass=weight)
                inputs = {key: example[key] for key in spec["fields"]}
                cases.append([spec, inputs, {key: input_limits(key) for key in inputs}])
                answers.append(compute(k, inputs, sex))

    script = (
        (ROOT / "paper/compute.js").read_text("utf8")
        + """
    const rows = JSON.parse(require("fs").readFileSync(0, "utf8"));
    const curve = {center:0, scale:1, support:[-1e6,1e6], knots:[-1e6,1e6], pieces:[[0,0,0,0]]};
    const answers = rows.map(([t,x,limits])=>evaluateTerm({...curve,...t}, x, limits).value);
    process.stdout.write(JSON.stringify(answers));
    """
    )
    output = subprocess.check_output(["node", "-e", script], input=json.dumps(cases).encode())
    assert json.loads(output) == pytest.approx(answers, rel=1e-12)


def test_calculated_ldl_equations_have_distinct_fasting_domains():
    x = {"tc": 200, "hdl": 50, "tg": 125, "serum_tg": 500}
    for k, limit in [(93, 400), (1230, 800)]:
        assert tuple(calculation(k, 2)["fields"]) == ("tc", "hdl", "tg")
        with pytest.raises(ValueError, match="below"):
            compute(k, dict(x, tg=limit), 2)
        with pytest.raises(ValueError, match="positive"):
            compute(k, dict(x, tc=40), 2)
    assert compute(93, x, 2) == pytest.approx(125)
    assert compute(1230, x, 2) == pytest.approx(
        200 / 0.948 - 50 / 0.971 - 125 / 8.56 - 18750 / 2140 + 15625 / 16100 - 9.44
    )
    assert compute(1230, dict(x, tg=400), 2) > 0


def test_vldl_requires_the_fasting_assay_and_respects_its_upper_limit():
    assert tuple(calculation(1235, 2)["fields"]) == ("serum_tg",)
    term = calculation(2719, 2)
    assert tuple(term["fields"]) == ("tg",)
    assert compute(2719, {"tg": 399, "serum_tg": 90}, 2) == pytest.approx(79.8)
    with pytest.raises(ValueError, match="below 400"):
        compute(2719, {"tg": 400, "serum_tg": 90}, 2)
    run = (
        (ROOT / "paper/compute.js").read_text("utf8")
        + """
    const term = JSON.parse(process.argv[1]);
    const result = evaluateTerm(term, {tg:400,serum_tg:90}, {tg:[0,false,null]});
    process.stdout.write(JSON.stringify(result));
    """
    )
    result = json.loads(subprocess.check_output(["node", "-e", run, json.dumps(term)]))
    assert result["field"] == "tg" and result["error"] == "undefined"
    assert "below 400 mg/dL" in result["reason"]
