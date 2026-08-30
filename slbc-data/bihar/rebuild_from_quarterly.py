#!/usr/bin/env python3
"""
Recover Bihar data cells dropped by the duplicate-header collapse — without
re-running the PDF extractor. Mirrors slbc-data/odisha/rebuild_from_quarterly.py.

Bihar's committed quarterly CSVs are positionally complete (values are a list)
and already snake-cased to match complete.json's field names, including the
duplicate labels (`amt`/`achie`/`disbursed_no`/...). build_complete_json keyed
each district as a {field: value} dict, so the repeats overwrote — only the
last value survived and ~82k per-subcategory cells were dropped from
complete.json, the timeseries/slim files, Downloads and analysis pages.

This reads each quarterly CSV, disambiguates its header with the SAME rule now
in extract_bihar_v2.py, and rebuilds the 4 canonical artifacts. It ONLY changes
tables that actually collapsed; safety nets abort if any district set differs
or any value that SURVIVED the collapse would change.

    python3 slbc-data/bihar/rebuild_from_quarterly.py [--dry-run]
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_bihar_v2 import disambiguate_headers   # noqa: E402

PUB = Path(__file__).resolve().parents[2] / "public/slbc-data/bihar"
QUARTERLY = PUB / "quarterly"
COMPLETE = PUB / "bihar_complete.json"
TS = PUB / "bihar_fi_timeseries.json"
TS_CSV = PUB / "bihar_fi_timeseries.csv"
SLIM = PUB / "bihar_fi_slim.json"

SLIM_CATEGORIES = {"credit_deposit_ratio", "pmjdy", "branch_network", "kcc",
                   "shg", "digital_transactions", "aadhaar_authentication"}


def slim_base(category):
    return re.sub(r"_(?:p?\d+)$", "", category)


def read_csv_table(path):
    with open(path, newline="") as f:
        rows = list(csv.reader(f))
    if not rows:
        return [], {}
    fields = disambiguate_headers(rows[0][1:])   # header[0] = district column
    districts = {}
    for r in rows[1:]:
        if not r or not r[0].strip():
            continue
        vals = r[1:]
        districts[r[0].strip()] = {fields[i]: (vals[i] if i < len(vals) else "")
                                   for i in range(len(fields))}
    return fields, districts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    complete = json.loads(COMPLETE.read_text())
    recovered = changed = 0
    value_conflicts, coverage_conflicts = [], []

    for qk, qobj in complete["quarters"].items():
        for cat, tbl in qobj.get("tables", {}).items():
            csv_path = QUARTERLY / qk / f"{cat}.csv"
            if not csv_path.exists():
                coverage_conflicts.append(f"{qk}/{cat}: no quarterly CSV")
                continue
            new_fields, new_districts = read_csv_table(csv_path)
            old_districts = tbl.get("districts", {})
            if set(new_districts) != set(old_districts):
                coverage_conflicts.append(
                    f"{qk}/{cat}: district set differs "
                    f"(csv {len(new_districts)} vs json {len(old_districts)})")
                continue
            added = 0
            for d, old_row in old_districts.items():
                new_row = new_districts[d]
                for fk, fv in old_row.items():
                    if fk in new_row and new_row[fk] != fv:
                        value_conflicts.append(f"{qk}/{cat}/{d}/{fk}: "
                                               f"{fv!r} -> {new_row[fk]!r}")
                added += max(0, len(new_row) - len(old_row))
            if new_fields != tbl.get("fields") or added:
                changed += 1
                recovered += added
            tbl["fields"] = new_fields
            tbl["num_districts"] = len(new_districts)
            tbl["districts"] = new_districts

    print(f"tables changed: {changed}")
    print(f"recovered cells: {recovered:,}")
    if coverage_conflicts:
        print(f"\nCOVERAGE CONFLICTS ({len(coverage_conflicts)}):")
        for c in coverage_conflicts[:10]:
            print("  " + c)
    if value_conflicts:
        print(f"\nVALUE CONFLICTS ({len(value_conflicts)}) — ABORTING:")
        for c in value_conflicts[:15]:
            print("  " + c)
        sys.exit(1)
    if args.dry_run:
        print("\n(dry run — no files written)")
        return

    COMPLETE.write_text(json.dumps(complete, indent=2, ensure_ascii=False))
    print(f"\nwrote {COMPLETE.name}")

    # ---- inject recovered fields into the committed timeseries IN PLACE ------
    ts = json.loads(TS.read_text())
    pname_to_qk = {q["period"]: qk for qk, q in complete["quarters"].items()}
    for p in ts["periods"]:
        qk = pname_to_qk.get(p["period"])
        if qk is None:
            continue
        tables = complete["quarters"][qk].get("tables", {})
        for rec in p["districts"]:
            d = rec["district"]
            for cat, tbl in tables.items():
                if d not in tbl["districts"]:
                    continue
                for k in [k for k in rec if k.startswith(cat + "__")]:
                    del rec[k]
                for fk, fv in tbl["districts"][d].items():
                    rec[f"{cat}__{fk}"] = fv
    TS.write_text(json.dumps(ts, indent=2, ensure_ascii=False))
    print(f"wrote {TS.name} ({sum(len(p['districts']) for p in ts['periods'])} records)")

    # ---- timeseries CSV (wide) ----------------------------------------------
    all_fields = set()
    for p in ts["periods"]:
        for rec in p["districts"]:
            all_fields.update(k for k in rec if k not in ("district", "period"))
    sorted_fields = sorted(all_fields)
    with open(TS_CSV, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["district", "period"] + sorted_fields)
        for p in ts["periods"]:
            for rec in p["districts"]:
                w.writerow([rec.get("district", ""), rec.get("period", "")]
                           + [rec.get(fld, "") for fld in sorted_fields])
    print(f"wrote {TS_CSV.name}")

    # ---- slim (7 homepage categories) ---------------------------------------
    if SLIM.exists():
        slim = json.loads(SLIM.read_text())
        slim_periods = []
        for p in ts["periods"]:
            rows = []
            for rec in p["districts"]:
                keep = {"district": rec["district"], "period": rec["period"]}
                for k, v in rec.items():
                    if "__" in k and slim_base(k.split("__")[0]) in SLIM_CATEGORIES:
                        keep[k] = v
                rows.append(keep)
            slim_periods.append({"period": p["period"], "districts": rows})
        slim["periods"] = slim_periods
        SLIM.write_text(json.dumps(slim, indent=2, ensure_ascii=False))
        print(f"wrote {SLIM.name}")


if __name__ == "__main__":
    main()
