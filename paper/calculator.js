"use strict";
const dataset = JSON.parse(document.getElementById("data").textContent);
const el = (id) => document.getElementById(id);
const nfmt = (x, digits = 4) => Number(x.toPrecision(digits)).toString().replace("-", "−");
const sign = (x, digits = 4) =>
    Math.abs(x) < 0.5 * 10 ** -digits
        ? "0." + "0".repeat(digits)
        : (x > 0 ? "+" : "−") + Math.abs(x).toFixed(digits);
const views = ["start", "edit", "answer"];
const sectionFocus = { start: "welcome", edit: "heading", answer: "resultHeading" };
const label = { men: "Men", women: "Women" };
const fieldNames = {
    sbp: "Systolic blood pressure, mean",
    thigh: "Mid-thigh circumference",
    dbp: "Diastolic blood pressure, mean",
    pulse: "Resting pulse at the wrist",
    fev1: "FEV₁, first second",
    fvc: "Forced vital capacity (FVC)",
    fef: "Mid-expiratory flow (FEF₂₅–₇₅)",
    pef: "Peak expiratory flow (PEF)",
    a1c: "HbA1c",
    rdw: "Red cell distribution width (RDW-CV)",
    crp: "C-reactive protein (CRP or hs-CRP)",
    esr: "Erythrocyte sedimentation rate (ESR)",
};
// Convert the number as entered once, when preparing values for the scoring kernel.
// Glucose uses the NHANES GLU_J factor documented in the measurement guide.
const units = {
    height: { in: 2.54, m: 100 },
    mass: { lb: 0.45359237 },
    grip: { lbf: 0.45359237 },
    other_grip: { lbf: 0.45359237 },
    hip: { in: 2.54 },
    tc: { "mmol/L": 1 / 0.02586 },
    suprailiac: { cm: 10 },
    fev6: { mL: 0.001 },
    platelets: { "10⁹/L": 1, "/µL": 0.001 },
    monocytes: { "10⁹/L": 1, "/µL": 0.001 },
    neutrophils: { "10⁹/L": 1, "/µL": 0.001 },
    morning_albumin: { "µg/mL": 1, "mg/dL": 10 },
    ogtt: { "mmol/L": 1 / 0.05551 },
    hb: { "g/L": 0.1 },
    hct: { "L/L": 100 },
    wbc: { "10⁹/L": 1, "/µL": 0.001 },
    lymphocytes: { "10⁹/L": 1, "/µL": 0.001 },
    rbc: { "10¹²/L": 1 },
    total_protein: { "g/L": 0.1 },
    creatinine: { "µmol/L": 1 / 88.4 },
    calcium: { "mmol/L": 4 },
    hdl: { "mmol/L": 1 / 0.02586 },
    urate: { "µmol/L": 1 / 59.48 },
    iron: { "µmol/L": 1 / 0.1791 },
    magnesium: { "mmol/L": 1 / 0.4114 },
    waist: { in: 2.54 },
    arm: { in: 2.54 },
    calf: { in: 2.54 },
    triceps: { cm: 10 },
    tg: { "mmol/L": 1 / 0.01129 },
    serum_tg: { "mmol/L": 1 / 0.01129 },
    thigh: { in: 2.54 },
    fev1: { mL: 0.001 },
    fvc: { mL: 0.001 },
    pef: { "L/s": 60, "mL/s": 0.06 },
    fef: { "mL/s": 0.001 },
    fpg: { "mmol/L": 1 / 0.05551 },
    glucose: { "mmol/L": 1 / 0.05551 },
    albumin: { "g/L": 0.1 },
    crp: { "mg/dL": 10 },
    urine_albumin: { "µg/mL": 1, "mg/dL": 10 },
    urine_creatinine: { "mg/L": 0.1 },
};
const research = "@@READER@@".split("#")[0];
const symbol = (i) => (side === "men" ? "f" : "g") + (i + 1);
let side = null,
    model = null,
    idx = 0,
    current,
    refs = {},
    bars = [],
    groupCounters = [],
    tried = false,
    active = "start";
