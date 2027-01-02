"""Build the local-only calculator and cross-check it against the research code."""

import base64
import json
import subprocess
from pathlib import Path

import numpy as np

from lwc.combined import score
from lwc.score import input_limits
from studies.reconstruction.profiles import grid

from .explorer import EQUIPMENT, input_groups
from .labels import FIELDS
from .metadata import BASE, CALCULATOR, TOOL
from .study import LABELS

HERE = Path(__file__).parent


def payload(s):
    dimension = max(len(c.model["reconstruction"]["columns"]) for c in s.clocks)
    normals = grid(dimension, 4096)[1].astype("<f8")
    data = dict(
        integration=base64.b64encode(normals.tobytes()).decode("ascii"),
        dimension=dimension,
        fields={},
        groups=[],
    )
    fields = {k for c in s.clocks for k in c.fields}
    for group, keys in input_groups(fields).items():
        data["groups"].append([EQUIPMENT[group][0], keys])
        for k in keys:
            name, unit, code = FIELDS[k]
            data["fields"][k] = dict(name=name, unit=unit, code=code, range=input_limits(k))
    for c in s.clocks:
        assert set(c.fields) <= data["fields"].keys()
        terms = [dict(**t, unit=LABELS[t["metric"]][2]) for t in c.terms]
        data[c.side] = dict(
            fields=c.fields,
            ignored_fields=c.model["ignored_fields"],
            score_fields=c.direct_fields,
            terms=terms,
            reconstruction=c.model["reconstruction"],
            scale=c.model["scale"],
            example=c.values,
            observed=c.perf["audit"]["observed"],
            complete=c.perf["audit"]["complete"],
            tested=c.perf["audit"]["n"],
            c=c.perf["audit"]["estimates"]["score"],
        )
    return data


def check(s, data, js):
    records = []
    expected = []
    for c in s.clocks:
        for x in (
            c.values,
            {**c.values, **dict.fromkeys(c.model["ignored_fields"], -1)},
            {"sodium": 140},
            {"sodium": 137, "grip": 31},
            {"sodium": 139, "lymphocytes": 1.8},
            {k: v for k, v in c.values.items() if k not in ("iron", "tibc")},
            {k: v for k, v in c.values.items() if k not in ("lymphocytes", "lymph_pct", "wbc")},
            {
                k: c.values[k]
                for k in ("grip", "hct", "crp", "urine_albumin", "urine_creatinine")
                if k in c.values
            },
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
for(const side of ['men','women']){
  const excluded=Object.fromEntries(data[side].ignored_fields.map(k=>[k,-1]));
  assert.equal(estimate(data,side,excluded),null);
  assert.deepEqual(estimate(data,side,{sodium:140,...excluded}),estimate(data,side,{sodium:140}));
}
for(const bad of [{tg:401},{arm:3,triceps:70},{age:52},{a1c:110},{hct:-1}])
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
        assert row["profiles"] == truth["profiles"] and row["pairing"] == truth["pairing"]
        for key in ["sd", "year_range", "score_range"]:
            np.testing.assert_allclose(row[key], truth[key], atol=1e-9, rtol=0)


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
