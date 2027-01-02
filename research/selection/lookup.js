// Search the inventory, including names that never reached the mortality analysis.
const synonyms = {
    7: ["SBP", "systolic BP", "blood pressure systolic", "blood pressure"],
    8: ["DBP", "diastolic BP", "blood pressure diastolic", "blood pressure"],
    9: ["pulse", "RHR", "resting pulse", "resting ECG heart rate"],
    12: ["SpO2"],
    13: ["HRV", "heart rate variability"],
    19: ["weight"],
    20: ["waist"],
    21: ["hip"],
    27: ["BMI"],
    31: ["WHtR", "waist height ratio"],
    32: ["WHR", "waist hip ratio"],
    52: ["leg press", "leg press 1RM"],
    53: ["grip", "grip strength", "hand grip strength", "handgrip"],
    75: ["SRI", "sleep regularity"],
    81: ["FEV1"],
    82: ["FVC"],
    83: ["FEV1 FVC"],
    84: ["PEF", "peak flow"],
    85: ["fasting blood sugar", "blood sugar", "fasting blood glucose", "glucose", "FBG", "FPG"],
    87: ["A1c", "HbA1c", "hemoglobin A1c", "glycated hemoglobin", "glycosylated haemoglobin"],
    93: ["LDL", "LDL-C", "LDL cholesterol", "calculated LDL"],
    94: ["HDL", "HDL-C"],
    95: ["cholesterol", "total cholesterol"],
    96: ["non HDL"],
    97: ["TG", "triglycerides"],
    98: ["Apo B", "ApoB", "apolipoprotein B100"],
    99: ["Lp(a)"],
    100: ["Hb", "Hgb", "haemoglobin"],
    101: ["Hct", "haematocrit"],
    102: ["RBC"],
    103: ["MCV"],
    104: ["MCH"],
    105: ["MCHC"],
    106: ["RDW", "RDV", "RDW-CV"],
    108: ["WBC", "leukocytes"],
    109: ["serum creatinine"],
    110: ["BUN"],
    116: ["eGFR", "kidney filtration", "CKD-EPI"],
    117: ["CysC"],
    121: ["ALP"],
    123: ["serum albumin"],
    125: ["GGT", "gamma GT"],
    126: ["ferritin"],
    130: ["vitamin D", "25-OH D"],
    132: ["folic acid"],
    135: ["ESR"],
    138: ["testosterone"],
    958: ["random blood glucose", "random blood sugar", "nonfasting glucose"],
    966: ["2h OGTT"],
    974: ["ANC"],
    1125: ["CRP", "hsCRP", "hs-CRP", "high sensitivity CRP", "high sensitivity C reactive protein"],
    1224: ["direct LDL"],
    1226: ["cholesterol ratio"],
    1299: ["NfL"],
    6603: ["HOMA IR"],
    6640: ["VAI"],
    6692: ["VO2max"],
    6698: ["Navy method", "US Navy", "Navy body fat"],
    7074: ["combined grip strength"],
    7605: ["RW-apoB", "risk-weighted ApoB", "risk-weighted apolipoprotein B", "Rehman 2026"],
    7606: ["Rehman and Tudrej 2024"],
    7607: ["RW-apoB fasting", "fasting risk-weighted apolipoprotein B"],
};
// Device names help find measurements without making different protocols synonyms.
const deviceTerms = {
    raw100033: ["InBody", "InBody body composition"],
    m221: ["InBody phase angle"],
    m230: ["InBody extracellular water", "InBody ECW"],
    m233: ["InBody intracellular water", "InBody ICW"],
    m236: ["InBody extracellular to intracellular water ratio", "InBody ECW ICW"],
    m293: ["InBody arm impedance"],
    m294: ["InBody leg impedance"],
    m295: ["InBody whole body impedance"],
};
const relatedMethods = {
    m234: ["InBody body fat percentage", "NHANES wrist-to-ankle equation"],
    m6696: ["InBody skeletal muscle mass", "Sergi equation"],
};
const rawIndex = new Map();
const shortSteps = [
    "",
    "Inventory",
    "Definition",
    "Age dependence",
    "Personal history",
    "Progression",
    "Volition",
    "Modifiability",
    "Accessibility",
    "Recommended use",
    "Systematic review",
    "Linked data",
    "Retest data",
    "Mortality",
    "Recommendations",
    "Clock repeatability",
];
const words = (s) =>
    s
        .normalize("NFKD")
        .toLowerCase()
        .replace(/[\u0300-\u036f]/g, "")
        .replace(/æ/g, "ae")
        .replace(/α/g, " alpha ")
        .replace(/β/g, " beta ")
        .replace(/γ/g, " gamma ")
        .replace(/[^a-z0-9]+/g, " ")
        .trim();
