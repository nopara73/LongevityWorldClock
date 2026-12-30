"use strict";
const el = (id) => document.getElementById(id);
const study = JSON.parse(el("data").textContent);
const [men, women, n] = study.counts.at(-1);
el("stats").innerHTML =
    `<span><b>${n}</b> finalists</span><span><b>${men}</b> men</span><span><b>${women}</b> women</span>`;
const mode = { subset: "in", scale: "wide" };
const esc = (s) =>
    String(s)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;");
const fmt = (x) =>
    Number(x.toPrecision(4)).toLocaleString("en-US", {
        maximumSignificantDigits: 4,
    });
const range = ([a, b]) => (fmt(a) === fmt(b) ? fmt(a) : fmt(a) + "–" + fmt(b));
const normalize = (s) =>
    s
        .normalize("NFKD")
        .toLowerCase()
        .replace(/[^a-z0-9]+/g, "");
const stage = (a) =>
    a.stage === 15
        ? "Retained"
        : a.stage === 13
          ? a.review === "unavailable" ? "13 · Unstable fit" : "13 · Conflict"
          : a.stage === 14
            ? "14 · " +
              {
                  untested: "No repeat test",
                  inputs: "Input failed",
                  below: "No improvement",
                  insufficient: "Inconclusive",
              }[a.decision]
            : a.stage === 11
              ? "11 · No data"
              : "12 · Insufficient evidence";
const aliases = {
    53: "strength grip",
    85: "blood sugar",
    106: "rdw rdv",
    1125: "hscrp inflammation",
    87: "a1c HbA1c",
    81: "fev1",
    84: "PEF",
    82: "FVC",
    123: "albumin",
    31: "whtr",
    1226: "cholesterol ratio",
    9: "RHR pulse",
    94: "HDL",
    125: "GGT",
    121: "ALP",
    6603: "HOMA IR",
};
const glossary = {
    aligned: "Agreement",
    silent: "No applicable advice",
    unconfirmed: "Preference alone",
    opposite: "Conflict",
    unavailable: "No stable curve",
};
function sources(items) {
    const printed = new Set();
    return items.map(row => {
        const fact = printed.has(row.fact) ? "" : row.fact;
        printed.add(row.fact);
        const [first, again] = row.accepted;
        const repeat = first === again ? "" : " · Repeat differed";
        const status = row.used ? " · Used" : first ? "" : " · Not applied";
        const where = row.locator.replace(/ · excerpt \d+$/, "");
        return '<div class="source"><small>' + esc(study.kinds[row.kind].split(" including ")[0]) +
            status + repeat + '</small><p>' + esc(fact) +
            (row.scope ? ' ' + esc(row.scope) : '') +
            '</p><a target="_blank" rel="noreferrer" href="' + esc(row.url) + '">Source ' +
            row.source + ' · ' + esc(where) + ' ↗</a></div>';
    }).join("");
}
function explain(a) {
    if (a.stage === 11) return "";
    const evidence = a.evidence || [];
    const cited = evidence.filter(row => row.focus);
    let s = '<p>' + esc(a.reason) + '</p>';
    if (a.repeat) s += '<p><b>Independent repeat · ' + glossary[a.repeat] + '</b></p>';
    if (cited.length) s += '<div class="citations">' + cited.map(row => '<a target="_blank" rel="noreferrer" href="' + esc(row.url) +
        '">Source ' + row.source + ' · ' + esc(row.locator.replace(/ · excerpt \d+$/, "")) + ' ↗</a>').join("") + '</div>';
    if (a.checks) {
        s += '<div class="checks"><b>One input at a time</b><small>Profiles where some change in the indicated direction could improve the score despite a conflict. These are possible changes, not recorded events.</small>';
        for (const p of a.checks) {
            s += '<div class="check"><div><b>' + esc(p.name) + '</b><span class="amount">' +
                p.conflicts.toLocaleString("en-US") + ' / ' + p.n.toLocaleString("en-US") + '</span></div>' +
                '<div class="' + (p.conflicts ? 'warn' : '') + '">' + esc(p.summary) + '</div>';
            if (p.evidence.length) s += '<details class="more"><summary>Sources for this input</summary>' +
                sources(p.evidence) + '</details>';
            s += '</div>';
        }
        s += '<p>Combination alone · ' + glossary[a.whole] + '</p></div>';
    }
    const direct = evidence.filter(row => !row.ingredient);
    if (direct.length) s += '<details class="more"><summary>Sources for the ' +
        (a.checks ? 'combination' : 'measurement') + ' (' + direct.length + ')</summary>' + sources(direct) + '</details>';
    if (a.q != null)
        s += '<p>Step 12 · adjusted p = ' + fmt(a.q) + (a.flagged ? ' · ' +
            a.flagged.toLocaleString("en-US") + ' assay codes omitted from the fit' : '') + '</p>';
    if (a.decision)
        s += '<p>Step 14 · ' + (a.repeatQ != null ? fmt(a.pairs) + ' pairs · adjusted p = ' + fmt(a.repeatQ) : 'No comparable retest') +
        (a.parts.length ? '<br>Inputs · ' + esc(a.parts.join(', ')) : '') +
        (a.blocked.length ? '<br>Failed inputs · ' + esc(a.blocked.join(', ')) : '') + '</p>';
    const heading = a.stage === 12 ? "Why it fell out" : glossary[a.review] + (a.repeat ? " · readings differed" : "") + " · Evidence";
    return '<details><summary>' + heading + '</summary>' + s + '</details>';
}

