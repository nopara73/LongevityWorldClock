const el = (id) => document.getElementById(id);
const study = JSON.parse(el("data").textContent);
const [men, women, n] = study.counts.at(-1);
el("stats").innerHTML =
    `<span><b>${n}</b> finalists</span><span><b>${men}</b> men</span><span><b>${women}</b> women</span>`;
const mode = {
    subset: "in",
    scale: "wide",
    period: "whole",
    view: "score",
    compare: false,
    hrRange: "central",
};
const esc = (s) =>
    String(s)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;");
const fmt = (x) =>
    Math.abs(x) > 0 && Math.abs(x) < 0.0001
        ? x.toExponential(2)
        : Number(x.toPrecision(4)).toLocaleString("en-US", {
              maximumSignificantDigits: 4,
          });
const range = ([a, b]) => (fmt(a) === fmt(b) ? fmt(a) : fmt(a) + "–" + fmt(b));
const stage = (a) => {
    if (isFinalist(a.stage)) return "Retained";
    if (a.stage === 21) return "21 · Zero weight";
    if (a.stage === 15) return "15 · Zero weight";
    if (a.stage === 14) return a.review === "unavailable" ? "14 · Unstable fit" : "14 · Conflict";
    if (a.stage === 13) return a.q == null ? "13 · No test" : "13 · Insufficient evidence";
    return a.stage === 12 ? "12 · No comparable retest" : "11 · No data";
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
    return items
        .map((row) => {
            const fact = printed.has(row.fact) ? "" : row.fact;
            printed.add(row.fact);
            const [first, again] = row.accepted;
            const repeat = first === again ? "" : " · Repeat differed";
            const status = row.used ? " · Used" : first ? "" : " · Not applied";
            const where = row.locator.replace(/ · excerpt \d+$/, "");
            return (
                '<div class="source"><small>' +
                esc(study.kinds[row.kind].split(" including ")[0]) +
                status +
                repeat +
                "</small><p>" +
                esc(fact) +
                (row.scope ? " " + esc(row.scope) : "") +
                '</p><a target="_blank" rel="noreferrer" href="' +
                esc(row.url) +
                '">Source ' +
                row.source +
                " · " +
                esc(where) +
                " ↗</a></div>"
            );
        })
        .join("");
}
function explain(a) {
    if (a.stage <= 12) return "";
    const evidence = a.evidence || [];
    const cited = evidence.filter((row) => row.focus);
    let s = (a.stage>=15 && guide.steps.length===15 ? "<p><b>Step "+(a.stage===15?15:21)+"</b> · "+exitReason(a)+"</p>" : "")+"<p>" + esc(a.reason) + "</p>";
    if (a.repeat) s += "<p><b>Independent repeat · " + glossary[a.repeat] + "</b></p>";
    if (cited.length)
        s +=
            '<div class="citations">' +
            cited
                .map(
                    (row) =>
                        '<a target="_blank" rel="noreferrer" href="' +
                        esc(row.url) +
                        '">Source ' +
                        row.source +
                        " · " +
                        esc(row.locator.replace(/ · excerpt \d+$/, "")) +
                        " ↗</a>",
                )
                .join("") +
            "</div>";
    if (a.checks) {
        s +=
            '<div class="checks"><b>One input at a time</b><small>Profiles where some change in the indicated direction could improve the score despite a conflict. These are possible changes, not recorded events.</small>';
        for (const p of a.checks) {
            s +=
                '<div class="check"><div><b>' +
                esc(p.name) +
                '</b><span class="amount">' +
                p.conflicts.toLocaleString("en-US") +
                " / " +
                p.n.toLocaleString("en-US") +
                "</span></div>" +
                '<div class="' +
                (p.conflicts ? "warn" : "") +
                '">' +
                esc(p.summary) +
                "</div>";
            if (p.evidence.length)
                s +=
                    '<details class="more"><summary>Sources for this input</summary>' +
                    sources(p.evidence) +
                    "</details>";
            s += "</div>";
        }
        s += "<p>Combination alone · " + glossary[a.whole] + "</p></div>";
    }
    const direct = evidence.filter((row) => !row.ingredient);
    if (direct.length)
        s +=
            '<details class="more"><summary>Sources for the ' +
            (a.checks ? "combination" : "measurement") +
            " (" +
            direct.length +
            ")</summary>" +
            sources(direct) +
            "</details>";
    if (a.q != null)
        s +=
            "<p>Step 13 · adjusted p = " +
            fmt(a.q) +
            (a.flagged
                ? " · " + a.flagged.toLocaleString("en-US") + " assay codes omitted from the fit"
                : "") +
            "</p>";
    if (a.pairs)
        s += "<p>Step 12 · " + fmt(a.pairs) + " independent retest pairs" +
            (a.parts.length ? "<br>Inputs · " + esc(a.parts.join(", ")) : "") + "</p>";
    const heading =
        a.stage === 13
            ? "Why it fell out"
            : glossary[a.review] + (a.repeat ? " · readings differed" : "") + " · Evidence";
    return "<details><summary>" + heading + "</summary>" + s + "</details>";
}

