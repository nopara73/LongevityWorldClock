const sections = [methodNames, viewNames, edNames];
const topics = {
    joint: byModel,
    gaps: fillStory,
    groups,
    fit: fitting,
    panel: sizeStory,
    bends,
    results,
    direct,
    robust: robustness,
    changes: revisions,
    years: ageExample,
    distribution,
    recovery,
    projection,
};
function missingPage() {
    return step(
        "Study index",
        "This view is unavailable",
        "Try the " + pathLink("inventory", "inventory") + " or check the release number in the address.",
    );
}
const docHome = book.repo + "/tree/" + book.version;
$("resources").innerHTML =
    further(book.latest, "Calculator") +
    " " +
    further(book.paper, "Paper") +
    " " +
    further(docHome, "GitHub");
const requested = new URLSearchParams(location.search).get("v");
if (requested && book.version !== requested) {
    $("mismatch").hidden = false;
    $("mismatch").innerHTML =
        `This is ${tex(book.version)}. ${/^v\d{4}-\d\d-\d\d\.\d+$/.test(requested) ? further(book.repo + "/releases/tag/" + requested, "Get the requested edition " + requested) + " and open its study HTML file." : "Check the edition in the address."}`;
}
let lastSex = "men",
    focusView = "",
    lastLink = null;
