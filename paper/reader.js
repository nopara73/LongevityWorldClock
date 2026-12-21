const sections = [methodNames, viewNames, edNames];
const topics = {
    joint: byModel,
    gaps: fillStory,
    groups,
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
    if (page === "inventory" || /^r([1-9]|1[01])$/.test(page)) {
        const i = page === "inventory" ? 0 : Number(page.slice(1));
        ix = !i ? 0 : i < 5 ? 1 : i < 8 ? 2 : i < 11 ? 3 : 4;
        if (i >= 8 && people.includes(side)) document.body.className = s;
        browserPage(i, next, params);
    } else if (page === "entry" && /^\d+$/.test(next)) {
        ix = 0;
        markup = showEntry(Number(next));
    } else if (page === "test" && /^\d+$/.test(next)) {
        const n = measures[next]?.exit ?? 11;
        ix = n < 5 ? 1 : n < 8 ? 2 : n < 11 ? 3 : 4;
        markup = showMetric(Number(next), people.includes(detail) ? detail : null);
        if (people.includes(detail)) s = detail;
    } else if (page === "sources") {
        ix = 1;
        markup = showDocs();
    } else if (page === "surveys") {
        ix = 3;
        markup = showSurveys();
    } else if (section >= 0) {
        ix = 5 + section;
        document.body.className = s;
        const v = /^[1-9]\d{0,2}$/.test(detail) ? Number(detail) : undefined;
        const sub = choose(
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
    $("contents").innerHTML =
        '<div class="mini brow">The investigation</div>' +
        chapters
            .map(([key, title], index) =>
                pathLink(
                    index >= 5 ? key + "/" + s : key,
                    `<b>0${index + 1}</b> ${title}`,
                    ix === index,
                ),
            )
            .join("") +
        `<div class="bridge">${docLink("reproduce", "Technical appendix")}${further(book.offline, "Save study offline")}</div>`;
    document.title = (main.querySelector("h1")?.textContent || "Study") + " · Longevity World Clock";
    const activeLink = qs("#contents [aria-current]");
    if (activeLink && matchMedia("(max-width:1010px)").matches)
        $("contents").scrollLeft = Math.max(0, activeLink.offsetLeft - $("contents").clientWidth / 3);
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
