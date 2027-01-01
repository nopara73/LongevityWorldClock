"""Read compatible examination results, retaining the original study and partitions."""

from lwc.profiles.database import COVERAGE, load

from .domains import panel_ids
from .external import append
from .inputs import bases, label
from .joint import JointModel


def files(folder, additions=None, *, released=False):
    keys = panel_ids(released=released)
    all_keys = set(sum(keys, []))

    # Preserve even readings whose only derived term left the panel.
    inputs = panel_ids(released=True)
    extra = {b for w in COVERAGE for k in sum(inputs, []) if k in COVERAGE[w] for b in bases(w, k)}
    p, x, _ = load(folder, all_keys | extra)
    # Neither the reconstruction nor the comparisons see a sampling weight or event.
    p = p[
        [
            "wave",
            "source",
            "sex",
            "exam_age",
            "age",
            "partition",
            "fold",
            "crp_lab",
            "stratum",
            "psu",
        ]
    ].copy()
    lab = p.wave.eq("CRELES-2005")
    p.loc[lab, "source"] = p.loc[lab, "source"] + "/" + p.loc[lab, "crp_lab"]
    if additions is not None:
        p, x = append(p, x, additions)
    return p, x, keys


def features(p, x, keys, direct=False):
    cols = {}
    for (wave, source), rows in p.groupby(["wave", "source"]).groups.items():
        for k in keys:
            target = label(wave, source, k)
            if target not in x or not x.loc[rows, target].notna().any():
                continue
            for b in (k,) if direct else bases(wave, k):
                key = label(wave, source, b)
                if key in x:
                    cols[key] = None
    return x.loc[p.index, list(cols)]


def fit(people, x, keys, sex):
    """One fit for the entire sex-specific research database."""
    train = people[people.sex.eq(sex) & people.partition.eq("development")]
    return JointModel.fit(train, features(train, x, keys))
