// Each view takes one sex-specific model. Changes of sex retain the current question.
const fieldName = (k) => tex(book.fields[k][0]),
    fieldNames = (xs) => xs.map(fieldName).join(", ");
const termLinks = (ids) => ids.map((k) => metricLink(k)).join(" · ");
const fullname = (k) => measures[k].availability?.name || measures[k].name;
const curveName = (t) => t.name;
const markVars = (fields) => fields.map((f) => mark(fieldName(f))).join(" ");
function byModel(s, d) {
    const panel = d.path.panels.small;
    const full = d.path.panels.full;
    const prior = Object.values(measures).filter(
        (m) => m[s] && [null, "joint", "selection"].includes(m[s].exit),
    );
    const pick = prior.filter((m) => m[s].exit === "joint");
    const rank = (m) => m[s].mortality.c;
    const all = prior.toSorted
        ? prior.toSorted((a, b) => rank(b) - rank(a))
        : [...prior].sort((a, b) => rank(b) - rank(a));
    let h = step(
        "Step 14 · Inputs",
        "How many measurements would the full model take?",
        "Weight and grip strength give us a third number, grip per kilogram. Reusing either reading in a ratio does not require measuring it twice.",
    );
    h += bar("What entered the model", [
        ["Passed individually", prior.length],
        ["Joint terms", full.ids.length],
        ["Readings behind them", full.fields.length],
        ["Selected readings", panel.fields.length],
    ]);
    h +=
        "<p>Some formulas rank everyone in exactly the same order. We kept one representative when that happened, then counted the readings behind the remaining formulas. The paired observations below show which studies connect them.</p>";
    h += table(
        ["Set aside", "Reason", "Used instead"],
        pick.map((m) => [
            metricLink(m.metric),
            tex(m[s].reason),
            m[s].replace ? metricLink(m[s].replace) : "Separate analysis",
        ]),
    );
    const v = book.sedimentation[s]?.audit;
    if (v)
        h += explain(
            "What could the 1970s survey tell us?",
            `<p>NHANES I measured sedimentation rate. We could also compare this test with albumin and systolic pressure in the same ${fmt(v.n)} internal test participants (${fmt(v.pairs)} comparable pairs).</p>` +
                table(
                    ["Test", "C and 95% interval"],
                    ["sedimentation", "albumin", "systolic"].map((k) => [k, ci(v.estimates[k])]),
                    [1],
                ),
        );
    h +=
        "<h2>What would we need to measure?</h2><p>Here is every candidate for the joint model. The individual C values come from different eligible groups. They cannot tell us how much each term adds to the others.</p>";
    h += table(
        ["Term", "Readings needed", "Alone, C", "Final panel"],
        all
            .filter((m) => full.ids.includes(m.metric))
            .map((m) => [
                metricLink(m.metric),
                fieldNames(book.formula[m.metric].fields),
                ci(m[s].mortality),
                panel.ids.includes(m.metric) ? mark("Included", "keep") : "—",
            ]),
        [2],
    );
    h += explain("Which readings would the full model require?", markVars(full.fields));
    h += "<h2>Who supplied each measurement?</h2><p>Counts use only training participants with measured values. A pair counts here if both people have that measurement. The model also used other pairs by estimating missing terms.</p>";
    const audit = book.participation[s];
    const src = audit.candidates;
    const exclusive = Object.keys(audit.changes);
    h += table(["Test", "People", "Deaths", "Pairs", "Source samples", "Overlapping tests"],
        [...full.ids].sort((i,j)=>src[j].exclusive-src[i].exclusive || src[j].n-src[i].n).map(k => {
            const r = src[k];
            return [metricLink(k),fmt(r.n),fmt(r.deaths),fmt(r.pairs),
                explain(Object.keys(r.sources).length + " · see counts", Object.entries(r.sources).map(([code,n])=> period(code) + " · " + fmt(n)).join("<br>")),
                explain(Object.keys(r.bridges).length + " · see tests", Object.entries(r.bridges).sort((a,b)=>b[1]-a[1]).map(([ix,n])=> metricLink(+ix) + " · " + fmt(n)).join("<br>"))];
        }),[1,2,3]);
    if (exclusive.length) {
        h += "<h2>What did the other studies contribute?</h2><p>NHANES III and the 1999–2014 US survey waves supplied no readings for the tests below. We removed one test at a time from the full model and the estimation of missing values. We refitted the other terms and compared both equations on the same pairs with that test measured.</p>";
        h += table(["Test", "People", "Pairs", "Without", "With", "Change (95% CI)"], exclusive.map(key=>{
            const t = audit.changes[key].measured;
            return [metricLink(+key),fmt(t.n),fmt(t.pairs),ci(t.estimates.without),ci(t.estimates.with),ci(t.deltas["with-without"],"diff")];
        }),[1,2,3,4,5]);
        h += '<p class="share">Other inputs could still require estimation. This check uses the full model. ' + pathLink("surveys","Where the tests came from") + "</p>";
    }
    return (
        h +
        pages(
            ["r12/all?sex=" + s, "See the individual tests"],
            ["gaps/" + s, methodNames.gaps],
        )
    );
}
function fillStory(s, d) {
    const f = d.factors,
        expl = d.audit.one_test.find((t) => t.metric === 106) || d.audit.one_test[0];
    let h = step(
        "Step 15 · Missing tests",
        "How do you compare tests given years apart?",
        "A laboratory may run one test only for people who fasted. Even if others had different tests, a shared measurement can connect the two sets of records.",
    );
    const hidden = d.hidden;
    h += `<p>Take two tests with no overlap. Use the tests they each overlap with to predict one from the other. This assumes the shared tests capture the relationship. It can miss a link that only a joint measurement could reveal.</p>
 <h2>We hid connections we already knew</h2><p>A correlation of 1 means two readings move together perfectly. Zero means no linear trend. In each trial we kept the answer out of the fitting step, predicted the missing correlation, then measured how far we missed. Smaller errors are better.</p>`;
    h += table(
        ["Hidden together", "Comparisons", "Assume zero", "Fit matrix only", "Use shared tests"],
        Object.entries(hidden).map(([k, x]) => [
            k === "block" ? "Whole groups" : "Random pairs",
            fmt(x.n),
            dec(x.zero.mae),
            dec(x.psd.mae),
            dec(x.conditional.mae),
        ]),
        [1, 2, 3, 4],
    );
    h += `<p class="share">Mean absolute error. Pairs share participants, so there are fewer independent tests than rows. The matrix-only method adjusts the available entries until they can all describe a single population.</p>`;
    const gaps = [],
        present = [];
    for (let a = 0; a < f.ids.length; a++)
        for (let b = a + 1; b < f.ids.length; b++) {
            const item = [
                metricLink(f.ids[a]),
                metricLink(f.ids[b]),
                fmt(f.overlap[a][b]),
                dec(f.completed[a][b]),
                dec(f.age_adjusted[a][b]),
            ];
            (f.overlap[a][b] ? present : gaps).push(item);
        }
    const tab = (rows) =>
        table(
            ["First test", "Second test", "Overlap", "Completed r", "Age-adjusted r"],
            rows,
            [2, 3, 4],
        );
    h += explain("Pairs with no joint measurements (" + gaps.length + ")", tab(gaps));
    h += explain(
        "Pairs with some measured overlap (" + present.length + ")",
        `<p class="sub">These are the final fitted correlations. The matrix adjustment can move even observed values. The estimate used to group tests first removes the age pattern.</p>` +
            tab(present),
    );
    h += explain(
        "Every hidden correlation",
        table(
            ["Mask", "First", "Second", "Known", "Matrix only", "Shared tests"],
            d.hide.map((x) => [
                x.kind,
                metricLink(x.left),
                metricLink(x.right),
                dec(x.observed),
                dec(x.psd),
                dec(x.conditional),
            ]),
            [3, 4, 5],
        ),
    );
    const e = expl.performance;
    h += `<h2>Can an estimate outperform the test it replaces?</h2>
 <p>We hid ${metricLink(expl.metric)} in ${fmt(e.n)} people with the actual reading. Its own mortality ranking was ${dec(e.estimates.small.c)}. An estimate built from other tests scored ${dec(e.estimates.hidden.c)} on the same pairs.</p>
 <p>The estimate borrows information from those other tests. It can rank deaths well even when it fails to reproduce the missing reading. In the clock itself, every selected reading is required.</p>`;
    h += table(
        [
            "Hidden reading",
            "People",
            "Pairs",
            "Rebuilt vs real r",
            "Real C",
            "Rebuilt C",
            "Real − rebuilt",
        ],
        d.audit.one_test.map((x) => [
            metricLink(x.metric),
            fmt(x.n),
            fmt(x.performance.pairs),
            dec(x.corr),
            ci(x.performance.estimates.small),
            ci(x.performance.estimates.hidden),
            ci(x.performance.deltas.hidden, "diff"),
        ]),
        [1, 2, 3, 4, 5, 6],
    );
    h += explain(
        "How we prevented a copy from giving away the answer",
        `<p>We also hid quantities that need the same reading. For gaps, the model estimates average curve contributions compatible with the available readings. The fallback uses a population distribution if no predictor remains. No death was estimated.</p>` +
            table(
                ["Test", "Also hidden, including shared ingredients", "No predictors"],
                d.audit.one_test.map((o) => [
                    metricLink(o.metric),
                    termLinks(o.protected.filter((k) => k !== o.metric)) || "None",
                    fmt(o.empty),
                ]),
                [2],
            ),
    );
    return (
        h + pages(["joint/" + s, "Finalists"], ["groups/" + s, methodNames.groups])
    );
}
function groups(s, d, which) {
    const f = d.factors,
        coeff = f.weights,
        ids = f.ids;
    let h = step(
        "Step 16 · Shared information",
        "How many votes should waist size get?",
        "Several ratios contain the same waist measurement. If we let every version count equally, making more ratios can change the result without measuring anything new.",
    );
    h += `<p>We removed the usual age trend in the development data, then grouped tests whose correlations have magnitude at least 0.707 within each group. An inverse relationship can be just as redundant as a positive one. The model scales each group so its strongest shared pattern counts as much as one standardized test.</p>`;
    h += table(
        ["Group", "Measurements", "Multiplier"],
        f.groups.map((g, i) => [i + 1, termLinks(g), dec(coeff[ids.indexOf(g[0])])]),
        [2],
    );
    const total = f.variances.reduce((a, b) => a + b, 0),
        j = Math.max(0, Math.min(ids.length - 1, Number(which || 1) - 1)) || 0;
    h += `<h2>What tends to move together?</h2><p>Multiple factor analysis finds directions of variation after this adjustment. We used all ${ids.length} directions to constrain the fit. Their order reflects variation in measurements, not predictive accuracy.</p>
 <div class="bar"><label for="axis">Pattern</label><select id="axis">${userOptions(
     f.variances.map((v, i) => [String(i + 1), i + 1 + " · " + pct(v / total) + " of the variation"]),
     String(j + 1),
 )}</select></div>`;
    const ranked = ids
        .map((k, i) => [k, f.loadings[i][j]])
        .sort((a, b) => Math.abs(b[1]) - Math.abs(a[1]));
    h += table(
        ["Measurement", "Link to pattern " + (j + 1), "Negative ← 0 → positive"],
        ranked.map(([k, v]) => [
            metricLink(k),
            plus(v),
            `<div class="dotbar" style="min-width:130px;height:11px"><i style="width:${Math.abs(v) * 50}%;margin-left:${50 + Math.min(0, v) * 50}%;background:${v < 0 ? "var(--gold)" : "var(--accent)"}"></i></div>`,
        ]),
        [1],
    );
    h +=
        '<p class="share">Signs indicate relative direction. Reversing every sign gives the same pattern. Shared variation cannot establish a physiological mechanism.</p>';
    return h + pages(["gaps/" + s, "Check missing tests"], ["fit/" + s, methodNames.fit]);
}
function fitting(s, d) {
    const t = book.tuning.results.find((r) => r.sex === d.curves.sex && r.family === "primary");
    let h = step(
        "Step 17 · Fitting the score",
        "Learning from pairs of peers",
        "In each pair, one person died while the other was still being followed. The model adds the contributions of the measurements. We want the person who died first to receive the higher score.",
    );
    h += '<h2>One hypothetical pair</h2><p>Move the first person’s score above or below the second. Once the order is correct, the C-index gives full credit. A smooth penalty still changes as the comparison becomes clearer. That gives the fitting algorithm a direction to move.</p>';
    h += `<div class="pairdemo">
    <label for="pairgap">Earlier death’s score minus the other score</label>
    <input type="range" id="pairgap" min="-3" max="3" step="0.1" value="0">
    <div><span>Difference <strong id="gapvalue">0.0</strong></span>
    <span>Credit in C <strong id="credit">0.5</strong></span>
    <span>Penalty <strong id="pairloss">0.693</strong></span></div></div>`;
    h += `<p>The penalty is ln(1 + exp(−difference)). We minimized its weighted average, also penalizing large coefficients, sharp bends and dependence on missing readings. We then compared the fitted models by their actual C-index.</p>
    <h2>Results in ${s}</h2><p>We tested ${t.smooth.grid.length} combinations of penalties. Each of five development groups took a turn outside the fit. The full panel selected a size penalty of <b>${t.smooth.setting[0]}</b> and a bending penalty of <b>${t.smooth.setting[1]}</b>, with C = ${dec(t.smooth.c, 5)}. These choices preceded the search for a smaller panel.</p>`;
    h += table(
        ["Size penalty","Bending penalty","Development C", ...t.runs.map((_, j) => "Fold " + (j + 1))],
        book.tuning.smooth_settings.map((v, j) => [
            ...v, dec(t.smooth.grid[j], 5), ...t.runs.map((q) => dec(q.smooth[j], 5)),
        ]), [1,2,3,4,5,6,7], t.smooth.grid.indexOf(t.smooth.c),
    );
    h += '<p class="share">' + docLink("fitting", "How the penalties work") + '</p>';
    return h + pages(["groups/" + s, "Related measurements"], ["panel/" + s, methodNames.panel]);
}
function sizeStory(s, d, which) {
    const path = d.path,
        sel = path.chosen_budget,
        j = Math.min(path.curve.length, Math.max(1, Number(which) || sel)) - 1;
    const b = path.curve[j],
        row = path.development_path[j],
        target = 0.5 + 0.95 * (path.full_oof - 0.5),
        u = d.audit.budgets[j],
        a = d.audit.budgets[sel - 1];
    let h = step(
        "Step 18 · Panel size",
        "What would we lose by doing fewer tests?",
        "A coin flip already gets half the pairs right. We asked how many readings preserved 95% of the improvement above that starting point.",
    );
    h += `<div class="calc">Full panel · ${dec(path.full_oof, 4)} &nbsp; → &nbsp; Target · 0.50 + 0.95 × (${dec(path.full_oof, 4)} − 0.50) ≈ <b>${dec(target, 4)}</b></div>`;
    h += spark(
        [
            { arr: path.curve.map((r) => [r.budget, r.c]), name: "Development" },
            {
                arr: d.audit.budgets.map((r) => [r.budget, r.all.estimates.small.c]),
                name: "Internal holdout",
                dash: true,
            },
        ],
        "The dots mark the budget chosen in development. The dashed line tests those choices on the holdout. Both curves include estimated measurements. The chart precedes the final tuning of individual curves.",
        {
            points: [
                [sel, path.oof, "Chosen budget", "#11594f"],
                [sel, a.all.estimates.small.c, "Internal test"],
            ],
            xlabel: "Maximum number of distinct readings",
            ylabel: "C-index",
            low: 0.5,
            format: (x) => dec(x, 2),
            wide: true,
        },
    );
    h += `<p>We split development participants into five groups. Each time we set one aside, chose and fitted panels using the other four, then tested on the group left out. We selected ${sel} readings, then repeated the search on the whole development sample. The tests selected across the five groups can differ.</p>`;
    h += bar(
        "First budget to reach each target",
        Object.entries(path.thresholds).map(([p, n]) => [p + "% of the gain", n ?? "—"]),
    );
    h += `<h2>What changes with the budget?</h2><div class="bar"><label for="size">Up to</label><select id="size">${userOptions(
        path.curve.map((v) => [
            String(v.budget),
            v.budget + " reading" + (v.budget > 1 ? "s" : "") + (v.budget === sel ? " · chosen" : ""),
        ]),
        String(j + 1),
    )}</select></div>
 <p><b>${row.fields.length} distinct readings</b></p>${markVars(row.fields)}
 <p><b>${row.ids.length} fitted terms</b> · ${termLinks(row.ids)}</p>`;
    h += table(
        ["Evaluation", "C and 95% interval", "People", "Deaths", "Pairs"],
        [
            ["Development", dec(b.c), fmt(path.train.n), "—", "—"],
            ...[
                [u.all, "Holdout with estimates"],
                [u.measured, "All chosen readings observed"],
            ].map(([v, label]) => [label, ci(v.estimates.small), fmt(v.n), fmt(v.deaths), fmt(v.pairs)]),
        ],
        [1, 2, 3, 4],
    );
    h += `<p class="share">${pct(u.fraction_missing)} of term values were estimated in the holdout. The development C combines the five test folds. No uncertainty interval was calculated for it. Who has every test changes with the panel.</p>`;
    h += explain(
        "What the five development fits chose at this budget",
        table(
            ["Group", "Terms", "C", "All observed", "Estimated"],
            b.folds.map((r, i) => [
                i + 1,
                termLinks(r.ids),
                dec(r.c),
                fmt(r.observed),
                pct(r.estimated),
            ]),
            [2, 3, 4],
        ),
    );
    h += explain(
        "Why the search could miss a better panel",
        `<p>We looked for subsets that reproduce the full model’s ordering, then fitted each selected menu directly on survival pairs. At each budget we kept ten promising sets, tried exchanges of readings and allowed every term supported by a set. A good early candidate can crowd out a better later one. The first crossing is a property of this search and dataset.</p>${docLink("fitting", "Search and tuning details")}`,
    );
    h += explain(
        "How often each term was selected at " + sel + " readings",
        table(
            ["Term", "In five fits", "Final choice"],
            [...path.stability]
                .sort((a, b) => b.n - a.n)
                .map((r) => [metricLink(r.metric), r.n + " / 5", r.selected ? "Included" : "—"]),
            [1],
        ),
    );
    h += explain(
        "Every budget and its test results",
        table(
            [
                "Budget",
                "Actual readings",
                "Development C",
                "Gain kept",
                "Test C",
                "All observed C",
                "Observed n",
            ],
            path.curve.map((c, i) => {
                let v = d.audit.budgets[i];
                return [
                    pathLink("panel/" + s + "/" + c.budget, c.budget),
                    v.n_fields,
                    dec(c.c, 4),
                    pct(c.retained),
                    ci(v.all.estimates.small),
                    ci(v.measured.estimates.small),
                    fmt(v.measured.n),
                ];
            }),
            [1, 2, 3, 4, 5, 6],
            sel - 1,
        ),
        true,
    );
    return h + painfulLosses("panel", s) + pages(["fit/" + s, "Fitting the score"], ["bends/" + s, methodNames.bends]);
}

