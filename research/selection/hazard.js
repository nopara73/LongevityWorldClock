// The fit is stored on the study scale. The labels follow the score plots.
function hrUnits(k, sex) {
    if (k === 6636) return [(x) => 64 + 12 * sex - 20 / x, (x) => 20 / (64 + 12 * sex - x)];
    if ([85, 958, 966].includes(k)) return [(x) => x / 18.01559, (x) => x * 18.01559];
    return [(x) => x, (x) => x];
}
function contrast(h, period, value) {
    const [lo, mid, hi] = h.knots,
        k = (mid - lo) / (hi - lo);
    const bend = (u) =>
        u <= 0 ? 0 : u <= k ? u ** 3 / (3 * k) : u - (1 + k) / 3 + (u < 1 ? (1 - u) ** 3 / (3 * (1 - k)) : 0);
    const a = (value - lo) / (hi - lo),
        b = (h.ref - lo) / (hi - lo);
    const x = a - b,
        y = bend(a) - bend(b);
    const [[p, q], [, r]] = period.covariance;
    const log = x * period.beta.at(-2) + y * period.beta.at(-1);
    const margin = 1.95996398454 * Math.sqrt(Math.max(0, x * x * p + 2 * x * y * q + y * y * r));
    return [log, log - margin, log + margin];
}
function ratio(log) {
    if (Math.abs(log) > 700) return "10^" + (log / Math.LN10).toFixed(1);
    if (Math.abs(log) > Math.log(100)) return Math.exp(log).toExponential(2);
    return Math.exp(log).toFixed(2);
}
function periodOf(h) {
    return mode.period === "whole" ? h : h[mode.period];
}
function hrPanel(r, a, sex) {
    const h = a.hr;
    const period = h && !h.gap ? periodOf(h) : h;
    const gap = period?.gap || (!h && a.gap);
    const end = h?.month,
        mid = end / 2;
    const time =
        mode.period === "whole"
            ? end + " months"
            : (mode.period === "early" ? "0–" + mid : mid + "–" + end) + " months";
    const counts =
        period?.n != null
            ? `<div class="caption"><span>${num(period.n)} at risk · ${num(period.deaths)} deaths</span>${time}</div>`
            : "";
    const body = gap
        ? `<p class="gap">${esc(gap)}</p>`
        : `<div class="graph"></div><div class="readout">
        <label><input type="number" step="any" aria-label="Compare ${esc(r.name)} in ${sex ? "women" : "men"}"> ${esc(r.unit)}</label>
        <output aria-live="polite"></output></div>
        <div class="caption"><span>Reference · ${fmt(hrUnits(r.k, sex)[0](h.ref))} ${esc(r.unit)}</span><span class="clipping"></span></div>`;
    const timing =
        h && !h.gap
            ? h.q == null
                ? "Too little information to compare periods."
                : `${h.q < 0.05 ? "<strong>Association changed over time.</strong> Compare halves." : "First vs second half"} · adjusted p = ${fmt(h.q)}`
            : "";
    return `<section class="panel ${sex ? "women" : ""}" data-sex="${sex}">
        <div class="caption"><h3 class="sex">${sex ? "Women" : "Men"}</h3><span>${gap ? "Estimate unavailable" : "Hazard ratio · 95% CI"}</span></div>
        ${body}${counts}${timing ? `<p class="timing">${timing}</p>` : ""}
        ${h?.calendar ? "<p>Calendar window only. The screening test had no usable duration.</p>" : ""}
        </section>`;
}
function plotHR(g, r, a, sex) {
    const h = a.hr,
        t = periodOf(h),
        [display, raw] = hrUnits(r.k, sex);
    const ref = display(h.ref);
    let [lo, hi] = t.bounds.map(display);
    if (mode.hrRange !== "full") {
        const small = Math.max(lo, display(h.central[0])),
            big = Math.min(hi, display(h.central[1]));
        if (big > small) [lo, hi] = [small, big];
    }
    const log = r.k === 1125 && lo > 0;
    const tx = log ? Math.log : (x) => x,
        inv = log ? Math.exp : (x) => x;
    const fraction = (x) => (tx(x) - tx(lo)) / (tx(hi) - tx(lo));
    const at = (f) => inv(tx(lo) + f * (tx(hi) - tx(lo)));
    const w = Math.max(240, g.clientWidth),
        left = 44,
        right = w - 13,
        top = 17,
        bottom = 200;
    const X = (x) => left + fraction(x) * (right - left);
    const points = [...Array.from({ length: 241 }, (_, i) => at(i / 240)), ref]
        .sort((a, b) => a - b)
        .map((x) => [X(x), ...contrast(h, t, x === ref ? h.ref : raw(x))]);
    const extent = Math.max(...points.map(([, v, l, u]) => Math.max(Math.abs(l), Math.abs(u))));
    const cap = [1.1, 1.25, 1.5, 2, 3, 5, 10, 20, 50, 100].find((c) => Math.log(c) >= extent) || 100;
    const half = Math.log(cap),
        Y = (y) => top + ((bottom - top) * (1 - y / half)) / 2;
    const clip = "clip" + r.k + "s" + sex;
    const coord = (x, y) => x.toFixed(2) + "," + y.toFixed(2);
    const path = (data, i) => data.map((point) => coord(point[0], Y(point[i]))).join(" L");
    const shade = path(points, 2) + " L" + path([...points].reverse(), 3);
    const text = (x, y, str, anchor = "middle") =>
        `<text x="${x}" y="${y}" text-anchor="${anchor}" fill="#506771">${str}</text>`;
    let lines = "";
    for (const z of [-1, -0.5, 0, 0.5, 1]) {
        const y = Y(z * half);
        lines +=
            `<line x1="${left}" y1="${y}" x2="${right}" y2="${y}" stroke="${z ? "#e2eae9" : "#617d82"}" ${z ? "" : 'stroke-dasharray="5 4"'}/>` +
            text(left - 6, y + 4, Number(Math.exp(z * half).toPrecision(3)), "end");
    }
    const ticks = w < 390 ? 4 : 6;
    for (let i = 0; i < ticks; i++) {
        const x = at(i / (ticks - 1));
        lines += text(
            X(x),
            bottom + 21,
            Number(x.toPrecision(3)),
            i === 0 ? "start" : i === ticks - 1 ? "end" : "middle",
        );
    }
    g.innerHTML = `<svg viewBox="0 0 ${w} 235" role="img" aria-label="Hazard ratio for ${esc(r.name)} with pointwise 95% confidence band. Horizontal in ${esc(r.unit)}, vertical on a log scale.">
        <defs><clipPath id="${clip}"><rect x="${left}" y="${top}" width="${right - left}" height="${bottom - top}"/></clipPath></defs>
        ${lines}<g clip-path="url(#${clip})"><path d="M${shade} Z" fill="var(--accent)" opacity=".14"/>
        <path d="M${path(points, 1)}" fill="none" stroke="var(--accent)" stroke-width="2.7"/></g>
        <circle cx="${X(ref)}" cy="${Y(0)}" r="4" stroke="var(--accent)" fill="#fff" stroke-width="2"/>
        <g class="cursor"><line y1="${top}" y2="${bottom}" stroke="#6e8591" stroke-dasharray="3 3"/>
        <circle r="5" fill="var(--accent)" stroke="#fff" stroke-width="1.5"/></g></svg>`;
    const root = g.parentNode,
        field = root.querySelector("input"),
        out = root.querySelector("output"),
        cursor = g.querySelector(".cursor");
    root.querySelector(".clipping").textContent = extent > half ? "Off-scale values clipped" : "";
    field.min = lo;
    field.max = hi;
    function show(x, update) {
        if (!Number.isFinite(x) || x < lo || x > hi) {
            cursor.setAttribute("visibility", "hidden");
            out.textContent = `Range · ${range([lo, hi])}`;
            return;
        }
        if (update) field.value = x;
        const [v, l, u] = contrast(h, t, x === ref ? h.ref : raw(x));
        cursor.setAttribute("visibility", "visible");
        cursor.setAttribute("transform", "translate(" + X(x) + ",0)");
        cursor.lastElementChild.setAttribute("cy", Math.max(top, Math.min(bottom, Y(v))));
        out.innerHTML = `<b>HR ${ratio(v)}</b> <span>95% CI ${ratio(l)}–${ratio(u)}</span>`;
    }
    function pick(f) {
        const x = at(Math.min(1, Math.max(0, f)));
        show(Math.min(hi, Math.max(lo, Number(x.toPrecision(4)))), true);
    }
    field.oninput = () => show(field.valueAsNumber, false);
    field.onkeydown = (e) => {
        if (!["ArrowRight", "ArrowLeft", "ArrowUp", "ArrowDown"].includes(e.key)) return;
        e.preventDefault();
        const pos = Number.isFinite(field.valueAsNumber) ? fraction(field.valueAsNumber) : 0.5;
        pick(pos + (/Up|Right/.test(e.key) ? 0.01 : -0.01));
    };
    g.onpointerdown = g.onpointermove = (e) => {
        if (e.type === "pointermove" && e.pointerType === "touch" && !e.buttons) return;
        pick((e.clientX - g.getBoundingClientRect().left - left) / (right - left));
    };
    if (field.value && field.valueAsNumber >= lo && field.valueAsNumber <= hi)
        show(field.valueAsNumber, false);
    else pick(fraction(ref) > 0.5 ? 0.22 : 0.78);
}
