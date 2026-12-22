// All lookups and navigation work in the downloaded edition, including the URL fragment.
const book = JSON.parse(document.getElementById("study-data").textContent);
const $ = (id) => document.getElementById(id),
    people = ["men", "women"],
    qs = (key) => document.querySelector(key);
const raw = book.raw,
    measures = book.metrics,
    allRaw = Object.values(raw),
    allMetrics = Object.values(measures);
const chapters = book.chapters.map((c) => [c.view, c.label]);
const roundNames = book.filters;
const chapterOf = (i) => book.chapters.findIndex((c) => c.filters.includes(i));
const stepLabel = (i) => {
    const index = chapterOf(i);
    return "Step " + (index + 1) + " · " + book.chapters[index].label;
};
const methodNames = {
    joint: "From finalists to inputs",
    gaps: "Missing tests",
    groups: "Grouping",
    fit: "Fitting the score",
    panel: "Panel size",
    bends: "Curves",
};
const viewNames = {
    results: "Overall",
    direct: "Complete records",
    robust: "Other checks",
    changes: "Earlier edition",
};
const edNames = {
    years: "Worked example",
    distribution: "Where years come from",
    recovery: "Missing data check",
    projection: "Beyond 79",
};
const tex = (v) =>
    String(v ?? "").replace(
        /[&<>"']/g,
        (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c],
    );
const fmt = (n, dec = 0) =>
    n == null
        ? "—"
        : n.toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec });
const dec = (n, k = 3) => (n == null ? "—" : Number(n).toFixed(k).replace("-", "−"));
const plus = (x, k = 3) => (x == null ? "—" : (x > 0 ? "+" : "") + dec(x, k));
const val = (n) =>
    n == null ? "—" : Number(n.toPrecision(5)).toLocaleString("en-US", { maximumFractionDigits: 9 });
const pct = (n, k = 1) => (n == null ? "—" : dec(n * 100, k) + "%");
const prob = (x) =>
    x == null ? "—" : x === 0 ? "< 10⁻¹⁵" : x < 0.0001 ? x.toExponential(2) : Number(x.toPrecision(4));
const ci = (a, key = "c") =>
    a?.[key] == null
        ? "—"
        : `${key == "diff" ? plus(a[key]) : dec(a[key])} <span class="sub">${dec(a.lo)} to ${dec(a.hi)}</span>`;
const sideName = (s) => (s === "men" ? "Men" : s === "women" ? "Women" : "Either sex");
const normalize = (s) =>
    String(s || "")
        .normalize("NFKD")
        .toLowerCase()
        .replace(/[\u0300-\u036f]/g, "")
        .replace(/[^a-z0-9]/g, "");
const entryLink = (k, text) => `<a href="#entry/${k}">${tex(text || raw[k]?.name || book.grouped.rows[k]?.name)}</a>`;
const metricLink = (k, text) => `<a href="#test/${k}">${tex(text || measures[k]?.name || book.grouped.rows[book.grouped.lookup[k]]?.choices[0].name)}</a>`;
const explain = (name, body, open = false) =>
    `<details ${open ? "open" : ""}><summary>${name}</summary>${body}</details>`;
const mark = (s, cl = "") => `<span class="badge ${cl}">${s}</span>`;
const bar = (h, items) =>
    `<div class="serial" aria-label="${tex(h)}">${items.map(([label, n]) => `<div><strong>${n}</strong><small>${label}</small></div>`).join("")}</div>`;
const step = (n, title, body) =>
    `<div class="brow">${tex(n)}</div><h1>${tex(title)}</h1>${body ? `<p class="intro">${body}</p>` : ""}`;
// The released URLs use the same public step numbers as the chapters.
const publicView = (path) => path.replace(/^r(\d+)(?=\/|\?|$)/, (_, n) => "step-" + (Number(n)+1));
const pathLink = (dest, label, active = false) =>
    `<a href="#${tex(publicView(dest))}"${active ? ' aria-current="page"' : ""}>${label}</a>`;
const further = (url, name) =>
    `<a href="${tex(url)}" target="_blank" rel="noopener noreferrer">${tex(name)} ↗</a>`;
const docLink = (target, title) =>
    further(book.repo + "/blob/" + book.version + "/docs/" + target + ".md", title);
const choose = (links, desc = "Select a view") =>
    `<nav class="choices" aria-label="${tex(desc)}">${links.map(([path, label, on]) => pathLink(path, label, on)).join("")}</nav>`;
const pages = (a, b) =>
    `<div class="turnpage">${a ? pathLink(a[0], "← " + a[1]) : ""}${b ? pathLink(b[0], b[1] + " →") : ""}</div>`;