function panel(a, sex) {
    const info =
        a.capacity && a.best && a.best[1] > a.best[0] ? "Plateau" : "Minimum";
    const value = a.best
        ? info === "Plateau"
            ? (a.capacity === 1 ? "≥ " : "≤ ") +
              fmt(a.best[a.capacity === 1 ? 0 : 1])
            : range(a.best)
        : "";
    return `<section class="panel ${sex ? "women" : ""}" data-sex="${sex}">
 <div class="caption"><h3 class="sex">${sex ? "Women" : "Men"}</h3><span class="tag ${a.stage === 15 ? "" : a.stage === 13 ? "out" : "mid"}">${stage(a)}</span></div>
 ${
     a.gap
         ? '<p class="gap">' + esc(a.gap) + "</p>"
         : `<div class="graph"></div>
 <div class="caption"><b>${info} · ${value}</b><span>${a.n.toLocaleString("en-US")} readings · ${a.month} mo</span></div>`
 }
 ${explain(a)}</section>`;
}
function card(r, group) {
    return `<article id="m${r.k}"><div class="title"><h2><a href="#m${r.k}">${esc(r.name)}</a></h2><span class="unit">${esc(r.unit)}${r.k === 1125 ? " · log scale" : ""}</span></div><div class="pair">${r.sexes.map((a, i) => (group && group !== i + 1 ? "" : panel(a, i))).join("")}</div></article>`;
}
function bound(a, x) {
    let l = 0,
        h = a.x.length - 1;
    while (h - l > 1) {
        const i = (l + h) >> 1;
        if (a.x[i] > x) h = i;
        else l = i;
    }
    const f = (x - a.x[l]) / (a.x[h] - a.x[l]);
    return ["before", "after"].map((k) => a[k][l] + (a[k][h] - a[k][l]) * f);
}
function plot(g, r, a) {
    const W = Math.max(270, g.clientWidth),
        H = W > 650 ? 300 : 235;
    const pad = 43,
        right = W - 12,
        bottom = H - 34,
        top = 19;
    const ticks = W < 420 ? 4 : 6;
    let [lo, hi] = r[mode.scale] || r.measured;
    if (mode.scale === "detail" && !r.detail) {
        const [l, h] = a.limit,
            c = a.best[0];
        [lo, hi] = [
            Math.max(l, c - (h - l) * 0.2),
            Math.min(h, c + (h - l) * 0.2),
        ];
    }
    if (!(hi > lo)) [lo, hi] = r.measured;
    const log = r.k === 1125;
    // A linear scale can hide all variation when a few observations span orders of magnitude.
    const nonzero = a.best.filter((v) => v > 0),
        unit = nonzero[0] || a.limit[1] / 50;
    const skew = !log && lo >= 0 && hi / unit > 35 && mode.scale !== "detail";
    const TX = log ? Math.log10 : skew ? (x) => Math.asinh(x / unit) : (x) => x;
    const IX = log
        ? (x) => 10 ** x
        : skew
          ? (x) => Math.sinh(x) * unit
          : (x) => x;
    const p = TX(lo),
        q = TX(hi),
        X = (x) => pad + ((TX(x) - p) / (q - p)) * (right - pad);
    const left = Math.max(lo, a.x[0]),
        end = Math.min(hi, a.x.at(-1));
    const ix = a.x
        .map((x, i) => i)
        .filter((i) => a.x[i] > left && a.x[i] < end);
    const xs = [left, ...ix.map((i) => a.x[i]), end];
    const data = [
        bound(a, left),
        ...ix.map((i) => [a.before[i], a.after[i]]),
        bound(a, end),
    ];
    const min = Math.min(0, ...data.flat()),
        max = Math.max(0.00001, ...data.flat());
    const Y = (y) => bottom - ((y - min) / (max - min)) * (bottom - top - 6);
    const box = (l, h) =>
        h > l
            ? `<rect x="${X(l)}" y="${top}" width="${X(h) - X(l)}" height="${bottom - top}" fill="#f0f4f3"/>`
            : "";
    const [l, h] = a.limit;
    let out = box(lo, Math.min(hi, l)) + box(Math.max(lo, h), hi);
    const line = (x, y, z, t, d = "") =>
        `<line x1="${x}" x2="${z}" y1="${y}" y2="${t}" stroke="#d4e0df" ${d}/>`;
    const label = (x, y, txt, anchor = "middle") =>
        `<text x="${x}" y="${y}" text-anchor="${anchor}" fill="#516873">${txt}</text>`;
    const tick = (v) =>
        Math.abs(v) < 1e-8
            ? "0"
            : Math.abs(v) >= 10000
              ? Number((v / 1000).toPrecision(2)) + "k"
              : Number(v.toPrecision(3)).toString();
    for (let i = 0; i <= 3; i++) {
        const v = min + ((max - min) * i) / 3;
        out +=
            line(pad, Y(v), right, Y(v)) +
            label(pad - 7, Y(v) + 4, tick(v), "end");
    }
    if (min < 0) out += line(pad, Y(0), right, Y(0));
    for (let i = 0; i < ticks; i++) {
        let z = IX(p + ((q - p) * i) / (ticks - 1));
        if (log && i !== ticks - 1 && i) z = 10 ** Math.round(Math.log10(z));
        out += label(
            X(z),
            bottom + 20,
            tick(z),
            !i ? "start" : i === ticks - 1 ? "end" : "middle",
        );
    }
    if (skew) out += label(right, 13, "compressed x scale", "end");
    for (let j = 0; j < 2; j++) {
        const color = j ? "var(--accent)" : "var(--old)";
        let path = "",
            dash;
        const commit = () => {
            if (path)
                out += `<path d="${path}" fill="none" stroke="${color}" stroke-width="${j ? 2.65 : 1.85}" stroke-linejoin="round" ${dash ? 'stroke-dasharray="5 4"' : ""}/>`;
        };
        for (let i = 1; i < xs.length; i++) {
            const t = (xs[i - 1] + xs[i]) * 0.5,
                external = t < l || t > h;
            if (external !== dash) {
                commit();
                dash = external;
                path =
                    "M" +
                    X(xs[i - 1]).toFixed(2) +
                    "," +
                    Y(data[i - 1][j]).toFixed(2);
            }
            path += "L" + X(xs[i]).toFixed(2) + "," + Y(data[i][j]).toFixed(2);
        }
        commit();
    }
    for (const v of new Set(a.best))
        if (v >= lo && v <= hi)
            out += `<circle cx="${X(v)}" cy="${Y(0)}" r="4.2" fill="var(--accent)" stroke="white" stroke-width="1.5"/>`;
    g.innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(r.name)}. Before and after. Horizontal axis in ${esc(r.unit)}, vertical in relative score months."><title>Change in score relative to the minimum, in months</title>${out}<line stroke="#486676" stroke-dasharray="2 3" y1="${top}" y2="${bottom}" visibility="hidden"/></svg><div class="tooltip" hidden></div>`;
    const bar = g.querySelector("svg").lastElementChild,
        tip = g.querySelector(".tooltip");
    g.onpointerleave = () => {
        bar.setAttribute("visibility", "hidden");
        tip.hidden = true;
    };
    g.onpointermove = g.onpointerdown = (e) => {
        const pos = e.clientX - g.getBoundingClientRect().left;
        const v = IX(p + ((pos - pad) / (right - pad)) * (q - p));
        if (v < left || v > end) {
            g.onpointerleave();
            return;
        }
        const [b, c] = bound(a, v);
        bar.setAttribute("x1", pos);
        bar.setAttribute("x2", pos);
        bar.setAttribute("visibility", "visible");
        tip.innerHTML = `<b>${fmt(v)} ${esc(r.unit)}</b>${v < l || v > h ? "<br>Extrapolated" : ""}<br>Before &nbsp; ${fmt(b)}<br>After &nbsp; ${fmt(c)}`;
        tip.hidden = false;
        tip.style.left =
            Math.max(
                0,
                Math.min(
                    W - tip.offsetWidth,
                    pos > W * 0.55 ? pos - tip.offsetWidth - 12 : pos + 12,
                ),
            ) + "px";
    };
}

