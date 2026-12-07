#!/usr/bin/env python3
"""
Merge the Sep 2025 annexure tables (bihar_95th_reference_2025-09.json) into
Bihar's timeseries.

Key naming, unchanged from the original merge:
    <category>__<field>                 when the table's subcategory == category
    <category>__<subcategory>_<field>   otherwise
A key that a published table (bihar_complete.json) already provides is left
alone: the published value wins.

The merge REPLACES every earlier reference-derived key in the September 2025
records, so stale or misnamed keys from an older extraction cannot linger.
It is idempotent. Called by convert_crore_to_lakh.py; can also be run alone:

    python3 slbc-data/bihar/merge_95th_reference.py [--check]
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import canonical_map_fields as canonical   # noqa: E402

PUB = HERE.parents[1] / "public/slbc-data/bihar"
COMPLETE = PUB / "bihar_complete.json"
TS = PUB / "bihar_fi_timeseries.json"
REFERENCE = HERE / "bihar_95th_reference_2025-09.json"
COLUMNS = HERE / "amount_columns.json"
QUARTER = "2025-09"


def reference_key(table, field):
    cat, sub = table["category"], table["subcategory"]
    return f"{cat}__{field}" if sub == cat else f"{cat}__{sub}_{field}"


def merge(ts, complete, reference, aliases):
    """Rebuild the reference-derived keys in place. Returns (removed, written)."""
    quarter = complete["quarters"][QUARTER]
    if complete.get("amount_unit") != reference.get("amount_unit"):
        raise SystemExit(
            f"unit mismatch: complete is {complete.get('amount_unit')!r}, reference "
            f"is {reference.get('amount_unit')!r}. Run convert_crore_to_lakh.py.")
    published = {f"{cat}__{f}" for cat, t in quarter["tables"].items() for f in t["fields"]}
    keep = published | set(canonical.CANONICAL) | set(aliases["amount"]) | set(aliases["count"])
    owners = {}
    for name, table in reference["tables"].items():
        for field in table["fields"]:
            key = reference_key(table, field)
            if key in owners:
                raise SystemExit(f"reference tables {owners[key][0]} and {name} "
                                 f"both produce {key}")
            owners[key] = (name, field)
    period = next(p for p in ts["periods"] if p["period"] == quarter["period"])
    removed = written = 0
    for rec in period["districts"]:
        prior = dict(rec)
        before = {k: v for k, v in rec.items() if "__" in k and k not in keep}
        for key in before:
            del rec[key]
        after = {}
        for key, (name, field) in owners.items():
            if key in published:
                continue
            value = reference["tables"][name]["districts"].get(rec["district"], {}).get(field)
            if value not in (None, ""):
                after[key] = value
        # A canonical key may have been supplied only by the reference tables
        # (it is in `keep`, so it was not cleared above).
        for key in list(after):
            if key in canonical.CANONICAL:
                if rec.get(key) in (None, ""):
                    rec[key] = after[key]
                del after[key]
        rec.update(after)
        removed += len(set(before) - set(after))
        written += sum(1 for k, v in after.items() if prior.get(k) != v)
    return removed, written


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if the timeseries is not in step with the reference tables")
    args = ap.parse_args()
    ts = json.loads(TS.read_text())
    removed, written = merge(ts, json.loads(COMPLETE.read_text()),
                             json.loads(REFERENCE.read_text()),
                             json.loads(COLUMNS.read_text())["timeseries_aliases"])
    print(f"{removed} stale keys removed, {written} cells written")
    if args.check:
        sys.exit(1 if removed or written else 0)
    if removed or written:
        print("timeseries changed in memory only: run convert_crore_to_lakh.py, "
              "which merges and rewrites the JSON, CSV and slim file together.")


if __name__ == "__main__":
    main()