function sourceLink(url, name) {
    if (!url || !/^https:\/\//.test(url)) return "";
    const state = book.links[url] || {};
    const title = name || state.title || new URL(url).hostname.replace(/^www\./, "");
    return (
        further(state.url || url, title) +
        (state.url ? ` <span class="sub">${further(url, "original link")}</span>` : "") +
        (state.note ? ` <span class="sub">${tex(state.note)}</span>` : "")
    );
}
const table = (h, rows, nums = [], active = -1, id = "") =>
    `<div class="scroll" tabindex="0" role="region" aria-label="${tex(h[0].replace(/<.*?>/g, ""))} table"><table ${id ? 'id="' + id + '"' : ""}><thead><tr>${h.map((x, i) => `<th scope="col" class="${nums.includes(i) ? "num" : ""}">${x}</th>`).join("")}</tr></thead><tbody>${rows.map((r, j) => `<tr${j === active ? ' class="hit"' : ""}>${r.map((v, i) => `<td class="${nums.includes(i) ? "num" : ""}">${v ?? "—"}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
function spark(
    series,
    desc,
    { low, high, points = [], format = val, xlabel = "", ylabel = "", legend = true, wide = false } = {},
) {
    // Data coordinates. Missing spans remain gaps. No curve is drawn beyond its support.
    const usable = series.filter((o) => o.arr?.length);
    const data = [...usable.flatMap((o) => o.arr), ...points].filter((p) => p[1] != null);
    if (!data.length) return "";
    const W = wide ? 760 : 610,
        H = 243,
        left = 70,
        right = W - 25,
        top = 17,
        base = H - 47;
    const xmin = Math.min(...data.map((p) => p[0])),
        xmax = Math.max(...data.map((p) => p[0]));
    let ymin = low ?? Math.min(...data.map((p) => p[1])),
        ymax = high ?? Math.max(...data.map((p) => p[1]));
    if (ymin === ymax) {
        ymin -= 0.2;
        ymax += 0.2;
    }
    const px = (v) => left + ((v - xmin) / Math.max(1e-10, xmax - xmin)) * (right - left),
        py = (v) => top + ((ymax - v) / (ymax - ymin)) * (base - top);
    const label = (x, y, txt, anchor = "middle") =>
        `<text x="${x}" y="${y}" fill="#476066" font-size="12" text-anchor="${anchor}">${tex(txt)}</text>`;
    let ink = "";
    for (let j = 0; j <= 4; j++) {
        const n = ymin + (j * (ymax - ymin)) / 4;
        ink +=
            `<path stroke="#d1dfdc" d="M ${left},${py(n)} H ${right}"/>` +
            label(left - 9, py(n) + 4, format(n), "end");
    }
    const gap = xmax - xmin;
    const slots = gap > 40 ? 6 : 4;
    for (let j = 0; j <= slots; j++) {
        const x =
            Number.isInteger(xmin) && Number.isInteger(xmax) && gap >= slots
                ? Math.round(xmin + (gap * j) / slots)
                : xmin + (gap * j) / slots;
        ink += label(
            px(x),
            base + 19,
            val(Number(x.toPrecision(3))),
            j === 0 ? "start" : j === slots ? "end" : "middle",
        );
    }
    ink += label((left + right) / 2, H - 3, xlabel);
    for (const [i, layer] of usable.entries()) {
        const clr = layer.color || ["var(--accent)", "#bd592e", "#5d739d", "#98702c"][i % 4];
        let start = true,
            d = "";
        for (let [x, y] of layer.arr) {
            if (y == null) {
                start = true;
                continue;
            }
            d += (start ? "M" : "L") + px(x).toFixed(2) + "," + py(y).toFixed(2) + " ";
            start = false;
        }
        ink += `<path stroke="${clr}" stroke-width="2.6" ${layer.dash ? 'stroke-dasharray="6 4"' : ""} d="${d}" fill="none"/>`;
    }
    for (let [x, y, l, color] of points)
        if (y != null)
            ink += `<circle cx="${px(x)}" cy="${py(y)}" r="4.4" fill="${color || "#b25223"}" stroke="white" stroke-width="1.1"><title>${tex(l)}</title></circle>`;
    return `<figure><figcaption>${tex(ylabel)}</figcaption><svg class="plot" viewBox="0 0 ${W} ${H}" role="img" aria-label="${tex(desc)}">${ink}</svg>${legend ? `<div class="legend">${usable.map((r, i) => `<span><i style="background:${r.color || ["var(--accent)", "#bd592e", "#5d739d", "#98702c"][i % 4]}"></i>${tex(r.name)}</span>`).join("")}</div>` : ""}<figcaption>${desc}</figcaption></figure>`;
}
const variants = {}, proposalById = {}, inventoryNames = {}, allNames = {};
for (const r of allRaw) {
    for (const q of r.choices) {
        proposalById[q.entry] = q;
        if (q.metric) (variants[q.metric] ??= []).push(q);
    }
    for (const [role, ids] of Object.entries(r.backfill || {})) {
        for (const id of ids) {
            (inventoryNames[id] ??= {})[role] ??= r.raw;
            (allNames[id] ??= new Set()).add(r.raw);
        }
    }
}
const allReferences = (r) => [...new Set(Object.values(r.backfill || {}).flat())].map(
    (id) => proposalById[id],
);
const laterGroup = (r) => {
    if (r.origin === "Later candidate") return "screened";
    if (!r.backfill) return null;
    if (r.backfill.proposal) return "defined";
    return Object.keys(r.backfill).every((k) => k === "target") ? "guidance" : "other";
};
const groupNames = {
    screened: "Screened separately",
    defined: "Definitions",
    guidance: "Recommendation terms",
    other: "Other names and protocols",
};
const isCatalogue = (r) => ["Catalogue comparison", "Family review"].includes(r.origin);
const sourceNames = (r) => r.urls.map((url) => sourceLink(url)).join(" · ");
const owners = (k) => variants[k] || [];
const outgoing = (status) =>
    typeof status === "number"
        ? "Out · " + stepLabel(status)
        : status === "joint"
          ? "Set aside"
          : status === "selection"
            ? "Larger panel"
            : "Final formula";
function tag(s) {
    return mark(outgoing(s), s == null ? "keep" : typeof s === "number" ? "cut" : "");
}
const period = (code) =>
    ({
        "I-1971": "NHANES I",
        "II-1976": "NHANES II",
        III: "NHANES III",
        A: "1999–00",
        B: "2001–02",
        C: "2003–04",
        D: "2005–06",
        E: "2007–08",
        F: "2009–10",
        G: "2011–12",
        H: "2013–14",
        I: "2015–16",
        J: "2017–18",
    })[code] || tex(code);
const duration = (ph) =>
    ph?.first_age != null
        ? ph.last_age
            ? ph.first_age + "–" + ph.last_age
            : ph.first_age + " onward"
        : "—";
function topic(k) {
    const r = measures[k],
        first = raw[r.raw];
    return [
        r.name,
        r.unit,
        first.name,
        first.domain,
        first.kind,
        ...owners(k).map((q) => [q.name, raw[q.raw].name]),
        ...owners(k).flatMap((q) => [...(allNames[q.entry] || [])].map((id) => raw[id].name)),
        r.decisions[6]?.target,
        r.decisions[5]?.route,
        shorthand[k] || "",
    ]
        .flat(2)
        .join(" ");
}
const shorthand = {
    7: "sbp bp systolic",
    8: "dbp bp diastolic",
    20: "abdominal girth",
    53: "grip strength handgrip",
    81: "fev1 forced expiratory volume",
    82: "fvc spirometry",
    83: "FEV1/FVC",
    84: "pef peak flow spirometry",
    85: "fasting glucose fpg",
    87: "hba1c a1c",
    106: "rdw red blood cell distribution width",
    117: "cysC kidney",
    221: "BIA impedance phase angle",
    570: "hsCTnT hs TnT high sensitivity troponin",
    966: "two hour OGTT oral glucose tolerance",
    2235: "MMA",
    2489: "ApoB/A1 ApoAI ApoB ApoA1",
    118: "UACR ACR urine albumin creatinine kidney",
    1125: "hscrp c reactive protein",
    135: "ESR sedimentation rate sed rate",
    911: "chair stands rises 5xsts five fast",
    958: "blood sugar serum glucose",
    1594: "FEF2575 lung spirometry",
    7048: "waist thigh",
    7074: "combined hand grip",
};
const keysFor = {};
function queryTerm(item, search) {
    return !search || item.search.includes(search);
}
function gripSourceLink(n) {
    return sourceLink(book.docs[n]?.url, book.docs[n]?.source);
}
const actualStage = (m, sex) => (sex === "either" ? m.exit : m[sex]?.exit);
const inRound = (m, i, sex) =>
    i < 8
        ? (m.exit || 12) >= i
        : !!m[sex === "either" ? people[0] : sex] &&
          (!Number.isInteger(actualStage(m, sex)) || actualStage(m, sex) >= i);
const keptIn = (m, i, sex) => inRound(m, i, sex) && actualStage(m, sex) !== i;
const rawAction = (r) => r.backfill ? groupNames[laterGroup(r)] :
    !r.choices.length
        ? r.old.reason === "cover"
            ? "Related test kept"
            : "No direct output"
        : r.choices.length > 1
          ? "Split into " + r.choices.length
          : r.choices[0].decision === "rating"
            ? "Rating removed"
            : r.choices[0].decision === "alias"
              ? "Merged"
              : measures[r.choices[0].metric].exit === 1
                ? "Removed"
                : r.recheck
                  ? "Restored"
                  : r.origin
                    ? "Added"
                    : r.name === r.choices[0].name
                      ? "Kept"
                      : "Defined";
const namesByMetric = (k) => owners(k).map((q) => raw[q.raw].name);
const countsBy = (items, field) =>
    items.reduce((a, i) => {
        const key = field(i) || "Unknown";
        a[key] = (a[key] || 0) + 1;
        return a;
    }, {});
const ordered = (obj) => Object.entries(obj).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
const archivedLabels = Object.values(book.grouped.rows);
const groupedByFamily = new Map();
for (const r of archivedLabels) {
    if (!groupedByFamily.has(r.group)) groupedByFamily.set(r.group, []);
    groupedByFamily.get(r.group).push(r);
}
const groupedResults = archivedLabels.map((r) => ({
    id: r.raw, raw: r, name: r.name, domain: r.domain,
    search: normalize([r.name, r.domain, r.specimen, raw[r.group].name,
        ...r.choices.map((c) => c.name)].join(" ")),
}));
const familyPath = (key) => "inventory/grouped?group=" + key;

function sourceMember(r) {
    const choice = r.choices[0],
        owner = choice ? book.grouped.rows[book.grouped.lookup[choice.metric]] : r;
    let h = step("Grouped label · " + r.domain, r.name,
        tex([r.kind, r.specimen, r.unit].filter(Boolean).join(" · ")));
    h += `<p>${entryLink(r.group)} · ${sourceNames(r)}</p><p class="share">This original label is included in the family above. It adds no extra measurement to the totals.</p>`;
    if (r.recovered) h += `<p>${tex(r.recovered)}</p>`;
    if (choice?.decision === "alias")
        h += `<p>We merged this name into ${entryLink(owner.raw)}.</p>`;
    const original = owner.choices[0];
    h += rowT(1, !!original, tex(original?.name || raw[r.group].family.batch.reason));
    for (const [index, id] of (owner.reasonIds || []).entries()) {
        const d = book.grouped.reasons[id];
        h += rowT(index + 2, d.allow, d.route ? accessEvidence(d.route) : decisionEvidence(d));
    }
    return h + pages([familyPath(r.group), "All labels in this group"], ["entry/" + r.group, "Family and exceptions"]);
}

function memberList(key, family) {
    const batch = family.batch;
    if (!batch) return "";
    const ids = groupedByFamily.get(Number(key));
    const separately = batch.keep.filter((j) => !family.examples.includes(j));
    return `<h2>How we counted this family</h2><p>${tex(batch.basis)}</p>
        <p>${pathLink(familyPath(key), "Search " + fmt(ids.length) + " grouped labels")} ·
        ${Object.entries(batch.counts).map(([k, n]) => fmt(n) + " out at Step " + k).join(" · ")}</p>
        ${batch.reason !== family.why ? "<p>" + tex(batch.reason) + "</p>" : ""}
        ${separately.length ? explain("Other entries kept separate (" + fmt(separately.length) + ")",
            "<ul>" + separately.map((j) => "<li>" + entryLink(j) + "</li>").join("") + "</ul>") : ""}`;
}

const dollars = (n) => n == null ? "No complete price" : "$" + fmt(n, 2);
function quoteLines(route) {
    const paid = new Set();
    const parts = [];
    for (const key of route.items) {
        const q = book.quotes[key];
        const fee = q.fee && !paid.has(q.provider);
        paid.add(q.provider);
        parts.push(sourceLink(q.source, q.provider + " · " + q.product) +
            " " + dollars(q.price) +
            (fee ? " + " + sourceLink(q.service, dollars(q.fee) + " required fee") : "") +
            (q.note ? '<span class="sub">' + tex(q.note) + "</span>" : ""));
    }
    return parts.join("<br>");
}
function purchaseTerms(key) {
    const route = book.routes[key];
    const terms = route.items.flatMap((id) => {
        const q = book.quotes[id];
        return [q.provider, q.product];
    });
    return normalize([route.definition, ...terms].join(" "));
}
function visitSummary() {
    const v = book.visit;
    return bar("Reference visit", v.options.map((o) => [tex(o.provider), dollars(o.total)])) +
        `<p>We used the middle quote, <strong>${dollars(v.benchmark)}</strong>. A price within that budget counted only where the exact result was widely available.</p>` +
        explain("What each visit includes", `<p>${tex(v.visit)} · ${tex(v.market)} · ${tex(v.date)}</p>` +
            table(["Order", "Price with fees"], v.options.map((o) => [quoteLines(o), dollars(o.total)])) +
            `<p>${tex(v.basis)}</p><p>${tex(v.limits)}</p>`);
}
function accessEvidence(key) {
    const a = book.routes[key];
    let h = `<p><b>${tex(key)}.</b> ${a.uncertain ? mark("Borderline") + " " : ""}${tex(a.definition)}</p>`;
    if (a.items.length) {
        const caption = a.available ? "Listed cost" : "Related costs";
        h += `<p>${caption} · ${dollars(a.total)} · ${pathLink("step-6", dollars(book.visit.benchmark) + " benchmark")}</p>` +
            explain("Price and source" + (a.items.length > 1 ? "s" : ""), quoteLines(a));
    }
    if (a.caution) h += `<p>${tex(a.caution)}</p>`;
    return h + sourceLink(a.reference || a.source, "Protocol or availability");
}
function decisionEvidence(d) {
    return (d.uncertain ? mark("Uncertain") + " " : "") + decisionText(d) + " " +
        sourceLink(d.reference || d.source, "Evidence");
}

const familyList = allRaw.filter((r) => r.family);
const individualList = allRaw.filter((r) => !r.family);
const domains = ordered(countsBy(individualList, (r) => r.domain));
const familySize = (f) => (typeof f.count === "number" ? fmt(f.count) : tex(f.count));
const familyDecision = (f) =>
    f.stop_step ? "Out · " + stepLabel(f.stop_step - 1) : "Mixed";
function catalogueGrid(list, view, filter, from) {
    return `<div class="grid">${list.map(([key, n]) => `<a href="#${publicView(view)}?${from ? `from=${encodeURIComponent(from)}&amp;` : ""}${filter}=${encodeURIComponent(key)}" style="--amount:${(n / list[0][1]) * 100}%">${tex(key)} <strong>${fmt(n)}</strong></a>`).join("")}</div>`;
}

function reviewLink(d, full = false) {
    const work = book.bibliography[d.reference];
    if (!work) return "";
    const label = work.journal + " · " + work.year;
    const title = full ? "<p>" + tex(work.title) + "</p>" : "";
    const alt = full && work.pmid
        ? " · " + further("https://europepmc.org/article/MED/" + work.pmid, "Europe PMC") : "";
    return title + sourceLink(d.reference, label) + alt;
}
function decisionText(d) {
    return (d.criterion ? "<b>" + tex(d.criterion) + ".</b> " : "") + tex(d.reason);
}
function reasonShort(m, i, sex) {
    const d = m.decisions[i],
        f = m[sex];
    if (i === 1) return tex(d?.reason || m.definition || m.unit);
    if (i <= 4) return (d.uncertain ? mark("Uncertain") + " " : "") + decisionText(d);
    if (i === 5) {
        const a = book.routes[d.route];
        return tex(d.route) + (a.total == null ? "" : " · " + (a.available ? "" : "related offer ") + dollars(a.total)) +
            (a.uncertain ? " " + mark("Borderline") : "") + '<span class="sub">' + tex(a.definition) + "</span>";
    }
    if (i === 6) return tex(d.allow ? d.match + " · " + d.target : d.reason);
    if (i === 7) return tex(d.note) + " " + reviewLink(d);
    if (!f) return "—";
    if (!inRound(m, i, sex)) return `<span class="sub">${tex(outgoing(f.exit))}</span>`;
    const p = f.phase,
        t = f.mortality;
    if (f.exit === i && i < 11) return mark(tex(f.reason), "cut");
    if (i === 8)
        return `${fmt(f.profile?.n)} measured<span class="sub">${fmt(f.profile?.linked)} with linkage</span>`;
    if (i === 9)
        return `${p.sign === 1 ? "↑ after low" : "↓ after high"} · ${p.bracket.join("–")}<span class="sub">${val(p.level)} ${tex(p.unit)}</span>`;
    if (i === 10) return mark(p.favorable === "higher" ? "Higher favorable" : "Lower favorable", "keep");
    return (
        mark(dec(t.c), t.pass ? "keep" : "cut") +
        `<span class="sub">${dec(t.lo)} to ${dec(t.hi)} · q ${prob(t.q)}</span>`
    );
}
function notableExclusions(page, sex) {
    const block = book.exclusions[page];
    if (!block) return "";
    const rows = block.rows.filter(({group}) =>
        !people.includes(sex) || !group || group === "Both sexes" || group.toLowerCase() === sex
    );
    if (!rows.length) return "";
    const items = rows.map(({path, name, reason, group}) => {
        const label = group && !people.includes(sex) ? ' <small>(' + tex(group.toLowerCase()) + ')</small>' : "";
        return '<li>' + pathLink(path, tex(name)) + label + ' — ' + tex(reason) + '</li>';
    });
    return explain(tex(block.title), '<ul class="excluded">' + items.join("") + '</ul>');
}
function quick(i) {
    const examples = [
        [["entry/13", "One idea, six HRV tests"], ["test/7", "Systolic pressure"]],
        [["test/1125", "CRP and hs-CRP"], ["entry/703", "Counting a pulse"], ["test/525", "Procedure time"]],
        [["test/116", "Estimated filtration"], ["test/109", "Creatinine"], ["test/117", "Cystatin C"]],
        [["test/7197", "Everyday pace"], ["test/64", "Timed walk"], ["test/39", "Cooper test"], ["test/1517", "Cotinine"], ["test/1512", "Blood lead"]],
        [["test/26", "Height"], ["test/31", "Waist divided by height"]],
        [["test/1801", "A trip to the dentist"], ["test/52", "Leg press"], ["test/7182", "Leg press power"]],
        [["test/41", "Ground contact time"], ["test/6693", "Estimated oxygen uptake"]],
        [["test/39", "Cooper distance"], ["test/6693", "The conversion equation"]],
        [["test/6462", "Why HRV fell out"], ["test/911", "Chair rises"]],
        [["test/7", "Systolic pressure"], ["test/8", "Diastolic pressure"]],
        [["test/847", "C-peptide"], ["test/6644", "HOMA1-β"]],
        [["test/7", "Systolic pressure"], ["test/742", "Automated cuff only"], ["test/7074", "Two-hand grip"]],
    ];
    return '<p class="share">Follow an example · ' + examples[i].map(([path, text]) => pathLink(path, text)).join(" · ") + '</p>';
}
const userOptions = (pairs, selected) =>
    pairs
        .map(
            ([v, t]) =>
                `<option value="${tex(v)}"${v === selected ? " selected" : ""}>${tex(t)}</option>`,
        )
        .join("");
function catRows(i, sex, view) {
    if (i === 0 && view === "grouped") return groupedResults;
    if (i === 0 || (i === 1 && ["unmapped", "split", "added", "rechecked", "different"].includes(view)))
        return allRaw
            .filter((r) => {
                if (r.family) return i === 0 && ["families", "all"].includes(view);
                if (view === "families") return false;
                if (view === "backfilled") return !!laterGroup(r);
                if (i === 1 && r.backfill) return false;
                if (view === "unmapped") return !r.choices.length;
                if (view === "new") return isCatalogue(r);
                if (view === "split") return r.choices.length > 1;
                if (view === "added") return r.origin || (r.old && r.choices.length);
                if (view === "rechecked") return r.recheck;
                if (view === "different")
                    return (
                        r.choices.length === 1 &&
                        r.choices[0].name !== r.name &&
                        r.choices[0].decision === "retain"
                    );
                return true;
            })
            .map((r) => ({
                id: r.raw,
                raw: r,
                name: r.name,
                domain: r.domain,
                search: (keysFor["u" + r.raw] ??= normalize(
                    [
                        r.name,
                        r.domain,
                        r.kind,
                        r.specimen,
                        r.unit,
                        ...(r.family
                            ? [r.family.samples, r.family.catalogue, r.family.scope, r.family.unit]
                            : []),
                        ...r.choices.map((c) => c.name + " " + (shorthand[c.metric] || "")),
                        ...allReferences(r).map((c) => [c.name, raw[c.raw].name, shorthand[c.metric] || ""].join(" ")),
                        ...r.urls.map((u) => new URL(u).hostname),
                    ].join(" "),
                )),
            }));
    if (i === 1 && ["merged", "ratings"].includes(view))
        return allRaw.flatMap((r) =>
            r.choices
                .filter((c) => c.decision === (view === "merged" ? "alias" : "rating"))
                .map((q) => ({
                    id: q.entry,
                    raw: r,
                    name: q.name,
                    domain: r.domain,
                    mapping: q,
                    search: normalize([q.name, r.name, q.metric && measures[q.metric].name].join(" ")),
                })),
        );
    return allMetrics
        .filter((m) => {
            if (!inRound(m, i, sex)) return false;
            if (view === "lost") return actualStage(m, sex) === i;
            if (view === "kept") return keptIn(m, i, sex);
            if (i === 1 && ["procedure", "rating"].includes(view))
                return m.decisions[1]?.kind === view;
            if (view === "uncertain" && i >= 3 && i <= 5) {
                const d = m.decisions[i];
                return i === 5 ? !!book.routes[d.route].uncertain : !!d.uncertain;
            }
            if (i === 3 && view === "exposure") return book.exposures.includes(m.metric);
            if (i >= 6 && i <= 7 && view === "rechecked") return !!m.decisions[i].recheck;
            if (i === 8 && view === "new") return book.newReviews.includes(m.metric);
            if (i === 8 && view === "no")
                return !(sex === "either" ? people : [sex]).some((s) => m[s]?.profile);
            if (i === 11 && view === "selected")
                return (sex === "either" ? people : [sex]).some((s) => m[s].exit === null);
            return true;
        })
        .map((m) => ({
            id: m.metric,
            m,
            name: m.name,
            domain: raw[m.raw].domain,
            search: (keysFor[m.metric] ??= normalize(topic(m.metric))) +
                (i === 5 ? " " + purchaseTerms(m.decisions[5].route) : "") +
                (i === 7 ? " " + normalize(Object.values(book.bibliography[m.decisions[7].reference] || {}).join(" ")) : ""),
        }));
}
function roundRows(row, i, sex, view) {
    let { raw: r, m, mapping: q } = row;
    if (r?.group) {
        return [entryLink(r.raw) + '<span class="sub">' + tex(r.unit || r.kind) + "</span>", entryLink(r.group), tag(r.stop - 1)];
    }
    if (r?.family) {
        const f = r.family;
        const heading = entryLink(r.raw) + `<span class="sub">${tex(f.samples)}</span>`;
        const total = familySize(f) + `<span class="sub">${tex(f.unit)}</span>`;
        return view === "families"
            ? [heading, total, mark(familyDecision(f)) + `<span class="sub">${tex(f.why)}</span>`]
            : [heading, tex(r.domain), total, mark(familyDecision(f))];
    }
    if (i === 0 && (view === "new" || (view === "backfilled" && !r.backfill))) {
        const c = r.choices[0],
            m = measures[c.metric];
        const note = !m.men
            ? reasonShort(m, m.exit, sex)
            : people.map((s) => sideName(s) + " " + tag(m[s].exit)).join(" ");
        const outcome = m.men ? note : `${tag(m.exit)}<span class="sub">${note}</span>`;
        const name = metricLink(c.metric) + `<span class="sub">${tex(c.unit)}</span>`;
        return view === "backfilled"
            ? [name + entryLink(r.raw, "Screened separately"), outcome]
            : [name, entryLink(r.raw, r.domain), outcome];
    }
    if (view === "backfilled") {
        const refs = allReferences(r);
        const label = laterGroup(r) === "guidance" ? "Related to " : "Links to ";
        return [
            entryLink(r.raw) + `<span class="sub">${tex(r.kind)}</span>`,
            refs.length === 1 && refs[0].metric
                ? metricLink(refs[0].metric, refs[0].name)
                : entryLink(r.raw, label + fmt(refs.length) + " readings"),
        ];
    }
    if (q)
        return [
            entryLink(r.raw, q.name),
            tex(q.unit),
            q.metric ? metricLink(q.metric) : "Personal judgment",
            tex(r.name),
        ];
    if (r)
        return [
            entryLink(r.raw) + `<span class="sub">${tex(r.kind)}</span>`,
            tex(r.domain),
            tex(r.unit || "—"),
            i === 0
                ? rawAction(r)
                : view === "unmapped"
                  ? tex(r.old.note || r.old.reason)
                  : r.choices
                        .map((q) => (q.metric ? metricLink(q.metric, q.name) : tex(q.name)))
                        .join(" · "),
        ];
    const title = metricLink(m.metric) + `<span class="sub">${tex(m.unit)}</span>`;
    if (i === 11 && sex !== "either") {
        const t = m[sex].mortality;
        return [
            title,
            mark(t.pass ? "Pass" : "Out", t.pass ? "keep" : "cut"),
            ci(t),
            prob(t.q),
            fmt(t.n),
            fmt(t.deaths),
            fmt(t.pairs),
        ];
    }
    if (i >= 8)
        return [
            title,
            ...(sex === "either" ? people : [sex]).map((s) => reasonShort(m, i, s)),
            mark(keptIn(m, i, sex) ? "Pass" : "Out", keptIn(m, i, sex) ? "keep" : "cut"),
        ];
    if (i === 1)
        return [
            title,
            entryLink(m.raw),
            tex(m.decisions[1]?.reason || m.definition || "Distinct quantitative result"),
        ];
    return [
        title,
        mark(m.exit === i ? "Out" : "Pass", m.exit === i ? "cut" : "keep"),
        reasonShort(m, i, sex),
    ];
}
function roundHeads(i, sex, view) {
    if (i === 0 && view === "grouped") return ["Original label", "Included in", "Shared outcome"];
    if (i === 0 && view === "families")
        return ["Family and examples", "Approximate size", "Shared decision or exceptions"];
    if (i === 0 && view === "new") return ["New candidate", "Entry and source", "Outcome"];
    if (i === 0 && view === "backfilled") return ["Name and origin", "Outcome or related reading"];
    if (i === 0 && view === "all") return ["Starting entry", "Category", "Unit or scope", "Decision"];
    if (i === 0 || (i === 1 && ["unmapped", "split", "added", "rechecked", "different"].includes(view)))
        return [
            "Starting entry",
            "Category",
            "Unit",
            i === 0
                ? "First decision"
                : view === "unmapped"
                  ? "Archived reason"
                  : "Resulting measurements",
        ];
    if (["merged", "ratings"].includes(view))
        return [
            "Quantified name",
            "Unit",
            view === "merged" ? "Merged into" : "Reason",
            "Starting entry",
        ];
    if (i === 1) return ["Measurement", "From", "Decision"];
    if (i === 11 && sex !== "either")
        return ["Measurement", "Result", "C and 95% CI", "Adjusted P", "People", "Deaths", "Pairs"];
    if (i >= 8)
        return ["Measurement", ...(sex === "either" ? ["Men", "Women"] : [sideName(sex)]), "Result"];
    return [
        "Measurement",
        "Result",
        ["", "", "Age", "What it measures", "Can it change?", "Route", "Match", "Review evidence"][i],
    ];
}
function recognizedBy(rows, doc) {
    return rows.filter(({m}) => m.decisions[6]?.allow && m.decisions[6].doc === doc);
}
function browserPage(i, choice, params) {
    const title = book.rounds[i],
        prev = i < 8 ? book.counts.rounds[i - 1] : null;
    const sex =
        i < 8 ? "either" : ["men", "women"].includes(params.get("sex")) ? params.get("sex") : "either";
    const slug = i ? "r" + i : "inventory";
    const n = (k) => (k < 8 ? book.counts.rounds[k] : book.bySex["r" + k][sex]);
    let views =
        i === 0
            ? [
                  ["all", "All entries"],
                  ["individual", "Individual entries"],
                  ["families", "Families"],
                  ["grouped", "Grouped labels"],
                  ["new", "Catalogue additions"],
                  ["backfilled", "Added from later steps"],
                  ["rechecked", "Revisited"],
              ]
            : i === 1
              ? [
                    ["kept", "Kept"],
                    ["unmapped", "No quantitative output"],
                    ["merged", "Merged"],
                    ["ratings", "Ratings"],
                    ["lost", "Further exclusions"],
                    ["rating", "Scores with ratings"],
                    ["procedure", "Procedure and quality"],
                    ["split", "Split"],
                    ["different", "Renamed or redefined"],
                    ["added", "Added or restored"],
                ]
              : [
                    ["all", "All considered"],
                    ["kept", "Kept"],
                    ["lost", "Excluded"],
                ];
    if (i >= 3 && i <= 5) views.push(["uncertain", i === 5 ? "Borderline" : "Uncertain"]);
    if (i === 3) views.push(["exposure", "New dose exclusions"]);
    if (i === 6 || i === 7) views.push(["rechecked", "Additional checks"]);
    if (i === 8) views.push(["new", "New to the data search"]);
    if (i === 8) views.push(["no", "No matched profile"]);
    if (i === 11) views.push(["selected", "In the clock"]);
    const view = views.some((v) => v[0] === choice) ? choice : views[0][0];
    const candidates = catRows(i, sex, view);
    const from = view === "backfilled" && Object.hasOwn(groupNames, params.get("from"))
        ? params.get("from") : "";
    const source = i === 6 && view === "kept" ? book.docs[Number(params.get("source"))] : null;
    const group = view === "grouped" && groupedByFamily.has(Number(params.get("group"))) ? Number(params.get("group")) : null;
    const data = group ? candidates.filter(({ raw }) => raw.group === group)
        : source ? recognizedBy(candidates, source.doc)
        : from ? candidates.filter(({ raw }) => laterGroup(raw) === from) : candidates;
    // A link on a count should open the list itself. The chapter link opens the rationale first.
    const focused = i >= 2 && ["kept", "lost", "uncertain", "exposure"].includes(view);
    let h = step(
        stepLabel(i),
        i ? title[0] : "The measurement inventory",
        focused ? "" : tex(title[1]),
    );
    let context = focused ? "<p>" + tex(title[1]) + "</p>" : "";
    if (i === 0) {
        h += bar("Inventory", [
            ["Individual entries", fmt(n(0))],
            ["Family entries", fmt(book.counts.family_rows)],
            ["Total rows", fmt(book.counts.inventory_rows)],
        ]);
        if (view === "grouped") {
            h += '<p>' + fmt(candidates.length) + " original labels are now grouped into " +
                fmt(groupedByFamily.size) + " families. Search here to see which family contains a particular result. " +
                "These labels add no extra rows to the screening counts.</p>";
            if (group) h += '<p>' + entryLink(group) + ' · ' + pathLink("inventory/grouped", "All groups") + '</p>';
        }
        if (view === "families")
            h += `<p>A shared exclusion gives one reason that covers the stated scope. Individual tests may have stopped sooner. Where the family is mixed, follow its examples for separate decisions.</p>`;
        if (view === "backfilled")
            h += `<p>We added ${fmt(candidates.length)} names found later in the study. ${fmt(book.counts.later_candidates)} needed new decisions. The others lead to existing measurements.</p>`;
        if (view === "new")
            h += `<p>These are the ${fmt(data.length)} additions to the original 8,900. Open a name to see the definition and how far it got. We also restored ${entryLink(1221, "a grip test")} from the original list.</p>`;
    } else {
        if (i >= 8)
            h += choose(
                ["either", ...people].map((s) => [
                    slug + "/" + view + "?sex=" + s,
                    sideName(s),
                    s === sex,
                ]),
                "Sex",
            );
        h +=
            i === 1
                ? bar("Defining measurements", [
                      ["Starting entries", fmt(prev)],
                      ["With a direct output", fmt(book.counts.represented_seeds)],
                      ["Proposed readings", fmt(book.counts.expanded)],
                      ["Distinct and objective", fmt(n(1))],
                  ])
                : bar("Result", [
                      ["Considered", fmt(n(i - 1))],
                      ["Kept", fmt(n(i))],
                      ["Excluded", fmt(n(i - 1) - n(i))],
                      ...(sex === "either" && i >= 8
                          ? [["Both sexes", fmt(book.bySex[slug].both)]]
                          : []),
                  ]);
        if (i === 1)
            context += `<p>The inventory includes ${pathLink("inventory/backfilled", fmt(book.counts.backfilled) + " names linked to earlier decisions")}. One entry can produce several readings. Of ${fmt(book.counts.expanded)} outputs, we merged ${fmt(book.counts.decisions.alias)}, removed ${fmt(book.counts.decisions.rating)} ratings and set aside ${fmt(book.counts.corrections.rating)} more that depend on judgment and ${fmt(book.counts.corrections.procedure)} that describe the procedure or data quality.</p>`;
        if (i === 11)
            context += `<p>We compared people of the same recorded sex, examination age in years and survey wave. C is the share of comparable pairs ranked correctly, counting ties as half. We required C above 0.50 and an adjusted P value (q) at most 0.05. ${docLink("screen", "See a pair worked out")}</p>`;
        context += quick(i);
    }
    if (i === 8)
        context += `<p class="share">${pathLink("surveys", "Participants and survey files")}</p>`;
    if (i === 3)
        context += `<p class="share">${pathLink("step-4/exposure", fmt(book.exposures.length) + " newly excluded dose readings")} · ${docLink("behavior-review", "Exposure, activity and the grouped measurements")}</p>`;
    if (i === 5) context += visitSummary() + '<p class="share">' + docLink("costs", "Prices, access and sensitivity to the budget") + '</p>';
    if (i === 6)
        context += `<p class="share">${pathLink("sources", "Browse all " + book.counts.documents + " recommendation sources")}</p>`;
    if (i === 9)
        context += `<p class="share">Open a measurement to see its curve, age bands and the comparison among known 15-year survivors.</p>`;
    if (i === 0)
        context += explain(
            "How many possible readings do these rows represent?",
            `<p>${entryLink(100001, "Genotyping")} could report alleles at roughly 1.17 billion catalogue identifiers. ${entryLink(100005, "DNA methylation")} could report fractions at roughly 28.2 million CpG sites. The catalogue includes variants outside our inherited subset.</p><p>Those are two different kinds of reading, even at the same DNA position. Other catalogues overlap or count tests, panels and formulas in different units. We cannot give a reliable grand total. The ${fmt(n(0))} entries include related names. We screen each distinct measurement once. ${docLink("coverage", "What we compared and what we missed")}</p>`,
        );
    context += notableExclusions(book.chapters[chapterOf(i)].page, sex);
    const summary = i === 5 ? "How we set the " + dollars(book.visit.benchmark) + " budget" : "Rule and examples";
    h += focused ? explain(summary, context) : context;
    const categories = ordered(countsBy(data, (r) => r.domain));
    const selected = categories.some((d) => d[0] === params.get("category"))
        ? params.get("category")
        : "";
    let text = params.get("q") || "",
        category = selected;
    let sort = params.get("sort") || "source",
        page = Math.max(1, Number(params.get("page")) || 1);
    const sorts = [
        ["source", "Original order"],
        ["name", "A to Z"],
        ...(view !== "backfilled" || from === "screened" ? [["later", "Went furthest"]] : []),
    ];
    if (i === 11 && sex !== "either") sorts.unshift(["rank", "Highest C"], ["q", "Smallest adjusted P"]);
    if (i === 11 && sex !== "either" && !params.get("sort")) sort = "rank";
    h += choose(
        views.map(([key, name]) => [
            slug + "/" + key + (i >= 8 ? "?sex=" + sex : ""),
            name,
            key === view,
        ]),
        "Disposition",
    );
    if (source) {
        h += `<p>${sourceLink(source.url, source.source)} · ${fmt(data.length)} of ${fmt(candidates.length)} matches · ${pathLink("r6/kept", "Clear source")}</p>`;
    }
    if (view === "backfilled") {
        const totals = countsBy(candidates, (x) => laterGroup(x.raw));
        h += choose([["inventory/backfilled", "All " + fmt(candidates.length), !from],
            ...Object.entries(groupNames).map(([id, label]) =>
                ["inventory/backfilled?from=" + id, label + " · " + fmt(totals[id] || 0), from === id]),
        ], "Where the name came from");
    }
    h += `<div class="bar"><input type="search" id="find" aria-label="Find a measurement" placeholder="${i === 7 ? "Find a test, paper or PMID" : i === 5 ? "Find a test, product or lab" : "Find a name, organ or test"}" value="${tex(text)}"><select id="selectCategory" aria-label="Filter by category"><option value="">All ${categories.length} categories</option>${userOptions(
        categories.map(([c, n]) => [c, c + " (" + fmt(n) + ")"]),
        selected,
    )}</select><select aria-label="Order" id="order">${userOptions(sorts, sort)}</select></div>`;
    if (!i)
        h += explain(
            "Browse the " + categories.length + " categories",
            catalogueGrid(categories, slug + "/" + view, "category", from),
            false,
        );
    if (i === 0 && view === "all") h += '<div id="groupMatches" class="share" aria-live="polite"></div>';
    h += `<div class="lineup"><span id="nfound" aria-live="polite"></span><span class="pageNav" id="topPages"></span></div><div id="listing"></div><div class="lineup"><span class="share">Open a name for the evidence.</span><span class="pageNav" id="bottomPages"></span></div>`;
    h += pages(
        !i ? null : i === 1 ? chapters[0] : ["r" + (i - 1), roundNames[i - 1]],
        i === 11
            ? ["joint", methodNames.joint]
            : ["r" + (i + 1), book.chapters[chapterOf(i + 1)].title],
    );
    $("main").innerHTML = h;
    const size = 24;
    function redraw(change = false) {
        const search = normalize(text);
        let rows = data.filter((r) => (!category || r.domain === category) && queryTerm(r, search));
        const end = (r) =>
            r.raw?.group ? r.raw.stop - 1 : r.raw?.family
                ? (r.raw.family.stop_step ?? 1) - 1
                : r.m
                  ? actualStage(r.m, sex)
                  : Math.max(
                        1,
                        ...r.raw.choices.map((c) => (c.metric ? measures[c.metric].exit || 12 : 1)),
                    );
        if (sort === "name") rows.sort((a, b) => a.name.localeCompare(b.name));
        if (sort === "later")
            rows.sort(
                (a, b) =>
                    (end(b) === 0 ? 0 : Number(end(b)) || 12) -
                    (end(a) === 0 ? 0 : Number(end(a)) || 12),
            );
        if (i === 11 && sex !== "either" && ["rank", "q"].includes(sort))
            rows.sort((a, b) =>
                sort === "rank"
                    ? b.m[sex].mortality.c - a.m[sex].mortality.c
                    : a.m[sex].mortality.q - b.m[sex].mortality.q,
            );
        const n = Math.max(1, Math.ceil(rows.length / size));
        page = Math.min(Math.floor(page), n);
        const pos = size * (page - 1);
        $("listing").innerHTML = rows.length
            ? table(
                  roundHeads(i, sex, view),
                  rows.slice(pos, pos + size).map((r) => roundRows(r, i, sex, view)),
                  i === 11 && sex !== "either" ? [2, 3, 4, 5, 6] : [],
                  -1,
                  "rows",
              )
            : '<p class="empty">No match here. Try another name or category, or go back to the <a href="#inventory">whole inventory</a>.</p>';
        $("nfound").textContent = rows.length
            ? fmt(pos + 1) + "–" + fmt(Math.min(rows.length, pos + size)) + " of " + fmt(rows.length)
            : "0 matches";
        if ($("groupMatches")) {
            const more = search ? groupedResults.filter((r) => (!category || r.domain === category) && queryTerm(r, search)) : [];
            const query = "q=" + encodeURIComponent(text) + (category ? "&category=" + encodeURIComponent(category) : "");
            $("groupMatches").innerHTML = more.length
                ? "<p>" + pathLink("inventory/grouped?" + query, fmt(more.length) + " matching grouped " + (more.length === 1 ? "label" : "labels")) +
                    " · " + more.slice(0, 2).map((r) => entryLink(r.id)).join(" · ") + "</p>" : "";
        }
        for (const id of ["topPages", "bottomPages"]) {
            $(id).innerHTML =
                n === 1
                    ? ""
                    : `<button type="button" aria-label="Previous page" ${page === 1 ? "disabled" : ""}>←</button> <span class="light">${fmt(page)} / ${fmt(n)}</span> <button type="button" aria-label="Next page" ${page === n ? "disabled" : ""}>→</button>`;
            $(id)
                .querySelectorAll("button")
                .forEach(
                    (b, i) =>
                        (b.onclick = () => {
                            page += i === 0 ? -1 : 1;
                            redraw(true);
                            $("topPages").scrollIntoView({ block: "start" });
                        }),
                );
        }
        if (change) {
            const p = new URLSearchParams();
            if (i >= 8) p.set("sex", sex);
            if (group) p.set("group", group);
            if (from) p.set("from", from);
            if (source) p.set("source", source.doc);
            if (text) p.set("q", text);
            if (category) p.set("category", category);
            if (sort) p.set("sort", sort);
            if (page !== 1) p.set("page", page);
            const route = "#" + publicView(slug) + "/" + view + "?" + p;
            try {
                history.replaceState(null, "", route);
            } catch {}
        }
    }
    $("find").oninput = (e) => {
        text = e.target.value;
        page = 1;
        redraw(true);
    };
    $("selectCategory").onchange = (e) => {
        category = e.target.value;
        page = 1;
        redraw(true);
    };
    $("order").onchange = (e) => {
        sort = e.target.value;
        page = 1;
        redraw(true);
    };
    redraw();
}

const rowT = (round, yes, body, label) =>
    `<section class="decide"><div><h4>${pathLink("r" + round, stepLabel(round))}</h4>${mark(label || (yes ? "Kept" : "Out"), yes ? "keep" : "cut")}</div><div>${body}</div></section>`;
function linkedEntry(r) {
    const targets = new Set(r.backfill.target || []);
    const related = new Set(Object.entries(r.backfill).filter(([role]) => role !== "target").flatMap(([, refs]) => refs));
    const tests = [...related].map((id) => proposalById[id]);
    const title = r.backfill.proposal ? "Where we defined it" :
        r.backfill.umbrella ? "Which readings does this cover?" :
        r.backfill.ingredient ? "Where we used this reading" : "Related measurements";
    let h = step("Inventory · " + r.domain, r.name, tex([r.kind, r.unit].filter(Boolean).join(" · ")));
    if (tests.length) {
        h += `<h2>${title}</h2>`;
        h += table(["Starting entry", "Measurement we screened", "Outcome"], tests.map((q) => [
            entryLink(q.raw),
            (q.metric ? metricLink(q.metric, q.name) : tex(q.name)) + `<span class="sub">${tex(q.unit)}</span>`,
            q.metric ? endLabel(measures[q.metric]) : "Rating removed",
        ]));
        if (tests.length === 1 && tests[0].definition && r.backfill.proposal)
            h += `<p>${tex(tests[0].definition)}</p>`;
        if (r.backfill.protocol || r.backfill.archive)
            h += "<p>Open the measurement to see the protocol used at each step. The outcome belongs to the version we screened.</p>";
        if (r.backfill.ingredient)
            h += "<p>Each result above uses this reading as an ingredient. We tested the combined result.</p>";
        h += `<p class="share">${sourceNames(r)}</p>`;
    }
    if (targets.size) {
        h += "<h2>Where the recommendations came in</h2>";
        h += "<p>We recorded this term when matching measurements to recommendations. The table shows the connection we made. A source can discuss a topic without endorsing every test we linked to it.</p>";
        h += table(["Measurement we screened", "Connection", "Source"], [...targets].map((id) => {
            const q = proposalById[id], prior = r.priorMatches?.[id];
            const d = prior || measures[q.metric].decisions[6], doc = book.docs[d.doc];
            const status = prior ? "Earlier match. Excluded at " + stepLabel(measures[q.metric].exit) + "." : d.match;
            return [metricLink(q.metric), tex(status), sourceLink(doc.url, doc.source)];
        }));
    }
    return h + pages(["inventory/backfilled", "Names added later"], ["r1", book.chapters[1].title]);
}
function showEntry(k) {
    const r = raw[k];
    if (!r) return book.grouped.rows[k] ? sourceMember(book.grouped.rows[k]) : missingPage();
    if (r.family) {
        const f = r.family;
        return (
            step("Measurement family · " + r.domain, r.name, familySize(f) + " " + tex(f.unit)) +
            `<p>${tex(f.scope)}</p><p>${sourceLink(r.urls[0], f.catalogue)}</p>
    <h2>${f.stop_step ? pathLink("r" + (f.stop_step - 1), familyDecision(f)) : "Members have different outcomes"}</h2>
    <p>${tex(f.why)}</p><p class="share">${f.stop_step ? "This exclusion applies to the whole group as defined here. Individual examples may stop at an earlier step." : "This count describes the catalogue. Its members have no single exclusion."} We counted this as one family entry.</p>
    ${memberList(k, f)}<h2>Examples</h2><p>${tex(f.samples)}</p><h3>Related entries screened individually</h3>` +
            table(
                ["Entry", "What we counted", "Disposition"],
                f.examples.map((j) => {
                    const q = raw[j];
                    return [
                        entryLink(j),
                        tex(q.kind),
                        q.choices.length
                            ? q.choices
                                  .map((c) =>
                                      c.metric
                                          ? metricLink(c.metric, c.name) +
                                            " · " +
                                            endLabel(measures[c.metric])
                                          : tex(c.name),
                                  )
                                  .join("<br>")
                            : tex(rawAction(q)),
                    ];
                }),
            ) +
            pages(["inventory/families", "All families"], ["inventory/new", "New individual candidates"])
        );
    }
    if (r.backfill) return linkedEntry(r);
    const old = r.old,
        re = r.recheck,
        q = r.choices;
    let h = step(
        "Starting entry · " + r.domain,
        r.name,
        tex([r.kind, r.specimen, r.unit].filter(Boolean).join(" · ")),
    );
    const origin = r.origin === "Later candidate" ? "First identified in a later step" :
        isCatalogue(r) ? "Added in the catalogue comparison" : "Original inventory";
    h += `<p>${origin} · ${sourceNames(r)}</p>`;
    const related = familyList.filter((x) => x.family.examples.includes(k) || x.family.batch?.keep.includes(k));
    if (related.length)
        h += `<p class="share">Related families · ${related.map((x) => entryLink(x.raw)).join(" · ")}</p>`;
    if (old) {
        h += `<h2>${q.length ? "Why we brought it back" : "Why it stopped here"}</h2><p>${tex(old.note || "The archive labels this “" + old.reason + "”. No individual rationale survives in the original list.")}</p>`;
        if (re)
            h += `<p><b>On review.</b> ${tex(re.review)} ${(re.related || []).map((j) => metricLink(j)).join(" · ")}</p>`;
    }
    if (q.length) {
        h += `<h2>${q.length === 1 ? "Which result did we use?" : "One entry became " + q.length + " readings"}</h2>`;
        h += table(
            ["Measurement", "First decision", "Last step"],
            q.map((a) => [
                (a.metric ? metricLink(a.metric, a.name) : tex(a.name)) +
                    `<span class="sub">${tex(a.unit)}${inventoryNames[a.entry]?.proposal ? " · " + entryLink(inventoryNames[a.entry].proposal, "Inventory entry") : ""}</span>`,
                a.decision === "alias"
                    ? "Merged into " + metricLink(a.metric)
                    : a.decision === "rating"
                      ? "Depends on a personal rating"
                      : tex(a.definition || "Defined separately"),
                a.metric ? endLabel(measures[a.metric]) : "Rating removed",
            ]),
        );
    }
    return h + pages(chapters[0], ["r1", book.chapters[1].title]);
}
function endLabel(m) {
    if (!m.men) return tag(m.exit);
    return people.map((s) => sideName(s) + " " + tag(m[s].exit)).join(" ");
}
function initial(m) {
    const k = m.metric,
        r = raw[m.raw],
        q = m.decisions;
    let h = step("Measurement · " + r.domain, m.name, tex(m.unit) + " · " + endLabel(m));
    h += `<p class="share">From ${entryLink(r.raw)} · ${sourceNames(r)}</p>`;
    const linked = [...new Set(owners(k).flatMap((a) => [...(allNames[a.entry] || [])]))];
    if (linked.length)
        h += `<p class="share">Also in the inventory · ${linked.map((id) => entryLink(id)).join(" · ")}</p>`;
    if (owners(k).length > 1)
        h += explain(
            "Other names merged into this measurement (" + (owners(k).length - 1) + ")",
            table(
                ["Entry", "Quantified name", "Unit"],
                owners(k)
                    .filter((v) => v.decision === "alias")
                    .map((a) => [entryLink(a.raw), tex(a.name), tex(a.unit)]),
            ),
        );
    h += rowT(
        1,
        m.exit !== 1,
        tex(m.definition || "Reported in " + m.unit + ".") + (q[1] ? " " + tex(q[1].reason) : ""),
    );
    if (m.exit === 1) return h;
    for (const i of [2, 3, 4]) {
        const d = q[i];
        h += rowT(i, d.allow, decisionEvidence(d));
        if (!d.allow) return h;
    }
    const e = q[5];
    h += rowT(5, e.allow, accessEvidence(e.route));
    if (!e.allow) return h;
    const d = q[6], doc = book.docs[d.doc];
    h += rowT(6, d.allow, d.allow
        ? `<p>${tex(d.match)} · ${inventoryNames[m.entry]?.target ? entryLink(inventoryNames[m.entry].target) : tex(d.target)}</p>${d.note ? `<p>${tex(d.note)}</p>` : ""}${sourceLink(doc.url, doc.source)} ${d.ref && d.ref !== doc.url ? sourceLink(d.ref, "Additional record") : ""}`
        : tex(d.reason) + " " + pathLink("sources", "Recommendation sources"));
    if (!d.allow) return h;
    const b = q[7];
    h += rowT(7, b.allow, tex(b.note) + reviewLink(b, true));
    if (!b.allow) return h;
    const l = m.link,
        av = m.availability;
    h += `<h2>Which data did we find?</h2><p><b>${tex(av.status)}.</b> ${sourceLink(l.source, l.search || "Search record")} ${tex(l.detail || av.note)} ${sourceLink(l.alternate, "Another source")}</p>`;
    if (av.name !== m.name || av.unit !== m.unit)
        h += `<p class="share">Survey definition · ${tex(av.name)} · ${tex(av.unit)}</p>`;
    return h;
}
function agePlot(m, sex) {
    const d = m[sex],
        p = d.profile,
        ph = d.phase;
    if (!p?.reference) return "";
    const r = p.reference,
        unit = ph.unit;
    const make = (name, r, color, dash = false) => ({
        name,
        arr: r?.values.map((v, i) => [r.start + i, v]),
        color,
        dash,
    });
    const observed = r.bands.map(([from, to, n, q1, median, q3]) => [
        (from + to) / 2,
        median,
        "Ages " + from + "–" + to + " · " + fmt(n) + " people · " + val(median),
    ]);
    let h = spark(
        [make("All available waves", r, "var(--accent)")],
        "Dots mark weighted medians in age bands. The line fits individual readings. These are different people at different ages.",
        { points: observed, xlabel: "Age at examination", ylabel: m.availability.name + " · " + unit },
    );
    if (p.external) {
        const source = book.externals[m.metric];
        h +=
            `<p>${sourceLink(source.source, "Separate age reference")} · ${tex(source.note)}</p>` +
            table(
                ["Age", "People", "Median"],
                p.external.map(([a, b, n, v]) => [a + "–" + b, fmt(n), val(v)]),
                [1, 2],
            );
    }
    if (p.early && p.survivors) {
        h += explain(
            "What if we require 15 years of survival?",
            spark(
                [
                    make("Earlier surveys", p.early, "#315e79"),
                    make("Known 15-year survivors", p.survivors, "#b45423", true),
                ],
                "Only the earlier surveys permit this comparison. Restricting the sample can itself change its composition. A difference cannot tell us what caused it.",
                { xlabel: "Age at examination", ylabel: unit },
            ) +
                `<p class="sub">${fmt(p.early.n)} records before and ${fmt(p.survivors.n)} after restriction. The full follow-up remains in the mortality test.</p>`,
        );
    } else h += '<p class="share">No pair of usable 15-year comparison curves in these data.</p>';
    h += explain(
        "Observed quartiles and fitted values",
        table(
            ["Age", "People", "25th percentile", "Median", "75th percentile"],
            r.bands.map(([a, b, n, q1, median, q3]) => [
                a + "–" + b,
                fmt(n),
                val(q1),
                val(median),
                val(q3),
            ]),
            [1, 2, 3, 4],
        ) +
            table(
                ["Age", "All waves", "Earlier waves", "15-year survivors"],
                r.values.map((v, j) => [
                    r.start + j,
                    val(v),
                    ...[p.early, p.survivors].map((sub) => val(sub?.values[r.start + j - sub?.start])),
                ]),
                [1, 2, 3],
            ),
    );
    return h;
}
function later(m, sex) {
    const d = m[sex],
        p = d.profile,
        ph = d.phase,
        t = d.mortality;
    let h = `<h2>${sideName(sex)} · ${outgoing(d.exit)}</h2>`;
    h += rowT(
        8,
        d.exit !== 8,
        (p
            ? `${fmt(p.n)} observations, ${fmt(p.linked)} with linked follow-up in development.<p class="sub">${p.waves.map(period).join(" · ")}</p>${studySources(p)}`
            : "") + (d.exit === 8 ? tex(d.reason) : ""),
    );
    if (d.exit === 8) return h;
    h += agePlot(m, sex);
    const dir = ph.sign === 1 ? "rise" : "fall";
    const peak = ph.r9
        ? `<p>${ph.sign === 1 ? "Low" : "High"} of ${val(ph.level)} ${tex(ph.unit)} ${ph.fit_age == null ? "in the external age band" : "at age " + ph.fit_age}. The reference bracket is ${ph.bracket.join("–")}. The subsequent ${dir} gives a measurement window of ages ${duration(ph)}.</p>`
        : `<p>${tex(d.reason)}.</p>`;
    h += rowT(
        9,
        ph.r9,
        peak + `<p class="sub">Curve review · ${tex(d.whyCurve)}</p>`,
    );
    if (!ph.r9) return h;
    h += rowT(
        10,
        ph.r10,
        `<p>${ph.favorable === "unclear" ? "No clear preferred direction" : ph.favorable === "higher" ? "Higher judged favorable" : "Lower judged favorable"}. ${!ph.r10 ? tex(d.reason) + ". " : ""}${tex(d.direction.reason)}</p>${sourceLink(d.direction.reference, "Direction evidence")}`,
    );
    if (!ph.r10) return h;
    h += rowT(
        11,
        t.pass,
        `<p>${t.sign === 1 ? "Higher" : "Lower"} values predicted the earlier death in <b>${pct(t.c)}</b> of weighted pairs, including half credit for ties. The rule required more than half and an adjusted P value of 0.05 or less.</p>` +
            table(
                ["C", "95% interval", "P", "Adjusted P"],
                [[dec(t.c), dec(t.lo) + " to " + dec(t.hi), prob(t.p), prob(t.q)]],
                [1, 2, 3],
            ) +
            table(
                ["People", "Deaths", "Pairs", "Median follow-up", "Ties"],
                [
                    [
                        fmt(t.n),
                        fmt(t.deaths),
                        fmt(t.pairs),
                        dec(t.median_followup, 1) + " years",
                        pct(t.ties),
                    ],
                ],
                [1, 2, 3, 4],
            ) +
            `<p class="sub">Ages ${t.age.join("–")} · ${t.waves.map(period).join(" · ")} · ${fmt(t.contributors)} people contributed comparable pairs. Without survey weights, C was ${dec(t.unweighted)}.</p>`,
    );
    const test = book.models[sex].tests[m.metric];
    if (test) {
        h += explain(
            "Would a curved score change the result?",
            `<p>After selection we tested a curve against the original ordering on ${fmt(test.n)} held-out people (${fmt(test.pairs)} comparable pairs). The screen above used the development sample.</p>` +
                table(
                    ["Directional C", "Curved C", "Paired change", "Adjusted P for change"],
                    [
                        [
                            ci(test.directional),
                            ci(test.nonlinear),
                            ci(test.gain, "diff"),
                            prob(test.gain.q),
                        ],
                    ],
                    [1, 2, 3],
                ) +
                `<p class="sub">Adjusted P for the curve against chance · ${prob(test.nonlinear.q)}. A curve can rank well even if it never turns. This check did not change selection.</p>`,
        );
    }
    if (t.pass) {
        const reason =
            d.exit === "joint"
                ? tex(d.reason) + (d.replace ? " " + metricLink(d.replace, "Retained version") : "")
                : d.exit === "selection"
                  ? "Available to the larger model. The selected measurement budget left it out."
                  : "Term " + d.term + " in the released equation.";
        const next = d.exit ? "joint/" + sex : "years/" + sex + "/" + d.term;
        h += `<section class="decide"><div>${tag(d.exit)}</div><div>${reason} ${pathLink(next, d.exit ? "See the joint selection" : "See this term in the calculation")}</div></section>`;
        const training = book.participation[sex].candidates[m.metric];
        if (training) {
            const supplied = Object.entries(training.sources);
            const overlap = Object.entries(training.bridges).sort((a, b) => b[1] - a[1]);
            const s = supplied.length === 1 ? period(supplied[0][0]) : supplied.length + " samples";
            const gaps = Object.keys(book.participation[sex].candidates).length - 1 - overlap.length;
            const unobserved = gaps
                ? "For " + gaps + (gaps === 1 ? " other test" : " other tests") +
                  " we had to estimate the correlations through shared measurements."
                : "Each other candidate had at least some overlap.";
            h += explain(
                "Where the joint model got this reading · " + s,
                `<p>We used ${fmt(training.n)} actual readings in training. In ${fmt(training.pairs)} comparable pairs both people had a reading. The joint fit uses the full adult study range. The individual test above uses the age window shown on the curve.</p>` +
                    table(["Training sample", "Readings"], supplied.map(([code,n]) => [period(code),fmt(n)]),[1]) +
                    `<p>We could observe both measurements in the same people for ${overlap.length} tests. ${unobserved} ${pathLink("gaps/" + sex, "Check the estimates")}</p>` +
                    table(["Other test", "People with both"], overlap.map(([key,n]) => [pathLink("test/" + key + "/" + sex, tex(measures[key].name)),fmt(n)]), [1]),
            );
        }
    }
    return h;
}
function showMetric(k, which) {
    const m = measures[k];
    if (!m) return book.grouped.lookup[k] ? sourceMember(book.grouped.rows[book.grouped.lookup[k]]) : missingPage();
    let h = initial(m);
    if (m.men) {
        const group = people.includes(which) ? [which] : people;
        if (m.men.profile || m.women.profile) {
            h += choose(
                [
                    ["test/" + k, "Both results", !which],
                    ...people.map((s) => ["test/" + k + "/" + s, sideName(s), s === which]),
                ],
                "Results shown",
            );
            for (const s of group) h += `<div class="${s}">${later(m, s)}</div>`;
        } else
            h += rowT(
                8,
                false,
                "Neither sex had a usable pair of age and survival sources in this study. Other datasets may exist.",
            );
    }
    return (
        h +
        pages(
            chapters[0],
            m.exit
                ? ["r" + m.exit, "Other decisions · " + roundNames[m.exit]]
                : ["joint", "Compare finalists"],
        )
    );
}
function showDocs() {
    const counts = countsBy(
        allMetrics.filter((m) => m.decisions[6]?.allow),
        (m) => m.decisions[6].doc,
    );
    return (
        step(
            stepLabel(6),
            "What counted as recognition?",
            "We included clinical recommendations, performance guidance and popular protocols. This choice reflects the project’s priorities. The sources differ in authority. Zero means no retained measurement cited that source as its recorded match.",
        ) +
        table(
            ["Source", "Area", "Matches"],
            Object.values(book.docs).map((d) => [
                sourceLink(d.url, d.source),
                tex(d.area),
                counts[d.doc] ? pathLink("r6/kept?source=" + d.doc, fmt(counts[d.doc])) : 0,
            ]),
            [2],
        ) +
        pages(["r6", "Review the matches"], ["r7", roundNames[7]])
    );
}
function cohortDetails(src) {
    const links = Object.entries(src.links).map(([label, url]) => sourceLink(url, label));
    return explain(
        tex(src.title + " · " + src.period + " · " + src.country),
        "<p>" + tex(src.details) + "</p><p>" + tex(src.caveat) + "</p><p>" +
        tex(src.access) + " · " + links.join(" · ") + "</p>",
    );
}
function studySources(p) {
    const sources = book.cohorts.filter(src => src.waves.some(wave => p.waves.includes(wave)));
    if (!sources.length) return "";
    return explain("Study protocols and source files", sources.map(cohortDetails).join(""));
}
function showSurveys() {
    return (
        step(
            stepLabel(8),
            "Where did follow-up come from?",
            "The study that tells us how fast younger adults can rise from a chair needn’t be the one that follows older adults after the test. The survival comparison always uses measurements and follow-up from the same people.",
        ) +
        `<p>We split ${new Set(people.flatMap(s => Object.keys(book.participation[s].sources.development))).size} samples into training and internal test groups, reserving about 30% within each for testing. Two later US waves (2015–18) provide a separate test. The 2021–23 US examinations supply age profiles for hormones and cuff readings only.</p>
        <p>${docLink("cohorts", "What changed when we included more studies")}</p>` +
        "<h2>Where did the training comparisons come from?</h2>" +
        "<p>The previous search included NHANES III and 1999–2014. We added NHANES I and II, two Costa Rican cohorts and two Japanese cohorts. The six additions supplied about half the weight in the training pairs. Each person can appear in several pairs.</p>" +
        table(
            ["Training data", "Men", "Pair weight", "Women", "Pair weight"],
            Object.entries(book.trainingMix).map(([label, group]) => [
                tex(label), fmt(group.men.n), pct(group.men.share), fmt(group.women.n), pct(group.women.share),
            ]),
            [1, 2, 3, 4],
        ) +
        "<h2>Study protocols and source files</h2>" +
        book.cohorts.map(cohortDetails).join("") +
        "<h2>Who had follow-up?</h2>" +
        table(
            ["Wave", "Recorded sex", "Examined", "Linked", "Deaths"],
            book.coverage.waves.map((w) => [
                period(w.wave),
                sideName(people[w.sex - 1]),
                fmt(w.examined),
                fmt(w.linked),
                fmt(w.deaths),
            ]),
            [2, 3, 4],
        ) +
        `<p class="share">People aged 20–79 before test-specific exclusions. ${docLink("surveys","How we decided which ages to study")}</p>` +
        "<h2>Which records contributed to the joint model?</h2>" +
        "<p>Participants needed follow-up and at least one eligible reading. Estimates can fill other measurements. Pairs are formed within the same sample, sex and exam age. Weight represents each sample’s share of the total weight of pairs in its group.</p>" +
        people.map(s=>explain(sideName(s)+" · training and test samples",
         table(["Group","Sample","People","Deaths","Pairs","Weight","All inputs measured","Terms estimated"],Object.entries(book.participation[s].sources).flatMap(([key,waves])=>Object.entries(waves).map(([wave,row])=>[
             ({development:"Training",audit:"Internal test",later:"Later test"})[key],period(wave),fmt(row.n),fmt(row.deaths),fmt(row.pairs),pct(row.share),fmt(row.complete),pct(row.estimated)
         ])),[2,3,4,5,6,7])+"<p>"+pathLink("joint/"+s,"Check each test and its overlaps")+" · "+pathLink("robust/"+s,"Compare countries")+"</p>")).join("")+
        explain(
            "All " + Object.keys(book.files).length + " input files and access routes",
            table(
                ["Original file", "Source"],
                Object.entries(book.files).map(([f, url]) => [tex(f), sourceLink(url)]),
            ),
        ) +
        pages(["r8", "Check measurement coverage"], ["r9", "Compare age profiles"])
    );
}
