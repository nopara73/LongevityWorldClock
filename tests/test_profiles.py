"""Synthetic examples only. No private files or release artifacts are written."""

import numpy as np
import pandas as pd
import pytest

from lwc import measure
from lwc.profiles import codebooks, database, sources
from lwc.profiles.audit import Distribution, contrast
from lwc.profiles.bridges import clean, urine_creatinine
from lwc.profiles.masked import parameters, plan, replay
from lwc.profiles.protocols import CONTINUOUS, compatible, leaves, method
from lwc.profiles.register import OTHER, describe, labels
from lwc.profiles.retests import qualified
from lwc.splits import partition
from studies.reconstruction.profiles import Reconstruction


def raw(wave, **data):
    return pd.DataFrame(data).assign(wave=wave)


def measured(d):
    d = d.assign(sex=1, BMXWT=68.0, BMXHT=170.0)
    out = {}
    empty = pd.Series(np.nan, index=d.index)
    measure.continuous(d, out.__setitem__, lambda k: out.get(k, empty))
    return pd.DataFrame(out)


def test_locked_inventory_covers_every_baseline_and_its_ingredients():
    assert len(codebooks.inventory()) == 326
    assert len(database.COVERAGE) == 40
    for w, metrics in database.COVERAGE.items():
        assert len(set(metrics)) == len(metrics)
        for k in metrics:
            assert k in labels()
            inputs = leaves(w, k)
            if w in CONTINUOUS:
                assert inputs <= set(sources.SURVEY) | {71, 73, 75, 6480, 6481, 7066, 6508}
                group = compatible(w, k)
                assert w in group
                for peer in group:
                    assert compatible(peer, k) == group
                    assert leaves(peer, k) == inputs
                    assert all(method(peer, v)[0] == method(w, v)[0] for v in inputs)
            elif w == "III":
                assert inputs <= set(sources.THIRD) | {6508}
            elif w.startswith("Olmsted-"):
                assert inputs == {109}
            else:
                assert describe(w, k, {j: [s] for j, s in OTHER[w].items()})["fields"]


def test_inventory_and_manifest_fail_closed(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "COVERAGE", {"A": [7]})
    f = raw("A", age=[55], sex=[1], exam_age=[55.4])
    x = pd.DataFrame({7: [120.0], 8: [72.0]})
    with pytest.raises(ValueError, match="inventory"):
        database.verify_baseline(f, x, x, {8}, (f, x, x))
    with pytest.raises(ValueError, match="New wave"):
        database.verify_baseline(f.assign(wave="K"), x, x, {7}, (f, x, x))
    with pytest.raises(ValueError, match="Unverified wave"):
        database.write_json(
            tmp_path / "manifest.json",
            dict(
                review=database.REVIEWED,
                records={"A": 1},
                code=dict.fromkeys(database.PREP),
                supplement=database.VID,
                files={},
            ),
        )
        database.verify(tmp_path)
    with pytest.raises(ValueError, match="Unexpected survey"):
        clean("K", raw("K", LBXGLU=[10.0]), {})


def test_panel_and_specimen_identity_precede_conversion():
    d = raw(
        "J",
        LBXSAL=[4.0],
        LBXSATSI=[20.0],
        LBXSASSI=[25.0],
        LBXSAPSI=[100.0],
        LBXSCR=[1.0],
        LBXSBU=[10.0],
        LBDSBUSI=[3.57],
        LBXSCH=[160.0],
        LBXTC=[162.0],
        LBXSTR=[180.0],
        LBXTR=[168.0],
        LBXSIR=[79.0],
        LBXIRN=[85.0],
        LBXUIB=[205.0],
        LBDTIB=[290.0],
        LBXSNASI=[133.0],
    )
    c = clean("J", d, {})
    v = c.values.iloc[0]
    assert v.LBXSAL == pytest.approx(4 * 1.044 + 0.01128)
    assert v.LBXSAPSI == pytest.approx(10 ** (2 * 1.001 - 0.04294))
    assert v.LBXSCR == pytest.approx(0.98155)
    assert v.LBXSIR == pytest.approx(79 * 0.9776 - 4.494)
    assert (v.LBXIRN, v.LBDTIB, v.LBXTR, v.LBXTC, v.LBXSNASI) == (85, 290, 168, 162, 133)
    assert v.LBXSCH != d.LBXSCH[0] and v.LBXSTR != d.LBXSTR[0]
    assert measured(c.values)[7075][0] == pytest.approx((25 * 1.018 + 3.762) / (20 * 1.013 + 2.688))
    assert d.LBXSCR[0] == 1
    with pytest.raises(ValueError, match="unprocessed"):
        clean("J", c.values, {})
    with pytest.raises(ValueError, match="frozen"):
        clean("J", d.assign(LBDTIB=284), {})
    with pytest.raises(ValueError, match="units"):
        clean("J", d.assign(LBDSBUSI=35.7), {})


