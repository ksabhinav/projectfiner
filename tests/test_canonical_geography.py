import json
import sqlite3
import sys
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "db"))

from build_district_pages import (
    GeographyRegistry,
    STATE_NAME_TO_SLUG,
    carry_forward_redirects,
    lost_routes,
)
from init_schema import SCHEMA


class GeographyRegistryTests(unittest.TestCase):
    def setUp(self):
        self.districts = [
            {
                "lgd_code": 101,
                "state_lgd_code": 18,
                "state": "Assam",
                "district": "Canonical One",
                "aliases": ["Old One"],
            },
            {
                "lgd_code": 201,
                "state_lgd_code": 22,
                "state": "Chhattisgarh",
                "district": "Canonical One",
                "aliases": [],
            },
        ]

    def test_resolution_is_state_scoped_and_returns_canonical_identity(self):
        registry = GeographyRegistry(self.districts)
        district, reason = registry.resolve("assam", "Old One")
        self.assertIsNone(reason)
        self.assertEqual(district["lgdCode"], 101)
        self.assertEqual(district["districtSlug"], "canonical-one")

        district, reason = registry.resolve("chhattisgarh", "Old One")
        self.assertIsNone(district)
        self.assertEqual(reason, "unmatched_district")

    def test_reviewed_alias_cannot_cross_a_state_boundary(self):
        with self.assertRaisesRegex(ValueError, "crosses state boundary"):
            GeographyRegistry(self.districts, [{
                "state": "chhattisgarh",
                "alias": "Wrong-state alias",
                "district_lgd": 101,
            }])

    def test_ambiguous_state_scoped_alias_is_rejected(self):
        districts = [dict(row) for row in self.districts]
        districts[0]["aliases"] = ["Shared alias"]
        districts[1] = {
            **districts[1],
            "state": "Assam",
            "state_lgd_code": 18,
            "aliases": ["Shared alias"],
        }
        registry = GeographyRegistry(districts)
        district, reason = registry.resolve("assam", "Shared alias")
        self.assertIsNone(district)
        self.assertEqual(reason, "ambiguous_district")


class SlbcSchemaIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript(SCHEMA)
        self.db.executemany(
            "INSERT INTO states (lgd_code, name, slug) VALUES (?, ?, ?)",
            [(18, "Assam", "assam"), (22, "Chhattisgarh", "chhattisgarh")],
        )
        self.db.execute(
            "INSERT INTO districts (lgd_code, name, state_lgd_code) VALUES (101, 'Example', 18)"
        )
        self.db.execute(
            "INSERT INTO periods (id, label, code) VALUES (1, 'June 2026', '2026-06')"
        )
        self.db.execute(
            "INSERT INTO slbc_fields (id, field_key, category, field_name) "
            "VALUES (1, 'example_value', 'example', 'value')"
        )

    def tearDown(self):
        self.db.close()

    def test_matching_state_and_district_is_accepted(self):
        self.db.execute(
            "INSERT INTO slbc_data "
            "(state_lgd_code, district_lgd, period_id, field_id, value_numeric) "
            "VALUES (18, 101, 1, 1, 1)"
        )

    def test_cross_state_district_is_blocked_on_insert(self):
        with self.assertRaisesRegex(sqlite3.IntegrityError, "does not belong to state"):
            self.db.execute(
                "INSERT INTO slbc_data "
                "(state_lgd_code, district_lgd, period_id, field_id, value_numeric) "
                "VALUES (22, 101, 1, 1, 1)"
            )

    def test_cross_state_district_is_blocked_on_update(self):
        self.db.execute(
            "INSERT INTO slbc_data "
            "(state_lgd_code, district_lgd, period_id, field_id, value_numeric) "
            "VALUES (18, 101, 1, 1, 1)"
        )
        with self.assertRaisesRegex(sqlite3.IntegrityError, "does not belong to state"):
            self.db.execute("UPDATE slbc_data SET state_lgd_code=22")



class PublishedRouteStabilityTests(unittest.TestCase):
    def setUp(self):
        self.canonical = [{"state": "assam", "districtSlug": "kamrup-metro", "lgdCode": 618}]
        self.previous = {
            "districts": [
                {"state": "assam", "districtSlug": "kamrup-metro", "lgdCode": 618},
                {"state": "assam", "districtSlug": "gone", "lgdCode": 999},
            ],
            "redirects": [
                {"state": "assam", "districtSlug": "kamrup-m", "lgdCode": 618,
                 "to": "/district/assam/kamrup-metro/"},
                {"state": "assam", "districtSlug": "orphan", "lgdCode": 998,
                 "to": "/district/assam/elsewhere/"},
            ],
        }

    def test_redirect_no_longer_in_the_sources_is_carried_forward(self):
        merged = carry_forward_redirects(self.previous, self.canonical, [])
        self.assertEqual(merged, [{
            "state": "assam",
            "districtSlug": "kamrup-m",
            "to": "/district/assam/kamrup-metro/",
            "lgdCode": 618,
        }])

    def test_carry_forward_does_not_duplicate_or_shadow_live_routes(self):
        live = [{"state": "assam", "districtSlug": "kamrup-m", "lgdCode": 618,
                 "to": "/district/assam/kamrup-metro/"}]
        self.assertEqual(carry_forward_redirects(self.previous, self.canonical, live), live)
        previous = {"redirects": [
            {"state": "assam", "districtSlug": "kamrup-metro", "lgdCode": 618},
        ]}
        self.assertEqual(carry_forward_redirects(previous, self.canonical, []), [])

    def test_routes_with_no_surviving_target_are_reported_as_lost(self):
        merged = carry_forward_redirects(self.previous, self.canonical, [])
        self.assertEqual(
            lost_routes(self.previous, self.canonical, merged),
            [("assam", "gone"), ("assam", "orphan")],
        )

    def test_first_build_has_nothing_to_lose(self):
        self.assertEqual(lost_routes({}, self.canonical, []), [])


