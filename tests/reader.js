// Embedded after the shipped view functions by test_reader_matches_the_released_study.
const assert = require("node:assert/strict");
function checked(html, page) {
    assert.doesNotMatch(html, /undefined|NaN|Infinity|\[object Object\]|@@/, page);
    for (const [, type, key] of html.matchAll(/href="#(entry|test)\/(\d+)/g)) {
        assert.ok(
            (type === "entry" ? raw : measures)[key],
            page + " links to missing " + type + " " + key,
        );
    }
}

for (const k of Object.keys(raw)) checked(showEntry(k), "entry " + k);
for (const k of Object.keys(measures)) checked(showMetric(k), "measurement " + k);
checked(showDocs(), "sources");
const surveys = showSurveys();
checked(surveys, "surveys");
assert.ok(surveys.includes(Object.keys(book.files).length + " input files"));
for (const study of book.cohorts) {
    assert.ok(surveys.includes(study.title));
    for (const key of study.waves) assert.ok(surveys.includes(period(key)));
}
assert.equal(catRows(0, "either", "all").length, book.counts.inventory_rows);
assert.equal(catRows(0, "either", "individual").length, book.counts.raw);
assert.equal(catRows(0, "either", "families").length, book.counts.family_rows);
for (let i = 1; i <= 11; i++) {
    for (const side of i < 8 ? ["either"] : ["either", ...people]) {
        const kept = catRows(i, side, "kept"),
            lost = catRows(i, side, "lost");
        const n = (j) => (j < 8 ? book.counts.rounds[j] : book.bySex["r" + j][side]);
        assert.equal(kept.length, n(i), side + " kept, round " + i);
        if (i > 1) assert.equal(kept.length + lost.length, n(i - 1), side + " at risk, round " + i);
        for (const row of [...kept, ...lost]) {
            const cells = roundRows(row, i, side, "all");
            assert.equal(cells.length, roundHeads(i, side, "all").length);
            checked(cells.join(" "), side + " table " + i + " / " + row.id);
        }
    }
}
for (const side of people) {
    const data = book.models[side];
    const participants = book.participation[side];
    assert.deepEqual(Object.keys(participants.candidates).map(Number).sort(), [...data.path.panels.full.ids].sort());
    for (const [key, training] of Object.entries(participants.candidates)) {
        const view = showMetric(+key, side);
        assert.ok(view.includes("Where the joint model got this reading"));
        for (const code of Object.keys(training.sources)) assert.ok(view.includes(period(code)));
        if (training.in_formula)
            assert.ok(view.includes('href="#years/' + side + "/" + measures[key][side].term + '"'));
    }
    const robustnessPage = robustness(side, data);
    for (const country of Object.keys(participants.balanced.audit.countries)) {
        const t = participants.refit_us.tests[country];
        assert.ok(robustnessPage.includes(country));
        assert.ok(robustnessPage.includes(dec(t.estimates.us.c, 4)));
        assert.ok(robustnessPage.includes(dec(t.estimates.all.c, 4)));
    }
    const chosen = catRows(11, side, "selected").map((v) => v.id);
    assert.deepEqual(chosen.sort(), data.example.terms.map((t) => t.metric).sort());
    for (const view of [
        byModel,
        fillStory,
        groups,
        sizeStory,
        bends,
        results,
        direct,
        robustness,
        revisions,
        ageExample,
        distribution,
        recovery,
        projection,
    ]) {
        checked(view(side, data), side + " " + view.name);
    }
    for (let i = 1; i <= data.example.terms.length; i++) {
        checked(ageExample(side, data, i), side + " example " + i);
        checked(bends(side, data, i), side + " curve " + i);
    }
    for (const row of data.path.development_path)
        checked(sizeStory(side, data, row.budget), side + " " + row.budget);
}