const scrollState = new Map();
function renderView() {
    const rawPath = location.hash.slice(1) || "inventory";
    const [namePart, search = ""] = rawPath.split("?", 2),
        [page, next, detail] = namePart.split("/"),
        params = new URLSearchParams(search);
    let ix = -1,
        markup,
        spot = null;
    let s = people.includes(next) ? next : lastSex;
    const side = params.get("sex");
    if (people.includes(side)) s = side;
    const main = $("main"),
        from = focusView;
    document.body.className = "";
    const section = sections.findIndex((g) => Object.hasOwn(g, page));
    // Old release links used the workbook order. Preserve the subject of each bookmark.
    const historic = [0, 1, gateIx.recognition, gateIx.age, gateIx.behavior, gateIx.access,
        gateIx.review, gateIx.change, gateIx.data, gateIx.mortality, gateIx.consistency, gateIx.mortality];
    const stepRoute = /^step-([1-9]\d*)$/.exec(page);
    const oldRoute = /^r([1-9]|1[01])$/.exec(page);
    if (page === repeatChapter.view || (page === "step-13" && next === "selected")) {
        if (people.includes(side)) document.body.className = s;
        ix = book.chapters.indexOf(repeatChapter);
        markup = repeatVisits(next, side);
    } else if (page === "inventory" || (stepRoute && +stepRoute[1] <= roundNames.length) || oldRoute) {
        const i = oldRoute ? historic[+oldRoute[1]] : stepRoute ? +stepRoute[1] - 1 : 0;
        ix = chapterOf(i);
        if (i >= gateIx.data && people.includes(side)) document.body.className = s;
        browserPage(i, next, params);
    } else if (page === "entry" && /^\d+$/.test(next)) {
        ix = 0;
        markup = showEntry(Number(next));
    } else if (page === "test" && /^\d+$/.test(next)) {
        const member = book.grouped.rows[book.grouped.lookup[next]];
        const item = measures[next];
        const status = people.includes(detail) && item?.[detail] ? item[detail].exit : item?.exit;
        const n = Number.isInteger(status) ? status : member ? member.stop - 1 : book.retired[next] ? 1 : roundNames.length-1;
        ix = chapterOf(n);
        markup = showMetric(Number(next), people.includes(detail) ? detail : null);
        if (people.includes(detail)) s = detail;
    } else if (page === "sources") {
        ix = chapterOf(gateIx.recognition);
        markup = showDocs();
    } else if (page === "surveys") {
        ix = chapterOf(gateIx.data);
        markup = showSurveys();
    } else if (section >= 0) {
        const root = section === 0 ? page : section === 1 ? "results" : "years";
        ix = book.chapters.findIndex((c) => c.view === root);
        document.body.className = s;
        const v = /^[1-9]\d{0,2}$/.test(detail) ? Number(detail) : undefined;
        const sub = section === 0 ? "" : choose(
            Object.entries(sections[section]).map(([key, caption]) => [
                key + "/" + s,
                caption,
                key === page,
            ]),
            "Topic",
        );
        const split = choose(
            people.map((t) => [page + "/" + t, sideName(t), t === s]),
            "Study population",
        );
        markup = `<div class="switches">${sub}${split}</div>` + topics[page](s, book.models[s], v);
        if (v && from.startsWith(page + "/" + s))
            spot = { panel: "size", groups: "axis", years: "work", bends: "curve" }[page];
    } else markup = missingPage();
    lastSex = s;
    if (markup !== undefined) main.innerHTML = markup;
    for (const id of ["size", "axis", "curve", "work"]) {
        const node = $(id);
        if (node)
            node.onchange = () => {
                location.hash = page + "/" + s + "/" + node.value;
            };
    }
    const reading = $("sharedReading");
    if (reading) {
        reading.onchange = () => {
            $("jointCalculation").innerHTML = combinedTable(book.models[s].example, reading.value);
        };
        const requestedReading = params.get("input");
        if (sharedReadings(book.models[s].example).includes(requestedReading)) {
            reading.value = requestedReading;
            reading.onchange();
            spot = "sharedReading";
        }
    }
    const gap = $("pairgap");
    if (gap) {
        gap.oninput = () => {
            const difference = Number(gap.value);
            $("gapvalue").textContent = plus(difference, 1);
            $("credit").textContent = difference < 0 ? "0" : difference > 0 ? "1" : "0.5";
            $("pairloss").textContent = dec(Math.log1p(Math.exp(-difference)), 3);
        };
        gap.oninput();
    }
    $("contents").innerHTML =
        chapters
            .map(([key, title], index) =>
                (book.chapters[index].group ? '<div class="groupTitle">' + tex(book.chapters[index].group) + '</div>' : '') +
                pathLink(
                    Object.hasOwn(topics, key) ? key + "/" + s : key,
                    `<b>${String(index + 1).padStart(2, "0")}</b> ${title}`,
                    ix === index,
                ),
            )
            .join("") +
        `<div class="bridge">${docLink("reproduce", "Technical appendix")}${further(book.offline, "Save study offline")}</div>`;
    document.title = (main.querySelector("h1")?.textContent || "Study") + " · Longevity World Clock";
    const activeLink = qs("#contents [aria-current]");
    if (activeLink && matchMedia("(max-width:1010px)").matches)
        $("contents").scrollLeft = Math.max(0, activeLink.offsetLeft - $("contents").clientWidth / 3);
    else if (activeLink && (activeLink.offsetTop < $("contents").scrollTop || activeLink.offsetTop + activeLink.offsetHeight > $("contents").scrollTop + $("contents").clientHeight))
        $("contents").scrollTop = activeLink.offsetTop - $("contents").clientHeight / 2;
    focusView = rawPath;
    if (spot && $(spot)) {
        $(spot).focus({ preventScroll: true });
        $(spot).scrollIntoView({ block: "center" });
    } else {
        main.focus({ preventScroll: true });
        window.scrollTo(0, lastLink === rawPath ? 0 : scrollState.get(rawPath) || 0);
    }
    lastLink = null;
}
if ("scrollRestoration" in history) history.scrollRestoration = "manual";
document.addEventListener("click", (event) => {
    const a = event.target.closest("a[href^='#']");
    if (!a || event.metaKey || event.ctrlKey) return;
    if (a.classList.contains("skip")) {
        event.preventDefault();
        $("main").focus();
        return;
    }
    scrollState.set(location.hash.slice(1) || "inventory", window.scrollY);
    lastLink = a.getAttribute("href").slice(1);
    if (a.hash === location.hash) {
        event.preventDefault();
        window.scrollTo(0, 0);
    }
});
window.addEventListener("hashchange", renderView);
renderView();