const index = new Map(study.items.map((r) => [r.k, r]));
let observer;
function draw(a) {
    const r = index.get(Number(a.id.slice(1)));
    for (const p of a.querySelectorAll(".panel")) {
        const g = p.querySelector(".graph");
        if (g) plot(g, r, r.sexes[Number(p.dataset.sex)]);
    }
}
function display() {
    const sex = Number(el("group").value),
        term = normalize(el("search").value);
    const items = study.items.filter((r) => {
        const subset = sex ? [r.sexes[sex - 1]] : r.sexes;
        const yes = subset.some((a) => a.stage === 15);
        const change = subset.some(
            (a) =>
                a.prior ||
                study.newly.some(([k, s]) => k === r.k && r.sexes[s - 1] === a),
        );
        const recommended = subset.some(a => a.stage >= 14);
        const conflict = subset.some(a => a.review === "opposite");
        const eligible =
            mode.subset === "all" ||
            (mode.subset === "linked" && subset.some(a => a.stage >= 12)) ||
            (mode.subset === "in" && yes) ||
            (mode.subset === "kept" && recommended) ||
            (mode.subset === "association" && subset.some(a=>a.stage>=13)) ||
            (mode.subset === "conflicts" && conflict) ||
            (mode.subset === "combined" && subset.some(a => a.checks)) ||
            (mode.subset === "inputs" && subset.some(a => a.checks && a.whole !== "opposite" && a.review === "opposite")) ||
            (mode.subset === "out" && !yes) ||
            (mode.subset === "change" && change);
        return (
            eligible &&
            normalize(r.name + " " + (aliases[r.k] || "") + " " + r.k).includes(
                term,
            )
        );
    });
    for (const k in mode)
        for (const b of el(k).querySelectorAll("button"))
            b.setAttribute("aria-pressed", String(mode[k] === b.value));
    el("pool").value = mode.subset;
    el("count").textContent =
        items.length + " biomarker" + (items.length === 1 ? "" : "s");
    el("empty").hidden = items.length !== 0;
    el("charts").innerHTML = items.map((r) => card(r, sex)).join("");
    if (observer) observer.disconnect();
    observer = new IntersectionObserver(
        (records) => {
            for (const e of records)
                if (e.isIntersecting) {
                    draw(e.target);
                    observer.unobserve(e.target);
                }
        },
        { rootMargin: "640px" },
    );
    for (const a of document.querySelectorAll("article")) observer.observe(a);
}
function focusCard() {
    const route = {"#step-11/kept":"linked","#step-12/kept":"association","#step-13/kept":"kept","#step-13/conflicts":"conflicts","#step-13/combined":"combined","#step-13/inputs":"inputs","#step-14/kept":"in"}[location.hash];
    if(route) {
        mode.subset = route;
        el("search").value="";
        el("group").value=0;
        display();
        return;
    }
    if (!/^#m\d+$/.test(location.hash)) return;
    const id = location.hash.slice(1);
    if (!el(id) || Number(el("group").value)) {
        mode.subset = "all";
        el("search").value = "";
        el("group").value = "0";
        display();
    }
    if (el(id)) {
        draw(el(id));
        for(const d of el(id).querySelectorAll(".panel > details")) d.open=true;
        el(id).scrollIntoView();
    }
}
function refresh() {
    const pos = document.querySelector(".controls").offsetTop;
    if (scrollY > pos) scrollTo(0, pos);
    history.replaceState(null, "", location.pathname + location.search);
    display();
}
for (const id in mode)
    el(id).onclick = (e) => {
        if (e.target.tagName !== "BUTTON") return;
        if (id === "scale") {
            mode.scale = e.target.value;
            for (const b of el(id).querySelectorAll("button"))
                b.setAttribute("aria-pressed", String(mode.scale === b.value));
            for (const a of document.querySelectorAll("article"))
                if (a.querySelector("svg")) draw(a);
        } else {
            mode[id] = e.target.value;
            refresh();
        }
    };
el("pool").onchange = () => {mode.subset = el("pool").value;refresh()};
el("search").oninput = el("group").onchange = refresh;
el("reset").onclick = () => {
    mode.subset = "in";
    el("search").value = "";
    el("group").value = 0;
    refresh();
};
let timer;
window.onresize = () => {
    clearTimeout(timer);
    timer = setTimeout(() => {
        for (const a of document.querySelectorAll("article"))
            if (a.querySelector("svg")) draw(a);
    }, 100);
};
window.onbeforeprint = () => document.querySelectorAll("article").forEach(draw);
const repo = "https://github.com/nopara73/LongevityWorldClock/blob/master/";
const reader = "https://nopara73.github.io/LongevityWorldClock/research/?v=" + study.base;
const sectionTitle = el("page-title").textContent, curveIntro = el("describe").textContent;
const guide = study.guide;
const sourceFor = new Map(guide.raw.map(([id,,domain]) => [id, domain]));
const stepLink = i => i === 1 ? "#inventory/individual" : "#step-" + i + "/kept";
const chapter = i => repo + "docs/" + guide.steps[i - 1][1] + ".md";
const num = n => n.toLocaleString("en-US");

function contents() {
    let html = '<div class="gintro">Select a title to read the chapter or a count to explore the measurements that remain.</div>';
    guide.steps.forEach(([title,,count,group],j) => {
        if (group) html += (j ? '</div>' : '') + '<h2>' + esc(group) + '</h2><div class="panelbox">';
        html += '<div class="gline"><a class="label" href="' + chapter(j+1) + '"><small>' +
            String(j+1).padStart(2,'0') + '</small>' + esc(title) + '</a><a class="total" href="' +
            stepLink(j+1) + '">' + num(count) + '<span>→</span></a></div>';
    });
    el("guide").innerHTML = html + '</div><h2>How do we build the clock?</h2>' +
        '<div class="panelbox"><div class="gline"><div class="gtext">The current screening ends at Step 14.' +
        '<small>Steps 15–22 and the calculator use the ' + esc(study.base) + ' screening.</small></div>' +
        '<a class="total" href="' + reader + '#joint">Published study ↗</a></div></div>';
}

function listPage(step, view, query) {
    const raw = step === 1, isAll = view === "all";
    const doc = query.get("source");
    const prev = step > 1 ? '<a href="' + stepLink(step-1) + '">← Previous</a>' : '';
    const opts = raw ? [["individual","Individual names"],["families","Families"],["backfilled","Found later"]] :
        step === 2 ? [["kept","Retained"]] : [["kept","Retained"],["lost","Excluded"],["all","All considered"]];
    const prefix = raw ? "#inventory/" : "#step-" + step + "/";
    const data = raw ? guide.raw.filter(r => view === "families" ? r[3] : view === "backfilled" ? r[4] : !r[3]) :
        guide.measurements.filter(r => (isAll ? r[2]>=step : view === "lost" ? r[2]===step : r[2]>step) &&
            (!doc || r[3]===Number(doc)));
    const domain = r => raw ? r[2] : sourceFor.get(r[4]);
    const categories = Array.from(new Set(data.map(domain))).sort();
    data.sort((a,b)=>a[1].localeCompare(b[1]));
    el("guide").innerHTML = '<div class="tools">' + prev + '<a href="' + chapter(step) +
        '">Read chapter ↗</a><a href="' + stepLink(step+1) + '">Next →</a>' +
        (doc ? '<a href="' + stepLink(step) + '">Source ' + esc(doc) + ' ×</a>' : '') +
        '</div><div class="tools"><input type="search" id="term" placeholder="Find a measurement" aria-label="Find a measurement">' +
        '<select id="choose" aria-label="Show">' + opts.map(([v,l]) => '<option value="'+v+'">'+l+'</option>').join('') +
        '</select><select id="category" aria-label="Category"><option value="">All categories</option>' +
        categories.map(d=>'<option>'+esc(d)+'</option>').join('') + '</select></div>' +
        '<div class="tools"><output id="found" aria-live="polite"></output><div class="nav"><button id="prev" aria-label="Previous page">←</button>' +
        '<button id="next" aria-label="Next page">→</button></div></div><div class="panelbox" id="results"></div>';
    el("choose").value=view;
    el("category").value=query.get("category")||"";
    el("choose").onchange=()=>{location.hash=prefix+el("choose").value;};
    const size=50;
    function render(page=0) {
        const term=normalize(el("term").value), category=el("category").value;
        const rows=data.filter(r=>(!category || domain(r)===category) && normalize(r[1]+' '+r[0]+' '+domain(r)).includes(term));
        const start=page*size;
        el("found").textContent=rows.length ? num(start+1)+'–'+num(Math.min(rows.length,start+size))+' of '+num(rows.length) : "No matches";
        el("prev").disabled=!page;
        el("next").disabled=start+size>=rows.length;
        el("prev").onclick=()=>render(page-1);
        el("next").onclick=()=>render(page+1);
        el("results").innerHTML=rows.slice(start,start+size).map(r => {
            const [id,name]=r;
            const metric=raw ? r[5][0] : id;
            const extra=guide.extra[metric];
            const via=raw ? 'entry/' : 'test/';
            const disposition=raw ? '' : (r[2]<=10 ? ' · Out at Step '+r[2] : ' · Reached Step 11');
            const detail=extra ? '<details><summary>Decisions</summary>'+ Object.entries(extra.decisions).map(([j,d]) =>
                '<p><a href="'+esc(d.source || extra.decisions[2].source)+'">Step '+(Number(j)+1)+' ↗</a> · '+esc(d.reason)+'</p>').join('')+'</details>' : '';
            const labels=raw ? '' : (r[3] && step>=9 ? ' · Source '+r[3] : '');
            const more=extra ? '<a href="'+esc(extra.decisions[2].source)+'">Source ↗</a>' :
                '<a href="'+reader+'#'+via+id+'">Evidence ↗</a>';
            const inspect=index.has(metric) ? '<a href="#m'+metric+'">Curve →</a>' : '';
            return '<div class="gline"><div class="gtext">'+esc(name)+'<small>'+esc(domain(r))+labels+disposition+
                '</small></div><div class="trail">'+more+inspect+'</div>'+ detail+'</div>';
        }).join('');
    }
    el("term").oninput=el("category").onchange=()=>render();
    render();
}

function navigate() {
    const [path,params]=location.hash.slice(1).split('?');
    const list=path.match(/^(inventory|step-(?:[2-9]|10))(?:\/(kept|lost|all|individual|backfilled|families))?$/);
    const home=path==="guide", front=home||!!list;
    el("guide").hidden=!front;
    el("filters").hidden=el("atlas").hidden=front;
    el("stats").hidden=!!list;
    el("back").href=home ? repo+"research/selection/README.md" : "#guide";
    el("back").textContent=home ? "Methods ↗" : "Interactive guide";
    const i=list && (list[1]==="inventory" ? 1 : Number(list[1].slice(5)));
    const heading=home ? "Interactive guide" : list ? guide.steps[i-1][0] : sectionTitle;
    document.title=heading+" · Longevity World Clock";
    el("page-title").textContent=heading;
    el("describe").textContent=home ? "Follow the current screening from the inventory to the final list." :
        list ? "Step "+i+" of 14" : curveIntro;
    window.scrollTo(0,0);
    if(home) return contents();
    if(list) return listPage(i,list[2]||(i===1?"individual":"all"),new URLSearchParams(params));
    if(!el("charts").children.length && !path.startsWith("step-")) display();
    focusCard();
}
window.onhashchange=navigate;
navigate();