function panel(a, sex) {
    const info = a.capacity && a.best && a.best[1] > a.best[0] ? "Plateau" : "Minimum";
    const value = a.best
        ? info === "Plateau"
            ? (a.capacity === 1 ? "≥ " : "≤ ") + fmt(a.best[a.capacity === 1 ? 0 : 1])
            : range(a.best)
        : "";
    return `<section class="panel ${sex ? "women" : ""}" data-sex="${sex}">
 <div class="caption"><h3 class="sex">${sex ? "Women" : "Men"}</h3><span class="tag ${isFinalist(a.stage) ? "" : a.stage === 14 ? "out" : "mid"}">${stage(a)}</span></div>
 ${
     a.gap
         ? '<p class="gap">' + esc(a.gap) + "</p>"
         : `<div class="graph"></div>
 <div class="caption"><b>${info} · ${value}</b><span>${a.n.toLocaleString("en-US")} readings · ${a.month} mo</span></div>`
 }
 ${explain(a)}</section>`;
}
function card(r, group) {
    const hr = mode.view === "hr";
    const heading = single
        ? hr
            ? "Hazard ratio"
            : "Mortality score"
        : `<h2><a href="#m${r.k}${hr ? "/hr" : ""}">${esc(r.name)}</a></h2>`;
    return `<article data-key="${r.k}"><div class="title ${single ? "compact" : ""}">${heading}<span class="unit">${esc(r.unit)}${r.k === 1125 ? " · log scale" : ""}</span></div><div class="pair">${r.sexes.map((a, i) => (group && group !== i + 1 ? "" : hr ? hrPanel(r, a, i) : panel(a, i))).join("")}</div></article>`;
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
        [lo, hi] = [Math.max(l, c - (h - l) * 0.2), Math.min(h, c + (h - l) * 0.2)];
    }
    if (!(hi > lo)) [lo, hi] = r.measured;
    const log = r.k === 1125;
    // A linear scale can hide all variation when a few observations span orders of magnitude.
    const nonzero = a.best.filter((v) => v > 0),
        unit = nonzero[0] || a.limit[1] / 50;
    const skew = !log && lo >= 0 && hi / unit > 35 && mode.scale !== "detail";
    const TX = log ? Math.log10 : skew ? (x) => Math.asinh(x / unit) : (x) => x;
    const IX = log ? (x) => 10 ** x : skew ? (x) => Math.sinh(x) * unit : (x) => x;
    const p = TX(lo),
        q = TX(hi),
        X = (x) => pad + ((TX(x) - p) / (q - p)) * (right - pad);
    const left = Math.max(lo, a.x[0]),
        end = Math.min(hi, a.x.at(-1));
    const ix = a.x.map((x, i) => i).filter((i) => a.x[i] > left && a.x[i] < end);
    const xs = [left, ...ix.map((i) => a.x[i]), end];
    const data = [bound(a, left), ...ix.map((i) => [a.before[i], a.after[i]]), bound(a, end)];
    const shown = mode.compare ? data.flat() : data.map((row) => row[1]);
    const min = Math.min(0, ...shown),
        max = Math.max(0.00001, ...shown);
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
        out += line(pad, Y(v), right, Y(v)) + label(pad - 7, Y(v) + 4, tick(v), "end");
    }
    if (min < 0) out += line(pad, Y(0), right, Y(0));
    for (let i = 0; i < ticks; i++) {
        let z = IX(p + ((q - p) * i) / (ticks - 1));
        if (log && i !== ticks - 1 && i) z = 10 ** Math.round(Math.log10(z));
        out += label(X(z), bottom + 20, tick(z), !i ? "start" : i === ticks - 1 ? "end" : "middle");
    }
    if (skew) out += label(right, 13, "compressed x scale", "end");
    for (let j = mode.compare ? 0 : 1; j < 2; j++) {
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
                path = "M" + X(xs[i - 1]).toFixed(2) + "," + Y(data[i - 1][j]).toFixed(2);
            }
            path += "L" + X(xs[i]).toFixed(2) + "," + Y(data[i][j]).toFixed(2);
        }
        commit();
    }
    for (const v of new Set(a.best))
        if (v >= lo && v <= hi)
            out += `<circle cx="${X(v)}" cy="${Y(0)}" r="4.2" fill="var(--accent)" stroke="white" stroke-width="1.5"/>`;
    g.innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(r.name)}. Horizontal axis in ${esc(r.unit)}, vertical in relative score months."><title>Change in score relative to the minimum, in months</title>${out}<line stroke="#486676" stroke-dasharray="2 3" y1="${top}" y2="${bottom}" visibility="hidden"/></svg><div class="tooltip" hidden></div>`;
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
        tip.innerHTML = `<b>${fmt(v)} ${esc(r.unit)}</b>${v < l || v > h ? "<br>Extrapolated" : ""}<br>Score · ${fmt(c)} mo${mode.compare ? "<br>v2026-12-29.1 · " + fmt(b) + " mo" : ""}`;
        tip.hidden = false;
        tip.style.left =
            Math.max(
                0,
                Math.min(W - tip.offsetWidth, pos > W * 0.55 ? pos - tip.offsetWidth - 12 : pos + 12),
            ) + "px";
    };
}