@pytest.mark.parametrize("wave", list("ABCDEFGHIJ"))
def test_plasma_fast_and_ogtt_paths(wave, monkeypatch):
    d = raw(
        wave,
        LBXGLU=[100.0] * 3,
        LBXSGL=[123.0] * 3,
        LBXIN=[10.0] * 3,
        PHAFSTHR=[8, 8, 24],
        PHAFSTMN=[29, 30, 0],
    )
    if wave in "DEFGHI":
        d = d.assign(LBXGLT=100.0, GTDDR2MN=[104, 105, 135], GTXDRANK=[1, 1, 2])
    v = clean(wave, d, {}).values
    if wave in "GH":
        # This synthetic specimen has neither a cognition file nor accelerometer minutes.
        monkeypatch.setattr(measure, "sleep", lambda: pd.DataFrame(index=v.index))
        missing = pd.Series(np.nan, index=v.index)
        monkeypatch.setattr(measure, "word_recall", lambda d: (missing, missing))
    result = measured(v)
    g = 101.7207 if wave in "ABC" else 100.0
    if wave in "ABCD":
        g += 1.148
    if wave in "ABCDEFGH":
        g = 1.023 * g - 0.5108
    assert result[85].notna().tolist() == [False, True, False]
    assert result[85][1] == pytest.approx(g)
    assert result[958].eq(123.0).all()
    assert result[6603][1] == pytest.approx(g * v.LBXIN[1] / 405)
    if wave in "IJ":
        assert v.LBXIN[1] == 10
    if wave in "DEFGHI":
        target = 101.148 if wave == "D" else 100
        if wave != "I":
            target = 1.023 * target - 0.5108
        assert result[966][1] == pytest.approx(target)
        assert result[966].count() == (3 if wave == "D" else 1)


def test_early_insulin_no_resurrection_and_bridges_once():
    v = clean("A", raw("A", LBXIN=[1.77, 2.0, 12.0], LBXHCY=[8.0] * 3), {}).values
    assert v.LBXIN.isna().tolist() == [True, True, False]
    x = 0.9501 * (12 * 1.0027 - 2.2934) + 1.4890
    assert v.LBXIN[2] == pytest.approx(
        10 ** (1.024 * np.log10(0.8868 * x + 0.0011 * x * x - 0.0744) - 0.0802)
    )
    assert v.LBXHCY[0] == pytest.approx(10 ** (0.983 * np.log10(8) + 0.0418))
    for w, field, expected in [
        ("A", "LBXFER", 100),
        ("C", "LBDFER", 0.2243 + 1.079 * 10 ** (2 * 0.989 + 0.049)),
        ("F", "LBXFER", 108.1243),
        ("I", "LBXFER", 100),
        ("J", "LBXFER", 100),
        ("D", "LBXAPB", 1.001 * 92.3 + 2.883),
        ("I", "LBXAPB", 100),
    ]:
        assert clean(w, raw(w, **{field: [100.0]}), {}).values[field][0] == pytest.approx(expected)


def test_urine_breakpoints_and_censored_denominator_change_the_ratio():
    u = pd.Series([0.0, 74.0, 75.0, 249.0, 250.0])
    target = [
        np.nan,
        (1.02 * np.sqrt(74) - 0.36) ** 2,
        (1.05 * np.sqrt(75) - 0.74) ** 2,
        (1.05 * np.sqrt(249) - 0.74) ** 2,
        (1.01 * np.sqrt(250) - 0.1) ** 2,
    ]
    np.testing.assert_allclose(urine_creatinine(u), target)
    d = raw("D", URXUCR=[75.0, 75.0], URXUMA=[0.21, 10.0], LBXSCR=[1.0, 1.0])
    v = measured(clean("D", d, {}).values)
    assert np.isnan(v[118][0])
    assert v[118][1] == pytest.approx(1000 / target[2])
    assert v[109][0] == pytest.approx(0.962)
    assert clean("E", d.assign(wave="E"), {}).values.URXUCR.eq(75).all()


