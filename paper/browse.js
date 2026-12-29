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
const repeatChapter = book.chapters.find((c) => c.page === "repeatability");
const chapterLabel = (view, label) => "Step " + (chapters.findIndex(([key]) => key === view) + 1) + " · " + label;
const roundNames = book.filters, gateIx = book.positions;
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
    changes: "Age adjustment",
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
const metricLink = (k, text) => `<a href="#test/${k}">${tex(text || measures[k]?.name || book.retired[k]?.name || book.grouped.rows[book.grouped.lookup[k]]?.choices[0].name)}</a>`;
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
const isLater = (view) => view === "backfilled";
const laterGroup = (r) => {
    if (r.origin === "Later candidate") return "screened";
    if (!r.backfill) return null;
    if (r.backfill.proposal) return "defined";
    return Object.keys(r.backfill).every((k) => k === "target") ? "guidance" : "other";
};
const groupNames = {
    screened: "Assessed at Step 2",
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
        : status === "joint" || status === "separate"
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

function topic(k) {
    const r = measures[k],
        first = raw[r.raw];
    return [
        r.name, r.sourceName,
        r.unit,
        first.name, first.sourceName,
        first.domain,
        first.kind,
        ...owners(k).map((q) => [q.name, q.sourceName, raw[q.raw].name, raw[q.raw].sourceName]),
        ...owners(k).flatMap((q) => [...(allNames[q.entry] || [])].map((id) => raw[id].name)),
        r.decisions[gateIx.recognition]?.target,
        r.decisions[gateIx.recognition]?.note,
        r.methods?.policy,
        r.decisions[gateIx.access]?.route,
        shorthand[k] || "",
    ]
        .flat(2)
        .join(" ");
}
const shorthand = {
    7: "sbp bp systolic",
    8: "dbp bp diastolic",
    9: "rhr resting pulse ecg heart rate",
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
    958: "blood sugar serum glucose glucose refrigerated serum untimed glucose casual plasma glucose",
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
    i < gateIx.data
        ? (m.exit || roundNames.length) >= i
        : !!m[sex === "either" ? people[0] : sex] &&
          (!Number.isInteger(actualStage(m, sex)) || actualStage(m, sex) >= i);
const keptIn = (m, i, sex) => inRound(m, i, sex) && actualStage(m, sex) !== i;
const original = (r) => r.sourceName ?? r.name;
const rawAction = (r) => r.backfill ? groupNames[laterGroup(r)] :
    !r.choices.length
        ? r.resolution?.resolution || "No direct output"
        : r.choices.length > 1
          ? "Split into " + r.choices.length
          : r.choices[0].decision === "rating"
            ? "Rating removed"
            : r.choices[0].decision === "alias"
              ? "Merged"
              : measures[r.choices[0].metric].exit === 1
                ? "Removed"
                : original(r) === original(r.choices[0])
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

function routeTerms(key) {
    const a = book.routes[key];
    return normalize([a.definition, a.borderline, a.reference].filter(Boolean).join(" "));
}
function routeBadge(a) {
    if (a.borderline) return mark("Borderline · kept") + " ";
    if (a.unverified) return mark("Access unverified", "cut") + " ";
    return "";
}
function accessEvidence(key) {
    const a = book.routes[key];
    return `<p><b>${tex(key)}.</b> ${routeBadge(a)}${tex(a.definition)}</p>` +
        (a.borderline ? `<p>${tex(a.borderline)}</p>` : "") +
        sourceLink(a.reference, "Protocol or availability");
}
function useEvidence(d) {
    const doc = book.docs[d.doc];
    const passage = [doc?.source, d.locator].filter(Boolean).join(" · ");
    return `<p><b>${tex(d.match)}</b> · ${tex(d.target)}</p><p>${tex(d.note || d.reason)} ${tex(d.access || "")}</p>` +
        sourceLink(d.ref || doc?.url, passage) +
        (d.basis ? " · " + sourceLink(d.basis, "Evidence for this protocol") : "") +
        (d.allow && d.doc ? " · " + pathLink("r8/kept?source=" + d.doc, "Other uses from this source") : "");
}
const linkedData = (m, s) => m.availability.by_sex.find(v => people[v.sex - 1] === s);
const alignment = {aligned:"Supported",silent:"No advice",opposite:"Opposed"};
const partial = t => t.winning?.partial;
const strength = t => t.p == null ? "Insufficient" : pct(partial(t), 3);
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
    if (i <= gateIx.change) return (d.uncertain ? mark("Uncertain") + " " : "") + decisionText(d);
    if (i === gateIx.access) {
        const a = book.routes[d.route];
        return routeBadge(a) + tex(d.route) + '<span class="sub">' + tex(a.definition) + "</span>";
    }
    if (i === gateIx.recognition) return tex(d.match) + " · " + tex(d.target) + '<span class="sub">' + tex(d.note || d.reason) + "</span>";
    if (i === gateIx.review) return tex(d.note) + " " + reviewLink(d);
    if (!f) return "—";
    if (!inRound(m, i, sex)) return `<span class="sub">${tex(outgoing(f.exit))}</span>`;
    if (i === gateIx.data) {
        const a=linkedData(m, sex);
        return a.available ? `${fmt(a.total)} linked<span class="sub">${fmt(a.development)} in development</span>` : mark("No linked readings", "cut");
    }
    const t = f.mortality;
    if (i === gateIx.mortality) {
        if (t.p == null) return tex(f.reason);
        return mark(strength(t) + " partial R²", t.predicts ? "keep" : "cut") +
            `<span class="sub">${fmt(t.winning.month)} months · q ${prob(t.q)}</span>`;
    }
    if (i === gateIx.repeatability) return repeatResult(book.repeats[m.metric]);
    return mark(alignment[t.judgment], t.pass13 ? "keep" : "cut") +
        '<span class="sub">' + tex(t.decision) + "</span>";
}
function painfulLosses(page, sex) {
    const block = book.exclusions[page];
    if (!block) return "";
    const rows = block.rows.filter(({group}) =>
        !people.includes(sex) || !group || group === "Both sexes" || group.toLowerCase() === sex
    );
    if (!rows.length) return "";
    const items = rows.map(({path, name, related = [], reason, group}) => {
        const label = group && !people.includes(sex) ? ' <small>(' + tex(group.toLowerCase()) + ')</small>' : "";
        const links = [{path, name}, ...related].map(item => pathLink(item.path, tex(item.name)));
        return '<li>' + links.join(", ") + label + ' — ' + tex(reason) + '</li>';
    });
    return explain(tex(block.title), '<ul class="excluded">' + items.join("") + '</ul>');
}
function quick(i) {
    const examples = [
        [["entry/13", "One idea, six HRV tests"], ["test/7", "Systolic pressure"]],
        [["test/9", "Pulse and resting ECG"], ["test/1125", "CRP and hs-CRP"], ["test/525", "Procedure time"]],
        [["test/6706", "Filtration equations"], ["test/109", "Creatinine"], ["test/117", "Cystatin C"]],
        [["test/7044", "Pack-years"], ["test/6953", "Previous operations"], ["test/6510", "Filled teeth"]],
        [["entry/10179", "Seven-night HRV average"], ["test/7561", "Change in HRV"], ["test/7522", "Weight change"], ["test/17", "Heart rate recovery"]],
        [["test/64", "Usual pace"], ["test/6860", "Rapid walk"], ["test/39", "Cooper test"], ["test/1517", "Cotinine"], ["test/1512", "Blood lead"]],
        [["test/26", "Height"], ["test/31", "Waist divided by height"]],
        [["test/1771", "Mean gum attachment loss"], ["test/52", "Leg press"], ["test/82", "Spirometry"]],
        [["test/59", "Bar hang to exhaustion"], ["test/6693", "Estimated oxygen uptake"]],
        [["test/39", "Cooper distance"], ["test/6693", "The conversion equation"]],
        [["test/6462", "Resting HRV"], ["test/52", "Leg press 1RM"], ["test/884","Cognition"]],
        [["test/53/men","Men’s grip"], ["test/93", "Calculated LDL"], ["test/98","ApoB"]],
        [["test/31", "Waist-to-height ratio"], ["test/109", "Creatinine"], ["test/9", "Resting pulse"]],
        [["test/106", "Red cell distribution width"], ["test/7", "Systolic pressure"], ["test/7077", "Fatty Liver Index"]],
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
                        original(r.choices[0]) !== original(r) &&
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
                        r.name, r.sourceName,
                        r.domain,
                        r.kind,
                        r.specimen,
                        r.unit,
                        ...(r.family
                            ? [r.family.samples, r.family.catalogue, r.family.scope, r.family.unit]
                            : []),
                        ...r.choices.map((c) => [c.name, c.sourceName, measures[c.metric]?.name, shorthand[c.metric]].join(" ")),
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
                    search: normalize([q.name, q.sourceName, r.name, r.sourceName, q.metric && measures[q.metric].name].join(" ")),
                })),
        );
    return allMetrics
        .filter((m) => {
            if (!inRound(m, i, sex)) return false;
            if (view === "lost") return actualStage(m, sex) === i;
            if (view === "kept") return keptIn(m, i, sex);
            if (i === 1 && ["procedure", "rating"].includes(view))
                return m.decisions[1]?.kind === view;
            if (view === "uncertain" && i >= gateIx.behavior && i <= gateIx.access) {
                const d = m.decisions[i];
                return i === gateIx.access ? !!book.routes[d.route].borderline : !!d.uncertain;
            }
            if (i === gateIx.behavior && view === "incidental") return book.incidental.includes(m.metric);
            if (i === gateIx.behavior && view === "exposure") return book.exposures.includes(m.metric);
            if (i === gateIx.access && view === "unverified") return !!book.routes[m.decisions[gateIx.access].route].unverified;
            if (i === gateIx.recognition && view === "proxy") return m.decisions[gateIx.recognition].match === "Established proxy";
            if (i === gateIx.data && view === "new") return book.newReviews.includes(m.metric);
            if (i === gateIx.mortality && view === "insufficient")
                return (sex === "either" ? people : [sex]).some((s) => m[s].mortality && m[s].mortality.p == null);
            if (i === gateIx.repeatability && view === "selected")
                return (sex === "either" ? people : [sex]).some((s) => m[s].exit === null);
            return true;
        })
        .map((m) => ({
            id: m.metric,
            m,
            name: m.name,
            domain: raw[m.raw].domain,
            search: (keysFor[m.metric] ??= normalize(topic(m.metric))) +
                (i === gateIx.access ? " " + routeTerms(m.decisions[gateIx.access].route) : "") +
                (i === gateIx.review ? " " + normalize(Object.values(book.bibliography[m.decisions[gateIx.review].reference] || {}).join(" ")) : ""),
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
    if (i === 0 && (view === "new" || (isLater(view) && !r.backfill))) {
        const c = r.choices[0],
            m = measures[c?.metric];
        if (!m) {
            const label = tex(rawAction(r));
            return isLater(view) ? [entryLink(r.raw), label] : [entryLink(r.raw),tex(r.domain),label];
        }
        if (c.decision === "alias") {
            const merged = "Merged into " + metricLink(c.metric);
            return isLater(view) ? [entryLink(r.raw), merged] : [entryLink(r.raw), tex(r.domain), merged];
        }
        const note = !m.men
            ? reasonShort(m, m.exit, sex)
            : people.map((s) => sideName(s) + " " + tag(m[s].exit)).join(" ");
        const outcome = m.men ? note : `${tag(m.exit)}<span class="sub">${note}</span>`;
        const name = metricLink(c.metric) + `<span class="sub">${tex(c.unit)}</span>`;
        return isLater(view)
            ? [name + entryLink(r.raw, r.name === m.name ? "Source" : r.name), outcome]
            : [name, entryLink(r.raw, r.domain), outcome];
    }
    if (isLater(view)) {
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
                  ? tex(r.resolution?.note || r.old?.note || r.old?.reason)
                  : r.choices
                        .map((q) => (q.metric ? metricLink(q.metric, q.name) : tex(q.name)))
                        .join(" · "),
        ];
    const title = metricLink(m.metric) + `<span class="sub">${tex(m.unit)}</span>`;
    if (i === gateIx.mortality && sex !== "either") {
        const t = m[sex].mortality;
        return [
            title,
            t.p == null ? tex(m[sex].reason) : mark(t.predicts ? "Pass" : "Out", t.predicts ? "keep" : "cut"),
            strength(t),
            t.p == null ? "—" : prob(t.q),
            fmt(t.winning?.n ?? t.n),
            fmt(t.winning?.deaths ?? t.deaths),
            t.winning ? fmt(t.winning.month) : "—",
        ];
    }
    if (i >= gateIx.data)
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
const decisionHeadings = {
    [gateIx.age]: "Use of age",
    [gateIx.personal_history]: "What the reading records",
    [gateIx.progression]: "What the readings establish",
    [gateIx.behavior]: "Role of choice",
    [gateIx.change]: "Can it change?",
    [gateIx.access]: "Route",
    [gateIx.recognition]: "Recommended use",
    [gateIx.review]: "Review evidence",
};
function roundHeads(i, sex, view) {
    if (i === 0 && view === "grouped") return ["Original label", "Included in", "Shared outcome"];
    if (i === 0 && view === "families")
        return ["Family and examples", "Approximate size", "Shared decision or exceptions"];
    if (i === 0 && view === "new") return ["New candidate", "Entry and source", "Outcome"];
    if (i === 0 && isLater(view)) return ["Name and origin", "Outcome or related reading"];
    if (i === 0 && view === "all") return ["Starting entry", "Category", "Unit or scope", "Decision"];
    if (i === 0 || (i === 1 && ["unmapped", "split", "added", "rechecked", "different"].includes(view)))
        return [
            "Starting entry",
            "Category",
            "Unit",
            i === 0
                ? "First decision"
                : view === "unmapped"
                  ? "Resolution"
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
    if (i === gateIx.mortality && sex !== "either")
        return ["Measurement", "Result", "Partial R²", "Adjusted P", "People", "Deaths", "Months"];
    if (i >= gateIx.data)
        return ["Measurement", ...(sex === "either" ? ["Men", "Women"] : [sideName(sex)]), "Result"];
    return ["Measurement", "Result", decisionHeadings[i]];
}
function recognizedBy(rows, doc) {
    return rows.filter(({m}) => m.decisions[gateIx.recognition]?.allow && m.decisions[gateIx.recognition].doc === doc);
}
function browserPage(i, choice, params) {
    if (i === gateIx.behavior && choice === "burden") choice = "incidental";
    const title = book.rounds[i],
        prev = i < gateIx.data ? book.counts.rounds[i - 1] : null;
    const sex =
        i < gateIx.data ? "either" : ["men", "women"].includes(params.get("sex")) ? params.get("sex") : "either";
    const slug = i ? "r" + i : "inventory";
    const n = (k) => (k < gateIx.data ? book.counts.rounds[k] : book.bySex["r" + k][sex]);
    let views =
        i === 0
            ? [
                  ["all", "All entries"],
                  ["individual", "Individual entries"],
                  ["families", "Families"],
                  ["grouped", "Grouped labels"],

                  ["new", "Catalogue additions"],
                  ["backfilled", "Added from later steps"],

              ]
            : i === 1
              ? [
                    ["kept", "Kept"],
                    ["unmapped", "Other starting entries"],
                    ["merged", "Merged"],
                    ["ratings", "Ratings"],
                    ["lost", "Further exclusions"],
                    ["rating", "Scores with ratings"],
                    ["procedure", "Procedure and quality"],
                    ["split", "Split"],
                    ["different", "Renamed or redefined"],

                ]
              : [
                    ["all", "All considered"],
                    ["kept", "Kept"],
                    ["lost", "Excluded"],
                ];
    if (i >= gateIx.behavior && i <= gateIx.access) views.push(["uncertain", i === gateIx.access ? "Borderline" : "Uncertain"]);
    if (i === gateIx.behavior) views.push(["exposure", "Intake and dose"], ["incidental", "Involuntary exposure"]);
    if (i === gateIx.access) views.push(["unverified", "Access unverified"]);
    if (i === gateIx.recognition) views.push(["proxy","Established proxies"]);
    if (i === gateIx.mortality) views.push(["insufficient","Too little information"]);
    // Keep the archived comparisons addressable without mixing them into the study.
    const archiveView = (i === 0 && ["rechecked"].includes(choice)) ||
        (i === 1 && choice === "added") || (i === gateIx.data && choice === "new");
    const view = archiveView || views.some((v) => v[0] === choice) ? choice : views[0][0];
    const candidates = catRows(i, sex, view);
    const from = isLater(view) && Object.hasOwn(groupNames, params.get("from"))
        ? params.get("from") : "";
    const source = i === gateIx.recognition && view === "kept" ? book.docs[Number(params.get("source"))] : null;
    const group = view === "grouped" && groupedByFamily.has(Number(params.get("group"))) ? Number(params.get("group")) : null;
    const data = group ? candidates.filter(({ raw }) => raw.group === group)
        : source ? recognizedBy(candidates, source.doc)
        : from ? candidates.filter(({ raw }) => laterGroup(raw) === from) : candidates;
    // A link on a count should open the list itself. The chapter link opens the rationale first.
    const focused = i >= 2 && ["kept", "lost", "uncertain", "exposure","incidental"].includes(view);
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
            h += '<p>' + fmt(candidates.length) + " labels share decisions across " +
                fmt(groupedByFamily.size) + " families. Search here to see which family contains a particular result. " +
                "These labels add no extra rows to the screening counts.</p>";
            if (group) h += '<p>' + entryLink(group) + ' · ' + pathLink("inventory/grouped", "All groups") + '</p>';
        }
        if (view === "families")
            h += `<p>A shared exclusion gives one reason that covers the stated scope. Individual tests may have stopped sooner. Where the family is mixed, follow its examples for separate decisions.</p>`;
        if (isLater(view)) {
            const added = candidates.filter(({raw}) => !raw.backfill);
            const since = " during later steps";
            h += "<p>We added " + fmt(candidates.length) + " names" + since + ". We assessed " +
                fmt(added.length) + " at Step 2. The other " + fmt(candidates.length - added.length) +
                " link back to existing decisions.</p>";
        }
        if (view === "new")
            h += `<p>These ${fmt(data.length)} entries came from comparing measurement catalogues. Open a name to see what we could measure and how far it got.</p>`;
    } else {
        if (i >= gateIx.data)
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
                      ...(sex === "either" && i >= gateIx.data
                          ? [["Both sexes", fmt(book.bySex[slug].both)]]
                          : []),
                  ]);
        if (i === 1)
            context += `<p>Of the ${pathLink("inventory/backfilled", fmt(book.counts.backfilled + book.counts.later_candidates) + " entries discovered later")}, ${fmt(book.counts.backfilled)} point to earlier decisions. We assessed ${pathLink("inventory/backfilled?from=screened",fmt(book.counts.later_candidates) + " additional candidates")}. An entry can yield several readings. Across all ${fmt(book.counts.expanded)} proposals, we merged ${fmt(book.counts.decisions.alias)}, removed ${fmt(book.counts.decisions.rating)} ratings and set aside ${fmt(book.counts.corrections.rating)} more that depend on judgment and ${fmt(book.counts.corrections.procedure)} that describe the procedure or data quality.</p>`;
        if (i === 1) context += "<p>" + docLink("methods", "Which methods share a decision?") + "</p>";
        if (i === gateIx.mortality)
            context += `<p>Partial R² is the share of variation left after age that the biomarker explains. Each result uses its strongest month. We counted it if q was at most 0.05 after allowing for the months and biomarkers tested. ${docLink("screen", "Work through the grip example")}</p>`;
        context += quick(i);
    }
    if (i === gateIx.data)
        context += `<p class="share">${pathLink("surveys", "Participants and survey files")}</p>`;
    if (i === gateIx.behavior)
        context += `<p class="share">${pathLink("step-6/exposure", fmt(book.exposures.length) + " intake and dose readings excluded")} · ${pathLink("step-6/incidental", fmt(book.incidental.length) + " involuntary exposure readings kept")} · ${docLink("behavior-review", "How we judged close calls")}</p>`;
    if (i === gateIx.access) context += '<p class="share">' + docLink("routes", "All procedures and close calls") + '</p>';
    if (i === gateIx.recognition)
        context += `<p class="share">${pathLink("sources", "Browse all " + book.counts.documents + " recommendation sources")}</p>`;
    if (i === gateIx.mortality)
        context += '<p class="share">Open a measurement to inspect its curve and the evidence on either side of a turn. ' + docLink("eligibility", "All mortality and medical decisions") + '</p>';
    if (i === 0)
        context += explain(
            "How many possible readings do these rows represent?",
            `<p>${entryLink(100001, "Genotyping")} could report alleles at roughly 1.17 billion catalogue identifiers. ${entryLink(100005, "DNA methylation")} could report fractions at roughly 28.2 million CpG sites. The catalogue includes variants outside our inherited subset.</p><p>Those are two different kinds of reading, even at the same DNA position. Other catalogues overlap or count tests, panels and formulas in different units. We cannot give a reliable grand total. The ${fmt(n(0))} entries include related names. We screen each distinct measurement once. ${docLink("coverage", "What we compared and what we missed")}</p>`,
        );
    context += painfulLosses(book.chapters[chapterOf(i)].page, sex);
    const summary = "Rule and examples";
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
        ...(!isLater(view) || from === "screened" ? [["later", "Went furthest"]] : []),
    ];
    if (i === gateIx.mortality && sex !== "either") sorts.unshift(["rank", "Highest partial R²"], ["q", "Smallest adjusted P"]);
    if (i === gateIx.mortality && sex !== "either" && !params.get("sort")) sort = "rank";
    h += choose(
        views.map(([key, name]) => [
            slug + "/" + key + (i >= gateIx.data ? "?sex=" + sex : ""),
            name,
            key === view,
        ]),
        "Disposition",
    );
    if (source) {
        h += `<p>${sourceLink(source.url, source.source)} · ${fmt(data.length)} of ${fmt(candidates.length)} matches · ${pathLink("r8/kept", "Clear source")}</p>`;
    }
    if (isLater(view)) {
        const totals = countsBy(candidates, (x) => laterGroup(x.raw));
        h += choose([["inventory/" + view, "All " + fmt(candidates.length), !from],
            ...Object.entries(groupNames).map(([id, label]) =>
                ["inventory/" + view + "?from=" + id, label + " · " + fmt(totals[id] || 0), from === id]),
        ], "Where the name came from");
    }
    h += `<div class="bar"><input type="search" id="find" aria-label="Find a measurement" placeholder="${i === gateIx.review ? "Find a test, paper or PMID" : i === gateIx.access ? "Find a test, product or lab" : "Find a name, organ or test"}" value="${tex(text)}"><select id="selectCategory" aria-label="Filter by category"><option value="">All ${categories.length} categories</option>${userOptions(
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
        i === gateIx.consistency
            ? [repeatChapter.view, repeatChapter.title]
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
                        ...r.raw.choices.map((c) => (c.metric ? measures[c.metric].exit || roundNames.length : 1)),
                    );
        if (sort === "name") rows.sort((a, b) => a.name.localeCompare(b.name));
        if (sort === "later")
            rows.sort(
                (a, b) =>
                    (end(b) === 0 ? 0 : Number(end(b)) || roundNames.length) -
                    (end(a) === 0 ? 0 : Number(end(a)) || roundNames.length),
            );
        if (i === gateIx.mortality && sex !== "either" && ["rank", "q"].includes(sort))
            rows.sort((a, b) =>
                sort === "rank"
                    ? (partial(b.m[sex].mortality) ?? -1) - (partial(a.m[sex].mortality) ?? -1)
                    : (a.m[sex].mortality.q ?? Infinity) - (b.m[sex].mortality.q ?? Infinity),
            );
        const n = Math.max(1, Math.ceil(rows.length / size));
        page = Math.min(Math.floor(page), n);
        const pos = size * (page - 1);
        $("listing").innerHTML = rows.length
            ? table(
                  roundHeads(i, sex, view),
                  rows.slice(pos, pos + size).map((r) => roundRows(r, i, sex, view)),
                  i === gateIx.mortality && sex !== "either" ? [2, 3, 4, 5, 6] : [],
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
            if (i >= gateIx.data) p.set("sex", sex);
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
        h += "<h2>Where this name leads</h2><p>This label points to assessments in the source material. We counted each distinct measurement once. A mention alone cannot satisfy Step 9.</p>";
        h += table(["Related measurement", "Connection", "Source", "Screening decision"], r.previousTargets.map(old => [
            metricLink(old.metric), tex(old.match), sourceLink(old.url,old.source),
            old.current.length ? old.current.map(k => metricLink(k) + '<span class="sub">' + endLabel(measures[k]) + '</span>').join(" ") : "Grouped in the archive"
        ]));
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
    if (r.sourceName) h += `<p class="share">Original label · ${tex(r.sourceName)}</p>`;
    if (r.parent && raw[r.parent] && r.parent !== k)
        h += `<p class="share">Related inventory entry · ${entryLink(r.parent)}</p>`;
    const related = familyList.filter((x) => x.family.examples.includes(k) || x.family.batch?.keep.includes(k));
    if (r.resolution) {
        const a=r.resolution;
        h += `<h2>${tex(a.resolution)}</h2><p>${tex(a.note)}</p>` +
            (a.metrics || []).map(j=>metricLink(j)).join(" · ");
    }
    if (r.rediscovery) h += `<p>${tex(r.rediscovery.note)}</p>`;
    if (related.length)
        h += `<p class="share">Related families · ${related.map((x) => entryLink(x.raw)).join(" · ")}</p>`;
    if (old && !q.length && !r.resolution) {
        if (re) h += `<p>${tex(re.review)} ${(re.related || []).map(j => metricLink(j)).join(" · ")}</p>`;
        else h += `<p>${tex(old.note || ("The source lists “" + old.reason + "”. We have no more specific reason."))}</p>`;
    }
    if (q.length) {
        h += `<h2>${q.length === 1 ? "Which result did we use?" : "One entry became " + q.length + " readings"}</h2>`;
        h += table(
            ["Measurement", "First decision", "Biomarker outcome"],
            q.map((a) => [
                (a.metric ? metricLink(a.metric, a.name) : tex(a.name)) +
                    `<span class="sub">${tex(a.unit)}${inventoryNames[a.entry]?.proposal ? " · " + entryLink(inventoryNames[a.entry].proposal, "Inventory entry") : ""}</span>`,
                a.decision === "alias"
                    ? "Merged into " + metricLink(a.metric) +
                      (a.definition ? '<span class="sub">' + tex(a.definition) + "</span>" : "")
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
    h += `<p class="share">${entryLink(r.raw, r.name === m.name ? "Inventory entry" : r.name)} · ${sourceNames(r)}</p>`;
    if (k === 958) h += "<p>Routine blood chemistry with no fasting requirement. The study also tests " + metricLink(85, "fasting plasma glucose") + " and " + metricLink(966, "two-hour glucose after an oral glucose load") + " separately.</p>";
    if (m.methods) {
        h += `<h2>Which methods count together?</h2><p>${tex(m.methods.policy)}</p>`+
            (m.methods.reference ? sourceLink(m.methods.reference,"Protocol")+" · " : "")+
            docLink("methods","Paired measurements and overlap");
    }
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
    for (let i = gateIx.age; i < gateIx.access; ++i) {
        const d = q[i];
        h += rowT(i, d.allow, decisionEvidence(d));
        if (!d.allow) return h;
    }
    const e = q[gateIx.access];
    h += rowT(gateIx.access, e.allow, accessEvidence(e.route));
    if (!e.allow) return h;
    const d = q[gateIx.recognition];
    h += rowT(gateIx.recognition, d.allow, useEvidence(d));
    if (!d.allow) return h;
    const b = q[gateIx.review];
    h += rowT(gateIx.review, b.allow, tex(b.note) + reviewLink(b, true));
    if (!b.allow) return h;
    const l = m.link || m.availability,
        av = m.availability;
    h += `<h2>Which data did we find?</h2><p><b>${tex(av.status)}.</b> ${sourceLink(l.source, l.search || "Search record")} ${tex(l.detail || av.note)} ${sourceLink(l.alternate, "Another source")}</p>`;
    if (av.name !== m.name || av.unit !== m.unit)
        h += `<p class="share">Survey definition · ${tex(av.name)} · ${tex(av.unit)}</p>`;
    return h;
}
function evidenceFor(m, sex) {
    const method = book.methods.find(v => v.first === m.metric && !v.context);
    if (!method) return "";
    const q = method.sex[people.indexOf(sex)];
    if (!q?.paired) return "";
    const [lo, mid, hi] = q.quantiles || [];
    return explain("How closely did two methods agree?",
        `<p>${tex(method.label)}. We found ${fmt(q.paired)} people with both readings in development. Subtracting the first reading from the second gave a median difference of ${val(mid)} ${tex(m.unit)}. The middle 95% ran from ${val(lo)} to ${val(hi)}. ${docLink("methods","All paired comparisons")}</p>`);
}
function survivalGraphs(m, sex, v) {
    const g = v.graph;
    if (g.unavailable) return "<p>" + tex(g.unavailable) + "</p>";
    const unit = m.metric === 6636 ? "waist / height" : v.unit;
    const reading = x => val(x) + (unit === "%" ? "" : " ") + tex(unit);
    const ref = g.typical ? "the median reading of " : "";
    const xlabel = "Reading (" + unit + ")";
    const contrast = spark([2, 3, 1].map(i => ({
        color: i === 1 ? "var(--accent)" : "#8fa8aa",
        arr: g.curve.map(a => [a[0], a[i]]),
    })), "Difference in months lived and approximate 95% limits", {
        legend: false, xlabel, ylabel: "Difference in months lived",
    });
    const score = g.score;
    const [first, last] = score.best, [lo, hi] = score.bounds;
    const interval = first === last ? reading(first) : val(first) + " to " + reading(last);
    const location = first === lo && last === hi ? "The score is flat across the measured range."
        : "Lowest score at " + interval + ". " + (first === lo || last === hi
            ? "The minimum reaches the edge of the data. We can’t locate a best value beyond it."
            : "This estimate is not a health target.");
    const loss = spark([{arr: score.rows.map(r => [r[0], r[1]])}], "Loss score after accounting for uncertainty", {
        legend: false, xlabel, ylabel: "Loss score (months)",
    });
    const note = m.metric === 6636
        ? "Relative fat mass is a reversible transformation of waist divided by height. The shared test uses that ratio. "
        : m.metric === 864 ? "The inventory lists uric acid in µmol/L. The survival analysis uses mg/dL. " : "";
    const assay = g.flags
        ? "<p>" + fmt(g.flags) + " readings had confirmed or possible reporting codes. "
          + (g.minimum != null ? "The lowest quantifiable reading was " + reading(g.minimum) + ". " : "")
          + "Values below the detection limit cannot locate a minimum.</p>"
        : "";
    return "<p>" + note + "Zero on the vertical axis is the estimated time lived at "
        + ref + reading(g.reference) + ". We compare each reading with that reference over "
        + v.w.month + " months. The grey lines show approximate 95% limits.</p>" + contrast + assay
        + explain("Loss score after accounting for uncertainty",
            "<p>We use the same distribution of ages at every reading. A lower score can reflect "
            + "a smaller estimated loss or a more precise estimate.</p>" + loss
            + "<p>" + location + "</p>"
            + further(book.screening + "#test/" + m.metric + "/" + sex,
                "Explore the curves and assay limits") + " · "
            + further(book.repo + "/blob/" + book.version + "/research/rms.md#what-happens-beyond-the-last-measurement",
                "How uncertainty grows beyond the data"));
}
function survival(m, sex, t) {
    const v = book.survival[sex][m.metric];
    if (v.missing) return "<p>" + tex(v.missing) + "</p>";
    const w = v.w;
    return survivalGraphs(m, sex, v) +
        table(["People","Deaths","Lost","Partial R²","Duration P","Adjusted P"],
          [[fmt(w.n), fmt(w.deaths), fmt(w.lost), strength(t), prob(v.p), prob(v.q)]],[0,1,2,3,4,5]) +
        "<p>We tested " + fmt(v.tested) + " follow-up durations. In " + fmt(v.exceed) + " of " + fmt(v.draws) +
        " shuffles, chance gave at least as much evidence. Pooling studies can capture differences between populations and incomplete follow-up.</p>" +
        explain("Every duration tested",table(["Months","People","Deaths","Lost","Partial R²","Test statistic"],
          v.months.map(a => [a[0],fmt(a[1]),fmt(a[2]),fmt(a[3]),dec(a[4],3)+"%",dec(a[5],2)]),[0,1,2,3,4,5],v.months.findIndex(a=>a[0]===w.month))) +
        further(book.screening+"#test/"+m.metric+"/"+sex,"Detailed statistical evidence");
}
function later(m, sex) {
    const d = m[sex], a = linkedData(m,sex), t = d.mortality;
    let h = `<h2>${sideName(sex)}</h2>`;
    if (!a.available) return h + rowT(gateIx.data, false, "We could not link any measurements to individual follow-up in this group.");
    h += rowT(gateIx.data,true,
        `<p>${fmt(a.total)} linked readings. ${fmt(a.development)} in development, ${fmt(a.audit)} in the internal test and ${fmt(a.later)} in later waves.</p>`+
        (a.individual_only ? `<p>${fmt(a.individual_only)} readings were usable only in the individual test.</p>` : "") +
        explain("Observations by sample",table(["Sample","People"],Object.entries(a.waves).map(([key,n]) => [period(key),fmt(n)]),[1]))+
        studySources({waves:Object.keys(a.waves)}) + evidenceFor(m,sex));
    h += rowT(gateIx.mortality, t.predicts, survival(m, sex, t),
        t.p == null ? "Insufficient evidence" : undefined);
    if (t.predicts) {
        const v = book.survival[sex][m.metric];
        const ref = t.recommendation && book.docs[t.recommendation];
        h += rowT(gateIx.consistency,t.pass13,
            "<p>" + tex(v.case) + "</p><p><b>" + tex(v.assessment) + "</b> · " + tex(t.decision) + "</p>" +
            (ref ? "<p>" + sourceLink(ref.url,ref.source) + "</p>" : "") +
            explain("Independent repeat · " + tex(v.repeat), "<p>" + tex(v.again) + "</p>") +
            explain("Passages and question", "<p>" + tex(v.message).replaceAll("\n","<br>") + "</p>") +
            further(book.screening+"#review/"+m.metric+"/"+sex,"Review the numerical comparisons"));
    }
    if (t.pass13) {
        const repeat = book.repeats[m.metric];
        const passed = repeat.decision === "retain";
        const group = (passed ? "kept" : repeat.decision) + "?sex=" + sex;
        let details = repeat.q == null ? tex(repeat.gap) :
            fmt(repeat.n) + " pairs · Error reduction " + pct(repeat.reduction, 2) +
            " · Adjusted p " + prob(repeat.q);
        if (!passed && repeat.q != null) details += "<p>" + tex(d.reason) + "</p>";
        details += "<p>" + pathLink(repeatChapter.view + "/" + group, "Compare repeat visits") + "</p>";
        if (repeat.inputs.length) details += repeatInputs(repeat);
        h += rowT(gateIx.repeatability, passed, details);
        if (!passed) return h;
        const reason =
            d.exit === "joint" || d.exit === "separate"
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
                `<p>We used ${fmt(training.n)} actual readings in training. In ${fmt(training.pairs)} comparable pairs both people had a reading. This joint model uses full follow-up and requires compatible inputs. The individual screen used a common cutoff.</p>` +
                    table(["Training sample", "Readings"], supplied.map(([code,n]) => [period(code),fmt(n)]),[1]) +
                    `<p>We could observe both measurements in the same people for ${overlap.length} tests. ${unobserved} ${pathLink("gaps/" + sex, "Check the estimates")}</p>` +
                    table(["Other test", "People with both"], overlap.map(([key,n]) => [pathLink("test/" + key + "/" + sex, tex(measures[key].name)),fmt(n)]), [1]),
            );
        }
    }
    return h;
}
const repeatGroups = {
    kept: ["Retained", (r) => r.decision === "retain"],
    lost: ["Excluded", (r) => r.decision !== "retain"],
    selected: ["In the clock", (r, k, sex) => r.decision === "retain" &&
        (sex === "either" ? people : [sex]).some((s) => measures[k][s].exit === null)],
    inputs: ["Excluded by an input", (r) => r.decision === "inputs"],
    insufficient: ["Inconclusive", (r) => r.decision === "insufficient"],
    below: ["No improvement", (r) => r.decision === "below"],
    untested: ["Untested", (r) => r.decision === "untested"],
    tested: ["Tested", (r) => r.q != null],
    all: ["All", () => true],
};
function repeatResult(r, extra = false) {
    if (r.decision === "untested") return tex(r.gap);
    if (r.decision === "retain") return mark(extra ? "Pass" : "Retained", "keep");
    const [label] = repeatGroups[r.decision];
    const failed = r.decision === "inputs" ? r.blocked_by.map(inputLink).join(", ") : "";
    return mark(label) + (failed ? '<span class="sub">' + failed + "</span>" : "");
}
function inputLink(k) {
    if (book.repeats[k]) return metricLink(k, book.repeats[k].name);
    return pathLink(repeatChapter.view + "/readings", tex(book.extraReadings[k].name));
}
function repeatInputs(r) {
    return table(["Required reading", "Pairs", "Reduction", "Adjusted p", "Input test"],
        r.inputs.map((k) => {
            const item = book.repeats[k] || book.extraReadings[k];
            return [inputLink(k), fmt(item.n), pct(item.reduction, 2), prob(item.q), repeatResult(item, true)];
        }), [1, 2, 3]);
}
function repeatVisits(view, side) {
    const {view: route, title} = repeatChapter;
    const counts = book.repeatCounts;
    const extra = view === "readings";
    const group = Object.hasOwn(repeatGroups, view) ? view : "kept";
    const eligibleSex = (k) => people.filter((s) => measures[k][s]?.mortality?.pass13);
    const sex = !extra && people.includes(side) ? side : "either";
    const query = sex === "either" ? "" : "?sex=" + sex;
    const pairs = Object.entries(book.repeats).filter(([k]) => sex === "either" || eligibleSex(k).includes(sex));
    const readings = Object.entries(book.extraReadings);
    const rows = (extra ? readings : pairs.filter(([k, r]) => repeatGroups[group][1](r, k, sex))).sort(([, a], [, b]) =>
        (b.reduction ?? -Infinity) - (a.reduction ?? -Infinity) || a.name.localeCompare(b.name));
    let h = step(chapterLabel(route, repeatChapter.label), title,
        "Does knowing your first reading help predict your next one? We compare the two predictions on the same people. A biomarker and every reading it uses must beat the population median after correction for multiple tests.");
    h += bar("Repeat visits", [
        ["Candidates", counts.total], ["Tested", counts.tested], ["Lower error", counts.above],
        ["Passed own test", counts.supported], ["Retained", counts.retain],
    ]);
    const countsBySex = book.bySex["r" + gateIx.repeatability];
    h += "<p>After applying this test to each sex’s list, " + countsBySex.men +
        " candidates remain for men and " + countsBySex.women + " for women. " +
        countsBySex.both + " qualify in both groups.</p>";
    h += quick(gateIx.repeatability) + painfulLosses(repeatChapter.page);
    if (!extra) h += choose(["either", ...people].map((s) => [
        route + "/" + group + (s === "either" ? "" : "?sex=" + s),
        sideName(s) + " · " + countsBySex[s] + " retained", sex === s,
    ]), "Candidates entering the clock");
    const choices = Object.entries(repeatGroups).map(([key, [label, accepts]]) => [
        route + "/" + key + query, label + " · " + pairs.filter(([k, r]) => accepts(r, k, sex)).length, !extra && key === group,
    ]);
    choices.push([route + "/readings", "Additional readings · " + readings.length, extra]);
    h += choose(choices, "Repeatability decisions");
    if (extra) {
        h += "<p>These readings only enter as ingredients. We corrected their tests together, separately from the candidate list. A pass here can qualify a combination without adding a new candidate.</p>";
    } else if (group === "inputs") {
        h += rows.length ? "<p>Each combination passed its own test. The last column shows which readings ruled it out.</p>" :
            "<p>Every combination that passed its own test also passed the input check.</p>";
    }
    if (group === "selected") h += "<p>These terms also survived the panel search. The labels show which equation uses each term.</p>";
    if (group === "untested") {
        h += table(["Biomarker", "Missing evidence"], rows.map(([k, r]) => [metricLink(k, r.name), tex(r.gap)]));
    } else {
        h += "<p>Both errors are averages for the same people. The grip studies use their own first-visit interquartile range as the unit. We pooled both sexes and all short-term intervals.</p>";
        h += table(["Biomarker", "Reduction", "Adjusted p", "Pairs", "Error using median", "Error using first reading", "Decision"],
            rows.map(([k, r]) => [
                (extra ? tex(r.name) : metricLink(k, r.name) +
                    (r.decision === "retain" ? ' <span class="sub">' +
                        eligibleSex(k).filter((s) => (sex === "either" || s === sex) && (group !== "selected" || measures[k][s].exit === null)).map((s) => pathLink("test/" + k + "/" + s, sideName(s))).join(" · ") + "</span>" : "")) + (r.n == null ? "" : ' <span class="sub">' + tex(r.unit) + "</span>"),
                pct(r.reduction, 2), prob(r.q), fmt(r.n), val(r.population_mae), val(r.personal_mae),
                r.q == null && !extra ? pathLink(route + "/untested", "Untested") : repeatResult(r, extra),
            ]), [1, 2, 3, 4, 5]);
    }
    h += "<p>" + docLink("repeatability", "Method and examples") +
        " · " + pathLink("joint/men", "Men’s candidates") + " · " + pathLink("joint/women", "Women’s candidates") + "</p>";
    return h + pages([publicView("r12"), "Medical evidence"], ["joint", methodNames.joint]);
}
function showMetric(k, which) {
    const m = measures[k];
    if (book.retired[k]) {
        const prev=book.retired[k];
        return step("Related protocol",prev.name,tex(prev.policy || "We reconciled this name with the following measurement.")) +
            "<p>" + entryLink(prev.raw,"Original entry") + " · " + prev.metrics.map(j=>metricLink(j)).join(" · ") + "</p>" +
            (prev.metrics.length===1 ? initial(measures[prev.metrics[0]]) + '<p>'+metricLink(prev.metrics[0],"Follow this measurement through all steps")+'</p>' : "");
    }
    if (!m) return book.grouped.lookup[k] ? sourceMember(book.grouped.rows[book.grouped.lookup[k]]) : missingPage();
    let h = initial(m);
    if (book.extraReadings[k]) {
        const item = book.extraReadings[k];
        h += "<p>" + pathLink(repeatChapter.view + "/readings", "Step 14 · Input only") +
            " · " + repeatResult(item, true) + (item.q == null ? "" : " · Error reduction " + pct(item.reduction, 2)) + "</p>";
    }
    if (m.men) {
        const group = people.includes(which) ? [which] : people;
        if (m.availability.by_sex.some(q=>q.available)) {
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
                gateIx.data,
                false,
                "We found no usable records connecting this measurement to individual follow-up for either sex. Other datasets may exist.",
            );
    }
    const exit = people.includes(which) && m[which] ? m[which].exit : m.exit;
    const query = people.includes(which) && exit >= gateIx.data ? "?sex=" + which : "";
    return h + pages(chapters[0], Number.isInteger(exit)
        ? ["r" + exit + "/lost" + query, "Other decisions · " + roundNames[exit]]
        : ["joint" + (people.includes(which) ? "/" + which : ""), "Compare finalists"]);

}
function showDocs() {
    const counts = countsBy(
        allMetrics.filter((m) => m.decisions[gateIx.recognition]?.allow),
        (m) => m.decisions[gateIx.recognition].doc,
    );
    return (
        step(
            stepLabel(gateIx.recognition),
            "Which sources recommended a use?",
            "We selected guidelines, professional practice guides and published advice with some knowledge of the candidates. Each retained measurement cites one supported use in adults. A zero means no decision relied on that source.",
        ) +
        table(
            ["Source", "Area", "Matches"],
            Object.values(book.docs).map((d) => [
                sourceLink(d.url, d.source),
                tex(d.area),
                counts[d.doc] ? pathLink("r8/kept?source=" + d.doc, fmt(counts[d.doc])) : 0,
            ]),
            [2],
        ) +
        pages(["r8", "Review the matches"], ["r9", roundNames[gateIx.review]])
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
            stepLabel(gateIx.data),
            "Where did follow-up come from?",
            "A study can supply one test, a set of overlapping measurements or a complete panel. We only compare people within the same sample, age and sex.",
        ) +
        `<p>We reserved about 30% of participants for internal testing. Two NHANES waves from 2015–18 provide a separate test. Follow-up in two hospital series ends at death or discharge. ${docLink("sensitivity", "Does including patients change the result?")}</p>
        <p>${docLink("cohorts", "Enrollment and sources")} · ${docLink("data-search","Other studies checked")}</p>` +
        "<h2>Where did the training comparisons come from?</h2>" +
        "<p>Pair weight describes the influence of each population on the score. A person may contribute to several comparisons. The US survey row combines NHANES III with eight cycles from 1999 to 2014.</p>" +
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
        `<p class="share">People aged 20–79 before test-specific exclusions. ${docLink("surveys","Which studies qualified")}</p>` +
        "<h2>Which records contributed to the joint model?</h2>" +
        "<p>Participants needed follow-up and at least one eligible reading. Estimates can fill other measurements. The clock compares people in the same sample and sex. The pair weights account for the ages of both people. Weight represents each sample’s share of the total weight of pairs in its group.</p>" +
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
        pages(["r10", "Check measurement coverage"], ["r11", "Check the survival evidence"])
    );
}
