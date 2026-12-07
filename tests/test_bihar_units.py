"""Bihar amounts are stored in Rs. Lakh (the booklets print Rs. Crore)."""
import importlib.util
import json
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
BIHAR = REPO_ROOT / "slbc-data/bihar"
PUB = REPO_ROOT / "public/slbc-data/bihar"


def _load():
    spec = importlib.util.spec_from_file_location(
        "convert_crore_to_lakh", BIHAR / "convert_crore_to_lakh.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


conv = _load()


class ToLakhTests(unittest.TestCase):
    def test_exact_decimal_arithmetic(self):
        self.assertEqual(conv.to_lakh("5818.08"), "581808")
        self.assertEqual(conv.to_lakh("0.845"), "84.5")
        self.assertEqual(conv.to_lakh("0.07"), "7")
        self.assertEqual(conv.to_lakh("1,946.8"), "194680")
        self.assertEqual(conv.to_lakh("0"), "0")
        self.assertEqual(conv.to_lakh("0.00"), "0")

    def test_non_numbers_are_left_alone(self):
        for cell in ("", "-", "NA", "nan", "12/03/2025"):
            self.assertIsNone(conv.to_lakh(cell))


class ColumnMapTests(unittest.TestCase):
    def setUp(self):
        self.columns = json.loads((BIHAR / "amount_columns.json").read_text())
        self.complete = json.loads((PUB / "bihar_complete.json").read_text())
        self.reference = json.loads(
            (BIHAR / "bihar_95th_reference_2025-09.json").read_text())

    def test_every_table_has_a_unit_and_listed_columns_exist(self):
        # raises SystemExit on a missing table or an unknown column
        conv.build_key_classes(self.complete, self.columns)
        conv.reference_amount_fields(self.reference, self.columns)

    def test_percentages_and_counts_are_never_amounts(self):
        pub = self.columns["published"]
        kcc = pub["2025-09"]["kcc"]["amount_fields"]
        self.assertIn("kcc_new_target_amt", kcc)
        self.assertIn("kcc_new_target_amt_2", kcc)
        self.assertNotIn("kcc_new_target_amt_3", kcc)          # achievement %
        self.assertNotIn("kcc_new_target_no", kcc)
        cd = pub["2025-09"]["credit_deposit_ratio"]["amount_fields"]
        self.assertEqual(cd, ["deposits", "advances"])
        self.assertNotIn("pmjdy_zero_balance", pub["2025-03"]["pmjdy"]["amount_fields"])
        self.assertEqual(pub["2025-03"]["pmjdy"]["amount_fields"], ["pmjdy_deposits_held"])

    def test_lakh_tables_are_not_converted(self):
        pub = self.columns["published"]
        for quarter, table in (("2024-12", "pmegp"), ("2025-09", "pmegp"),
                               ("2025-09", "rseti"), ("2025-09", "pm_vishwakarma"),
                               ("2025-09", "pm_surya_ghar_inception"),
                               ("2025-06", "pm_surya_ghar")):
            self.assertEqual(pub[quarter][table]["unit"], "lakh", (quarter, table))
            self.assertNotIn("amount_fields", pub[quarter][table])
        self.assertNotIn("2016-03", pub)


class PublishedUnitTests(unittest.TestCase):
    def setUp(self):
        self.complete = json.loads((PUB / "bihar_complete.json").read_text())
        ts = json.loads((PUB / "bihar_fi_timeseries.json").read_text())
        self.ts = {(r["district"], r["period"]): r
                   for p in ts["periods"] for r in p["districts"]}

    def test_files_are_marked_lakh(self):
        self.assertEqual(self.complete["amount_unit"], "Rs. Lakh")
        reference = json.loads((BIHAR / "bihar_95th_reference_2025-09.json").read_text())
        self.assertEqual(reference["amount_unit"], "Rs. Lakh")

    def test_araria_june_2024_cd_ratio(self):
        # 90th booklet: deposits 5818.08, advances 5150.02 (Rs. Crore), CD 88.52
        row = self.complete["quarters"]["2024-06"]["tables"]["credit_deposit_ratio"]["districts"]["Araria"]
        self.assertEqual(row["deposit"], "581808")
        self.assertEqual(row["advances"], "515002")
        self.assertEqual(row["cd_ratio"], "88.52")
        self.assertEqual(row["no_of_branches"], "169")

    def test_timeseries_matches_and_canonical_keys_follow(self):
        rec = self.ts[("Araria", "June 2024")]
        self.assertEqual(rec["credit_deposit_ratio__deposit"], "581808")
        self.assertEqual(rec["credit_deposit_ratio__total_deposit"], "581808")
        self.assertEqual(rec["credit_deposit_ratio__cd_ratio"], "88.52")

    def test_percent_columns_kept_as_printed(self):
        rec = self.ts[("Araria", "June 2024")]
        self.assertEqual(rec["kcc__kcc_new_target_amt"], "33038")
        self.assertEqual(rec["kcc__kcc_new_target_amt_3"], "1.96")
        self.assertEqual(rec["kcc__kcc_new_target_no"], "22033")

    def test_lakh_and_2016_values_untouched(self):
        # March 2016 (Wayback) was already in Lakh
        self.assertEqual(self.ts[("Araria", "March 2016")]["credit_deposit_ratio__deposit"], "245384")
        # PMEGP margin money is printed in Lakh
        pmegp = self.complete["quarters"]["2024-12"]["tables"]["pmegp"]["districts"]
        self.assertTrue(any("." in r.get("mm_in_lakh_m", "") for r in pmegp.values()))

    def test_bihar_deposits_are_the_same_order_as_2016(self):
        now = float(self.ts[("Patna", "September 2025")]["credit_deposit_ratio__deposits"])
        then = float(self.ts[("Patna", "March 2016")]["credit_deposit_ratio__deposit"])
        self.assertTrue(1 < now / then < 5, now / then)


if __name__ == "__main__":
    unittest.main()
