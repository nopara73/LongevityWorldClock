// Exercise the same embedded catalogue and functions as the published guide.
const { readFileSync } = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const html = readFileSync("output/selection/index.html", "utf8");
const payload = html.split('id="data">')[1].split("</script>")[0];
const script = html.split("<script>")[1].split("</script>")[0];
new vm.Script(script);
const study = JSON.parse(payload),
    guide = study.guide;
const scope = vm.createContext({
    guide,
    index: new Map(study.items.map((r) => [r.k, r])),
    sourceFor: new Map(guide.raw.map(([i, , domain]) => [i, domain])),
});
vm.runInContext(script.slice(0, script.indexOf("const el =")), scope);
scope.buildIndex();
for (const [term, key] of Object.entries({
    ApoB: 98,
    hba1c: 87,
    "hs-CRP": 1125,
    FEV1: 81,
    "FEV₁/FVC": 83,
    WHtR: 31,
    "grip strength": 53,
    "glucose fasting": 85,
    eGFR: 116,
    "Lp(a)": 99,
    cholestrol: 95,
    "Cystatin C": 117,
    "navy method": 6698,
    triglycerides: 97,
    "Peak expiratory flow": 84,
})) {
    assert.equal(scope.rank(term)[0]?.id, "m" + key, term);
}
assert.equal(
    scope
        .rank("blood pressure")
        .slice(0, 2)
        .map((r) => r.id)
        .join(","),
    "m7,m8",
);
for (const [k, record] of Object.entries(guide.paths)) {
    const result = scope.stops("m" + k);
    assert.equal(Math.min(11, Math.max(...result)), record[2].length + 1);
    assert.ok(scope.resultLabel("m" + k));
}
for (const [sex, r] of scope.index.get(53).sexes.entries()) {
    const h = r.hr;
    const result = scope.contrast(h, h, 30).map((x) => Math.exp(x).toFixed(2));
    assert.equal(result.join(","), sex ? "0.66,0.51,0.84" : "2.09,1.74,2.51");
}
for (const row of study.items) {
    for (const [sex, a] of row.sexes.entries()) {
        const h = a.hr;
        if (a.stage === 11) continue;
        if (!h.beta) {
            assert.ok(h.gap);
            continue;
        }
        const [display, raw] = scope.hrUnits(row.k, sex);
        for (const t of [h, h.early, h.late]) {
            if (t.gap) continue;
            const ref = scope.contrast(h, t, h.ref);
            assert.ok(ref.every((x) => x === 0));
            for (const x of t.bounds) {
                assert.ok(Math.abs(raw(display(x)) - x) < 1e-7);
                const [v, low, high] = scope.contrast(h, t, x);
                assert.ok(Number.isFinite(v) && low <= v && v <= high);
            }
        }
    }
}
console.log("Verified guide searches, paths, units and hazard contrasts.");