const short = (x, n = 6) => (x == null ? "—" : String(Number(x.toPrecision(n))).replace("-", "−"));
const repeatTurn = (d, i) => d.curves.stability.filter((row) => row.shapes[i].turns.length).length;
const waveName = (w) => period(w);
function curveDetail(s, d, i) {
    const c = d.curves,
        t = d.example.terms[i],
        sh = c.shapes[i],
        opts = c.settings[i],
        sample = evaluate(d.example, d.example.example).terms[i];
    const unit = t.unit === "ratio" ? "" : " " + tex(t.unit);
    const x = t.knots,
        dense = Array.from({ length: 161 }, (_, n) => x[0] + ((x.at(-1) - x[0]) * n) / 160);
    const lo = onScale(t, t.support[0]),
        hi = onScale(t, t.support[1]);
    const tail = (a, b) => Array.from({ length: 51 }, (_, n) => a + ((b - a) * n) / 50);
    const points = (v) => v.map((z) => [rawValue(t, z), atZ(t, z)]);
    let h = `<div class="bar"><label for="curve">Fitted term</label><select id="curve">${userOptions(
        d.example.terms.map((v, n) => [String(n + 1), v.name]),
        String(i + 1),
    )}</select></div>`;
    const turn = sh.turns
        .map((v) => (v.kind === "min" ? "Low" : "High") + " point at " + val(v.at) + unit)
        .join(" · ");
    h += spark(
        [
            { name: "Between the outer knots", arr: points(dense) },
            {
                name: "Fitted ends",
                dash: true,
                arr: [
                    ...points(tail(lo, x[0])),
                    [rawValue(t, x[0]), null],
                    ...points(tail(x.at(-1), hi)),
                ],
            },
        ],
        `${turn || "No interior turn in this fit"}. ${repeatTurn(d, i)} of 5 development refits showed a turn. The dot marks the fictional example.`,
        {
            points: [[sample.value, sample.effect, "Example"]],
            format: (n) => dec(n, 3),
            xlabel: tex(t.name) + unit,
            ylabel: "Contribution to the mortality score",
        },
    );
    const joint = t.fields.filter((k) => d.example.terms.filter((v) => v.fields.includes(k)).length > 1);
    if (joint.length)
        h += `<p>${fieldNames(joint)} also enters ${d.example.terms
            .filter((v) => v !== t && joint.some((k) => v.fields.includes(k)))
            .map((v) => metricLink(v.metric, v.name))
            .join(
                ", ",
            )}. This chart isolates one term. You cannot vary the shared reading in isolation.</p>`;
    const e = d.audit.extremes[t.metric];
    const tr = (side) => {
        const u = e[side];
        return [
            side === "low" ? "Low" : "High",
            fmt(u.n),
            fmt(u.deaths),
            fmt(u.edge_contributors),
            fmt(u.pairs),
            ci(u.edge_died_first),
            ci(u.estimates.small),
        ];
    };
    h += explain(
        "How much evidence is there at the ends?",
        `<p>The middle runs between ${val(sh.knots[0])} and ${val(sh.knots[1])}${unit}. Both people had this test measured. Others may be estimated. A value over 0.50 in the next to last column means the person at this end more often died first. The last column evaluates the entire panel.</p>` +
            table(
                [
                    "End",
                    "People",
                    "Deaths",
                    "Compared",
                    "Pairs with middle",
                    "End died first",
                    "Panel C",
                ],
                ["low", "high"].map(tr),
                [1, 2, 3, 4, 5, 6],
            ) +
            `<p>Intervals cover 95% under the survey assumptions. The comparison uses observed pairs in the internal holdout and does not adjust for the other biomarkers. ${t.metric === 7 ? "Below 90 mmHg, only " + fmt(e.example.edge_contributors) + " " + s + " contributed pairs with a peer at 110 to under 130. The fitted curve is especially uncertain there." : ""}</p>`,
        true,
    );
    h += explain(
        "How much freedom did this curve get?",
        `<p>The three development comparisons contributed ${opts.pairs.map((n) => fmt(n)).join(", ")} pairs, respectively. Each gets one third of the vote. We took the smoothest fit within one estimated standard error of the highest average. If a comparison spans fewer than two folds, we keep the shared setting.</p>` +
            table(
                [
                    "Bending penalty",
                    "Low vs middle",
                    "Middle vs middle",
                    "High vs middle",
                    "Equal average",
                    "SE of gap to best",
                ],
                c.grid.map((pen, j) => [
                    pen,
                    ...opts.by_band.map((b) => dec(b[j], 5)),
                    dec(opts.balanced[j], 5),
                    dec(opts.paired_se[j], 5),
                ]),
                [1, 2, 3, 4, 5],
                opts.chosen,
            ) +
            `<p>Smaller penalties allow sharper turns. The highlighted row is the choice. The standard error describes variation across validation folds and only guides the choice.</p>`,
    );
    return h;
}
function sharedReadings(model) {
    return Object.keys(model.fields).filter(k => model.terms.filter(t => t.fields.includes(k)).length>1);
}
function varyReading(model,key) {
    const terms = model.terms.filter(q => q.fields.includes(key));
    const typical = model.example[key];
    const make = value => {
        const x = {...model.example,[key]:value};
        if (Object.keys(conflicts(x)).length) return null;
        const contributions = terms.map(t=>evaluateTerm(t,x,model.limits));
        if (contributions.some(v=>v.error || v.outside)) return null;
        const parts=contributions.map(q=>q.effect);
        const {score,years} = evaluate(model,x);
        return {value,parts,sum:parts.reduce((a,b)=>a+b,0),score,years};
    };
    // Keep the exercise local to the fictional person's measurements. This is
    // a calculation in a fixed equation, never a confidence or reference range.
    const step = 10 ** Math.floor(Math.log10(typical/10));
    const stride = [1,2,5,10].map(x=>x*step).find(x=>x>=typical/14);
    const grid = Array.from({length:7},(_,i)=>Number(((Math.round(typical/stride)+i-3)*stride).toPrecision(8)));
    const values = [...new Set([...grid,typical])].sort((a,b)=>a-b).map(make).filter(Boolean);
    return {terms,values,typical};
}
function combinedTable(model,key) {
    const {terms,values,typical} = varyReading(model,key);
    const [label,unit]=model.fields[key];
    const fixed=[...new Set(terms.flatMap(q=>q.fields))].filter(k=>k!==key)
        .map(k=>tex(model.fields[k][0])+" "+val(model.example[k])+" "+tex(model.fields[k][1]));
    const rows=values.map(r=>[val(r.value),...r.parts.map(v=>plus(v,4)),plus(r.sum,4),plus(r.score,4),dec(r.years,1)]);
    return '<p class="sub">Held fixed · '+fixed.join(" · ")+'</p>' +
        table([tex(label)+" ("+tex(unit)+")", ...terms.map(t=>tex(t.name)), "Sum", "Whole score", "Years"], rows,
            terms.map((_,i)=>i+1).concat(terms.length+1,terms.length+2,terms.length+3),values.findIndex(r=>r.value===typical),"jointTerms");
}
function combinedInputs(model,side) {
    const options=sharedReadings(model);
    if (!options.length) return "";
    const first=(side==="men"?"waist":"sbp");
    const key=options.includes(first)?first:options[0];
    return '<h2>When one reading affects several terms</h2>'+
        '<p>Change one reading in the fictional example. The table recalculates every term that uses it. Each change in the sum carries through to the whole score. The last column converts that score to years. The highlighted row is the original example.</p>'+
        '<div class="bar"><label for="sharedReading">Reading</label><select id="sharedReading">'+
        userOptions(options.map(k=>[k,model.fields[k][0]]),key)+'</select></div>'+
        '<div id="jointCalculation" aria-live="polite">'+combinedTable(model,key)+'</div>';
}
function bends(s, d, which) {
    const t = d.example.terms,
        c = d.curves;
    const example = s === "men" ? 81 : 7,
        ix = Number(which) - 1;
    const i = t[ix]
        ? ix
        : Math.max(
              0,
              t.findIndex((q) => q.metric === example),
          );
    const turns = c.shapes.filter((sh) => sh.turns.length).length;
    let h = step(
        "Step 19 · Risk curves",
        "Can too little and too much both matter?",
        `A straight line can only reward or penalize more. We let each term bend. In ${s}, ${turns} of ${t.length} fitted terms changed direction inside the data.`,
    );
    h += `<p>We first gave all terms the same penalty for bending. Then we loosened it for one term at a time and checked the ends separately, where a reversal is easiest to miss. ${c.settings.every((a) => a.chosen === 0) ? "Every term kept the shared setting. The extra tuning changed no predictions." : "The final fit uses each term’s chosen penalty."}</p>`;
    h += curveDetail(s, d, i);
    h += table(
        ["Explore a term", "Low / high point", "Refits with a turn", "End behavior", "Penalty"],
        t.map((u, j) => {
            const sh = c.shapes[j];
            return [
                pathLink("bends/" + s + "/" + (j + 1), tex(u.name)),
                sh.turns.map((v) => (v.kind === "min" ? "min " : "max ") + val(v.at)).join(" · ") || "—",
                repeatTurn(d, j) + " / 5",
                sh.flat.map((v) => (v ? "flat" : "taper")).join(" / "),
                c.settings[j].rho,
            ];
        }),
        [2, 4],
        i,
    );
    h += combinedInputs(d.example,s);
    h += `<h2>Could we miss a real turn?</h2><p>Yes. In artificial data we know which curves make a U, which make a J and which flatten. Each experiment ran 40 times. Finding more true turns can also create false ones.</p>`;
    h += table(
        [
            "Experiment",
            "Method",
            "U detected",
            "J or second U detected",
            "False plateau turns",
            "Average C",
        ],
        Object.values(book.experiments).flatMap((row) =>
            Object.entries(row.summary[s]).map(([k, v]) => [
                (row.variant === "j" ? "J" : "Off-center U") + " · " + tex(row.label),
                { revised: "Per term", shared: "Shared", unsmoothed: "No bend penalty" }[k],
                v.u + " / 40",
                (v.j ?? v.offset_u) + " / 40",
                v.plateau_turns + " / 40",
                dec(v.mean_c),
            ]),
        ),
        [2, 3, 4, 5],
    );
    h += `<p>The simulations test a method on invented data. They cannot establish the true shape of a human relationship. ${docLink("curves", "How the tests work")}</p>`;
    return h + pages(["panel/" + s, "Panel size"], ["results/" + s, "Test the shorter equations"]);
}

