// Embedded after the shipped view functions by test_reader_matches_the_released_study.
const assert = require("node:assert/strict");
function checked(html, page) {
    assert.doesNotMatch(html, /undefined|NaN|Infinity|\[object Object\]|@@/, page);
    assert.doesNotMatch(html, /\? →<\/a>/, page);
    for (const [, type, key] of html.matchAll(/href="#(entry|test)\/(\d+)/g)) {
        assert.ok(
            (type === "entry" ? (raw[key] || book.grouped.rows[key]) : (measures[key] || book.retired[key] || book.grouped.lookup[key])),
            page + " links to missing " + type + " " + key,
        );
    }
}

for (const k of Object.keys(raw)) checked(showEntry(k), "entry " + k);
for (const k of Object.keys(measures)) checked(showMetric(k), "measurement " + k);
for (const k of Object.keys(book.grouped.rows)) checked(showEntry(k), "grouped label " + k);
for (const k of Object.keys(book.grouped.lookup)) checked(showMetric(k), "grouped measurement " + k);
for (const [side, profiles] of Object.entries(book.survival)) {
    for (const [key, v] of Object.entries(profiles)) {
        if (v.missing) continue;
        const html = survivalGraphs(measures[key], side, v);
        checked(html, "screen " + side + " " + key);
        if (v.graph.unavailable) {
            assert.ok(html.includes(tex(v.graph.unavailable)));
            continue;
        }
        assert.ok(!("age" in v.graph) && !("age" in v.graph.score));
        assert.ok(html.includes("same distribution of ages"));
        assert.ok(html.includes("/research/rms.md#what-happens-beyond-the-last-measurement"));
        if (key === "106" || key === "1125") assert.ok(html.includes("edge of the data"));
        const {rows, best} = v.graph.score;
        assert.ok(rows.length > 1 && best[0] <= best[1]);
        for (let i = 1; i < rows.length; i++) {
            assert.ok(rows[i][0] >= rows[i-1][0]);
            const dx = rows[i][0], dy = rows[i][1] - rows[i-1][1];
            if (dx <= best[0]) assert.ok(dy <= 1e-9);
            if (rows[i-1][0] >= best[1]) assert.ok(dy >= -1e-9);
        }
        assert.equal((html.match(/<svg\b/g) || []).length, 2);
        assert.ok(html.includes("Loss score after accounting for uncertainty"));
        assert.ok(html.includes("Reading (" + tex(key === "6636" ? "waist / height" : v.unit) + ")"));
        if (key === "864") assert.equal(v.unit, "mg/dL");
        if (v.graph.flags) assert.match(html, /detection limit/);
    }
}
assert.equal(roundNames.length,14);
assert.equal(book.rounds.length,14);
assert.deepEqual(Object.values(book.positions).sort((a,b)=>a-b),Array.from({length:14},(_,i)=>i));
assert.equal(measures[958].name, "Random blood glucose");
assert.match(showMetric(958), /fasting plasma glucose/);
assert.match(showMetric(958), /href="#test\/966"/);
assert.ok(showEntry(1288).includes("Glucose, refrigerated serum"));
const glucoseEntry = catRows(0, "either", "individual").find(r=>r.id===1288);
for (const label of ["Random blood glucose", "Glucose, refrigerated serum"]) {
    assert.ok(glucoseEntry.search.includes(normalize(label)));
    assert.ok(normalize(topic(958)).includes(normalize(label)));
}
assert.match(showMetric(7044),/Step 4 · Personal history/);
assert.doesNotMatch(showMetric(7044),/Step 5 · Progression/);
assert.match(showMetric(7524),/Step 5 · Progression/);
assert.doesNotMatch(showMetric(7524),/Step 6 · Volition/);
for (const id of [6581,6582]) {
    assert.match(showMetric(id),/Step 5 · Progression/);
    assert.match(showMetric(id),/Step 8 · Access/);
    assert.doesNotMatch(showMetric(id),/Step 9 ·/);
}
assert.match(showMetric(6462),/Step 12 · Mortality/);
assert.match(showEntry(10179), /href="#entry\/13"/);
assert.match(showEntry(10179), /A resting daytime recording cannot supply this result/);
assert.match(showEntry(10179), /href="#test\/7575/);
assert.match(showMetric(7575), /Step 10 ·/);
assert.doesNotMatch(showMetric(7575), /Step 11 ·/);
assert.match(showEntry(10183), /first standardized weigh/);
const sources = showDocs();
checked(sources, "sources");
const recognized = catRows(8, "either", "kept");
const bySource = Object.values(book.docs).flatMap(d => {
    const rows = recognizedBy(recognized, d.doc);
    const link = 'href="#step-9/kept?source=' + d.doc + '">' + fmt(rows.length) + '</a>';
    assert.equal(sources.includes(link), rows.length > 0, d.source);
    return rows.map(r => r.id);
});
assert.deepEqual(bySource.sort(), recognized.map(r => r.id).sort());
const papers = catRows(9, "either", "all");
for (const {m,search} of papers) {
    const d = m.decisions[9];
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
for (let i = 5; i <= 7; ++i) {
    const expected = allMetrics.filter(m => {
        const d = m.decisions[i];
        return d && (i === 7 ? book.routes[d.route].borderline : d.uncertain);
    }).map(m => m.metric);
    const actual = catRows(i, "either", "uncertain").map(r => r.id);
    assert.ok(actual.length);
    assert.deepEqual(actual, expected);
}
for (const [k, r] of Object.entries(book.routes)) {
    const h = accessEvidence(k);
    assert.equal(h.includes(mark("Borderline · kept")), !!r.borderline, k);
    assert.equal(h.includes(mark("Access unverified","cut")), !!r.unverified, k);
    assert.ok(routeTerms(k).includes(normalize(r.definition)));
    assert.doesNotMatch(h,/required fee|price|affordability|\$\d/i);
}
for(const id of groupedByFamily.keys()){
    assert.match(showEntry(String(id)),/Search [0-9,]+ grouped labels/);
}
const newRows = catRows(0, "either", "new");
assert.deepEqual(newRows.map(t=>t.id).sort((a,b)=>a-b),
    Object.values(book.raw).filter(r=>["Catalogue comparison", "Family review"].includes(r.origin) && !r.family)
        .map(r=>r.raw).sort((a,b)=>a-b));
for (const row of newRows) {
    const cells=roundRows(row,0,"either","new");
    assert.equal(cells.length,roundHeads(0,"either","new").length);
    checked(cells.join(" "), "catalogue additions " + row.id);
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
assert.deepEqual(book.chapters.map(c => c.filters), [...Array.from({length:14}, (_, i) => [i]), ...Array.from({length:8},()=>[])]);
assert.match(showEntry(9206), /href="#test\/7"/);
assert.match(showEntry(9206), /href="#test\/8"/);
assert.match(showEntry(13), /href="#entry\/9038"/);
assert.match(showEntry(9038), /href="#entry\/13"/);
assert.match(showEntry(9038), /href="#test\/13"/);
assert.doesNotMatch(showEntry(9038), /href="#test\/14"/);
assert.match(showEntry(9556), /Related measurement table/);
assert.match(showEntry(9556), /World Falls Guidelines/);
assert.match(showEntry(9556), /#test\/6850/);
assert.match(showEntry(9556), /Out · Step 10 · Reviews/);
assert.deepEqual(book.chapters.flatMap((c,i)=>c.group?[i+1]:[]),[1,3,9,11,15]);
assert.equal(publicView("r12/kept?sex=women"), "step-13/kept?sex=women");
assert.equal(catRows(gateIx.data,"either","new").length,book.newReviews.length);
assert.deepEqual(book.chapters.slice(roundNames.length).map(c=>c.view), ["joint","gaps","groups","fit","panel","bends","results","years"]);
const repeatLosses = painfulLosses("repeatability");
assert.match(repeatLosses, /<summary>Painful losses<\/summary>/);
assert.match(repeatLosses, /href="#test\/\d+"/);
for (const [, key] of repeatLosses.matchAll(/href="#test\/(\d+)"/g)) {
    assert.notEqual(book.repeats[key].decision, "retain");
}
for (const group of ["kept", "lost", "selected", "below", "insufficient", "untested", "inputs", "tested", "all"]) {
    const html = repeatVisits(group);
    checked(html, "Step 14 " + group);
    assert.ok(html.includes(repeatLosses));
    const results = html.match(/<tbody>(.*?)<\/tbody>/s)[1];
    // The decision cell can also link to one or more failed inputs.
    const keys = Array.from(results.matchAll(/<tr><td[^>]*><a href="#test\/(\d+)"/g), m => m[1]);
    assert.equal(keys.length, (results.match(/<tr>/g) || []).length);
    const expected = Object.keys(book.repeats).filter(k => {
        const decision = book.repeats[k].decision;
        if (group === "all") return true;
        if (group === "lost") return decision !== "retain";
        if (group === "selected") return people.some(s => book.models[s].example.terms.some(t => t.metric === Number(k)));
        if (group === "tested") return decision !== "untested";
        return decision === (group === "kept" ? "retain" : group);
    });
    assert.deepEqual(keys.sort(), expected.sort());
    if (group === "kept") {
        for (const k of ["7","9","85","94","106","107","958","7074","7077"]) assert.ok(keys.includes(k));
        for (const k of ["111","114","115","7235"]) assert.ok(!keys.includes(k));
    }
    assert.match(html, /Step 14 · Repeatability/);
    assert.match(html, /href="#joint"/);
    for (const side of people) assert.ok(html.includes('href="#step-14/' + group + '?sex=' + side + '"'));
}
const extraTests = repeatVisits("readings");
checked(extraTests, "Step 14 input tests");
for (const item of Object.values(book.extraReadings)) assert.ok(extraTests.includes(tex(item.name)));
for (const [key, r] of Object.entries(book.repeats)) {
    if (!r.inputs.length) continue;
    const html = showMetric(key);
    assert.match(html, /Required reading/);
    for (const i of r.inputs) {
        const item = book.repeats[i] || book.extraReadings[i];
        assert.ok(html.includes(inputLink(i)));
        assert.equal(item.decision !== "retain", r.blocked_by.includes(i));
    }
}
assert.match(showMetric(7077), /href="#step-14\/kept\?sex=(men|women)"/);
assert.match(showMetric(7082), /href="#test\/85"/);
assert.match(showMetric(7082), /href="#test\/94"/);
assert.match(showMetric(7082), /href="#step-14\/readings"/);
assert.match(showMetric(115), /href="#step-14\/insufficient\?sex=(men|women)"/);
assert.match(showMetric(30), /href="#step-14\/untested\?sex=(men|women)"/);
assert.equal(chapterLabel("joint","Inputs"), "Step 15 · Inputs");
assert.equal(chapterLabel("years","Reference years"), "Step 22 · Reference years");
for (const {page} of book.chapters.slice(1, roundNames.length)) {
    assert.match(painfulLosses(page, "either"), /<summary>Painful losses<\/summary>/);
}
assert.match(painfulLosses("screen","women"), /#test\/7074\/women/);
assert.doesNotMatch(painfulLosses("screen","men"), /#test\/7074\/women/);
for (const m of Object.values(measures)) {
    for (const side of people) {
        const t=m[side]?.mortality;
        if (!t) continue;
        const v=book.survival[side][m.metric];
        const view=survival(m,side,t);
        checked(view,side+" "+m.metric);
        if(t.p==null) {
            assert.ok(v.missing);
            continue;
        }
        assert.match(view,/Partial R²/);
        assert.equal(v.q,t.q);
        assert.equal(v.w.month,t.winning.month);
        assert.equal(v.months.length,v.tested);
        if (v.graph.unavailable) continue;
        for (const [,y,lo,hi] of v.graph.curve) assert.ok(lo<=y && y<=hi);
        // Survival can have one peak. Each bounded loss score can have one valley.
        for (const [p, sense] of [[v.graph.curve,1], [v.graph.score.rows,-1]]) {
            assert.ok(p.length>1);
            const slopes=p.slice(1).map(([,y],j)=>sense*(y-p[j][1])).filter(a=>Math.abs(a)>1e-9);
            assert.ok(slopes.slice(1).every((a,j)=>slopes[j]>0 || a<0), side+" "+m.metric);
        }
    }
}
for (const side of people) {
    assert.deepEqual(book.survival[side][31].graph,book.survival[side][6636].graph);
    assert.match(showMetric(6636, side),/waist divided by height\. The shared test uses that ratio/);
}
for (const [k,old] of Object.entries(book.retired)){
    const html=showMetric(k);
    checked(html,"earlier protocol "+k);
    for(const id of old.metrics) assert.ok(html.includes('href="#test/'+id+'"'));
}
assert.match(showMetric(9),/How closely did two methods agree/);
assert.match(showMetric(558),/#test\/9/);
assert.match(showMetric(27, "men"),/Review the numerical comparisons/);
assert.match(showMetric(52),/Cooper Center/);
assert.match(showMetric(6693),/Established proxy/);
for(let i=0;i<roundNames.length;++i) checked(quick(i), "step "+(i+1)+" examples");
for(const [stage, view] of [[0,"new"],[7,"unverified"],[8,"proxy"],[8,"added"],[11,"insufficient"]]){
    const items=catRows(stage,"either",view);
    assert.ok(items.length);
    for(const r of items) checked(roundRows(r,stage,"either",view).join(" "),view+" "+r.id);
}
for (const [view, ids, kept] of [
    ["exposure", book.exposures, false],
    ["incidental", book.incidental, true],
]) {
    const rows = catRows(5, "either", view);
    assert.ok(rows.length > 0);
    assert.equal(new Set(rows.map(r => r.id)).size, ids.length);
    assert.deepEqual(rows.map(r => r.m.metric).sort((a,b)=>a-b), ids);
    for (const row of rows) {
        assert.equal(row.m.decisions[5].allow, kept);
        const cells = roundRows(row, 5, "either", view);
        assert.equal(cells.length,roundHeads(5, "either", view).length);
        checked(cells.join(" "), view + " " + row.id);
    }
}
assert.equal(catRows(1,"either","procedure").length,book.counts.corrections.procedure);
assert.equal(catRows(1,"either","rating").length,book.counts.corrections.rating);
assert.equal(allMetrics.filter(m=>m.decisions[8]?.allow).length,book.counts.rounds[8]);
for(const m of allMetrics){
    const html=showMetric(m.metric);
    for(let n=gateIx.age;n<gateIx.data;n++){
        const reached = m.exit == null || m.exit >= n;
        const d=m.decisions[n];
        assert.equal(!!d,reached);
        assert.equal(html.includes('href="#step-'+(n+1)+'"'),reached, m.metric+" in "+n);
        if (reached) assert.equal(d.allow,m.exit!==n);
    }
}
for (let i = 1; i < roundNames.length; i++) {
    for (const side of i < gateIx.data ? ["either"] : ["either", ...people]) {
        for (const view of ["all", "kept", "lost"]) {
            const headers = roundHeads(i, side, view);
            assert.ok(headers.every(h => typeof h === "string" && h.trim()), "Missing table heading at step " + (i + 1));
        }
        const kept = catRows(i, side, "kept"),
            lost = catRows(i, side, "lost");
        const n = (j) => (j < gateIx.data ? book.counts.rounds[j] : book.bySex["r" + j][side]);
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
    const joint = byModel(side, data);
    const passed = catRows(gateIx.repeatability, side, "kept");
    for (const choice of ["kept", "selected", "lost", "all"]) {
        const printed = repeatVisits(choice, side).match(/<tbody>(.*?)<\/tbody>/s)[1];
        const actual = Array.from(printed.matchAll(/<tr><td[^>]*><a href="#test\/(\d+)"/g), m => Number(m[1]));
        const expected = catRows(gateIx.repeatability, side, choice).map(r => r.id);
        assert.deepEqual(actual.sort(), expected.sort());
    }
    for (const m of allMetrics) {
        const t = m[side]?.mortality;
        if (!t) continue;
        const view = later(m, side);
        assert.equal(view.includes("Step 14 · Repeatability"), t.pass13 === true);
        const qualified = !!t.pass13 && book.repeats[m.metric].decision === "retain";
        assert.equal(view.includes("See this term in the calculation") || view.includes("See the joint selection"), qualified);
        if (t.pass13 && !qualified) {
            assert.equal(m[side].exit, gateIx.repeatability);
            assert.ok(showMetric(m.metric, side).includes('#step-14/lost?sex=' + side));
        }
    }
    assert.ok(joint.includes("<strong>" + passed.length + "</strong><small>Passed Step 14"));
    for (const {id} of passed) {
        if (!data.path.panels.full.ids.includes(id)) {
            assert.ok(joint.includes(tex(measures[id][side].reason)), side + " set aside " + id);
        }
    }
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
        const t = participants.refit_us.tests?.[country];
        assert.ok(robustnessPage.includes(country));
        if(t?.pairs) {
            assert.ok(robustnessPage.includes(dec(t.estimates.us.c)));
            assert.ok(robustnessPage.includes(dec(t.estimates.all.c)));
        }
    }
    const chosen = catRows(gateIx.repeatability, side, "selected").map((v) => v.id);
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
    const profile = data.example;
    for (const key of sharedReadings(profile)) {
        const {terms, values, typical} = varyReading(profile,key);
        const initial = values.find(r=>r.value===typical);
        assert.ok(initial && values.length>=2 && terms.length>=2,key);
        const full = evaluate(profile, profile.example).score;
        for(const row of values) {
            const calc = evaluate(profile, {...profile.example,[key]:row.value});
            assert.ok(calc.score!=null && !calc.extrapolated.length);
            assert.equal(calc.years,row.years);
            assert.equal(calc.score,row.score);
            assert.ok(Math.abs((calc.score-full) - (row.sum-initial.sum))<1e-10);
        }
        if (key === "waist") {
            assert.ok(terms.length>=2);
            assert.ok(values.some(r => r.sum !== initial.sum));
        }
        if (key === "albumin" && profile.terms.some(t=>t.metric===7482)) assert.ok(terms.some(t => t.metric === 7482));
        checked(combinedTable(profile,key),side+" shared "+key);
    }
    for (let i = 1; i <= data.example.terms.length; i++) {
        checked(ageExample(side, data, i), side + " example " + i);
        const curvePage = bends(side, data, i);
        checked(curvePage, side + " curve " + i);
        const setting = data.curves.settings[i - 1];
        assert.equal(curvePage.includes("Folds with pairs"), !setting.supported);
        assert.equal(curvePage.includes("SE of gap to best"), setting.supported);
    }
    for (const row of data.path.development_path)
        checked(sizeStory(side, data, row.budget), side + " " + row.budget);
}