// Normalize a leading brand name without changing phrases like "change in body weight".
const queryWords = (s) =>
    words(s)
        .replace(/^in ?body(?=\d|h\d|dial\b)/, "inbody ")
        .replace(/^in ?body(?: (?:scan|test))?\b/, "inbody")
        .replace(/^inbody (?:dial )?home(?: scales?)?\b/, "inbody dial")
        .replace(/\bbodyfat\b/g, "body fat");
const fromRaw = (id) => {
    const raw = rawIndex.get(id);
    if (raw[5].length) return raw[5];
    return guide.records[id][1];
};
const metricName = (k) => index.get(k)?.name || guide.paths[k][0];
function guideRoute(address) {
    const path = address.replace(/\/hr$/, "").replace(/^entry\//, "raw");
    const match = path.match(/^(?:test\/|m)(\d+)(?:\/(men|women))?$/);
    if (!match) return [path];
    const [, k, sex] = match;
    return [guide.redirects[k] ? "raw" + guide.redirects[k] : "m" + k, sex];
}
const searchRows = new Map();
function searchPriority(id) {
    if (id.startsWith("group")) return 1.5;
    if (id.startsWith("raw")) return 0.45;
    return index.has(+id.slice(1)) ? -0.2 : 0;
}
function searchTerms(names) {
    const versions = [...new Set(names.map(words).filter(Boolean))];
    const keys = versions.map((n) => n.replaceAll(" ", ""));
    return { versions, keys, tokens: versions.map((s) => s.split(" ")) };
}
function candidate(id, name, category, names = []) {
    const terms = searchTerms([name, ...names, ...(deviceTerms[id] || [])]);
    const row = { id, name, category, priority: searchPriority(id), ...terms };
    if (relatedMethods[id]) {
        const [alias, method] = relatedMethods[id];
        row.related = { id, name, category: "Related · " + method, ...searchTerms([alias]) };
    }
    searchRows.set(id, row);
}
function buildIndex() {
    for (const row of guide.raw) rawIndex.set(row[0], row);
    const alternative = new Map();
    for (const [id, name, domain, family] of guide.raw) {
        const mapped = fromRaw(id);
        if (mapped.length === 1 && !family && (rawIndex.get(id)[5].length || guide.records[id][5])) {
            const k = mapped[0];
            if (!alternative.has(k)) alternative.set(k, []);
            alternative.get(k).push(name);
        } else
            candidate("raw" + id, name, family ? "Measurement family" : domain, [guide.records[id][3] || ""]);
    }
    for (const [key, [name, id]] of Object.entries(guide.paths)) {
        const k = Number(key);
        candidate("m" + key, metricName(k), sourceFor.get(id), [
            name,
            ...(name.startsWith("Risk-weighted ApoB (")
                ? [name.replace("Risk-weighted ApoB", "RW-apoB"), name.replace("ApoB", "apolipoprotein B")]
                : []),
            ...(synonyms[k] || []),
            ...(alternative.get(k) || []),
        ]);
    }
    for (const [id, [name, group]] of Object.entries(guide.grouped))
        candidate("group" + id, name, rawIndex.get(group)[1]);
}
// One insertion, deletion, substitution or adjacent transposition. Preserve numbers.
function near(a, b) {
    if (a.length < 4 || Math.abs(a.length - b.length) > 1 || /\d/.test(a + b)) return false;
    if (a.length > b.length) [a, b] = [b, a];
    let i = 0;
    while (i < a.length && a[i] === b[i]) i++;
    return a.length !== b.length
        ? a.slice(i) === b.slice(i + 1)
        : a.slice(i + 1) === b.slice(i + 1) ||
              (a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2));
}
function rank(query, entries = searchRows.values()) {
    const phrase = queryWords(query),
        compact = phrase.replaceAll(" ", "");
    if (!compact) return [];
    const parts = phrase.split(" ");
    function score(r) {
        if (r.id === "m" + phrase || r.keys.includes(compact)) return 0;
        if (
            parts.length > 1 &&
            r.tokens.some(
                (tokens) => tokens.length === parts.length && parts.every((x) => tokens.includes(x)),
            )
        )
            return 0.5;
        if (r.tokens[0].includes(phrase)) return 1;
        if (r.keys[0].startsWith(compact)) return 2;
        if (r.keys.some((k) => k.startsWith(compact))) return 3;
        if (r.tokens.some((tokens) => parts.every((x) => tokens.some((t) => t.startsWith(x))))) return 4;
        // Keep compact prefixes such as "FEV1FVC", but preserve word boundaries inside names.
        if (r.versions.some((s) => s.includes(phrase))) return 5;
    }
    function spelling(r) {
        if (r.keys.some((k) => near(compact, k))) return 0;
        if (
            r.tokens.some((tokens) =>
                parts.every((x) => tokens.some((t) => t.startsWith(x) || near(x, t))),
            )
        )
            return 1;
    }
    const rows = Array.from(entries);
    const matches = [];
    function collect(match) {
        for (const r of rows) {
            const value = match(r);
            if (value !== undefined) {
                matches.push([value + (match === score ? r.priority : 0), r]);
            } else if (r.related) {
                // List related methods after all direct hits, at most once per measurement.
                const related = match(r.related);
                if (related !== undefined) matches.push([related + 7, r.related]);
            }
        }
    }
    collect(score);
    const similar = !matches.length && compact.length >= 4 && compact.length < 75 && !/^\d+$/.test(phrase);
    if (similar) collect(spelling);
    return matches
        .sort(
            ([a, p], [b, q]) =>
                a - b ||
                Number(index.has(+q.id.slice(1))) - Number(index.has(+p.id.slice(1))) ||
                p.name.length - q.name.length ||
                p.name.localeCompare(q.name),
        )
        .map(([, r]) => ({ ...r, similar }));
}
function stops(id) {
    if (id.startsWith("m")) {
        const k = Number(id.slice(1));
        return index.get(k)?.sexes.map((a) => a.stage) || [guide.paths[k][2].length + 1];
    }
    if (id.startsWith("group")) return [guide.grouped[id.slice(5)][2]];
    const k = id.slice(3),
        [, refs, stop] = guide.records[k];
    if (rawIndex.get(+k)[3]) return [stop || 0];
    if (rawIndex.get(+k)[5].length === 1) return stops("m" + rawIndex.get(+k)[5][0]);
    return [rawIndex.get(+k)[5].length || refs.length ? -1 : 2];
}
function isFinalist(s) {
    return s === (guide.influence ? 22 : guide.steps.length + 1);
}
function outcome(s) {
    return isFinalist(s)
        ? "Finalist"
        : s === 0
          ? "Mixed decisions"
          : s === -1
            ? "See definitions"
            : "Out at Step " + s;
}
function resultLabel(id) {
    const [a, b] = stops(id);
    if (!b || a === b) return outcome(a);
    return "Men · " + outcome(a) + "   /   Women · " + outcome(b);
}
function resultLine(r) {
    const last = resultLabel(r.id);
    return `<a class="hit" href="#${r.id}"><span><b>${esc(r.name)}</b><small>${r.similar ? "Similar spelling · " : ""}${esc(r.category)}</small></span><span class="end${last === "Finalist" ? " good" : ""}">${last}</span></a>`;
}
function lookup() {
    const box = el("lookup"),
        hits = el("hits"),
        feedback = el("feedback");
    let all = [],
        shown = 0,
        active = -1;
    function more() {
        const slice = all.slice(shown, shown + 10);
        hits.insertAdjacentHTML("beforeend", slice.map(resultLine).join(""));
        shown += slice.length;
        el("more").hidden = shown >= all.length;
    }
    function refresh() {
        const value = box.value.trim();
        all = rank(value);
        hits.replaceChildren();
        active = -1;
        shown = 0;
        el("suggest").hidden = !value;
        el("ideas").hidden = !!value;
        feedback.textContent = all.length
            ? num(all.length) + (all.length === 1 ? " result" : " results")
            : "No matches. Try a shorter name or abbreviation.";
        more();
    }
    box.oninput = () => {
        history.replaceState({ query: box.value }, "");
        refresh();
    };
    box.onkeydown = (e) => {
        if (e.key === "Escape") {
            box.value = "";
            box.oninput();
            return;
        }
        if (e.key === "Enter" && all.length) {
            location.hash = all[Math.max(active, 0)].id;
            return;
        }
        if (!["ArrowDown", "ArrowUp"].includes(e.key) || !all.length) return;
        e.preventDefault();
        if (active >= 0) hits.children[active].classList.remove("selected");
        active = Math.max(0, Math.min(active + (e.key === "ArrowDown" ? 1 : -1), all.length - 1));
        if (active >= shown) more();
        hits.children[active].classList.add("selected");
        feedback.textContent = active + 1 + " of " + num(all.length) + " · " + all[active].name;
        hits.children[active].scrollIntoView({ block: "nearest" });
    };
    el("go").onclick = () => {
        if (all.length) location.hash = all[Math.max(0, active)].id;
        else box.focus();
    };
    el("more").onclick = more;
    refresh();
}
function urls(note) {
    return note
        .slice(1)
        .map(
            (u, i) =>
                `<a class="cite" href="${esc(u)}" target="_blank" rel="noreferrer">Source${note.length > 2 ? " " + (i + 1) : ""} ↗</a>`,
        )
        .join("");
}
function noteHTML(id) {
    const note = guide.notes[id];
    return esc(note[0]) + " " + urls(note);
}
function exitReason(a) {
    if (a.stage <= 12) return esc(a.gap);
    if (a.stage === 13)
        return a.q == null
            ? esc(a.gap || a.reason)
            : `The evidence fell short after correcting for multiple tests (adjusted p = ${fmt(a.q)}, required ≤ 0.05).`;
    if (a.stage === 14)
        return (
            esc(a.reason) +
            " " +
            urls([
                "",
                ...(a.evidence || [])
                    .filter((e) => e.focus)
                    .map((e) => e.url)
                    .slice(0, 1),
            ])
        );
    if (guide.influence && a.stage >= 15) {
        if (isFinalist(a.stage))
            return "The clock uses this curve with a coefficient of " + fmt(a.coefficient) + ".";
        return (a.stage === 21
            ? "It passed repeatability. Distributing influence across biomarkers gave this curve zero weight."
            : "When we optimized repeatability in biological years, this curve received zero weight.") +
            (a.uses ? " A shared input still contributes to another term." : " Its readings are also excluded from estimates of missing results.");
    }
    if (a.stage === 15)
        return (
            "Passed all 14 steps" +
            (a.parts?.length ? ", including retest data for " + esc(a.parts.join(", ")) : "") +
            "."
        );
    throw new Error("Unexpected decision");
}
function influenceDetail(a) {
    const [before, after] = a.influence;
    return `Average gap · ${fmt(before)} → <b>${fmt(after)}</b> of the whole-score RMS gap.`;
}
function rail(stop, label) {
    return `<div class="rail">${label ? `<span>${label}</span>` : ""}${(guide.influence ? [...guide.steps, guide.influence] : guide.steps)
        .map(([name], j) => {
            const step = j === 15 ? 21 : j + 1,
                active = step <= stop;
            return `<button class="${step < stop ? "ok" : step === stop ? "stop" : ""}" data-step="${step}" ${active ? "" : "disabled"} title="Step ${step} · ${esc(name)}" aria-label="${label} Step ${step} · ${esc(name)} · ${step < stop ? "Passed" : step === stop ? "Excluded" : "Not reached"}">${step}</button>`;
        })
        .join("")}</div>`;
}
function journey(k) {
    const [, first, trail] = guide.paths[k],
        id = "m" + k,
        r = index.get(k),
        result = stops(id);
    const summary = r
        ? r.sexes
              .map(
                  (a, i) =>
                      `<div class="finding"><b class="${isFinalist(a.stage) ? "good" : ""}">${i ? "Women" : "Men"} · ${outcome(a.stage)}${isFinalist(a.stage) ? "" : " · " + (a.stage===21 ? "Influence" : shortSteps[a.stage])}</b><div>${exitReason(a)}</div></div>`,
              )
              .join("")
        : `<div class="finding"><b>${outcome(result[0])} · ${shortSteps[result[0]]}</b><div>${noteHTML(trail.at(-1))}</div></div>`;
    const box = el("journey");
    box.innerHTML = `<section class="path"><div class="pathHead"><b>Screening path</b><span>Select a step for details</span></div>
      ${result.map((s, j) => rail(s, r ? (j ? "Women" : "Men") : "")).join("")}
      <div class="findings">${summary}</div><div id="stepNote" hidden></div></section>`;
    const detail = el("stepNote");
    box.onclick = (e) => {
        const btn = e.target.closest("button[data-step]");
        if (!btn) return;
        const j = Number(btn.dataset.step),
            close = btn.getAttribute("aria-pressed") === "true";
        for (const b of box.querySelectorAll("button[data-step]"))
            b.setAttribute("aria-pressed", String(!close && +b.dataset.step === j && !b.disabled));
        detail.hidden = close;
        if (close) return;
        const sharedRetest = j === 12 && r.sexes.every((a) => a.stage >= 12);
        const text =
            j === 1
                ? `<a href="#raw${first}">${esc(rawIndex.get(first)[1])}</a> · ${esc(sourceFor.get(first))}`
                : j <= 11
                  ? noteHTML(trail[j - 2])
                  : r.sexes
                        .map((a, i) => {
                            const msg =
                                a.stage < j
                                    ? "Didn’t reach this step."
                                    : j === 21
                                      ? influenceDetail(a)
                                      : a.stage === j
                                        ? exitReason(a)
                                        : j === 12
                                          ? num(a.pairs) + " retest pairs." + (a.parts.length ? " Retests also available for " + esc(a.parts.join(", ")) + "." : "")
                                          : j === 13
                                            ? "Adjusted p = " + fmt(a.q) + " after testing multiple biomarkers."
                                            : j === 15 ? "Kept a positive weight for repeatability in biological years." : esc(a.reason);
                            if (sharedRetest && i) return "";
                            return `<div><strong>${sharedRetest ? "Retest data" : i ? "Women" : "Men"}</strong> · ${msg}</div>`;
                        })
                        .join("");
        detail.innerHTML = `<a href="${chapter(j)}" target="_blank" rel="noreferrer">${j}. ${esc(stepInfo(j)[0])} ↗</a><div>${text}</div>`;
        detail.scrollIntoView({ block: "nearest" });
    };
}
function entryPage(id) {
    const archive = id.startsWith("group"),
        key = Number(id.slice(archive ? 5 : 3));
    const group = archive ? guide.grouped[key] : null;
    const i = archive ? group[1] : key;
    const [, name, domain, family] = rawIndex.get(i);
    const [note, links, stop, examples, status, , members] = guide.records[i];
    const refs = Array.from(new Set([...rawIndex.get(i)[5], ...links]));
    const title = archive
        ? outcome(group[2])
        : family
          ? outcome(stop || 0)
          : refs.length
            ? "Definitions and related measurements"
            : status || "Out at Step 2";
    const body = archive
        ? noteHTML(group[3]) + `<p>Grouped under <a href="#raw${i}">${esc(name)}</a>.</p>`
        : noteHTML(note);
    el("guide").innerHTML =
        `<article class="record"><small>${esc(domain)} · ${archive ? "Grouped entry" : family ? "Measurement family" : "Inventory"}</small><h2>${esc(title)}</h2><p>${body}</p>${!archive && examples ? `<p>Examples · ${esc(examples)}</p>` : ""}</article>` +
        (archive
            ? ""
            : refs.map((k) => resultLine(searchRows.get("m" + k))).join("") +
              members
                  .filter((j) => rawIndex.has(j))
                  .map((j) =>
                      resultLine({ id: "raw" + j, name: rawIndex.get(j)[1], category: "Individual entry" }),
                  )
                  .join(""));
}
