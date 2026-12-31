"""Summarize reconstruction checks. Only aggregate results belong in public reports."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def mean(table, values):
    return np.average(values, weights=table.n)


def quantities(data):
    return dict(
        n=data.n.sum(),
        gap=100 * mean(data, data.ks),
        coverage=100 * data.covered.sum() / data.n.sum(),
    )


def quality(pairs):
    return {k: mean(g, abs(g.reconstructed - g.actual)) for k, g in pairs.groupby("scale")}


def errors(df):
    x = df.assign(loss=df.n * df.mae).groupby(["metric", "method"])[["loss", "n"]].sum()
    t = (x.loss / x.n).unstack()
    if not x.n.unstack().nunique(axis=1).eq(1).all():
        raise ValueError("Unmatched targets")
    t["change"] = 100 * (t.inputs / t.direct - 1)
    return t


def detail(data, sex):
    from lwc.combined import SIDES, eligible
    from lwc.profiles.register import labels

    names = {t["metric"]: t["name"] for t in eligible(SIDES[sex - 1])}
    rows = []
    for (k, method), g in data.groupby(["metric", "method"]):
        rows.append(
            dict(
                sex=SIDES[sex - 1],
                metric=k,
                name=names[k],
                method=method,
                unit=labels()[k][1],
                mae=mean(g, g.mae),
                **quantities(g),
            )
        )
    return pd.DataFrame(rows)


def marker_tables(data):
    lines = [
        "# Hidden readings by biomarker",
        "",
        "[Study design and overall results](results.md)",
        "",
        "Error is the mean absolute difference between the measured value and the predicted "
        "median, in the stated units. The distribution gap is the average KS distance in "
        "percentage points. Coverage is the percentage of readings inside the proposed "
        "95% interval. Counts refer to hidden readings.",
        "",
        "The first table for each sex compares reconstructing each quantity directly "
        "with calculating combinations from shared inputs on the same people. The next "
        "two tables omit an entire NHANES wave from training. Their samples differ.",
        "",
    ]
    for sex, part in data.groupby("sex"):
        by = {k: v.set_index("metric") for k, v in part.groupby("method")}
        for method, title in [
            ("inputs", "individuals"),
            ("single", "one biomarker across a wave"),
            ("panel", "whole panels across a wave"),
        ]:
            compare = method == "inputs"
            lines.extend([f"## {sex.title()}, {title}", ""])
            before = " Direct error |" if compare else ""
            lines.append(f"| Biomarker | Unit | Readings |{before} Error | Gap | Coverage |")
            lines.append("| --- | --- |" + " ---: |" * (4 + int(compare)))
            for k, row in by[method].sort_values("name").iterrows():
                direct = f" {by['direct'].at[k, 'mae']:.3g} |" if compare else ""
                lines.append(
                    f"| {row['name']} | {row.unit} | {int(row.n):,} |{direct} {row.mae:.3g} | "
                    f"{row.gap:.2f} | {row.coverage:.1f}% |"
                )
            lines.append("")
    return "\n".join(lines)


def summary(root):
    tables, details = [], []
    for sex in (1, 2):

        def read(name, side=sex):
            return pd.read_csv(root / f"{name}-{side}.csv")

        individual, pairs = read("individual"), read("pairs")
        if not read("personal").status.eq("ok").all():
            raise ValueError("Unresolved profile checks")
        e = errors(individual)
        print(sex, "MAE", len(e), sum(e.change < 0), e.change.median())
        print(e.reindex([118, 1239, 129, 7074, 972, 7088, 2719]).round(4))
        print(e.sort_values("change").iloc[[0, -1]])
        e.to_csv(root / f"errors-{sex}.csv")
        for method, data in individual.groupby("method"):
            joint = pairs[pairs.method.eq(method)]
            tables.append(dict(sex=sex, test=method, **quantities(data), **quality(joint)))
            check = joint[joint.a.eq(118) & joint.b.eq(1239)]
            for scale, r in check.groupby("scale"):
                print(
                    "urine",
                    sex,
                    method,
                    scale,
                    r.n.sum(),
                    mean(r, r.actual),
                    mean(r, r.reconstructed),
                )
        later = read("later-targets")
        new = read("later-individual").merge(
            later[later.gap][["source", "metric"]], on=["source", "metric"], validate="many_to_one"
        )
        if new.n.sum() != later.loc[later.gap, "compared"].sum():
            raise ValueError("Unreconciled later targets")
        tables.append(dict(sex=sex, test="later gaps", **quantities(new)))
        for _, r in new.groupby("source"):
            print(sex, r.source.iloc[0], quantities(r))
        waves = read("waves")
        details.append(
            detail(pd.concat([individual, waves.rename(columns={"test": "method"})]), sex)
        )
        for kind, g in waves.groupby("test"):
            correlations = quality(read("panels")) if kind == "panel" else {}
            tables.append(dict(sex=sex, test=kind, **quantities(g), **correlations))
            worst = g.assign(miss=g.n - g.covered).groupby("metric")[["miss", "n"]].sum()
            print(sex, kind, "misses", worst.nlargest(4, "miss").to_dict("index"))
        gaps = read("all-studies")
        if gaps.other_studies.ge(2).any():
            raise ValueError("A cross-study match is now possible. Run the transfer check.")
        print(
            "Whole study",
            sex,
            len(gaps),
            gaps.study.nunique(),
            gaps.n.sum(),
            gaps.loc[gaps.other_studies.gt(1), "n"].sum(),
        )
        inferred = pd.concat([read("inferred"), read("extra/inferred")], ignore_index=True)
        records = pd.concat([read("pair-support"), read("extra/pair-support")], ignore_index=True)
        if set(inferred.source) - set(records.source):
            raise ValueError("Untracked pair source")
        if inferred.duplicated(["source", "a", "b", "scale"]).any():
            raise ValueError("Repeated pair")
        print(
            sex, records.status.value_counts().to_dict(), inferred.groupby("scale").size().to_dict()
        )
        tables.append(dict(sex=sex, test="no pairs", **quality(inferred)))
    df = pd.DataFrame(tables)
    (root / "by-biomarker.md").write_text(marker_tables(pd.concat(details)), encoding="utf8")
    pd.concat(details).to_csv(root / "by-biomarker.csv", index=False, float_format="%.6g")
    df.to_csv(root / "summary.csv", index=False)
    return df


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    print(summary(parser.parse_args().root).round(5).to_string(index=False))