const drafts = {};
function node(tag, text, cls) {
    const n = document.createElement(tag);
    if (text != null) n.textContent = text;
    if (cls) n.className = cls;
    return n;
}
function goto(view, save = true) {
    active = view;
    for (const v of views) el(v).hidden = v !== view;
    document.body.className = view === "start" ? "" : side;
    if (save && location.hash !== "#" + view) {
        try {
            history.pushState(null, "", "#" + view);
        } catch {}
    }
    window.scrollTo(0, 0);
    el(sectionFocus[view]).focus({ preventScroll: true });
}
function goHome() {
    goto("start");
}
function makeGroup(title, fields) {
    const panel = node("section", null, "group"),
        heading = node("h2", title === "Examination" ? "Body measurements" : title);
    const show = node("button", "?"),
        counter = node("span");
    show.type = "button";
    show.setAttribute("aria-expanded", "false");
    const tips = [];
    show.setAttribute("aria-label", "Measurement tips for " + title.toLowerCase());
    show.setAttribute("aria-controls", fields.map((k) => "tip-" + k).join(" "));
    show.onclick = () => {
        const expand = show.getAttribute("aria-expanded") !== "true";
        for (const tip of tips) tip.hidden = !expand;
        show.setAttribute("aria-expanded", String(expand));
    };
    heading.append(show, counter);
    groupCounters.push({ counter, fields });
    panel.append(heading);
    for (const k of fields) {
        const row = node("div", null, "row");
        const [long, unit] = model.fields[k],
            caption = fieldNames[k] || long;
        const lab = node("label", caption);
        const input = node("input");
        input.type = "text";
        input.inputMode = "decimal";
        input.autocomplete = "off";
        input.spellcheck = false;
        input.id = "field-" + k;
        lab.htmlFor = input.id;
        input.setAttribute("aria-label", caption + " (" + unit + ")");
        const msg = node("div", null, "message");
        msg.id = "check-" + k;
        msg.hidden = true;
        input.setAttribute("aria-describedby", msg.id);
        const d = drafts[side];
        input.value = d.values[k] ?? "";
        input.addEventListener("input", () => {
            d.undo = null;
            d.values[k] = input.value;
            if (d.demo) d.changed = true;
            refresh();
        });
        input.addEventListener("keydown", (event) => {
            if (event.key === "Enter" && event.target.enterKeyHint === "next") {
                event.preventDefault();
                const list = Object.values(refs);
                list[list.indexOf(input) + 1]?.focus();
            }
        });
        let display = node("span", unit, "unit");
        if (units[k]) {
            d.units ??= {};
            const box = node("span", null, "unit convertible"),
                pick = node("select");
            pick.setAttribute("aria-label", "Unit for " + caption);
            for (const opt of [unit, ...Object.keys(units[k])]) pick.append(node("option", opt));
            pick.value = d.units[k] ?? unit;
            const conv = node("span", null, "converted");
            conv.id = "converted-" + k;
            function update() {
                input.setAttribute("aria-label", caption + " (" + pick.value + ")");
                input.dataset.multiplier = units[k][pick.value] ?? 1;
                box.dataset.alternate = pick.value !== unit;
            }
            update();
            pick.onchange = () => {
                d.units[k] = pick.value;
                d.undo = null;
                if (d.demo) d.changed = true;
                update();
                refresh();
            };
            box.append(pick);
            display = box;
            row.append(lab, input, display, msg, conv);
            input.setAttribute("aria-describedby", msg.id + " " + conv.id);
        } else row.append(lab, input, display, msg);
        const note = node("p", model.tips[k], "help");
        note.id = "tip-" + k;
        note.hidden = true;
        tips.push(note);
        row.append(note);
        input.setAttribute("aria-describedby", input.getAttribute("aria-describedby") + " " + note.id);
        refs[k] = input;
        panel.append(row);
    }
    return panel;
}
function rebuild(key, save = true) {
    side = key;
    model = dataset[key];
    idx = 0;
    drafts[side] ??= { values: {}, demo: false, changed: false };
    refs = {};
    tried = false;
    groupCounters = [];
    el("fullRange").checked = false;
    document
        .querySelectorAll(".tab")
        .forEach((b) => b.setAttribute("aria-pressed", b.dataset.side === side));
    el("scope").hidden = side !== "women";
    el("evidence").textContent = model.note;
    el("equation").href = "@@BASE@@/blob/@@VERSION@@/docs/" + side + ".md";
    el("verification").href = research + "#direct/" + side;
    el("worked").href = research + "#years/" + side;
    el("years").href = research + "#distribution/" + side;
    const columns = [node("div"), node("div")];
    const groups = Object.entries(model.groups);
    // With three groups, place the two shorter cards in the first column.
    if (groups.length === 3) groups.sort((a, b) => a[1].length - b[1].length);
    const split = Math.ceil(groups.length / 2);
    groups.forEach(([title, fields], i) =>
        columns[i < split ? 0 : 1].append(makeGroup(title, fields)),
    );
    el("rows").replaceChildren(...columns);
    const inputs = Object.values(refs);
    inputs.forEach((input, j) => (input.enterKeyHint = j === inputs.length - 1 ? "done" : "next"));
    el("select").replaceChildren();
    el("terms").replaceChildren();
    bars = model.terms.map((t, i) => {
        const option = node("option", t.name);
        option.value = String(i);
        el("select").append(option);
        const b = node("button", null, "item"),
            track = node("span", null, "track"),
            fill = node("i"),
            num = node("b");
        b.type = "button";
        track.append(fill);
        b.append(node("span", symbol(i), "id"), node("span", t.name), track, num);
        b.onclick = () => {
            mark(i);
            if (el("plot").getBoundingClientRect().top < 0)
                el("plot").scrollIntoView({ block: "center" });
        };
        el("terms").append(b);
        return { b, num, fill };
    });
    refresh();
    goto("edit", save);
}
function readings() {
    return Object.fromEntries(
        Object.entries(refs).map(([k, input]) => {
            const v = input.value.trim().replace(",", ".");
            return [
                k,
                !v
                    ? null
                    : /^[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?$/.test(v)
                      ? Number(v) * Number(input.dataset.multiplier ?? 1)
                      : NaN,
            ];
        }),
    );
}
function refresh() {
    const d = drafts[side],
        v = readings();
    current = evaluate(model, v);
    const errors = {};
    for (const [k, value] of Object.entries(v)) {
        if (value === null) {
            if (tried) errors[k] = "Enter a reading";
            continue;
        }
        const issue = invalidReading(value, model.limits[k]);
        if (issue) errors[k] = issue;
        if (issue && Number(refs[k].dataset.multiplier ?? 1) !== 1 && Number.isFinite(value))
            errors[k] += " (" + model.fields[k][1] + ")";
    }
    Object.assign(errors, conflicts(v));
    current.terms.forEach((r, i) => {
        if (r.error === "undefined") errors[r.field || model.terms[i].fields[0]] =
            r.reason || (r.field === "height" ? "Check height and units. This gives a nonpositive reference weight." : "Check the numbers and units");
    });
    for (const [k, input] of Object.entries(refs)) {
        const msg = el("check-" + k);
        msg.hidden = !errors[k];
        msg.textContent = errors[k] || "";
        const conversion = el("converted-" + k);
        if (conversion) {
            conversion.hidden = !!errors[k] || v[k] === null || Number(input.dataset.multiplier) === 1;
            conversion.textContent = conversion.hidden
                ? ""
                : "= " + nfmt(v[k], 6) + " " + model.fields[k][1];
        }
        if (errors[k]) input.setAttribute("aria-invalid", "true");
        else input.removeAttribute("aria-invalid");
    }
    const bad = el("bad"),
        problems = Object.keys(errors).length;
    bad.hidden = !tried || !problems;
    bad.textContent = bad.hidden ? "" : "Check " + problems + (problems === 1 ? " field" : " fields");
    let total = 0;
    for (const { counter, fields } of groupCounters) {
        const n = fields.filter((k) => v[k] != null && !errors[k]).length;
        total += n;
        counter.textContent = n === fields.length ? "✓" : n + " / " + fields.length;
        counter.dataset.full = n === fields.length;
    }
    const count = Object.keys(refs).length;
    el("progress").max = count;
    el("progress").value = total;
    el("progress").setAttribute("aria-label", total + " of " + count + " readings filled");
    el("count").textContent =
        total === count ? "All " + count + " readings complete" : total + " of " + count + " readings";
    el("context").textContent = d.demo
        ? d.changed
            ? "Edited example"
            : "Fictional example"
        : "Biological age calculator";
    el("example").textContent = d.demo ? "My readings" : "Use example";
    el("clear").textContent = d.undo ? "Undo clear" : "Clear";
    el("clear").hidden = d.demo;
    el("another").textContent = d.demo ? "Back to my readings" : "Clear all & start over";
    el("clear").disabled = !d.undo && !Object.values(refs).some((n) => n.value);
    return Object.keys(refs).find((k) => errors[k]);
}
function mark(i) {
    idx = Number(i);
    el("select").value = String(idx);
    draw();
}
function result(save = true) {
    if (!model) return;
    tried = true;
    const err = refresh();
    if (err || current.years === null) {
        (refs[err] || Object.values(refs)[0]).focus();
        return;
    }
    const d = drafts[side],
        outside = current.extrapolated.length > 0;
    el("mode").textContent =
        label[side] +
        " · " +
        (d.demo
            ? d.changed
                ? "Edited example"
                : "Fictional example"
            : Object.keys(refs).length + " readings");
    el("resultHeading").textContent = d.demo ? "Example result" : "Your result";
    const ageText = current.years.toFixed(1);
    el("ageValue").textContent = ageText;
    el("total").textContent = sign(current.score, 5);
    el("status").textContent =
        current.years >= 80
            ? "Projected beyond the observed reference"
            : Number(ageText) === 18
              ? "18 is the lower limit"
              : "Reference starts at 18 · 80+ is projected";
    const beyond = el("beyond");
    beyond.hidden = !outside;
    beyond.replaceChildren();
    if (outside) beyond.append(node("strong", "Outside the training data · Check units"));
    const max = Math.max(0.0001, ...current.terms.map((r) => Math.abs(r.effect)));
    current.terms.forEach((r, i) => {
        const { b, num, fill } = bars[i],
            t = model.terms[i],
            length = (Math.abs(r.effect) / max) * 49;
        num.textContent = sign(r.effect);
        fill.style.left = (r.effect < 0 ? 50 - length : 50) + "%";
        fill.style.width = length + "%";
        fill.className = r.effect < 0 ? "negative" : "";
        if (r.outside) {
            const btn = node("button");
            btn.type = "button";
            const unit = t.unit === "ratio" ? "" : " " + t.unit;
            btn.append(
                node("span", t.name + " · " + nfmt(r.value, 5) + unit),
                node("span", "Observed " + t.support.map((v) => nfmt(v, 5)).join("–") + unit + " ↘"),
            );
            btn.onclick = () => {
                mark(i);
                el("select").focus({ preventScroll: true });
                el("plot").scrollIntoView({ block: "center" });
            };
            beyond.append(btn);
        }
    });
    goto("answer", save);
    let strongest = 0;
    current.terms.forEach((r, i) => {
        if (Math.abs(r.effect) > Math.abs(current.terms[strongest].effect)) strongest = i;
    });
    mark(outside ? current.terms.findIndex((t) => t.outside) : strongest);
}
function tailOf(t, r) {
    if (r.error) return null;
    return r.z <= t.knots[0] ? "low" : r.z >= t.knots.at(-1) ? "high" : null;
}
function draw() {
    if (!current || active !== "answer") return;
    drawRuler(current.years);
    const t = model.terms[idx],
        r = current.terms[idx];
    for (const [k, input] of Object.entries(refs))
        input.parentElement.classList.toggle("on", t.fields.includes(k));
    bars.forEach(({ b }, i) => b.setAttribute("aria-pressed", i === idx));
    const unit = t.unit === "ratio" ? "" : " " + t.unit;
    el("reading").textContent = r.error
        ? r.error === "missing"
            ? "Reading needed"
            : "Check this reading"
        : nfmt(r.value, 5) + unit;
    el("effect").textContent = r.error ? "—" : sign(r.effect, 5);
    const related = el("related");
    related.replaceChildren();
    model.terms.forEach((other, i) => {
        if (i === idx || !other.fields.some((k) => t.fields.includes(k))) return;
        if (!related.childNodes.length) related.append("Shared input");
        const link = node("button", other.name + " ↗");
        link.type = "button";
        link.addEventListener("click", () => {
            mark(i);
            el("select").focus({ preventScroll: true });
        });
        related.append(link);
    });
    el("scale").textContent = (t.log ? "Log" : "Linear") + " scale" + (unit ? " ·" + unit : "");
    const notes = {
        ratio:
            "Divide " +
            model.fields[t.fields[0]][0] +
            " by " +
            (t.fields.length === 2 ? model.fields[t.fields[1]][0] : "") +
            ". ",
        sum: "Add the two readings. ",
        difference: "Subtract mean diastolic from mean systolic pressure. ",
        ratio10: "Multiply " + model.fields[t.fields[0]][0].toLowerCase() + " by ten and divide by the red cell count in millions per microlitre. ",
        ratio100: "Multiply the first reading by 100 and divide by the second. ",
        corrected_ca: "Add 0.8 times (4 minus serum albumin in g/dL) to total calcium in mg/dL. ",
        gnri: `Reference weight = height in cm − 100 − (height − 150) ÷ ${t.divisor}. Multiply albumin in g/dL by 14.89 and add 41.7 times the ratio of weight to reference weight, capped at one. `,
        gnri22: "Use 22 × height in metres squared as the reference weight. Multiply albumin in g/dL by 14.89 and add 41.7 times the ratio of weight to reference weight, capped at one. ",
        bmi: "Divide weight in kilograms by height in metres squared. ",
        acr: "Multiply urine albumin (mg/L) by 100 and divide by urine creatinine (mg/dL). ",
        troponin: "Whole ng/L, with all readings under 6 counted as 6. ",
        absi: "Divide waist in metres by BMI to the power of ⅔ times the square root of height in metres. ",
        conicity: "Divide waist in metres by 0.109 times the square root of weight in kg divided by height in metres. ",
        wwi: "Divide waist in centimetres by the square root of weight in kg. ",
        arm: "Subtract π times the skinfold thickness in centimetres from the upper arm circumference. ",
        tyg: "Take the natural logarithm of fasting triglycerides × fasting glucose ÷ 2, with both readings in mg/dL. ",
        tyg_waist: "Multiply waist in cm by the triglyceride–glucose index. ",
        lap: `Subtract ${t.offset} from waist in cm. If the difference is zero or less, use 1. Multiply by triglycerides in mmol/L. `,
        identity: "",
    };
    const tail = tailOf(t, r),
        detail = el("detail");
    detail.dataset.tail = !!tail;
    let note = "The zero point is a reference. No part of this curve establishes a safe range.";
    if (r.limit) {
        note = "At 0 mm/h we use the limit of the curve as the rate approaches zero. No training result was this low.";
    } else if (r.outside) {
        const flat = t.outward[tail === "low" ? 0 : 1] === 0;
        note =
            (flat
                ? "The fitted curve stays flat here. "
                : "The fitted curve extends beyond the data. ") + "Accuracy at this value is unknown.";
    } else if (tail) {
        const flat = t.outward[tail === "low" ? 0 : 1] === 0;
        const count = t.tail_counts[tail];
        const people = t.contributors[tail].toLocaleString("en-US");
        const evidence = count
            ? people +
              " people in this range contributed " +
              count.toLocaleString("en-US") +
              " comparisons with the middle."
            : "Nobody in this range had a matched comparison with the middle.";
        note =
            (flat ? "The score is flat here. " : "") +
            "Internal holdout · " +
            evidence +
            " A low score does not establish safety.";
    }
    detail.textContent =
        (notes[t.op] ?? (t.expression.replace(/\{(\d+)\}/g, (_, i) => model.fields[t.fields[i]][0]) + ". ")) +
        "Observed range " +
        t.support.map((v) => nfmt(v, 5)).join(" to ") +
        unit +
        ". " +
        note;
    plot(t, r);
}
function drawRuler(years) {
    const svg = el("ruler"),
        w = svg.getBoundingClientRect().width;
    if (!w) return;
    const end = Math.max(100, 20 * Math.ceil(((years ?? 18) + 3) / 20));
    const x = (y) => 12 + ((y - 18) / (end - 18)) * (w - 29);
    svg.setAttribute("viewBox", "0 0 " + w + " 38");
    svg.replaceChildren();
    function add(tag, attrs, text) {
        const n = document.createElementNS("http://www.w3.org/2000/svg", tag);
        for (const [key, v] of Object.entries(attrs)) n.setAttribute(key, v);
        if (text !== undefined) n.textContent = text;
        svg.append(n);
    }
    const style = { stroke: "currentColor", "stroke-width": 1.35, opacity: 0.78 };
    add("line", { ...style, x1: x(18), y1: 9, x2: x(80), y2: 9 });
    add("line", { ...style, x1: x(80), y1: 9, x2: w - 3, y2: 9, "stroke-dasharray": "4 4" });
    add("path", {
        ...style,
        d: "M" + (w - 7) + " 5 L" + (w - 2) + " 9 L" + (w - 7) + " 13",
        fill: "none",
    });
    let prev = -100;
    for (const t of [18, 40, 60, 80, end]) {
        if (t !== 18 && t !== 80 && t !== end && (x(t) - prev < 38 || x(80) - x(t) < 38)) continue;
        add("line", { ...style, x1: x(t), y1: 5, x2: x(t), y2: 13 });
        add(
            "text",
            { x: x(t), y: 30, fill: "currentColor", "text-anchor": "middle", "font-size": 12 },
            t,
        );
        prev = x(t);
    }
    if (years === null) return;
    add("circle", { cx: x(years), cy: 9, r: 8.8, fill: "currentColor", opacity: 0.23 });
    add("circle", {
        cx: x(years),
        cy: 9,
        r: 5.4,
        fill: "currentColor",
        stroke: "var(--accent)",
        "stroke-width": 1.7,
    });
}
function plot(t, r) {
    const svg = el("graph"),
        w = Math.max(245, Math.round(svg.getBoundingClientRect().width)),
        h = w < 400 ? 200 : 232;
    const left = 49,
        right = w - 18,
        top = 15,
        bottom = h - 31;
    svg.setAttribute("viewBox", "0 0 " + w + " " + h);
    svg.setAttribute("height", h);
    svg.setAttribute(
        "aria-label",
        t.name + ". " + el("reading").textContent + ". Score contribution " + el("effect").textContent,
    );
    svg.replaceChildren();
    const color = "var(--accent)",
        mid = "var(--muted)";
    function add(type, props, text) {
        const n = document.createElementNS("http://www.w3.org/2000/svg", type);
        for (const [k, v] of Object.entries(props)) n.setAttribute(k, v);
        if (text !== undefined) n.textContent = text;
        svg.appendChild(n);
    }
    const knots = t.knots;
    const full = el("fullRange").checked;
    const [start, end] = t.support.map((x) => onScale(t, x));
    // Preserve the shape of the measured region when the typed value is far away.
    const shown = r.error ? null : Math.min(end + 4, Math.max(start - 4, r.z));
    const clipped = !r.error && shown !== r.z;
    el("pointLabel").textContent = clipped ? "Value off scale" : "Current value";
    el("extension").hidden = !r.outside;
    const lo =
        shown !== null && shown < start
            ? shown
            : full
              ? start
              : Math.max(start, Math.min(knots[0] - 1.2, (shown ?? Infinity) - 0.24));
    const hi =
        shown !== null && shown > end
            ? shown
            : full
              ? end
              : Math.min(end, Math.max(knots.at(-1) + 1.2, (shown ?? -Infinity) + 0.24));
    const curve = (a, b, n) =>
        Array.from({ length: n + 1 }, (_, i) => a + (i * (b - a)) / n).map((z) => [z, atZ(t, z)]);
    const p = curve(Math.max(start, lo), Math.min(end, hi), 240);
    const ext = lo < start ? curve(lo, start, 60) : hi > end ? curve(end, hi, 60) : [];
    const domain = [0, ...p.map(([, v]) => v), ...ext.map(([, v]) => v)];
    const low = Math.min(...domain),
        high = Math.max(...domain);
    const X = (z) => left + ((z - lo) / (hi - lo)) * (right - left);
    const Y = (v) => bottom - ((v - low) / Math.max(high - low, 1e-9)) * (bottom - top);
    const line = (x, y, b, c, stroke, dash = "none") =>
        add("line", { x1: x, x2: b, y1: y, y2: c, stroke, "stroke-dasharray": dash });
    for (const [a, b] of [
        [lo, knots[0]],
        [knots.at(-1), hi],
    ]) {
        add("rect", { x: X(a), y: top, width: X(b) - X(a), height: bottom - top, fill: "var(--pale)" });
    }
    const ticks = w > 405 ? 5 : 3;
    for (let i = 0; i < ticks; i++) {
        const z = lo + ((hi - lo) * i) / (ticks - 1),
            xx = X(z);
        line(xx, bottom, xx, bottom + 5, mid);
        // Use the measured limits directly. Undoing standardization can turn 0 into 2e−16.
        const raw =
            i === 0 && lo === start
                ? t.support[0]
                : i === ticks - 1 && hi === end
                  ? t.support[1]
                  : rawValue(t, z);
        add(
            "text",
            { x: xx, y: h - 8, "text-anchor": i === 0 ? "start" : i === ticks - 1 ? "end" : "middle" },
            nfmt(raw, 3),
        );
    }
    const levels = [low, (high + low) / 2, high];
    for (const v of levels) {
        line(left, Y(v), right, Y(v), "var(--faint)");
        add("text", { x: left - 7, y: Y(v) + 4, "text-anchor": "end" }, sign(v, 3));
    }
    line(left, Y(0), right, Y(0), mid, "3 3");
    const path = (data) =>
        data.map(([z, v], i) => (i ? "L" : "M") + X(z).toFixed(3) + " " + Y(v).toFixed(3)).join(" ");
    add("path", {
        d: path(p),
        fill: "none",
        stroke: color,
        "stroke-width": 2.8,
        "stroke-linecap": "round",
    });
    if (ext.length) {
        const boundary = lo < start ? start : end;
        line(X(boundary), top, X(boundary), bottom, "var(--warm)", "2 4");
        add("path", {
            d: path(ext),
            fill: "none",
            stroke: "var(--warm)",
            "stroke-width": 2.6,
            "stroke-dasharray": "6 4",
        });
    }
    knots.forEach((z, i) =>
        add("circle", {
            cx: X(z),
            cy: Y(t.heights[i]),
            r: 3.5,
            fill: "white",
            stroke: color,
            "stroke-width": 1.5,
        }),
    );
    if (!r.error) {
        const x = X(shown),
            y = Y(atZ(t, shown));
        if (clipped) {
            const dx = r.z > shown ? 7 : -7;
            add("path", {
                d: "M" + (x - dx) + " " + (y - 5) + " L" + x + " " + y + " L" + (x - dx) + " " + (y + 5),
                fill: "none",
                stroke: "var(--warm)",
                "stroke-width": 2.8,
            });
            return;
        }
        line(x, top, x, bottom, color, "4 3");
        add("circle", { cx: x, cy: y, r: 10, fill: color, opacity: 0.18 });
        add("circle", { cx: x, cy: y, r: 5.6, fill: color, stroke: "white", "stroke-width": 1.5 });
    }
}

el("select").addEventListener("change", (e) => mark(e.target.value));
el("fullRange").addEventListener("change", draw);
document.querySelectorAll("[data-side]").forEach(
    (b) =>
        (b.onclick = () => {
            if (active !== "edit" || side !== b.dataset.side) rebuild(b.dataset.side);
        }),
);
el("inputs").onsubmit = (e) => {
    e.preventDefault();
    result();
};
el("return").onclick = () => goto("edit");
el("home").onclick = (e) => {
    e.preventDefault();
    goHome();
};
el("example").onclick = () => {
    const d = drafts[side];
    if (d.demo) {
        d.values = d.mine;
        d.units = d.savedUnits;
        d.demo = false;
    } else {
        d.mine = d.values;
        d.savedUnits = d.units;
        d.units = {};
        d.values = { ...model.example };
        d.demo = true;
    }
    d.changed = false;
    d.undo = null;
    rebuild(side, false);
};
el("clear").onclick = () => {
    const d = drafts[side];
    if (d.undo) {
        Object.assign(d, d.undo);
        d.undo = null;
    } else {
        d.undo = { demo: d.demo, values: d.values, units: d.units, changed: d.changed };
        d.units = {};
        d.values = {};
        d.demo = false;
        d.changed = false;
    }
    rebuild(side, false);
    Object.values(refs)[0].focus({ preventScroll: true });
};
el("another").onclick = () => {
    if (drafts[side].demo) {
        const d = drafts[side];
        d.values = d.mine;
        d.units = d.savedUnits;
        d.demo = false;
        d.changed = false;
        d.undo = null;
        rebuild(side);
        return;
    }
    for (const key of Object.keys(drafts)) delete drafts[key];
    for (const id of [
        "ageValue",
        "mode",
        "total",
        "graph",
        "related",
        "terms",
        "ruler",
        "reading",
        "effect",
        "detail",
        "beyond",
    ])
        el(id).replaceChildren();
    bars = [];
    groupCounters = [];
    model = null;
    side = null;
    current = null;
    refs = {};
    el("rows").replaceChildren();
    goHome();
};
for (const key of ["men", "women"])
    el(key + "-count").textContent = Object.keys(dataset[key].fields).length + " measurements";
window.addEventListener("resize", draw);
window.addEventListener("popstate", () => {
    if (location.hash === "#edit" && side) goto("edit", false);
    else if (location.hash === "#answer" && side && current?.years != null) result(false);
    else goto("start", false);
});
// The study may link to a built-in example. Never read personal measurements from a URL.
const preview = /^#example\/(men|women)$/.exec(location.hash);
if (preview) {
    const exampleSide = preview[1];
    drafts[exampleSide] = {
        values: { ...dataset[exampleSide].example },
        demo: true,
        changed: false,
        mine: {},
        savedUnits: {},
    };
    rebuild(exampleSide, false);
    result(false);
    try {
        history.replaceState(null, "", "#answer");
    } catch {}
} else if (location.hash && location.hash !== "#start") {
    try {
        history.replaceState(null, "", "#start");
    } catch {}
}
