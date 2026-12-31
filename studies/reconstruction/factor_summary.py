"""Check the reference replay and summarize factor comparisons on identical pairs."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

METHODS = ["reference", "factor", "gaps"]
KEYS = ["sex", "source", "scale", "a", "b"]


def matched(root, original, scope, sex):
    name = f"inferred-{sex}.csv"
    reference = pd.read_csv(original / ("" if scope == "all" else scope) / name)
    trial = pd.read_csv(root / scope / name)
    actual = reference.set_index(KEYS).sort_index()
    replay = trial.loc[trial.method.eq("reference")].set_index(KEYS).sort_index()
    pd.testing.assert_frame_equal(
        actual, replay[actual.columns], check_exact=False, rtol=1e-7, atol=1e-8
    )
    if trial.duplicated(KEYS + ["method"]).any():
        raise ValueError("Repeated pair")
    wide = trial.pivot(index=KEYS + ["n", "actual"], columns="method", values="reconstructed")
    if len(wide) != len(actual) or wide[METHODS].isna().any().any():
        raise ValueError("Different denominators")
    return wide.reset_index()


def averages(table, groups, *, error):
    y = table[METHODS]
    if error:
        y = y.sub(table.actual, axis=0).abs()
    else:
        y = y.assign(measured=table.actual)
    weighted = y.mul(table.n, axis=0)
    totals = pd.concat([table[groups + ["n"]], weighted], axis=1).groupby(groups).sum()
    return totals.drop(columns="n").div(totals.n, axis=0)


def report(root, data, by_pair, isolated, limited):
    overview = averages(data, ["sex", "scale"], error=True)
    lines = [
        "# Recovering correlations from hidden pairs",
        "",
        "Lower error means a closer match to the measured correlations. "
        "Each source contributes in proportion to its number of paired measurements. "
        "The final column counts distinct pairs where factor analysis had lower error.",
        "",
        "| Sex | Comparison | Current error | Factor error | Factors for gaps | Improved pairs |",
        "| --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for sex, title in [(1, "Men"), (2, "Women")]:
        for scale, label in [("raw", "Readings"), ("curve", "Curve contributions")]:
            r = overview.loc[(sex, scale)]
            rows = by_pair.loc[(sex, scale)]
            better = int((rows.factor < rows.reference).sum())
            lines.append(
                f"| {title} | {label} | {r.reference:.4f} | {r.factor:.4f} | "
                f"{r.gaps:.4f} | {better:,} / {len(rows):,} |"
            )
    lines.extend(
        [
            "",
            "## Removing just one pairing at a time",
            "",
            "These are correlations. The closer an estimate is to the measured value, "
            "the better. The limited fit reduces the number of possible factors when "
            "there are too few observed correlations to estimate the loadings.",
            "",
            "| Pair | Sex | Measured | Current | Factor | Factors for gaps | Limited factor |",
            "| --- | --- | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    index = ["sex", "a", "b"]
    names = {
        (7, 8): "Systolic and diastolic pressure",
        (28, 474): "Upper arm circumference and triceps skinfold",
        (87, 958): "HbA1c and random glucose",
        (100, 101): "Hemoglobin and hematocrit",
    }
    full = averages(isolated[isolated.scale.eq("raw")], index, error=False)
    small = averages(limited[limited.scale.eq("raw")], index, error=False)
    for (sex, a, b), row in full.sort_index(level=["a", "b"]).iterrows():
        name = "Men" if sex == 1 else "Women"
        lines.append(
            f"| {names[a, b]} | {name} | {row.measured:.3f} | {row.reference:.3f} | "
            f"{row.factor:.3f} | {row.gaps:.3f} | {small.loc[(sex, a, b), 'factor']:.3f} |"
        )
    lines.extend(
        [
            "",
            "## Grip pairings without joint NHANES measurements",
            "",
            "These estimates have no measured answer in the development waves. "
            "The procedure codes identify compatible NHANES waves. "
            "Different procedures remain separate. Maximum grip with reaction time, "
            "and combined grip with reaction time or hip circumference, lack a supported link.",
            "",
            "| Sex | Grip | Other reading | Procedure | Current | Factor | Factors for gaps | Limited factor |",
            "| --- | --- | --- | --- | ---: | ---: | ---: | ---: |",
        ]
    )
    from lwc.profiles.register import labels

    for sex in (1, 2):

        def grip(base, side=sex):
            g = pd.read_csv(base / f"grip-{side}.csv")
            return g[g.scale.eq("raw")].pivot(
                index=["a", "b", "protocol"], columns="method", values="implied"
            )

        simple = grip(root / "limited")
        for (a, b, code), row in grip(root).iterrows():
            name = "Men" if sex == 1 else "Women"
            kind = "Maximum" if a == 53 else "Combined"
            lines.append(
                f"| {name} | {kind} | {labels()[b][0]} | {code} | {row.reference:.3f} | "
                f"{row.factor:.3f} | {row.gaps:.3f} | {simple.loc[(a, b, code), 'factor']:.3f} |"
            )
    lines.extend(
        [
            "",
            "[Methods and reproduction](https://github.com/nopara73/LongevityWorldClock/blob/master/studies/reconstruction/factors.md)",
            "",
        ]
    )
    (root / "comparison.md").write_text("\n".join(lines), encoding="utf8")


def summarize(root, original):
    data = pd.concat(
        [matched(root, original, name, s) for s in (1, 2) for name in ("all", "extra")],
        ignore_index=True,
    )
    isolated = pd.concat([matched(root, original, "isolated", s) for s in (1, 2)])
    limited = pd.concat([matched(root / "limited", original, "isolated", s) for s in (1, 2)])
    print("Mean absolute correlation errors")
    print(averages(data, ["sex", "scale"], error=True).round(5))
    by_pair = averages(data, ["sex", "scale", "a", "b"], error=True)
    report(root, data, by_pair, isolated, limited)
    by_pair.to_csv(root / "errors.csv")
    print("Distinct pairs, average error with each pair counting once")
    print(by_pair.groupby(level=["sex", "scale"]).agg(["size", "mean"]).round(5))
    print("Pairs that improved")
    print(by_pair.lt(by_pair.reference, axis=0).groupby(level=["sex", "scale"]).sum())
    for name, df in (("Isolated", isolated), ("Limited", limited)):
        print(name)
        print(averages(df, ["sex", "scale", "a", "b"], error=False).round(4))
    for variant in (root, root / "limited"):
        grip = pd.concat([pd.read_csv(variant / f"grip-{s}.csv") for s in (1, 2)])
        t = grip.pivot(
            index=["sex", "a", "b", "protocol", "scale"], columns="method", values="implied"
        )
        if not np.isfinite(t.to_numpy()).all():
            raise ValueError("Nonfinite indirect correlations")
        delta = t[["factor", "gaps"]].sub(t.reference, axis=0).abs()
        print(
            "Indirect estimates only", t.reset_index().drop_duplicates(["sex", "a", "b"]).shape[0]
        )
        print(delta.groupby(["sex", "scale"]).agg(["median", "max"]).round(4))
        print(t.xs("raw", level="scale").loc[(1, 7074, 474)].round(4))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("original", type=Path)
    args = parser.parse_args()
    summarize(args.root, args.original)
