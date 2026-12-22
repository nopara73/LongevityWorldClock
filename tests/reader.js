// Embedded after the shipped view functions by test_reader_matches_the_released_study.
const assert = require("node:assert/strict");
function checked(html, page) {
    assert.doesNotMatch(html, /undefined|NaN|Infinity|\[object Object\]|@@/, page);
    assert.doesNotMatch(html, /\? →<\/a>/, page);
    for (const [, type, key] of html.matchAll(/href="#(entry|test)\/(\d+)/g)) {
        assert.ok(
            (type === "entry" ? (raw[key] || book.grouped.rows[key]) : (measures[key] || book.grouped.lookup[key])),
            page + " links to missing " + type + " " + key,
        );
    }
}

for (const k of Object.keys(raw)) checked(showEntry(k), "entry " + k);
for (const k of Object.keys(measures)) checked(showMetric(k), "measurement " + k);
for (const k of Object.keys(book.grouped.rows)) checked(showEntry(k), "grouped label " + k);
for (const k of Object.keys(book.grouped.lookup)) checked(showMetric(k), "grouped measurement " + k);
const sources = showDocs();
checked(sources, "sources");
const recognized = catRows(6, "either", "kept");
const bySource = Object.values(book.docs).flatMap(d => {
    const rows = recognizedBy(recognized, d.doc);
    const link = 'href="#step-7/kept?source=' + d.doc + '">' + fmt(rows.length) + '</a>';
    assert.equal(sources.includes(link), rows.length > 0, d.source);
    return rows.map(r => r.id);
});
assert.deepEqual(bySource.sort(), recognized.map(r => r.id).sort());
const papers = catRows(7, "either", "all");
for (const {m,search} of papers) {
    const d = m.decisions[7];
    if (!d.reference) {
        assert.equal(d.allow, false);
        continue;
    }
    const work = book.bibliography[d.reference];
    assert.ok(work.title && work.year && work.journal);
    assert.ok(initial(m).includes(tex(work.title)));
    if (work.pmid) assert.ok(queryTerm({search}, String(work.pmid)));
}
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
assert.equal(catRows(0,"either","grouped").length,book.counts.grouped_names);
assert.equal(Object.keys(book.grouped.lookup).length,book.counts.grouped_metrics);
assert.equal(groupedByFamily.size,book.counts.groups_with_archive);
for (let i = 3; i <= 5; ++i) {
    const expected = allMetrics.filter(m => {
        const d = m.decisions[i];
        return d && (i === 5 ? book.routes[d.route].uncertain : d.uncertain);
    }).map(m => m.metric);
    const actual = catRows(i, "either", "uncertain").map(r => r.id);
    assert.ok(actual.length);
    assert.deepEqual(actual, expected);
}
for (const [k, r] of Object.entries(book.routes)) {
    const h = accessEvidence(k);
    assert.equal(h.includes(mark("Borderline")), !!r.uncertain, k);
    const fees = new Set(r.items.map(key => book.quotes[key]).filter(q => q.fee).map(q => q.provider));
    assert.equal((h.match(/ required fee/g) || []).length, fees.size, k);
    for (const item of r.items) assert.ok(purchaseTerms(k).includes(normalize(book.quotes[item].provider)));
}
for(const id of groupedByFamily.keys()){
    assert.match(showEntry(String(id)),/Search [0-9,]+ grouped labels/);
}
const laterRows = catRows(0, "either", "backfilled");
assert.equal(laterRows.length, book.counts.backfilled + book.counts.later_candidates);
assert.equal(laterRows.filter(r => laterGroup(r.raw) === "screened").length, book.counts.later_candidates);
const noOutput = catRows(1, "either", "unmapped");
assert.ok(noOutput.every(r => !r.raw.backfill));
assert.equal(noOutput.length + book.counts.backfilled + book.counts.represented_seeds, book.counts.raw);
assert.equal(catRows(1, "either", "merged").length, book.counts.decisions.alias);
assert.equal(catRows(1, "either", "ratings").length, book.counts.decisions.rating);
assert.equal(book.counts.expanded, Object.values(book.counts.decisions).reduce((sum, n) => sum + n, 0));
for (const row of laterRows) {
    const cells = roundRows(row, 0, "either", "backfilled");
    assert.equal(cells.length, roundHeads(0, "either", "backfilled").length);
    checked(cells.join(" "), "backfilled " + row.id);
}
assert.match(catalogueGrid([["Vitals", 1]], "inventory/backfilled", "category", "defined"),
    /from=defined&amp;category=Vitals/);
assert.deepEqual(book.chapters.map(c => c.filters), [...Array.from({length:12}, (_, i) => [i]), ...Array.from({length:8},()=>[])]);
assert.match(showEntry(9206), /href="#test\/7"/);
assert.match(showEntry(9206), /href="#test\/8"/);
assert.match(showEntry(13), /href="#entry\/9038"/);
assert.match(showEntry(9038), /href="#entry\/13"/);
assert.match(showEntry(9038), /href="#test\/13"/);
assert.doesNotMatch(showEntry(9038), /href="#test\/14"/);
assert.match(showEntry(9556), /Excluded at Step 2 · Definitions/);
assert.deepEqual(book.chapters.flatMap((c,i)=>c.group?[i+1]:[]),[1,3,7,9,13]);
assert.equal(publicView("r11/kept?sex=women"), "step-12/kept?sex=women");
assert.equal(catRows(8,"either","new").length,book.newReviews.length);
assert.deepEqual(book.chapters.slice(12).map(c=>c.view), ["joint","gaps","groups","fit","panel","bends","results","years"]);
for (const {page} of book.chapters.slice(1, 12)) {
    assert.match(notableExclusions(page, "either"), /<summary>Notable exclusions<\/summary>/);
}
assert.match(notableExclusions("trajectories", "men"), /#test\/98\/men/);
assert.doesNotMatch(notableExclusions("trajectories", "women"), /#test\/98\//);
assert.match(notableExclusions("panel", "women"), /#test\/98\/women/);
assert.doesNotMatch(notableExclusions("panel", "men"), /#test\/98\//);
const exposureRows = catRows(3,"either","exposure");
assert.equal(exposureRows.length,book.exposures.length);
assert.equal(new Set(exposureRows.map(r=>r.id)).size,book.exposures.length);
assert.equal(exposureRows.filter(r=>r.m.decisions[3].allow).length,0);
for (const row of exposureRows) {
    const cells = roundRows(row, 3, "either", "exposure");
    assert.equal(cells.length,roundHeads(3, "either", "exposure").length);
    checked(cells.join(" "), "exposure " + row.id);
}
assert.equal(catRows(1,"either","procedure").length,book.counts.corrections.procedure);
assert.equal(catRows(1,"either","rating").length,book.counts.corrections.rating);
assert.equal(allMetrics.filter(m=>m.decisions[6]?.allow).length,book.counts.rounds[6]);
for(const m of allMetrics){
    const html=showMetric(m.metric);
    for(let n=2;n<=7;n++){
        const reached = m.exit == null || m.exit >= n;
        const d=m.decisions[n];
        assert.equal(!!d,reached);
        assert.equal(html.includes('href="#step-'+(n+1)+'"'),reached, m.metric+" in "+n);
        if (reached) assert.equal(d.allow,m.exit!==n);
    }
}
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
        fitting,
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