def test_reporting_limits_and_component_flags(tmp_path):
    d = raw(
        "I", LBXHSCRP=[0.08, 23.0, 23.01], LBDFOTSI=[24.0, 25.0, 26.0], LBXVIDMS=[60.0, 62.0, 65.0]
    )
    c = clean(
        "I",
        d,
        {
            "LBXHSCRP": {"HSCRP_I.LBDHRPLC": pd.Series([True, False, False])},
            "LBDFOTSI": {"FOLFMS_I.LBDSF1LC": pd.Series([True, False, False])},
            "LBXVIDMS": {"VID_I.LBDVD2LC": pd.Series([False, True, False])},
        },
    )
    assert c.values.LBXHSCRP.count() == 1
    assert c.values.LBXHSCRP[1] == pytest.approx(0.8695 * 23 + 0.2954)
    assert clean("J", raw("J", LBXHSCRP=[20.0, 20.1]), {}).values.LBXHSCRP.count() == 1
    assert c.values.LBDFOTSI.equals(d.LBDFOTSI)
    pd.DataFrame(c.caution).to_parquet(tmp_path / "I.flags.parquet")
    t = pd.DataFrame({k: [1.0, 2.0, 3.0] for k in (130, 132, 1426, 6615)})
    database.component_filter(tmp_path, "I", t)
    assert t.loc[0, [132, 1426, 6615]].isna().all()
    assert t[130].isna().tolist() == [False, True, False]
    with pytest.raises(ValueError, match="Unaligned"):
        clean("I", d, {"LBXHSCRP": {"bad": pd.Series([True])}})


def test_psa_ratio_and_assay_boundaries():
    d = raw(
        "E",
        LBXP1=[1.0, 1.0, 0.07],
        LBXP2=[0.04, 0.24, 0.07],
        LBDP3=[4.0, 24.0, 100.0],
        LBXPS4=[0.04, 0.8, 0.8],
    )
    v = clean("E", d, {}).values
    assert v.LBDP3.dropna().tolist() == [24.0]
    assert np.isnan(v.LBXPS4[0]) and v.LBXPS4[1] == pytest.approx(1.047 * 0.8)
    with pytest.raises(ValueError, match="ratio"):
        clean("E", d.assign(LBDP3=50.0), {})
    v = clean("C", raw("C", LBXB12=[80.0, 81.0, 1688.0, 1689.0]), {}).values
    assert v.LBXB12.notna().tolist() == [False, True, True, False]
    assert clean("H", raw("H", LBDB12=[1900.0]), {}).values.LBXB12[0] == 1900
    assert clean("B", raw("B", SSTNT=[4.0, 6.0, 7.0]), {}).values.SSTNT.count() == 1


def test_no_unidentified_cbc_or_cross_protocol_composite():
    d = pd.DataFrame(
        {
            k: [2.0]
            for k in (
                100,
                101,
                103,
                104,
                105,
                106,
                108,
                972,
                7152,
                6615,
                1426,
                132,
                123,
                "basophils_pct",
            )
        }
    )
    g = d.copy()
    sources.enforce("G", g, None)
    assert g.dropna(axis=1).columns.tolist() == [132, 123]
    sources.enforce("H", d, None)
    assert set(d.columns[d.isna().any()]) == {101, 103, 104, 105, 6615, 1426}
    assert compatible("F", 106) != compatible("G", 106) != compatible("H", 106)
    assert compatible("H", 106) == compatible("I", 106) == compatible("J", 106)
    assert compatible("I", 779) != compatible("J", 779)
    assert compatible("I", 127) != compatible("J", 127)
    assert compatible("A", 1125) != compatible("I", 1125)
    assert compatible("A", 85) == compatible("J", 85)
    assert compatible("I", 99999) == "I"
    assert leaves("J", 129) == {127, "uibc"}
    assert leaves("III", 118) == {1239, 1253}
    p = pd.DataFrame(
        {"wave": "CRELES-2005", "source": "CRELES-2005", "crp_lab": ["HSJD", "CENAHC"]}
    )
    assert database.scale(p, 7153).nunique() == 2
    assert database.scale(p, 7).nunique() == 1


def test_historical_timing_retest_and_boston_draw(monkeypatch):
    t = pd.DataFrame(
        {
            430: 12,
            445: 12,
            448: 905,
            459: [1050, 1120, 1121, 1105, 1105, 1061],
            457: [9, 9, 9, 3, 9, 9],
            464: [0, 0, 0, 0, 8, 0],
        }
    )
    assert sources.glucose_challenge(t).tolist() == [True, True, False, False, False, False]
    r = qualified(
        pd.DataFrame({1125: [2.1], 7153: [1.0], 1253: [7.9], 118: [2.0], 130: [45.0], 1435: [1.0]})
    )
    assert r[[1125, 7153, 1253, 118, 130]].isna().all().all()
    assert r[1435][0] == pytest.approx(1.0566 - 1.9345 / 56.78)
    monkeypatch.setattr(
        sources,
        "admission_specimens",
        lambda d: pd.DataFrame({119: [1, 3], 120: [2, 3]}, index=[1, 2]),
    )
    v = pd.DataFrame({7075: [1.0, 2.0]}, index=["Boston-MIMIC-1", "Boston-MIMIC-2"])
    sources.enforce("Boston-MIMIC", v, None)
    assert v[7075].dropna().tolist() == [2.0]


