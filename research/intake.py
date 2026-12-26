"""Step 11 extension for newly eligible tests, separate from the fitted clocks."""

from pathlib import Path

from lwc.files import RESULTS, read_json, write_json

from .accessible import DROPPED

EXTRA = Path(__file__).with_name("linked.json")
RATIO = 2489
RATIO_SPEC = dict(name="Apolipoprotein B to apolipoprotein A-I ratio", unit="ratio")
SOURCE = "https://wwwn.cdc.gov/nchs/nhanes/nhanes3/datafiles.aspx"


def add_ratio(f, x, w):
    """Same examination and phase, same units, no reconstruction."""
    obs = f.wave.eq("III") & x[98].gt(0) & x[1222].gt(0)
    assert (w.loc[obs, 98] == w.loc[obs, 1222]).all()
    x[RATIO] = x[98].where(obs).div(x[1222].where(obs))
    w[RATIO] = w[98].where(obs, 0)


def availability():
    prior = read_json(RESULTS / "availability.json")
    extra = read_json(EXTRA)["linked"]
    assert not {r["metric"] for r in prior} & {r["metric"] for r in extra}
    return [r for r in prior + extra if r["metric"] not in DROPPED]


def baseline():
    # The original enrollment file also includes tests eliminated before linkage.
    active = {r["metric"] for r in availability()}
    tests = read_json(RESULTS / "screening.json")["tests"] + read_json(EXTRA)["development"]
    return {(r["metric"], r["sex"]): r for r in tests if r["metric"] in active}


def acquire():
    from lwc.age import linkage
    from lwc.screen import design
    from lwc.splits import mortality_records, sample

    f, x, w = sample("coverage")
    add_ratio(f, x, w)
    source = dict(
        source=SOURCE,
        detail="NHANES III phase 1. Serum ApoB divided by ApoA-I, both in mg/dL at the same examination.",
    )
    linked = linkage(f, x, w, {RATIO: RATIO_SPEC}, {RATIO}, {RATIO: source})
    f, x, w = sample("development")
    add_ratio(f, x, w)
    u = design(f, RATIO)
    v = u.loc[mortality_records(u) & x.loc[u.index, RATIO].notna()]
    development = []
    for item in linked[0]["by_sex"]:
        sex = item["sex"]
        z = v.loc[v.sex.eq(sex)]
        assert len(z) == item["development"] and set(z.wave) == {"III"}
        development.append(dict(metric=RATIO, sex=sex, n=len(z), deaths=int(z.dead.sum())))
    print(linked, development)
    write_json(EXTRA, dict(linked=linked, development=development))


if __name__ == "__main__":
    acquire()