class ReviewedAliasTests(unittest.TestCase):
    def test_source_spellings_resolve_to_their_reviewed_lgd_district(self):
        registry = GeographyRegistry.from_files()
        cases = [
            ("andhra-pradesh", "Ysr Kadapa", 504),
            ("assam", "Kamrup Metropolitan", 618),
            ("bihar", "Purnea", 214),
            ("jharkhand", "Hazaribag", 332),
            ("karnataka", "Bengaluru South", 631),
            ("telangana", "Jayashankar Bhupalpally", 687),
            ("uttar-pradesh", "Lakhimpur Kheri", 159),
            ("west-bengal", "South Twenty Four Parganas", 304),
        ]
        for state, label, lgd in cases:
            district, reason = registry.resolve(state, label)
            self.assertIsNone(reason, (state, label))
            self.assertEqual(district["lgdCode"], lgd, (state, label))
            self.assertEqual(district["state"], state, (state, label))

    def test_districts_created_after_2022_resolve_to_their_lgd_code(self):
        # Codes are those returned by the LGD districtList web service.
        registry = GeographyRegistry.from_files()
        cases = [
            ("arunachal-pradesh", "Bichom", 787),
            ("arunachal-pradesh", "Keyi Panyor", 786),
            ("gujarat", "Vav Tharad", 789),
            ("madhya-pradesh", "Maihar", 784),
            ("madhya-pradesh", "Mauganj", 766),
            ("madhya-pradesh", "Pandhurna", 785),
            ("nagaland", "Meluri", 788),
            ("rajasthan", "Balotra", 775),
            ("rajasthan", "Beawar", 774),
            ("rajasthan", "Deeg", 767),
            ("rajasthan", "Deedwana Kuchaman", 768),
            ("rajasthan", "Khairthal Tijara", 770),
            ("rajasthan", "Kotputli Behror", 782),
            ("rajasthan", "Phalodi", 772),
            ("rajasthan", "Salumber", 777),
        ]
        for state, label, lgd in cases:
            district, reason = registry.resolve(state, label)
            self.assertIsNone(reason, (state, label))
            self.assertEqual(district["lgdCode"], lgd, (state, label))

    def test_registry_metadata_matches_its_contents(self):
        registry = json.loads((REPO_ROOT / "public/district_lgd_codes.json").read_text())
        districts = registry["districts"]
        codes = [row["lgd_code"] for row in districts]
        self.assertEqual(len(codes), len(set(codes)))
        self.assertEqual(registry["metadata"]["total_districts"], len(districts))
        self.assertEqual(
            registry["metadata"]["total_aliases"],
            sum(len(row["aliases"]) for row in districts),
        )

    def test_capital_complex_is_not_folded_into_papum_pare(self):
        # PhonePe reports Itanagar Capital Complex and Papum Pare as two rows.
        district, reason = GeographyRegistry.from_files().resolve(
            "arunachal-pradesh", "Itanagar Capital Complex"
        )
        self.assertIsNone(district)
        self.assertEqual(reason, "unmatched_district")

    def test_merged_union_territory_name_maps_to_its_state_slug(self):
        self.assertEqual(
            STATE_NAME_TO_SLUG["dadra and nagar haveli and daman and diu"],
            "dadra-nagar-haveli",
        )


class GeneratedDistrictIndexTests(unittest.TestCase):
    def test_index_has_one_canonical_route_per_lgd(self):
        payload = json.loads((REPO_ROOT / "public/districts/index.json").read_text())
        districts = payload["districts"]
        redirects = payload["redirects"]

        lgd_codes = [row["lgdCode"] for row in districts]
        canonical_routes = {
            (row["state"], row["districtSlug"]) for row in districts
        }
        redirect_routes = {
            (row["state"], row["districtSlug"]) for row in redirects
        }
        self.assertEqual(payload["count"], len(districts))
        self.assertEqual(len(lgd_codes), len(set(lgd_codes)))
        self.assertEqual(len(canonical_routes), len(districts))
        self.assertTrue(canonical_routes.isdisjoint(redirect_routes))

    def test_sitemap_excludes_alias_redirects(self):
        payload = json.loads((REPO_ROOT / "public/districts/index.json").read_text())
        sitemap = (REPO_ROOT / "public/sitemap.xml").read_text()
        for redirect in payload["redirects"]:
            alias_url = (
                f'/district/{redirect["state"]}/{redirect["districtSlug"]}/'
            )
            self.assertNotIn(alias_url, sitemap)

    def test_every_canonical_route_has_a_matching_json_download(self):
        payload = json.loads((REPO_ROOT / "public/districts/index.json").read_text())
        for district in payload["districts"]:
            json_path = (
                REPO_ROOT
                / "public/districts"
                / district["state"]
                / f'{district["districtSlug"]}.json'
            )
            self.assertTrue(json_path.exists(), json_path)
            self.assertEqual(district["dataFiles"], [district["districtSlug"]])

    def test_no_payload_outlives_its_canonical_route(self):
        payload = json.loads((REPO_ROOT / "public/districts/index.json").read_text())
        canonical = {(row["state"], row["districtSlug"]) for row in payload["districts"]}
        on_disk = {
            (path.parent.name, path.stem)
            for path in (REPO_ROOT / "public/districts").glob("*/*.json")
        }
        self.assertEqual(on_disk - canonical, set())


if __name__ == "__main__":
    unittest.main()
