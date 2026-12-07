import importlib.util
import json
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, REPO_ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


bihar = _load("slbc-data/bihar/canonical_map_fields.py", "bihar_canonical_map_fields")


def _indicator(indicator, quarter, state):
    payload = json.loads(
        (REPO_ROOT / f"public/indicators/{indicator}/{quarter}.json").read_text()
    )
    return {r["district"]: r for r in payload["districts"] if r["state"] == state}


class BiharCanonicalMappingTests(unittest.TestCase):
    def test_binds_the_outstanding_column_not_the_disbursed_one(self):
        ts = {"periods": [{"period": "June 2024", "districts": [{
            "district": "X", "period": "June 2024",
            "women_finance__outstanding_loans_to_women_a_c": "10",
            "women_finance__outstanding_loans_to_women_a_amt": "755.64",
            "women_finance__loans_disbursed_to_women_from_01_april_to_end_of_current_qua": "3",
            "women_finance__loans_disbursed_to_women_from_01_april_to_end_of_current_qua_amt": "133.74",
        }]}]}
        bihar.apply(ts)
        rec = ts["periods"][0]["districts"][0]
        self.assertEqual(rec["women_finance__o_s_amt"], "755.64")
        self.assertEqual(rec["women_finance__cy_disb_amt"], "133.74")
        self.assertEqual(rec["women_finance__cy_disb_no"], "3")

    def test_date_stamped_kcc_columns_resolve_and_targets_are_ignored(self):
        ts = {"periods": [{"period": "June 2025", "districts": [{
            "district": "X", "period": "June 2025",
            "kcc__kcc_new_target_no": "34329",
            "kcc_outstanding__kcc_outstanding_as_on_30_06_2025_no": "184869",
            "kcc_outstanding__kcc_outstanding_as_on_30_06_2025_amt": "1237.36",
        }]}]}
        bihar.apply(ts)
        rec = ts["periods"][0]["districts"][0]
        self.assertEqual(rec["kcc__total_no_of_kcc"], "184869")
        self.assertEqual(rec["kcc__outstanding_amt"], "1237.36")

    def test_source_keys_are_never_removed_and_rerun_is_a_no_op(self):
        rec = {"district": "X", "period": "March 2025",
               "mudra__total_account_amount": "541.46",
               "mudra_outstanding__disbursement_amt": "2.69"}
        ts = {"periods": [{"period": "March 2025", "districts": [rec]}]}
        before = dict(rec)
        self.assertEqual(bihar.apply(ts), {"mudra__total_mudra_disb_amt": 1})
        self.assertEqual(rec["mudra__total_mudra_disb_amt"], "541.46")
        self.assertEqual({k: rec[k] for k in before}, before)
        self.assertEqual(bihar.apply(ts), {})

    def test_stand_up_india_uses_the_since_inception_table_per_period(self):
        def rec(period):
            return {"district": "X", "period": period,
                    "sui__total_a_cs": "45", "sui_2__total_a_cs": "265",
                    "sui__total_no_of_a_cs": "24"}
        ts = {"periods": [{"period": p, "districts": [rec(p)]}
                          for p in ("December 2024", "March 2025", "June 2025")]}
        bihar.apply(ts)
        dec, mar, jun = (p["districts"][0] for p in ts["periods"])
        self.assertNotIn("sui__sui_o_s_no", dec)
        self.assertEqual(mar["sui__sui_o_s_no"], "265")
        self.assertEqual(jun["sui__sui_o_s_no"], "24")

    def test_conflicting_existing_value_is_refused(self):
        ts = {"periods": [{"period": "March 2025", "districts": [{
            "district": "X", "period": "March 2025",
            "mudra__total_mudra_disb_amt": "1.00",
            "mudra__total_account_amount": "541.46"}]}]}
        with self.assertRaisesRegex(ValueError, "already"):
            bihar.apply(ts)

    def test_ambiguous_pattern_is_refused(self):
        ts = {"periods": [{"period": "June 2025", "districts": [{
            "district": "X", "period": "June 2025",
            "kcc_outstanding__kcc_outstanding_as_on_30_06_2025_no": "1",
            "kcc_outstanding__kcc_outstanding_as_on_31_03_2025_no": "2"}]}]}
        with self.assertRaisesRegex(ValueError, "matches"):
            bihar.apply(ts)

    def test_committed_timeseries_already_carries_every_canonical_key(self):
        ts = json.loads((REPO_ROOT / "public/slbc-data/bihar/bihar_fi_timeseries.json").read_text())
        self.assertEqual(bihar.apply(ts), {})


class PublishedMapValueTests(unittest.TestCase):
    """Values checked by hand against the positional quarterly CSVs."""

    def test_bihar_women_outstanding_is_not_the_disbursed_amount(self):
        row = _indicator("women_finance", "2024-06", "bihar")["Bhagalpur"]
        self.assertEqual(row["o_s_amt"], "2008.79")
        self.assertEqual(row["cy_disb_amt"], "351.21")

    def test_bihar_kcc_reads_the_outstanding_position(self):
        row = _indicator("kcc", "2024-09", "bihar")["Samastipur"]
        self.assertEqual(row["total_no_of_kcc"], "200307")
        self.assertEqual(row["outstanding_amt"], "1297.47")

    def test_bihar_kcc_targets_are_not_published_as_card_counts(self):
        self.assertEqual(_indicator("kcc", "2024-06", "bihar"), {})

    def test_odisha_semi_urban_branches_are_not_atm_counts(self):
        row = _indicator("branch_network", "2024-03", "odisha")["Sonepur"]
        self.assertEqual((row["branch_rural"], row["branch_semi_urban"], row["branch_urban"]),
                         ("51", "30", "3"))

    def test_odisha_digital_coverage_stays_on_the_debit_card_block(self):
        row = _indicator("digital_transactions", "2025-06", "odisha")["Deogarh"]
        self.assertEqual(row["coverage_sb_pct"], "69.29")
        self.assertEqual(row["digital_coverage_sb_a_c"], "116757")

    def test_odisha_timeseries_has_every_source_district_and_no_collapsed_keys(self):
        ts = json.loads((REPO_ROOT / "public/slbc-data/odisha/odisha_fi_timeseries.json").read_text())
        latest = ts["periods"][-1]
        names = {r["district"] for r in latest["districts"]}
        self.assertEqual(len(names), 30)
        self.assertTrue({"Angul", "Jajpur", "Keonjhar"} <= names)
        for period in ts["periods"]:
            for rec in period["districts"]:
                self.assertNotIn("branch_network__semi_urban", rec, (period["period"], rec["district"]))


if __name__ == "__main__":
    unittest.main()
