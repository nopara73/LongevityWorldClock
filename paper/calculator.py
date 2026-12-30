"""Build the local-only calculator and cross-check it against the research code."""

import json
import subprocess
from pathlib import Path

import numpy as np

from lwc.combined import score
from lwc.score import input_limits
from lwc.shapes import GRID, QUAD

from .explorer import EQUIPMENT
from .labels import FIELDS
from .metadata import BASE, CALCULATOR, TOOL
from .study import LABELS
from .text import EQUATION_ORDER

HERE = Path(__file__).parent


def payload(s):
    data = {"nodes": GRID.tolist(), "weights": QUAD.tolist(), "fields": {}, "groups": []}
    for group in EQUATION_ORDER:
        title, _, members = EQUIPMENT[group]
        keys = [k for k in members.split() if any(k in c.fields for c in s.clocks)]
        if keys:
            data["groups"].append([title, keys])
        for k in keys:
            name, unit, code = FIELDS[k]
            data["fields"][k] = dict(name=name, unit=unit, code=code, range=input_limits(k))
    for c in s.clocks:
        assert set(c.fields) <= data["fields"].keys()
        terms = [dict(**t, unit=LABELS[t["metric"]][2]) for t in c.terms]
        data[c.side] = dict(
            fields=c.fields,
            terms=terms,
            correlation=c.model["correlation"],
            scale=c.model["scale"],
            example=c.values,
            observed=c.perf["audit"]["observed"],
            c=c.perf["audit"]["estimates"]["score"],
        )
    return data


def check(s, data, js):
    records = []
    expected = []
    for c in s.clocks:
        for x in (
            c.values,
            {"grip": c.values["grip"]},
            {k: c.values[k] for k in c.budget["order"][: c.budget["targets"]["95"]]},
            {"fev1": 2.8, "albumin": 4.0, "arm": 34, "triceps": 18},
            {"crp": 0.001, "hip": 110, "hct": 40},
        ):
            records.append([c.side, x])
            expected.append(score(c.model, x))
    script = (
        js
        + """
const {data,records}=JSON.parse(require('fs').readFileSync(0,'utf8'));
const assert=require('node:assert/strict');
assert.equal(estimate(data,'men',{}),null);
assert.equal(estimate(data,'women',{height:170}),null);
for(const bad of [{tg:401},{arm:3,triceps:70},{fev1:4,fvc:2},{age:52},{a1c:110},{hct:-1}])
  assert.throws(()=>estimate(data,'women',bad));
console.log(JSON.stringify(records.map(([s,x])=>estimate(data,s,x))));
"""
    )
    result = subprocess.run(
        ["node", "-e", script],
        input=json.dumps(dict(data=data, records=records)),
        text=True,
        capture_output=True,
        encoding="utf8",
    )
    if result.returncode:
        raise ValueError(result.stderr[:500])
    for row, truth in zip(json.loads(result.stdout), expected, strict=True):
        assert row["known"] == truth["known"]
        np.testing.assert_allclose(row["parts"], truth["contributions"], atol=1e-10, rtol=1e-10)
        np.testing.assert_allclose(
            [row["score"], row["years"]], [truth["score"], truth["years"]], atol=1e-9, rtol=0
        )
        np.testing.assert_allclose(row["sd"], truth["sd"], rtol=0.06)


def render(folder, info, s):
    folder.mkdir(parents=True, exist_ok=True)
    data = payload(s)
    js = (HERE / "combined.js").read_text("utf8")
    check(s, data, js)
    content = (HERE / "combined.html").read_text("utf8")
    for key, value in {
        "VERSION": info["version"],
        "GUIDE": CALCULATOR + "curves/",
        "DOC": BASE + "/blob/" + info["version"] + "/docs/",
        "ENGINE": js,
        "JSON": json.dumps(
            data, allow_nan=False, ensure_ascii=False, separators=(",", ":")
        ).replace("<", r"\u003c"),
    }.items():
        content = content.replace("@@" + key + "@@", value)
    assert "@@" not in content
    (folder / TOOL).write_text(content, encoding="utf8", newline="\n")