const index = new Map(study.items.map((r) => [r.k, r]));
let observer;
function draw(a) {
    const r = index.get(Number(a.dataset.key));
    for (const p of a.querySelectorAll(".panel")) {
        const g = p.querySelector(".graph");
        if (g)
            (mode.view === "hr" ? plotHR : plot)(g, r, r.sexes[Number(p.dataset.sex)], Number(p.dataset.sex));
    }
}
function display() {
    const sex = Number(el("group").value),
        term = el("search").value.trim();
    const matches = term
        ? new Set(
              rank(
                  term,
                  study.items.map((r) => searchRows.get("m" + r.k)),
              ).map((e) => e.id),
          )
        : null;
    const items = study.items.filter((r) => {
        if (single) return r.k === single;
        const subset = sex ? [r.sexes[sex - 1]] : r.sexes;
        const yes = subset.some((a) => isFinalist(a.stage));
        const change = subset.some(
            (a) => a.prior || study.newly.some(([k, s]) => k === r.k && r.sexes[s - 1] === a),
        );
        const associated = subset.some((a) => a.stage >= 14);
        const conflict = subset.some((a) => a.review === "opposite");
        const eligible =
            mode.subset === "all" ||
            (mode.subset === "linked" && subset.some((a) => a.stage >= 12)) ||
            (mode.subset === "in" && yes) ||
            (mode.subset === "eligible" && subset.some((a)=>a.stage>=15)) ||
            (mode.subset === "stable" && subset.some((a)=>a.stage>15)) ||
            (mode.subset === "spreadZero" && subset.some((a)=>a.stage===21)) ||
            (mode.subset === "zero" && subset.some((a)=>a.stage===15)) ||
            (mode.subset === "association" && associated) ||
            (mode.subset === "retested" && subset.some((a) => a.stage >= 13)) ||
            (mode.subset === "conflicts" && conflict) ||
            (mode.subset === "combined" && subset.some((a) => a.checks)) ||
            (mode.subset === "inputs" &&
                subset.some((a) => a.checks && a.whole !== "opposite" && a.review === "opposite")) ||
            (mode.subset === "out" && !yes) ||
            (mode.subset === "change" && change);
        return eligible && (!matches || matches.has("m" + r.k));
    });
    el("pool").value = mode.subset;
    el("count").textContent = items.length + " biomarker" + (items.length === 1 ? "" : "s");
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
const routes = {
    "step-11/kept": "linked",
    "step-12/kept": "retested",
    "step-13/kept": "association",
    "step-14/conflicts": "conflicts",
    "step-14/combined": "combined",
    "step-14/inputs": "inputs",
    "step-14/kept": study.guide.steps.length===15 ? "eligible" : "in",
    "step-15/kept": "stable",
    "step-21/kept": "in",
    "step-21/lost": "spreadZero",
    "step-15/lost":"zero",
    hazards: "retested",
};
let single = 0;
function changeView() {
    const hr = mode.view === "hr";
    for (const k of ["view", "scale", "period"]) {
        for (const b of el(k).querySelectorAll("button"))
            b.setAttribute("aria-pressed", String(mode[k] === b.value));
    }
    for (const id of ["scores", "scale", "comparison"]) el(id).hidden = hr;
    for (const id of ["hazardLegend", "period", "extent"]) el(id).hidden = !hr;
    el("old").hidden = !mode.compare;
    el("disclaimer").textContent = hr
        ? "These supplementary age-adjusted estimates use the development data. The intervals are pointwise and conditional on the follow-up window. Estimates at the extremes can be very imprecise."
        : "A fitted minimum is an estimate, not a health target. Follow-up varies by biomarker and sex.";
    el("count").hidden = el("many").hidden = !!single;
    el("filters").classList.toggle("single", !!single);
    display();
}
for (const id of ["view", "scale", "period"])
    el(id).onclick = (e) => {
        if (e.target.tagName !== "BUTTON") return;
        mode[id] = e.target.value;
        if (id === "view") {
            const fragment = single
                ? "m" + single
                : mode.subset === "linked"
                  ? "step-11/kept"
                  : "list/" + mode.subset;
            history.replaceState(null, "", "#" + fragment + (mode.view === "hr" ? "/hr" : ""));
        }
        changeView();
    };
el("prior").onchange = () => {
    mode.compare = el("prior").checked;
    changeView();
};
el("full").onchange = () => {
    mode.hrRange = el("full").checked ? "full" : "central";
    changeView();
};
el("pool").onchange = () => {
    mode.subset = el("pool").value;
    history.replaceState(null, "", "#list/" + mode.subset + (mode.view === "hr" ? "/hr" : ""));
    display();
};
el("search").oninput = el("group").onchange = () => display();
el("reset").onclick = () => {
    el("search").value = "";
    el("group").value = "0";
    display();
};
let timer;
window.onresize = () => {
    clearTimeout(timer);
    timer = setTimeout(() => {
        for (const a of document.querySelectorAll("article")) if (a.querySelector("svg")) draw(a);
    }, 100);
};
window.onbeforeprint = () => document.querySelectorAll("article").forEach(draw);
const repo = "https://github.com/nopara73/LongevityWorldClock/blob/master/";
const sectionTitle = el("page-title").textContent;
const guide = study.guide;
const sourceFor = new Map(guide.raw.map(([id, , domain]) => [id, domain]));
const stepLink = (i) => (i === 1 ? "#inventory/individual" : "#step-" + i + "/kept");
const stepInfo = (i) => (i === 21 ? guide.influence : guide.steps[i - 1]);
const chapter = (i) => repo + "docs/" + stepInfo(i)[1] + ".md";
const num = (n) => n.toLocaleString("en-US");

function contents() {
    let html =
        '<div class="gintro">Select a title to read the chapter or a count to explore the measurements that remain.</div>';
    function row(i, title, count) {
        return `<div class="gline"><a class="label" href="${chapter(i)}"><small>${String(i).padStart(2,"0")}</small>${esc(title)}</a><a class="total" href="${stepLink(i)}">${num(count)}<span>→</span></a></div>`;
    }
    guide.steps.forEach(([title, , count, group], j) => {
        if (group) html += (j ? "</div>" : "") + "<h2>" + esc(group) + '</h2><div class="panelbox">';
        html += row(j + 1, title, count);
    });
    html += '</div><h2>How do we build the clock?</h2><div class="panelbox">';
    (study.chapters || []).forEach(([title, slug], j) => {
        const i = j + guide.steps.length + 1;
        html += slug === "influence"
            ? row(i, title, n)
            : `<a class="gline" href="${repo}docs/${slug}.md"><div class="label"><small>${i}</small>${esc(title)}</div><span>↗</span></a>`;
    });
    el("guide").innerHTML = html +
        '<a class="gline" href="https://nopara73.github.io/LongevityWorldClock/">Open calculator ↗</a></div>';
}

function listPage(step, view, query) {
    const raw = step === 1,
        isAll = view === "all";
    const doc = query.get("source");
    const prev = step > 1 ? '<a href="' + stepLink(step - 1) + '">← Previous</a>' : "";
    const opts = raw
        ? [
              ["individual", "Individual names"],
              ["families", "Families"],
              ["backfilled", "Found later"],
          ]
        : step === 2
          ? [["kept", "Retained"]]
          : [
                ["kept", "Retained"],
                ["lost", "Excluded"],
                ["all", "All considered"],
            ];
    const prefix = raw ? "#inventory/" : "#step-" + step + "/";
    const data = raw
        ? guide.raw.filter((r) => (view === "families" ? r[3] : view === "backfilled" ? r[4] : !r[3]))
        : guide.measurements.filter(
              (r) =>
                  (isAll ? r[2] >= step : view === "lost" ? r[2] === step : r[2] > step) &&
                  (!doc || r[3] === Number(doc)),
          );
    const domain = (r) => (raw ? r[2] : sourceFor.get(r[4]));
    const categories = Array.from(new Set(data.map(domain))).sort();
    data.sort((a, b) => a[1].localeCompare(b[1]));
    el("guide").innerHTML =
        '<div class="tools">' +
        prev +
        '<a href="' +
        chapter(step) +
        '">Read chapter ↗</a><a href="' +
        stepLink(step + 1) +
        '">Next →</a>' +
        (doc ? '<a href="' + stepLink(step) + '">Source ' + esc(doc) + " ×</a>" : "") +
        '</div><div class="tools"><input type="search" id="term" placeholder="Find a measurement" aria-label="Find a measurement">' +
        '<select id="choose" aria-label="Show">' +
        opts.map(([v, l]) => '<option value="' + v + '">' + l + "</option>").join("") +
        '</select><select id="category" aria-label="Category"><option value="">All categories</option>' +
        categories.map((d) => "<option>" + esc(d) + "</option>").join("") +
        "</select></div>" +
        '<div class="tools"><output id="found" aria-live="polite"></output><div class="nav"><button id="prev" aria-label="Previous page">←</button>' +
        '<button id="next" aria-label="Next page">→</button></div></div><div class="panelbox" id="results"></div>';
    el("choose").value = view;
    el("category").value = query.get("category") || "";
    el("choose").onchange = () => {
        location.hash = prefix + el("choose").value;
    };
    const size = 50;
    function render(page = 0) {
        const term = queryWords(el("term").value),
            category = el("category").value;
        const ids = term ? new Set(rank(term).map((r) => r.id)) : null;
        const rows = data.filter(
            (r) =>
                (!category || domain(r) === category) &&
                (!ids ||
                    ids.has((raw ? "raw" : "m") + r[0]) ||
                    (raw && r[5].some((k) => ids.has("m" + k))) ||
                    words(r[1]).includes(term) ||
                    String(r[0]).includes(term) ||
                    words(domain(r)).includes(term)),
        );
        const start = page * size;
        el("found").textContent = rows.length
            ? num(start + 1) + "–" + num(Math.min(rows.length, start + size)) + " of " + num(rows.length)
            : "No matches";
        el("prev").disabled = !page;
        el("next").disabled = start + size >= rows.length;
        el("prev").onclick = () => render(page - 1);
        el("next").onclick = () => render(page + 1);
        el("results").innerHTML = rows
            .slice(start, start + size)
            .map((r) => {
                const [id, name] = r;
                const metric = raw ? r[5][0] : id;
                const disposition = raw ? "" : r[2] <= 11 ? " · Out at Step " + r[2] : " · Linked data";
                const labels = step === 9 && r[3] ? " · Source " + r[3] : "";
                const more = '<a href="#' + (raw ? "raw" : "m") + id + '">Decisions →</a>';
                const inspect = index.has(metric) ? '<a href="#m' + metric + '">Curve →</a>' : "";
                return (
                    '<div class="gline"><div class="gtext">' +
                    esc(name) +
                    "<small>" +
                    esc(domain(r)) +
                    labels +
                    disposition +
                    '</small></div><div class="trail">' +
                    more +
                    inspect +
                    "</div></div>"
                );
            })
            .join("");
    }
    el("term").oninput = el("category").onchange = () => render();
    render();
}

function detailList([title, prefix, ids], params) {
    const filter = new URLSearchParams(params).get("group");
    const entries = ids.map(item => {
        const [id, label] = Array.isArray(item) ? item : [item];
        const row = prefix === "raw" ? rawIndex.get(id) : prefix === "group" ? guide.grouped[id] : guide.paths[id];
        const name = label || row[prefix === "raw" ? 1 : 0];
        return {id, name, group: row[1]};
    }).filter(r => !filter || String(r.group) === filter).sort((a,b) => a.name.localeCompare(b.name));
    el("guide").innerHTML = '<div class="tools"><a href="#steps">All steps</a>' +
        '<input type="search" id="term" placeholder="Find a measurement" aria-label="Find a measurement">' +
        '<output id="found" aria-live="polite"></output><button id="prev">←</button><button id="next">→</button></div>' +
        '<div class="panelbox" id="results"></div>';
    function render(start = 0) {
        const q = words(el("term").value);
        const rows = entries.filter(r => !q || words(r.name).includes(q));
        const end = Math.min(start + 50, rows.length);
        el("found").textContent = end ? num(start+1) + "–" + num(end) + " of " + num(rows.length) : "No matches";
        el("prev").disabled = !start;
        el("next").disabled = end === rows.length;
        el("prev").onclick = () => render(start-50);
        el("next").onclick = () => render(end);
        el("results").innerHTML = rows.slice(start,end).map(({id,name}) =>
            '<div class="gline"><a href="#'+prefix+id+'">'+esc(name)+'</a></div>').join("");
    }
    el("term").oninput = () => render();
    render();
}
function navigate() {
    const [address, params] = location.hash.slice(1).split("?");
    const [path, requestedSex] = guideRoute(address);
    const list = path.match(
        /^(inventory|step-(?:[2-9]|10)|step-11(?!\/kept))(?:\/(kept|lost|all|individual|backfilled|families))?$/,
    );
    const id = path.match(/^m(\d+)$/)?.[1],
        entry = path.match(/^(raw|group)(\d+)$/);
    const raw = entry && (entry[1] === "raw" ? rawIndex.get(+entry[2]) : guide.grouped[entry[2]]);
    const k = id && guide.paths[id] ? +id : 0;
    const curves = Boolean(index.has(k) || Object.hasOwn(routes, path) || path.startsWith("list/"));
    const extra = guide.views && Object.hasOwn(guide.views,path) && guide.views[path];
    const home = !(extra || list || raw || k || curves || path === "steps");
    const i = list && (list[1] === "inventory" ? 1 : Number(list[1].slice(5)));
    const heading = k
        ? metricName(k)
        : raw
          ? raw[entry[1] === "raw" ? 1 : 0]
          : list
            ? guide.steps[i - 1][0]
            : path === "steps"
              ? "All steps"
              : home
                ? "Find a biomarker"
                : sectionTitle;
    const title = extra ? extra[0] : heading;
    document.title = title + " · Longevity World Clock";
    el("page-title").textContent = title;
    el("heading").hidden = home;
    el("finder").hidden = !home;
    el("guide").hidden = !(extra || list || raw || path === "steps");
    el("journey").hidden = !k;
    el("filters").hidden = el("atlas").hidden = !curves;
    el("stats").hidden = !(path === "steps" || path === "step-"+(guide.influence?21:guide.steps.length)+"/kept");
    el("describe").textContent = list ? "Step " + i + " of " + guide.steps.length : "";
    for (const a of document.querySelectorAll("nav a")) {
        if (a.hash === "#" + path || (home && a.id === "back")) a.setAttribute("aria-current", "page");
        else a.removeAttribute("aria-current");
    }
    if (observer) observer.disconnect();
    el("guide").replaceChildren();
    el("journey").replaceChildren();
    el("charts").replaceChildren();
    scrollTo(0, 0);
    if (home) {
        if (path === "guide" && !history.state?.query) el("lookup").value = "";
        if (history.state?.query) el("lookup").value = history.state.query;
        lookup();
        if (matchMedia("(pointer: fine)").matches) el("lookup").focus({ preventScroll: true });
        return;
    }
    if (extra) return detailList(extra, params);
    if (path === "steps") return contents();
    if (list)
        return listPage(
            i,
            list[2] || (i === 1 ? "individual" : i === 2 ? "kept" : "all"),
            new URLSearchParams(params),
        );
    if (raw) return entryPage(path);
    if (k) journey(k);
    if (!curves) return;
    single = k;
    mode.subset = routes[path] || path.split("/")[1] || "linked";
    mode.view = address.endsWith("/hr") || path === "hazards" ? "hr" : "score";
    mode.period = "whole";
    el("search").value = "";
    const sex = new URLSearchParams(params).get("sex") || requestedSex;
    el("group").value = sex === "men" ? "1" : sex === "women" ? "2" : "0";
    changeView();
}
buildIndex();
window.onhashchange = navigate;
navigate();
