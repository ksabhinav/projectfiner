"""Sep 2025 Bihar annexure tables: clean extraction, in step with the timeseries."""
import importlib.util
import json
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
BIHAR = REPO_ROOT / "slbc-data/bihar"
PUB = REPO_ROOT / "public/slbc-data/bihar"


def _load(name):
    spec = importlib.util.spec_from_file_location(name, BIHAR / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _num(value):
    try:
        return round(float(str(value).replace(",", "")), 6)
    except ValueError:
        return value


class ReferenceTableTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reference = json.loads((BIHAR / "bihar_95th_reference_2025-09.json").read_text())
        cls.complete = json.loads((PUB / "bihar_complete.json").read_text())
        cls.ts = json.loads((PUB / "bihar_fi_timeseries.json").read_text())
        cls.columns = json.loads((BIHAR / "amount_columns.json").read_text())

    def test_every_table_has_all_38_districts(self):
        short = {n: t["num_districts"] for n, t in self.reference["tables"].items()
                 if t["num_districts"] != 38 or len(t["districts"]) != 38}
        self.assertEqual(short, {})

    def test_tables_shared_with_the_main_extractor_agree_cell_for_cell(self):
        # Two extractors, one PDF. A table both capture must be identical.
        published = self.complete["quarters"]["2025-09"]["tables"]
        identical = 0
        for table in self.reference["tables"].values():
            rows = table["districts"]
            for other in published.values():
                if len(other["fields"]) != len(table["fields"]):
                    continue
                if all(
                    district in other["districts"] and
                    [_num(rows[district].get(f, "")) for f in table["fields"]] ==
                    [_num(other["districts"][district].get(f, "")) for f in other["fields"]]
                    for district in rows
                ):
                    identical += 1
                    break
        self.assertGreaterEqual(identical, 55)

    def test_cells_the_echoed_pdf_used_to_corrupt(self):
        tables = self.reference["tables"]
        # p114: Araria agriculture achievement 889.15 Cr (was read as 54889.15)
        psa = tables["priority_sector_analysis"]
        self.assertEqual(psa["districts"]["Araria"][psa["fields"][1]], "88915")
        # p92: repeated-digit values were halved (66 -> 6)
        self.assertEqual(tables["branch_network"]["districts"]["Bhojpur"]["branch_semi_urban"], "66")
        # p98: the page title used to claim Patna's row, leaving it blank
        self.assertEqual(tables["pos_network"]["districts"]["Patna"]["pos_total"], "56766")
        # p188: minority headers were shifted one column
        minority = tables["minority_disbursement"]["districts"]["Araria"]
        self.assertEqual(minority["christians_no"], "40")
        self.assertEqual(minority["amt"], "128")            # 1.28 Cr
        self.assertEqual(minority["muslims_no"], "18008")

    def test_units(self):
        self.assertEqual(self.reference["amount_unit"], "Rs. Lakh")
        ref = self.columns["reference_2025-09"]
        self.assertEqual(set(ref), set(self.reference["tables"]))
        for name in ("pmegp_1st_loan", "pmegp_2nd_loan", "pm_vishwakarma",
                     "pm_surya_ghar", "pm_surya_ghar_inception", "rseti"):
            self.assertEqual(ref[name]["unit"], "lakh", name)
        for name, entry in ref.items():
            for field in entry.get("amount_fields", []):
                self.assertNotRegex(field, r"(^|_)(no|a_c|pct)(_\d+)?$", (name, field))

    def test_timeseries_is_in_step_and_carries_no_leftovers(self):
        merge = _load("merge_95th_reference")
        ts = json.loads(json.dumps(self.ts))
        self.assertEqual(
            merge.merge(ts, self.complete, self.reference,
                        self.columns["timeseries_aliases"]), (0, 0))
        period = next(p for p in self.ts["periods"] if p["period"] == "September 2025")
        garbled = re.compile(r"aretgt|dsbuirsed|sanicton|austnotding|__col_\d+$")
        bad = sorted({k for r in period["districts"] for k in r if garbled.search(k)})
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
