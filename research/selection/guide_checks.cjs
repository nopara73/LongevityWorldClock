// Exercise the same embedded catalogue and functions as the published guide.
const { readFileSync } = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const html = readFileSync(process.argv[2] || "output/selection/index.html", "utf8");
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
if (process.argv[2]) {
    const final = JSON.parse(readFileSync("studies/scoring/finalists.json", "utf8"));
    assert.equal(guide.steps.length, 15);
    assert.equal(guide.steps[14][1], "finalists");
    assert.equal(study.chapters[4][1], "stability");
    assert.equal(study.chapters.length, 9);
    assert.equal(study.chapters[5][1], "influence");
    assert.deepEqual(study.counts.at(-2), final.repeatability.count);
    assert.deepEqual(study.counts.at(-1), final.count);
    for (const [stage, entries] of [[22, final.pairs], [21, final.spread_zero], [15, final.repeatability.zero]]) {
        const actual = study.items.flatMap(({k, sexes}) =>
            sexes.flatMap((s, i) => s.stage === stage ? [[k, i + 1]] : []));
        assert.deepEqual(actual.sort((a,b) => a[0]-b[0] || a[1]-b[1]), entries);
        for (const [k, sex] of entries) {
            assert.equal(scope.stops("m"+k)[sex-1], stage);
            const a = scope.index.get(k).sexes[sex-1];
            assert.equal(a.coefficient > 0, stage === 22);
            assert.equal(scope.isFinalist(stage), stage === 22);
            if (stage !== 15) {
                assert(a.influence[0] > 0);
                assert.equal(a.influence[1] > 0, stage === 22);
            }
        }
    }
    assert.match(html, /#step-21\/kept">Finalists/);
}
for (const [term, key] of Object.entries({
    ApoB: 98,
    "RW-apoB": 7605,
    "risk weighted apo B": 7605,
    "risk-weighted apolipoprotein B": 7605,
    "risk-weighted apolipoprotein B 2026": 7605,
    "RW-apoB 2024": 7606,
    "fasting RW-apoB": 7607,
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
    "estimated VLDL": 97,
    "uncorrected upper arm muscle area": 6628,
    "FEV1 quotient": 81,
    "Peak expiratory flow": 84,
    "InBody phase angle": 221,
    "InBody 770 body fat": 7593,
    "InBody570 PBF": 7594,
    "in-body 720": 7595,
    "InBody 770S": 7600,
    "InBody H20N bodyfat": 7601,
    "InBodyDial H30": 7602,
    "InBody Dial (Home) H40": 7603,
    "InBody muscle mass": 7604,
    bodyfatpercentage: 33,
    "change in body mass index": 7524,
    "Garmin Body Battery": 6665,
})) {
    assert.equal(scope.rank(term)[0]?.id, "m" + key, term);
}
for (const [old, raw, target] of [[2719, 9134, 97], [7055, 8893, 6628], [7090, 8928, 81]]) {
    assert.equal(guide.redirects[old], raw);
    assert.deepEqual(guide.raw.find(([id]) => id === raw)[5], [target]);
    assert.equal(scope.guideRoute("m" + old)[0], "raw" + raw);
    assert.equal(scope.guideRoute("test/" + old + "/women")[0], "raw" + raw);
    assert.ok(!guide.paths[old] && !scope.index.has(old));
    assert.ok(guide.notes[guide.records[raw][0]][0]);
}
assert.deepEqual(Array.from(scope.guideRoute("test/53/men")), ["m53", "men"]);
assert.equal(scope.guideRoute("m53/hr")[0], "m53");
for (const [id, raw, step] of [[7605, 12029, 11], [7606, 12030, 9], [7607, 12031, 10]]) {
    assert.equal(guide.paths[id][1], raw);
    assert.equal(scope.resultLabel("raw" + raw), "Out at Step " + step);
    assert.ok(!scope.index.has(id));
}
// InBody is a device search. Include the family, its cited outputs and the two related equations.
const citesInBody = (i) => guide.notes[i].slice(1).some((url) => url.includes(".inbody."));
const cited = Object.entries(guide.paths)
    .filter(([, [, , path]]) => path.some(citesInBody))
    .map(([k]) => "m" + k);
assert.ok(cited.includes("m221"));
for (const term of ["inbody", "InBody", "In Body", "in-body", "InBody scan"]) {
    const hits = scope.rank(term);
    const direct = hits.slice(0, -2);
    const expected = new Set(["raw100033", ...cited]);
    for (const id of expected) assert.ok(direct.some((r) => r.id === id), id);
    assert.ok(direct.every((r) => expected.has(r.id) || /\binbody\b/i.test(r.name)), term);
    const related = hits.slice(-2);
    assert.deepEqual(new Set(related.map((r) => r.id)), new Set(["m234", "m6696"]));
    assert.ok(related.every((r) => r.category.startsWith("Related")));
    assert.ok(hits.every((r) => !r.similar));
}
for (const term of ["InBody Dial (Home)", "InBody home scale", "InBodyDial", "Dial (Home)"]) {
    const matches = scope.rank(term);
    assert.deepEqual(new Set(matches.map((r) => r.id)), new Set(["m7601", "m7602", "m7603", "m7604"]), term);
    assert.ok(matches.every((r) => !r.similar && scope.resultLabel(r.id) === "Out at Step 10"));
}
for (const term of ["InBody Dial (Home) body fat %", "InBody home scale body fat percentage"]) {
    assert.deepEqual(new Set(scope.rank(term).map((r) => r.id)), new Set(["m7601", "m7602", "m7603"]), term);
}
const estimates = scope.rank("InBody body fat");
assert.equal(estimates.at(-1).id, "m234");
assert.match(estimates.at(-1).category, /NHANES/);
assert.ok(estimates.slice(0, -1).every((r) => r.name.startsWith("InBody ")));
for (const [k, step] of [[7593, 11], [7594, 11], [7595, 11], [7596, 8], [7601, 10], [7604, 10]]) {
    assert.ok(guide.records[100033][1].includes(k));
    assert.equal(scope.resultLabel("m" + k), "Out at Step " + step);
    assert.ok(!scope.index.has(k));
}
assert.ok(scope.rank("InBody muscle mass").some((r) => r.id === "m6696" && r.category.includes("Sergi")));
// Suffixes of one word must not join the next word, even without a competing alias.
const unrelated = scope.rank("body").filter((r) => ["m6665", "m857", "m7524"].includes(r.id));
assert.equal(unrelated.length, 3);
assert.equal(scope.rank("inbody", unrelated).length, 0);
for (const term of ["teinbody", "ingblood", "ssindex"]) {
    assert.equal(scope.rank(term).length, 0, term);
}
assert.ok(scope.rank("cholestrol")[0].similar);
const globin = scope.rank("globin");
assert.ok(globin.some((r) => r.id === "m100"));
assert.ok(globin.every((r) => !r.similar));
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
        if (a.stage <= 12) {
            assert.ok(!h && a.gap);
            continue;
        }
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