def test_matching_removes_only_age_composition_and_honors_ties():
    a = Distribution.observed(np.array([25.0, 25.0, 27.0, 55.0]), np.array([3.0, 3.0, 4.0, 20.0]))
    b = Distribution.observed(np.array([25.0, 27.0, 27.0, 60.0]), np.array([3.0, 4.0, 4.0, 8.0]))
    assert contrast(a, b)["ks"] == 0
    assert contrast(a, b)["overlap"] == 2
    other = Distribution.observed(np.array([30]), np.array([1.0]))
    assert contrast(a, other) == {"overlap": 0, "years": 0}


def test_masks_and_conditional_marginals_use_only_visible_inputs():
    i = np.arange(96)
    p = pd.DataFrame({"wave": "A", "sex": 1, "age": 20 + i % 60}, index=[f"example-{j}" for j in i])
    x = pd.DataFrame(
        {
            7: 100 + i % 23,
            8: 62 + i % 9,
            85: 90 + i % 29,
            958: 98 + i % 19,
            106: 12 + (i % 8) * 0.1,
        },
        index=p.index,
    )
    train = partition(p).eq("development")
    model = Reconstruction.fit(p[train], x[train])
    _, a, b = plan(x[~train], 1)
    assert (a | b).all() and not (a & b).any()
    np.testing.assert_array_equal(a[:, 0], a[:, 1])
    np.testing.assert_array_equal(a[:, 2], a[:, 3])
    with pytest.raises(ValueError, match="masks"):
        replay(x[~train], 1)
    v = x[~train].astype(float)
    ages = p.age[~train].to_numpy() + 0.25
    mu, sd = parameters(model, v, ages, a, b)
    for j, row in enumerate(v.to_numpy()):
        mean, _, spread = model.conditional_parameters(np.where(a[j], row, np.nan), ages[j])
        np.testing.assert_allclose(mean, mu[j, b[j]], atol=1e-11)
        np.testing.assert_allclose(spread, sd[j, b[j]], atol=1e-11)


def test_read_api_splits_protocols_before_imputation(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "verify", lambda _: None)
    monkeypatch.setattr(database, "COVERAGE", dict.fromkeys("FGHIJ"))
    for w in "FGHIJ":
        p = pd.DataFrame({"wave": w, "source": w}, index=[w + "-1"])
        x = pd.DataFrame({106: [np.nan if w == "G" else 12.0], 779: [11.0]}, index=p.index)
        database.save_tables(tmp_path, w, p, x, x, x.where(x.isna(), 2.0))
    people, x, weight = database.load(tmp_path, [106, 779])
    assert x.columns.names == ["metric", "protocol"]
    assert list(people.index) == list(x.index) == list(weight.index)
    assert x[106].columns.tolist() == ["F", "HIJ"]
    assert x[106].loc["G-1"].isna().all()
    assert x[106]["HIJ"].dropna().index.tolist() == ["H-1", "I-1", "J-1"]
    assert x[779]["J"].count() == 1
    assert x.notna().equals(weight.gt(0))
    with pytest.raises(ValueError, match="Unknown"):
        database.load(tmp_path, [999999])


def test_original_file_comment_codes_must_align(monkeypatch):
    monkeypatch.setattr(sources, "MANIFEST", {"PBCD_J.xpt": {}})
    d = raw("J", LBXBPB=[4.0, 4.0])
    original = d.assign(LBDBPBLC=[0, 1])
    monkeypatch.setattr(sources, "xpt", lambda _: original.iloc[::-1])
    names, flags = sources.survey_flags("J", d, {1512: ["LBXBPB"]})
    assert names == {"LBXBPB": "PBCD_J"}
    assert clean("J", d, flags).values.LBXBPB.notna().tolist() == [True, False]
    with pytest.raises(ValueError, match="Original field"):
        sources.survey_flags("J", d.assign(LBXBPB=5.0), {1512: ["LBXBPB"]})


def test_released_folate_standardization_is_applied_once():
    d = raw("D", LBDFOLSI=[30.4], LBDRBFSI=[690.0], LBXHCT=[41.0])
    out = measured(clean("D", d, {}).values)
    assert out[132][0] == pytest.approx(45.9955, abs=0.001)
    whole = 10 ** (0.2204 + 1.017 * np.log10(690 * 0.41 + 30.4 * 0.59))
    assert out[1426][0] == pytest.approx((whole - out[132][0] * 0.59) / 0.41)
    d = raw("F", LBXFOLSI=[30.4], LBXRBFSI=[690.0], LBXHCT=[41.0])
    out = measured(clean("F", d, {}).values)
    assert (out[132][0], out[1426][0]) == (30.4, 690.0)
