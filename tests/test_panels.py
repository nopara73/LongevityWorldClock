import unittest

from research.panels import load_catalog, required_readings


class PanelTests(unittest.TestCase):
    def setUp(self):
        self.catalog = load_catalog()

    def test_candidate_readings(self):
        expected = {
            "men": (7, "nfl grip hs_ctnt fev1 fev6 rdw crp"),
            "men-waist": (11, "nfl grip hs_ctnt rdw waist height weight"),
            "women": (
                15,
                "cystatin_c fev1 nt_probnp glucose rdw trochanter_bmd height "
                "hs_ctnt urine_albumin urine_creatinine waist weight",
            ),
        }
        for name, (count, inputs) in expected.items():
            with self.subTest(panel=name):
                terms = self.catalog["panels"][name]["terms"]
                self.assertEqual(len(terms), count)
                self.assertEqual(required_readings(self.catalog, terms), sorted(inputs.split()))

    def test_no_age_input_or_standalone_height(self):
        for name, panel in self.catalog["panels"].items():
            with self.subTest(panel=name):
                self.assertIn(panel["sex"], {"male", "female"})
                terms = panel["terms"]
                self.assertNotIn("height", terms)
                inputs = required_readings(self.catalog, terms)
                forbidden = {"age", "chronological_age", "birth_date", "date_of_birth", "dob"}
                self.assertFalse(forbidden.intersection(terms))
                self.assertFalse(forbidden.intersection(inputs))

    def test_definitions_are_unambiguous(self):
        readings = self.catalog["readings"]
        derived = self.catalog["derived"]
        self.assertTrue(readings.keys().isdisjoint(derived))
        for item in derived.values():
            self.assertTrue(item["inputs"])
            self.assertLessEqual(set(item["inputs"]), readings.keys())
        for panel in self.catalog["panels"].values():
            terms = panel["terms"]
            self.assertEqual(len(terms), len(set(terms)))

    def test_shared_readings_are_counted_once(self):
        self.assertEqual(required_readings(self.catalog, ["fev1", "fev1_fev6"]), ["fev1", "fev6"])
        self.assertEqual(required_readings(self.catalog, ["whtr", "bri"]), ["height", "waist"])

    def test_missing_reading_is_an_error(self):
        del self.catalog["readings"]["fev6"]
        with self.assertRaisesRegex(ValueError, "fev6"):
            required_readings(self.catalog, ["fev1_fev6"])