const rowC = (label, a, key = "small") => [
    label,
    fmt(a.n),
    fmt(a.deaths),
    fmt(a.pairs),
    ci(a.estimates[key]),
];
const rowsC = (items) =>
    table(["People compared", "N", "Deaths", "Pairs", "C and 95% interval"], items, [1, 2, 3, 4]);
const testCI = `<p class="share">C counts a tie as half. Each person can appear in many pairs. The 95% intervals account for survey sampling and repeated participants. They treat the chosen formula as fixed, so they omit the uncertainty of the search itself.</p>`;
function results(s, d) {
    const a = d.audit,
        b = d.later,
        r = a.all,
        l = b.all,
        p = d.path.panels;
    const ratios = r.retained;
    let h = step(
        "Step 20 · Testing the clock",
        "Could the shorter list keep 95% of the gain?",
        `On the internal test it kept ${pct(ratios.fraction)} in ${s}. The 95% interval runs from ${pct(ratios.lo)} to ${pct(ratios.hi)}. ${ratios.lo>=.95?"The lower bound reaches the target.":ratios.hi<.95?"The interval falls short of the target.":"The interval includes the target."}`,
    );
    h += bar("Internal holdout · " + s, [
        ["People", fmt(r.n)],
        ["Died", fmt(r.deaths)],
        ["Comparable pairs", fmt(r.pairs)],
        ["Fully measured", fmt(a.verified.complete)],
    ]);
    h += `<p>The test outcomes were set aside during fitting. Prior knowledge of results in both test samples influenced some study choices. Independent confirmation will require new participants.</p>`;
    h += `<h2>Compare the same pairs</h2><p>Each pair shares sex, survey and age in years. One person died while the other was still under observation. The percentage ranked correctly is weighted. A coin flip gets 50%.</p>`;
    h += table(
        ["Sample", "Short C", "Full C", "Short − full", "Term values estimated"],
        [
            [a, "Internal holdout"],
            [b, "2015–18"],
        ].map(([u, name]) => [
            name +
                `<span class="sub">${fmt(u.all.n)} people · ${fmt(u.all.deaths)} deaths · ${fmt(u.all.pairs)} pairs</span>`,
            ci(u.all.estimates.small),
            ci(u.all.estimates.full),
            ci(u.all.deltas.full, "diff"),
            pct(u.coverage.small.missing_fraction),
        ]),
        [1, 2, 3, 4],
    );
    h += `<div class="spot">Gain kept = (${dec(r.estimates.small.c, 5)} − 0.50) ÷ (${dec(r.estimates.full.c, 5)} − 0.50) = <b>${pct(ratios.fraction)}</b></div>
 <p>We counted ${fmt(r.contributors)} people in at least one pair. Median follow-up was ${dec(r.median_followup, 1)} years, compared with ${dec(l.median_followup, 1)} years in the later surveys. People without even one measured candidate were excluded (${a.excluded_no_inputs} and ${b.excluded_no_inputs}).</p>`;
    h += `<p>During this comparison an estimated reading can borrow information from outside the ${p.small.fields.length} listed inputs. That gives these results a different meaning from a test of the calculator. ${pathLink("direct/" + s, "See who had every reading")}</p>`;
    h += `<h2>Were the bends worth it?</h2><p>Each alternative below uses the same test participants. The straight lines get their own coefficients. Positive differences favor the published equation. The interval for the difference is the useful comparison.</p>`;
    const others = [
        ["plain", "Straight, original units"],
        ["linear", "Straight, transformed inputs"],
        ["shared", "Shared bending penalty"],
        ["full_plain", "Full panel, straight in original units"],
        ["full_linear", "Full panel, straight after transforms"],
    ];
    h += table(
        ["Alternative", "C", "Clock − alternative", "Later C", "Later difference"],
        others.map(([key, n]) => [
            n,
            ci(r.estimates[key]),
            ci(r.deltas[key], "diff"),
            ci(l.estimates[key]),
            ci(l.deltas[key], "diff"),
        ]),
        [1, 2, 3, 4],
    );
    h +=
        testCI +
        "<p>Neither comparison with straight lines established an advantage for the curves in the internal test.</p>";
    return (
        h +
        pages(["bends/" + s, "Inspect the curves"], ["direct/" + s, viewNames.direct])
    );
}
function direct(s, d) {
    const a = d.audit,
        b = d.later,
        n = a.measured.n;
    const path = d.path;
    let h = step(
        "Step 20 · Testing the clock",
        "Who took every test?",
        n ? `We could apply the calculator to ${fmt(n)} ${s} using their own readings. These records gave ${fmt(a.measured.pairs)} comparable pairs.` :
            `We could not find a single person with all ${path.panels.small.fields.length} readings in the internal test. The result with estimates cannot tell us how well the exact calculator will work in someone who supplies every input.`,
    );
    h += rowsC([
        rowC("Internal · estimates allowed", a.all),
        rowC("Every input observed", a.measured),
        rowC("Also within fitted ranges", a.in_support),
        rowC("Later · estimates allowed", b.all),
        rowC("Later · every input observed", b.measured),
    ]);
    h += `<p>Rows use different people. Subtracting their C values would mix differences in the models with differences in who took the tests. A dash means the comparison cannot be made. ${pathLink("gaps/" + s, "See the hidden-test experiment")}</p>`;
    const check = book.participation[s].direct;
    if(check.omitted.length){
        h += `<h2>How much can we check directly?</h2><p>In development, the largest set measured together had ${check.fields.length} inputs. We kept the same coefficients and dropped only ${termLinks(check.omitted)}. We compared that sum with an estimate of the full equation in the same people.</p>`;
        h += rowsC([rowC("Measured part of the equation",check.results,"observed_sum"),rowC("Include estimated terms",check.results,"reconstructed")]);
        h += `<p>The change in C, with a 95% interval, was ${ci(check.results.deltas["reconstructed-observed_sum"],"diff")}. The partial score has no conversion to years. We still need the missing tests to evaluate the full equation.</p>`;
    }
    const ninety = path.thresholds["90"],
        short = a.budgets[ninety - 1],
        smaller = path.development_path[ninety - 1];
    h += `<h2>What if we accepted 90% in development?</h2>
 <p>The search first crossed that threshold with ${short.n_fields} readings. ${fieldNames(smaller.fields)}.</p>`;
    h += rowsC([
        rowC("Shorter list, all readings observed", short.measured),
        rowC("Shorter on shared records", a.matched_ninety, "ninety"),
        rowC("Published list on shared records", a.matched_ninety),
    ]);
    if (a.matched_ninety.pairs)
        h += `<p>On those shared pairs, the published panel minus the shorter one gave ${ci(a.matched_ninety.deltas.ninety, "diff")}. </p>`;
    h += explain(
        "A different search restricted to common tests",
        `<p>We started over using only records with all ${d.alternative.panels.full.fields.length} readings in a predetermined smaller pool. The resulting list uses ${fieldNames(d.alternative.panels.small.fields)}. It answers a different question and has its own benchmark.</p>` +
            rowsC([
                rowC("Internal · complete pool", a.common),
                rowC("Internal · selected, in range", a.common_small),
                rowC("Later · complete pool", b.common),
                rowC("Later · selected, in range", b.common_small),
            ]) +
            `<p>Among ${fmt(a.both_measured.n)} records with the entire common pool and the in-range public inputs, we could compare ${fmt(a.both_measured.pairs)} pairs. ${a.both_measured.pairs ? "Common fit minus published fit " + ci(a.both_measured.deltas.primary, "diff") + "." : ""}</p>`,
    );
    h += testCI;
    return (
        h +
        pages(["results/" + s, "Estimated comparison"], ["robust/" + s, "Sensitivity to assumptions"])
    );
}
function robustness(s, d) {
    const a = d.audit,
        b = d.later;
    let h = step(
        "Step 20 · Testing the clock",
        "What if illness is already changing the readings?",
        "A person near death may have lost weight before the exam. We repeated the test starting with people who were still alive and under observation two or five years later.",
    );
    h += rowsC([
        rowC("Original holdout", a.all),
        rowC("Observed beyond two years", a.landmark[24]),
        rowC("Observed beyond five years", a.landmark[60]),
        ...Object.entries(a.age).map(([k, v]) => rowC(k + "–" + (+k + 19) + " at exam", v)),
        rowC("At least one outer reading in the pair", a.tail_pairs),
        rowC("Outer, all observed", a.measured_tail_pairs),
        rowC("Equal weight per comparison", a.unweighted),
    ]);
    h += `<p>Excluding early deaths also changes the population. A remaining association can still reflect long-standing illness or other differences.</p>`;
    const bcountry = book.participation[s].balanced.audit;
    const original = bcountry.overall.small;
    h += "<h2>How much does each country count?</h2>";
    h += table(["Internal test", "People", "Deaths", "Pairs", "Weight", "C (95% CI)"],Object.entries(bcountry.countries)
        .sort(([a],[b])=>bcountry.shares[b]-bcountry.shares[a])
        .map(([code,r])=>[tex(code),fmt(r.n),fmt(r.deaths),fmt(r.pairs),pct(bcountry.shares[code]),ci(r.estimates.small)]),[1,2,3,4,5]);
    h += `<p>Giving each of the ${Object.keys(bcountry.countries).length} countries with comparable pairs equal weight moves C from ${dec(original.original, 4)} to ${dec(original.equal, 4)}. The paired change is ${plus(original.difference, 4)} with standard error ${dec(original.difference_se)}. This gives small patient cohorts much more influence. Only the evaluation weights change.</p>`;
    h += "<h2>What changed when we restricted training?</h2>" +
        "<p>First we held the public list and smoothing settings fixed, then refitted the curves and missing-test estimates after restricting the training records. Differences compare the full training set with each restricted fit on the same test pairs. In the separate " + pathLink("changes/" + s,"complete reruns") + " we also repeated the screening and selection.</p>";
    for (const [field, label, name] of [["refit_community","community","Excluding clinical cohorts"], ["refit_us","us","Using only US training data"]]) {
        const refit = book.participation[s][field];
        if (refit.unsupported?.length) {
            h += "<h3>" + name + "</h3><p>The reduced training sample lacks " + termLinks(refit.unsupported) + ". We cannot refit the same panel.</p>";
            continue;
        }
        const refitTable = (key) =>
            table(["Test participants", "People", "Deaths", "Pairs", "Terms estimated", "Restricted fit", "All training data", "Change (95% CI)"],
              Object.entries(refit.tests).filter(([k,r])=>r.pairs).map(([k,t])=>[
                    ({pooled:"All",complete:"All readings observed",clinical:"Clinical cohorts",community:"Other cohorts"})[k]||tex(k),
                    fmt(t.n), fmt(t.deaths), fmt(t.pairs), pct(t.estimated),
                    ci(t.estimates[label]), ci(t.estimates[key]), ci(t.deltas[key+"-"+label],"diff"),
              ]),[1,2,3,4,5,6,7]);
        h += explain(name, refitTable("all") + (refit.omitted.length ?
            "<p>Only the full fit could use " + termLinks(refit.omitted) +
            " for reconstruction. Here we hid these at evaluation too.</p>" + refitTable("same") : ""),label==="community");
    }
    h += '<p class="share">The choice of measurements already reflects all the training samples. These comparisons cannot establish performance in a new country.</p>';
    h += explain(
        "Test one survey at a time",
        rowsC(
            [a, b].flatMap((z) =>
                Object.entries(z.period).map(([code, row]) => rowC(period(code), row)),
            ),
        ) +
            `<p>Surveys differ in tests and in available follow-up. Each row uses only its own pairs.</p>`,
    );
    h += explain(
        "Change how missing readings are handled",
        table(
            ["Alternative", "C", "Published minus alternative"],
            [
                ["marginal", "Assign an average"],
                ["age_correlations", "Estimate links after accounting for age"],
                ["unprotected", "Remove missing-data penalty and reselect"],
            ].map(([k, l]) => [l, ci(a.all.estimates[k]), ci(a.all.deltas[k], "diff")]),
            [1, 2],
        ) +
            `<p>The last search picked ${fieldNames(d.sensitivity.panels.small.fields)}. ${pathLink("gaps/" + s, "What reconstruction can recover")}</p>`,
        true,
    );
    const rows = Object.values(d.tests).filter(r=>r.nonlinear).sort((a, b) => (b.nonlinear.c ?? -1) - (a.nonlinear.c ?? -1));
    h += "<h2>What if the curve could turn more than once?</h2><p>For each measurement we compared the Step 12 spline with a curve fitted using the clock’s method. Both ranked the same internal test pairs, using actual readings. The decision column includes the medical check. These comparisons played no part in selection.</p>";
    h += explain(
        "See all " + rows.length + " individual checks",
        table(
            [
                "Measurement",
                "Steps 12–13",
                "People",
                "Deaths",
                "Pairs",
                "Single turn",
                "Joint model method",
                "Adjusted p for alternative",
                "Difference",
            ],
            rows.map((r) => [
                metricLink(r.metric),
                r.survived ? "Kept" : "Out",
                fmt(r.n),
                fmt(r.deaths),
                fmt(r.pairs),
                ci(r.directional),
                ci(r.nonlinear),
                prob(r.nonlinear.q),
                ci(r.gain, "diff"),
            ]),
            [2, 3, 4, 5, 6, 7, 8],
        ),
    );
    h += testCI;
    return h + pages(["direct/" + s, "Measured records"], ["changes/" + s, viewNames.changes]);
}
function pairedEditions(s, release) {
    const prior = release[s];
    return table(
        ["Same participants", "N", "Deaths", "Pairs", "Alternative C", "Main C", "Main − alternative (95% CI)"],
        ["audit", "later"].flatMap((k) =>
            ["all", "both_measured"].map((g) => {
                const v = prior[k][g];
                return [
                    (k === "audit" ? "Internal" : "Later") +
                        (g === "all" ? " · estimates allowed" : " · all measured"),
                    fmt(v.n), fmt(v.deaths), fmt(v.pairs),
                    ci(v.estimates.prior), ci(v.estimates.current), ci(v.deltas["current-prior"], "diff"),
                ];
            }),
        ), [1, 2, 3, 4, 5, 6],
    );
}
function revisions(s) {
    const all=book.editions, now=all.current[s];
    const studies = {current:"Main study", community:"Without patient cohorts",documents:"Without uses credited to sources " + book.aside.span};
    let h = step(
        "Step 20 · Testing the clock",
        "How much do the sources matter?",
        "We repeated the entire analysis with two changes, one at a time. We removed the clinical cohorts to see how much the clock depended on patients with known illness. We also checked how much the choice of recommendations mattered.",
    );
    h += table(["Training data and source list", "Inputs", "Terms", "Internal C", "Complete records", "Later C", "Example in years"],
        Object.entries(studies).map(([key,title])=>{
            const v=all[key][s];
            return [tex(title),v.fields.length,v.ids.length,ci(v.audit.all.c),fmt(v.audit.measured.n),ci(v.later.all.c),dec(v.example.years,1)];
        }),[1,2,3,4,5,6]);
    h += "<p>These overall C-indices allow estimated readings. Complete records count people in the internal test who supplied every reading. The ages use the same fictional person and the age scale learned for each fit.</p>";
    const descriptions={
        community:"We excluded patient cohorts from both training and testing. The remaining studies still include people with health conditions.",
        documents:"We set aside support from "+pathLink("step-9/added",book.aside.sources.length + " of the " + book.counts.documents + " sources")+". We used only the documented recommendations. We didn’t search the other sources again.",
    };
    h+="<p>Each comparison below uses identical participants and survival pairs for the two fits. Positive differences favor the main study. A dash means we couldn’t estimate that result.</p>";
    for(const key of Object.keys(descriptions)){
        const rec=all[key], other=rec[s];
        h+="<h2>"+studies[key]+"</h2><p>"+descriptions[key]+"</p>";
        const change=(x,y)=>x.every(f=>y.includes(f)) ? "None" : fieldNames(x.filter(f=>!y.includes(f)));
        h+="<p><b>Only in the main equation</b> · "+ change(now.fields,other.fields) +
            "<br><b>Only in the alternative</b> · "+change(other.fields,now.fields)+"</p>";
        h+=pairedEditions(s,rec.paired);
    }
    return h + "<p>"+docLink("sensitivity","Which measurements changed?")+"</p>" +
        pages(["robust/" + s, "Other checks"], ["years/" + s, "Calculate an example"]);
}
function exampleStep(t, values, r) {
    const [a, b, c] = t.fields.map((k) => values[k]);
    const label = t.name + " · " + t.unit;
    const expressions = {
        absi: `(${a} ÷ 100) ÷ ((${b} ÷ (${c} ÷ 100)²)^(2/3) × √(${c} ÷ 100))`,
        conicity: `(${a} ÷ 100) ÷ (0.109 × √(100 × ${b} ÷ ${c}))`,
        gnri: `14.89 × ${a} + 41.7 × min(1, ${b} ÷ (${c} − 100 − (${c} − 150) ÷ ${t.divisor}))`,
        bmi: `${a} ÷ (${b} ÷ 100)²`,
        sum: `${a} + ${b}`,
        difference: `${a} − ${b}`,
        ratio10: `10 × ${a} ÷ ${b}`,
        ratio100: `100 × ${a} ÷ ${b}`,
        corrected_ca: `${a} + 0.8 × (4 − ${b})`,
        wwi: `${a} ÷ √${b}`,
        ratio: `${a} ÷ ${b}`,
        acr: `100 × ${a} ÷ ${b}`,
        arm: `${a} − π × ${b} ÷ 10`,
        tyg: `ln(${a} × ${b} ÷ 2)`,
        tyg_waist: `${a} × ln(${b} × ${c} ÷ 2)`,
        lap: `${a > t.offset ? "("+a+" − "+t.offset+")" : "1"} × 0.01129 × ${b}`,
    };
    const intro = (expressions[t.op] ? expressions[t.op] + " = " : "") + short(r.value, 10);
    const z = r.z,
        left = t.knots[0],
        last = t.knots.length - 1,
        right = t.knots[last];
    const input = t.log ? "ln(" + short(r.value, 10) + ")" : short(r.value, 10);
    let line = `<p>${tex(label)} · ${intro}</p><p>Standardize the reading using the fitted center and scale${t.log ? ", after taking the natural logarithm" : ""}.</p>
 <p class="math">z = (${input} − (${short(t.center, 10)})) ÷ ${short(t.scale, 10)} = ${short(z, 10)}</p>`;
    if (z < left || z > right) {
        const j = z < left ? 0 : last;
        line += `<p>The reading is beyond the ${j === 0 ? "first" : "last"} knot. We continue from the contribution at that knot. The hyperbolic tangent approaches one, so the extra contribution is bounded.</p>
  <p class="math">${short(t.heights[j], 10)} + ${short(t.outward[j === 0 ? 0 : 1], 10)} × ${t.taper} × tanh(|z − (${short(t.knots[j], 10)})| ÷ ${t.taper}) = <b>${plus(r.effect, 8)}</b></p>`;
    } else {
        let i = 0;
        while (i < last - 1 && z >= t.knots[i + 1]) i++;
        const [a, b, c, d] = t.pieces[i],
            sec = t.knots[i];
        line += `<p>This falls between ${short(sec, 9)} and ${short(t.knots[i + 1], 9)}. Measure from the left end of this piece, then evaluate the cubic for that interval.</p>
  <p class="math">x = z − (${short(sec, 10)}) = ${short(z - sec, 10)}</p>
  <p class="math">${short(a, 10)} x³ + (${short(b, 10)}) x² + (${short(c, 10)}) x + (${short(d, 10)}) = <b>${plus(r.effect, 8)}</b></p>`;
    }
    return line;
}
function ageExample(s, d, which) {
    const m = d.example,
        profile = m.example,
        result = evaluate(m, profile),
        S = result.score;
    let h = step(
        "Step 21 · From a score to years",
        "Follow one person through the equation",
        `Our fictional example gives ${dec(result.years, 1)} years. You can check every contribution below, or ${further(book.latest + "#example/" + s, "open this example in the live calculator")} and change a reading.`,
    );
    const terms = m.terms;
    const inputs = Object.keys(m.groups).flatMap((k) => m.groups[k]);
    h += table(
        ["Reading", "Value", "Unit", "Feeds"],
        inputs.map((k) => [
            fieldName(k),
            val(profile[k]),
            tex(m.fields[k][1]),
            terms
                .filter((t) => t.fields.includes(k))
                .map((q) => tex(q.name))
                .join(" · "),
        ]),
        [1],
    );
    h += `<h2>Add the ${terms.length} contributions</h2><p>Each input enters a fitted curve, alone or in a ratio. Every curve returns a number on the same score scale. A larger sum predicts earlier death among peers. It has no units.</p>`;
    const ix = Number(which) - 1,
        i = terms[ix] ? ix : Math.max(0, terms.findIndex((v) => v.op === "acr"));
    let sum = 0;
    h += table(
        ["Choose a calculation", "Curve input", "Contribution", "Running sum"],
        terms.map((t, k) => {
            const u = result.terms[k];
            sum += u.effect;
            return [
                pathLink("years/" + s + "/" + (k + 1), tex(t.name)),
                short(u.value, 7) + " " + tex(t.unit),
                plus(u.effect, 7),
                plus(sum, 7),
            ];
        }),
        [1, 2, 3],
        i,
    );
    h += `<div id="derivation" class="callout"><div class="bar"><label for="work">Show the arithmetic</label><select id="work">${userOptions(
        terms.map((t, k) => [String(k + 1), t.name]),
        String(i + 1),
    )}</select></div>${exampleStep(terms[i], profile, result.terms[i])}
 <p>${pathLink("bends/" + s + "/" + (i + 1), "View this curve")} · ${docLink(s, "Every coefficient and knot")}</p></div>`;
    const scale = m.scale,
        j = S * scale.ticks_per_score - scale.first_tick,
        n = Math.floor(j),
        frac = j - n;
    h += `<h2>Read the scale between two marks</h2>
 <p>The total, <b>${dec(S, 9)}</b>, falls between two entries in the published scale. We take the same fraction of the distance between their ages.</p>`;
    h += table(
        ["", "Mortality score", "Reference years"],
        [
            [0, "Below"],
            [1, "Above"],
        ].map(([k, word]) => [
            word,
            dec((n + k + scale.first_tick) / scale.ticks_per_score, 5),
            dec(scale.years[n + k], 7),
        ]),
        [1, 2],
    );
    h += `<p class="math">${dec(scale.years[n], 7)} + ${dec(frac, 7)} × (${dec(scale.years[n + 1], 7)} − ${dec(scale.years[n], 7)}) = <strong>${dec(result.years, 5)} years</strong></p>
 <p>We rounded numbers for display. This lookup has no place for the person’s age. ${docLink("years", "How we chose the scale")}</p>`;
    return (
        h + pages(["changes/" + s, "Check the sources"], ["distribution/" + s, "Build the scale itself"])
    );
}
function distribution(s, d) {
    const r = d.reference,
        q = r.synthetic,
        a = r.annual;
    let h = step(
        "Step 21 · Reference years",
        "Why doesn’t the typical 20-year-old score 20?",
        `A score can be typical at several ages. Instead of picking one of them, give each adult year equal weight. Start at 18 and add the share at each age with a lower score.`,
    );
    h += `<p>For the ${pathLink("years/" + s, "fictional example")}, ${pct(a[0].synthetic_fraction)} of the age-18 reference has a lower score. So the first group adds ${dec(a[0].synthetic_fraction, 4)} years. Add up the other 61 groups and a projected part for ages 80 and over.</p>`;
    h += spark(
        [{ name: "Fraction below example", arr: a.map((v) => [v.age, v.synthetic_fraction]) }],
        "Each age contributes between zero and one year.",
        {
            low: 0,
            high: 1,
            xlabel: "Age at examination",
            ylabel: "Share with a lower score than the example",
            format: (v) => pct(v, 0),
            legend: false,
        },
    );
    h += `<p class="math">18 + ${dec(q.observed_years, 5)} + ${dec(q.projected_years, 5)} = <b>${dec(q.total, 5)} years</b></p><p>The calculator interpolates a fine table of these sums. Here that changes the answer by ${short(Math.abs(q.published - q.total), 3)} years. A lower score than the median at 18 can still outrank some people in older groups.</p>`;
    let running = 18;
    h += explain(
        "Add up the 62 age groups yourself",
        table(
            ["Age", "People", "All inputs", "Share below", "Running years"],
            a.map((v) => [
                v.age,
                fmt(v.n),
                fmt(v.complete),
                dec(v.synthetic_fraction, 7),
                dec((running += v.synthetic_fraction), 7),
            ]),
            [0, 1, 2, 3, 4],
        ) +
            `<p>Add ${dec(q.projected_years, 7)} for the projected ages. The age-group shares use survey weights and allow 1,024 possible completions for missing measurements. The participant count is unchanged.</p>`,
    );
    h += `<h2>What the clock gives people of each age</h2><p>At age 20 the typical reading is <b>${dec(a[2].median, 1)}</b> years. Many older people score lower than a typical young adult. Those fractions add up even at age 20.</p>`;
    h += spark(
        [
            { name: "Median", arr: a.map((v) => [v.age, v.median]) },
            { name: "25th percentile", arr: a.map((v) => [v.age, v.q25]), color: "#839daa" },
            { name: "75th percentile", arr: a.map((v) => [v.age, v.q75]), color: "#839daa" },
            {
                name: "Calendar age",
                arr: [
                    [18, 18],
                    [79, 79],
                ],
                dash: true,
                color: "#b56939",
            },
        ],
        "The middle half of individual results is much wider than the uncertainty in the median. The table distinguishes them.",
        {
            xlabel: "Age at examination",
            ylabel: "Biological age in reference years",
            format: (x) => dec(x, 1),
        },
    );
    h += `<p>These individual results use one estimated score when inputs are missing. The reference scale uses a spread of possible scores. Among ${fmt(r.n)} ${s}, ${fmt(r.complete)} had all required inputs. This is a cross-sectional comparison. It cannot show any one person’s trajectory.</p>`;
    if (s === "women") {
        const { positive, negative } = book.pregnancy;
        h += `<p><strong>Unsuitable during pregnancy.</strong> In the US surveys from 1999 to 2018 at ages 20–44, the median reading was ${dec(positive.median, 1)} years during pregnancy and ${dec(negative.median, 1)} outside pregnancy. Both groups had missing tests. ${docLink("interpretation", "What affected these readings?")}</p>`;
    }
    h += explain(
        "Year by year, including uncertainty",
        table(
            [
                "Age",
                "People",
                "Estimated terms",
                "Median age",
                "95% interval for median",
                "Middle half of people",
                "Below 20",
                "Above 80",
            ],
            a.map((v) => [
                v.age,
                fmt(v.n),
                pct(v.missing_term_fraction),
                dec(v.median, 2),
                dec(v.lo, 2) + " to " + dec(v.hi, 2),
                dec(v.q25, 1) + " to " + dec(v.q75, 1),
                pct(v.below_20),
                pct(v.over_80),
            ]),
            [0, 1, 2, 3, 4, 5, 6, 7],
        ) +
            `<p>We resampled survey clusters 2,000 times. These intervals keep the fitted mortality equation and the simulated completions fixed.</p>`,
    );
    return h + pages(["years/" + s, "Example formula"], ["recovery/" + s, edNames.recovery]);
}
function recovery(s, d) {
    const r = d.reference,
        rows = Object.values(r.recovery);
    let h = step(
        "Step 21 · Missing readings in the reference",
        "What goes wrong if you guess once?",
        `A good single guess often lands near the middle. Guessing once for everyone can make the reference look too uniform and leave extreme scores looking rarer than they really are.`,
    );
    h += `<p>We borrowed actual patterns of missing tests from development participants of the same age and sex. ${rows[0].partial ? "We could check only part of the calculation because no one supplied all the readings together." : "We could test the complete panel in people with all the readings measured."}</p>
 <p>First we predicted one score. Then we simulated possible readings using other tests. Finally we used age and the other tests together. We accounted for differences between surveys when learning the age patterns. A real user enters every reading, with no age input.</p>`;
    const nm = (v) => (v.omitted.length ? "Without " + termLinks(v.omitted) : "All selected terms");
    h += table(
        ["Panel", "People", "Hidden", "One guess", "Draws", "Age-informed draws"],
        rows.map((v) => [
            nm(v),
            fmt(v.n),
            pct(v.hidden_fraction),
            ...["original", "basic", "corrected"].map((k) => dec(v[k].mae, 3)),
        ]),
        [1, 2, 3, 4, 5],
    );
    h += `<p class="share">Average absolute error in the years contributed by the represented age groups. Smaller is better. We repeated the test with 32 missingness patterns, 128 completions per person and 100 score thresholds. The error concerns the reference scale. There is no known true age for an individual to compare against.</p>`;
    h += explain(
        "What happens when we include the projection?",
        table(
            ["Panel", "One guess", "Draws", "Age-informed draws"],
            rows.map((v) => [
                nm(v),
                ...["original", "basic", "corrected"].map((k) => dec(v[k].projected_mae, 3)),
            ]),
            [1, 2, 3],
        ) +
            `<p>Absolute error in projected years at ${rows[0].partial ? "the 99.5th percentile of the partial development score" : "the score the point method labels 100 years"}. At high scores a small change in the fitted slope can shift the answer by several years.</p>`,
        true,
    );
    const old = r.point_reference;
    h += `<h2>How much does the reference change a reading?</h2><p>Hold the personal score fixed. Changing the reference from one guess to the age-informed distribution moved results by a median of ${dec(old.median_absolute_change, 2)} years in absolute value.</p>`;
    h += table(
        ["Single estimate", "Score held fixed", "Multiple draws", "Change", "95% interval of change"],
        old.readings.map((v) => [
            v.before,
            dec(v.score, 5),
            dec(v.after, 2),
            plus(v.after - v.before, 2),
            v.change_interval.map((a) => plus(a, 2)).join(" to "),
        ]),
        [0, 1, 2, 3, 4],
    );
    h += `<p class="share">Both calculations keep the equation and the mortality score fixed. Only the treatment of missing measurements in the reference population changes.</p>`;
    return h + pages(["distribution/" + s, "Age groups"], ["projection/" + s, "Past age 79"]);
}
function projection(s, d) {
    const r = d.reference,
        S = r.sensitivity;
    let h = step(
        "Step 21 · Older ages",
        "Why the clock can go past 80",
        `If the last reference age were 79, the most we could add to 18 would be 62. Even the highest scores would stop at 80. Continuing beyond that point requires an assumption.`,
    );
    h += `<p>From ages 55 to 79 the median score rose by ${dec(r.slope, 5)} per year in ${s} (95% interval ${r.slope_interval.map((x) => dec(x, 5)).join("–")}). We shifted the distributions at 70–79 forward to age 80, then continued at this speed, holding the spread constant.</p>
 <p>Suppose a reference score at 80 is 0.10 below yours. At that speed it would take ${dec(0.1 / r.slope, 2)} years to catch up. A score already higher than yours adds zero. Average these extra years across the age-80 distribution.</p>`;
    h += table(
        ["Score", "From ages 18–79", "From projection", "18 + both"],
        r.worked_examples.map((v) => [
            dec(v.score, 1),
            dec(v.observed_years, 4),
            dec(v.projected_years, 4),
            dec(v.total, 4),
        ]),
        [0, 1, 2, 3],
    );
    h += `<h2>Change the assumption</h2><p>For score 2.0, using half the slope gives ${dec(S.half_slope.years.at(-1), 1)} years. A slope 50% steeper gives ${dec(S.one_and_half_slope.years.at(-1), 1)}. The gap shows how much the answer can depend on the projection.</p>`;
    h += table(
        ["Score", "Published years", "Half speed", "1.5× speed", "Fit from 50", "Fit from 65"],
        S.scores.map((v, i) => [
            v,
            dec(S.published[i], 2),
            ...["half_slope", "one_and_half_slope", "start_at_50", "start_at_65"].map((k) =>
                dec(S[k].years[i], 2),
            ),
        ]),
        [0, 1, 2, 3, 4, 5],
    );
    h += `<h2>Check the edges separately</h2><p>Examination ages 18–19 help define the reference. Ages 80–89 with usable age information did not set its slope. These checks include inferred values. Only the final column requires a full panel within the development ranges.</p>`;
    h += table(
        ["Exam age", "People", "Deaths", "Median years", "Score C", "In-range n", "In-range C"],
        [
            ["young", "18–19"],
            ["older", "80–89"],
            ["early80s", "80–84"],
            ["late80s", "85–89"],
        ].map(([key, name]) => {
            const v = r.checks[key];
            return [
                name,
                fmt(v.n),
                fmt(v.survival.deaths),
                dec(v.median, 1),
                ci(v.survival.estimates.score),
                fmt(v.complete_in_range),
                ci(v.supported_survival.estimates.score),
            ];
        }),
        [1, 2, 3, 4, 5, 6],
    );
    h += `<p>At 18–19, ${pct(r.checks.young.over_80)} scored above 80 years. The interval for ranking includes chance at these ages. ${docLink("interpretation", "See which readings contributed")}</p>
 <p>The rankings cannot establish that someone aged 85 has an accurately calibrated reading of 85. Neither the ranking nor the scale tells us how many years someone will live or gain by changing an input.</p>
 <p>${docLink("scale", "Equations and assumptions")} · ${docLink("reproduce", "Technical appendix")} · ${further(book.latest, "Use the calculator")}</p>`;
    return h + pages(["recovery/" + s, "Check the correction"], ["inventory", "Back to the inventory"]);
}
