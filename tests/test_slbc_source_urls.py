"""The cron scripts must be able to read the SLBC portal URL map.

They used to regex-parse an object literal out of indicator-sources.ts and
broke silently for three months when that literal became a computed value.
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "db")]

import build_wayback_manifest  # noqa: E402
import check_new_quarters  # noqa: E402
import wayback_save  # noqa: E402


class SlbcSourceUrlTests(unittest.TestCase):
    def setUp(self):
        self.states = json.loads(
            (ROOT / "db/release_sources.json").read_text(encoding="utf-8")
        )["states"]

    def test_watcher_and_manifest_see_every_state(self):
        for parsed in (
            check_new_quarters.parse_slbc_urls(),
            build_wayback_manifest.parse_slbc_urls(),
        ):
            self.assertEqual(set(parsed), set(self.states))
            for slug, source in self.states.items():
                self.assertEqual(parsed[slug]["url"], source["url"])
                self.assertEqual(
                    parsed[slug]["aliasUrls"], source.get("aliasUrls", [])
                )

    def test_wayback_saver_covers_primary_and_alias_urls(self):
        expected = {s["url"] for s in self.states.values()}
        expected |= {u for s in self.states.values() for u in s.get("aliasUrls", [])}
        urls = wayback_save.load_upstream_slbc_urls()
        self.assertEqual(set(urls), expected)
        self.assertEqual(len(urls), len(set(urls)))

    def test_frontend_map_is_built_from_the_same_file(self):
        ts = (ROOT / "src/lib/indicator-sources.ts").read_text(encoding="utf-8")
        self.assertIn("db/release_sources.json", ts)
        self.assertIn("releaseSources.states", ts)


if __name__ == "__main__":
    unittest.main()
