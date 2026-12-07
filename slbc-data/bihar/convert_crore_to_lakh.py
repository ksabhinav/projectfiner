#!/usr/bin/env python3
"""
Convert Bihar's money columns from Rs. Crore to Rs. Lakh (x100).

SLBC Bihar's 2024+ booklets print amounts in Rs. Crore. FINER's canonical unit
is Rs. Lakh, and every other state is stored in Lakhs, so Bihar's amounts sat
100x too low next to its neighbours. This multiplies exactly the columns that
are Crore amounts and leaves everything else alone:

  * counts and percentages are never touched;
  * tables the booklet prints in Lakh (PMEGP, RSETI, PM Vishwakarma Sep 2025,
    PM Surya Ghar) are never touched;
  * March 2016 (Wayback) is already in Lakh and is never touched.

Which columns are Crore amounts is NOT guessed from names (they are positional:
`kcc_new_target_amt_3` is a percentage). It is read from amount_columns.json,
where every table of every quarter is listed with the unit printed on its
booklet page. A table missing from that file stops the run, so a new quarter
cannot be half-converted.

Files rewritten together, in one run:
  public/slbc-data/bihar/bihar_complete.json
  public/slbc-data/bihar/bihar_fi_timeseries.json / .csv
  public/slbc-data/bihar/bihar_fi_slim.json        (re-derived from timeseries)
  public/slbc-data/bihar/quarterly/<q>/<table>.csv
  slbc-data/bihar/bihar_95th_reference_2025-09.json

The run is guarded by `amount_unit` in bihar_complete.json: "Rs. Crore" means
not yet converted, "Rs. Lakh" means done. A second run is a no-op.

    python3 slbc-data/bihar/convert_crore_to_lakh.py [--dry-run | --check]

Order after a Bihar re-extraction (the extractors write Rs. Crore):
    extract_bihar_v2.py -> convert_crore_to_lakh.py -> canonical_map_fields.py
"""
import argparse
import csv
import json
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import canonical_map_fields as canonical   # noqa: E402

PUB = HERE.parents[1] / "public/slbc-data/bihar"
COMPLETE = PUB / "bihar_complete.json"
TS = PUB / "bihar_fi_timeseries.json"
TS_CSV = PUB / "bihar_fi_timeseries.csv"
SLIM = PUB / "bihar_fi_slim.json"
QUARTERLY = PUB / "quarterly"
REFERENCE = HERE / "bihar_95th_reference_2025-09.json"
COLUMNS = HERE / "amount_columns.json"

CRORE, LAKH = "Rs. Crore", "Rs. Lakh"
UNIT_NOTE = ("2024 onwards: printed in Rs. Crore, converted x100 by "
             "convert_crore_to_lakh.py. March 2016: printed in Rs. Lakh.")
ALREADY_LAKH = {"2016-03"}          # Wayback quarter, source is in Lakh
REFERENCE_QUARTER = "2025-09"
SLIM_CATEGORIES = {
    "aadhaar_authentication", "branch_network", "credit_deposit_ratio",
    "digital_transactions", "education_loan", "housing_pmay", "kcc", "pmegp",
    "pmjdy", "sc_st_finance", "shg", "social_security", "sui", "women_finance"}


def to_lakh(value):
    """'5818.08' -> '581808'. Returns None when the cell is not a number."""
    text = str(value).strip().replace(",", "")
    if not text:
        return None
    try:
        number = Decimal(text)
    except InvalidOperation:
        return None
    if not number.is_finite():
        return None
    out = format(number * 100, "f")
    if "." in out:
        out = out.rstrip("0").rstrip(".")
    return out


class Converter:
    def __init__(self):
        self.cells = 0
        self.skipped = {}      # non-numeric cell text -> count

    def convert_row(self, row, fields):
        for field in fields:
            if field not in row:
                continue
            new = to_lakh(row[field])
            if new is None:
                text = str(row[field]).strip()
                if text:
                    self.skipped[text] = self.skipped.get(text, 0) + 1
                continue
            row[field] = new
            self.cells += 1


def amount_fields(entry, table, where):
    """Validated list of Crore columns for one table."""
    if entry is None:
        raise SystemExit(
            f"{where}: not in amount_columns.json. Look up the unit printed on "
            f"the booklet page and add the table before converting.")
    unit = entry.get("unit")
    if unit not in ("crore", "lakh", "none"):
        raise SystemExit(f"{where}: unknown unit {unit!r}")
    listed = entry.get("amount_fields", [])
    if unit != "crore" and listed:
        raise SystemExit(f"{where}: amount_fields given for a {unit} table")
    missing = [f for f in listed if f not in table["fields"]]
    if missing:
        raise SystemExit(f"{where}: amount_fields not in the table: {missing}")
    return listed


def reference_key(table, field):
    """Timeseries key a reference-book column was merged under."""
    cat, sub = table["category"], table["subcategory"]
    return f"{cat}__{field}" if sub == cat else f"{cat}__{sub}_{field}"


def build_key_classes(complete, reference, columns):
    """{period name: {timeseries key: True if Crore amount else False}}."""
    aliases = columns["timeseries_aliases"]
    classes = {}
    for qk, quarter in complete["quarters"].items():
        if qk in ALREADY_LAKH:
            continue
        keys = {}
        if qk == REFERENCE_QUARTER:
            for name, table in reference["tables"].items():
                listed = set(amount_fields(columns["reference_2025-09"].get(name),
                                           table, f"reference/{name}"))
                for field in table["fields"]:
                    keys[reference_key(table, field)] = field in listed
        # Published tables win over the reference book on a shared key: that is
        # the value the timeseries carries.
        for cat, table in quarter["tables"].items():
            listed = set(amount_fields(columns["published"].get(qk, {}).get(cat),
                                       table, f"{qk}/{cat}"))
            for field in table["fields"]:
                keys[f"{cat}__{field}"] = field in listed
        for key in aliases["amount"]:
            keys.setdefault(key, True)
        for key in aliases["count"]:
            keys.setdefault(key, False)
        classes[quarter["period"]] = keys
    return classes


def canonical_source(rec, canonical_key, period):
    """The source key canonical_map_fields.py copied this canonical key from."""
    sources = canonical.CANONICAL[canonical_key]
    if isinstance(sources, dict):
        sources = sources.get(period, [])
    for source in sources:
        if isinstance(source, str):
            if rec.get(source) not in (None, ""):
                return source
        else:
            hits = [k for k in rec if source.fullmatch(k) and rec[k] not in (None, "")]
            if hits:
                return hits[0]
    return None


def convert_timeseries(ts, classes, conv):
    unknown = {}
    for period in ts["periods"]:
        keys = classes.get(period["period"])
        if keys is None:
            continue            # March 2016
        for rec in period["districts"]:
            todo = []
            for key in rec:
                if "__" not in key:
                    continue
                if key in keys:
                    is_amount = keys[key]
                elif key in canonical.CANONICAL:
                    source = canonical_source(rec, key, period["period"])
                    if source is None or source not in keys:
                        unknown[key] = unknown.get(key, 0) + 1
                        continue
                    if rec[source] != rec[key]:
                        raise SystemExit(
                            f"{rec['district']}/{period['period']}: {key} "
                            f"({rec[key]!r}) differs from its source {source} "
                            f"({rec[source]!r})")
                    is_amount = keys[source]
                else:
                    unknown[key] = unknown.get(key, 0) + 1
                    continue
                if is_amount:
                    todo.append(key)
            conv.convert_row(rec, todo)
    if unknown:
        raise SystemExit(
            "timeseries keys with no unit in amount_columns.json: "
            + ", ".join(f"{k} ({n})" for k, n in sorted(unknown.items())[:20]))


def convert_quarterly_csv(qk, cat, table, fields):
    """Multiply the listed columns of one quarterly CSV, checking each cell
    against complete.json (already converted) so the two cannot drift."""
    path = QUARTERLY / qk / f"{cat}.csv"
    if not path.exists() or not fields:
        return None
    with open(path, newline="") as f:
        rows = list(csv.reader(f))
    header = rows[0]
    if header[1:] != table["fields"]:
        raise SystemExit(f"{path}: header does not match complete.json")
    for row in rows[1:]:
        if not row or row[0] not in table["districts"]:
            continue
        for field in fields:
            col = header.index(field)
            if col >= len(row):
                continue
            new = to_lakh(row[col])
            if new is None:
                continue
            if new != table["districts"][row[0]].get(field):
                raise SystemExit(f"{path}: {row[0]}/{field} disagrees with complete.json")
            row[col] = new
    return path, rows


def rebuild_wide_csv(ts):
    with open(TS_CSV, newline="") as f:
        rows = list(csv.reader(f))
    header, body = rows[0], rows[1:]
    d_col, p_col = header.index("district"), header.index("period")
    records = {(r["district"], r["period"]): r
               for p in ts["periods"] for r in p["districts"]}
    for row in body:
        rec = records.get((row[d_col], row[p_col]))
        if rec is None:
            raise SystemExit(f"{TS_CSV.name}: no timeseries record for {row[:4]}")
        for col, key in enumerate(header):
            if "__" in key:
                row[col] = rec.get(key, "")
    return [header] + body


def rebuild_slim(ts, old_slim):
    """Same periods and categories as before, values taken from the timeseries.
    (The committed slim still carried pre-disambiguation keys like `kcc__amt`.)"""
    keep_periods = {p["period"] for p in old_slim["periods"]}
    periods = []
    for p in ts["periods"]:
        if p["period"] not in keep_periods:
            continue
        rows = []
        for rec in p["districts"]:
            keep = {"district": rec["district"], "period": rec["period"]}
            for key, value in rec.items():
                if "__" in key and re.sub(r"_\d+$", "", key.split("__")[0]) in SLIM_CATEGORIES:
                    keep[key] = value
            rows.append(keep)
        periods.append({"period": p["period"], "districts": rows})
    return {**{k: v for k, v in old_slim.items() if k != "periods"},
            "amount_unit": LAKH, "periods": periods}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if the committed files are still in Rs. Crore")
    args = ap.parse_args()

    complete = json.loads(COMPLETE.read_text())
    reference = json.loads(REFERENCE.read_text())
    units = (complete.get("amount_unit"), reference.get("amount_unit"))
    if units == (LAKH, LAKH):
        print("Bihar is already in Rs. Lakh. Nothing to do.")
        return
    if units != (CRORE, CRORE):
        raise SystemExit(f"inconsistent amount_unit markers: {units}")
    if args.check:
        print("Bihar is still in Rs. Crore.")
        sys.exit(1)

    columns = json.loads(COLUMNS.read_text())
    ts = json.loads(TS.read_text())
    classes = build_key_classes(complete, reference, columns)   # validates the map

    # timeseries first: its canonical keys are checked against their
    # still-unconverted sources.
    ts_conv = Converter()
    convert_timeseries(ts, classes, ts_conv)

    conv = Converter()
    csv_writes = []
    for qk, quarter in complete["quarters"].items():
        if qk in ALREADY_LAKH:
            continue
        for cat, table in quarter["tables"].items():
            fields = columns["published"][qk][cat].get("amount_fields", [])
            for row in table["districts"].values():
                conv.convert_row(row, fields)
            written = convert_quarterly_csv(qk, cat, table, fields)
            if written:
                csv_writes.append(written)
    complete["amount_unit"] = LAKH
    complete["amount_unit_note"] = UNIT_NOTE

    ref_conv = Converter()
    for name, table in reference["tables"].items():
        fields = columns["reference_2025-09"][name].get("amount_fields", [])
        for row in table["districts"].values():
            ref_conv.convert_row(row, fields)
    reference["amount_unit"] = LAKH
    reference["amount_unit_note"] = UNIT_NOTE

    # the timeseries must still agree with complete.json cell for cell
    by_period = {q["period"]: q for q in complete["quarters"].values()}
    for period in ts["periods"]:
        if period["period"] not in classes:
            continue
        tables = by_period[period["period"]]["tables"]
        for rec in period["districts"]:
            for cat, table in tables.items():
                row = table["districts"].get(rec["district"], {})
                for field, value in row.items():
                    if rec.get(f"{cat}__{field}", value) != value:
                        raise SystemExit(
                            f"{rec['district']}/{period['period']}/{cat}__{field}: "
                            f"timeseries {rec[f'{cat}__{field}']!r} vs complete {value!r}")

    print(f"complete.json   : {conv.cells:,} cells")
    print(f"timeseries      : {ts_conv.cells:,} cells")
    print(f"reference book  : {ref_conv.cells:,} cells")
    print(f"quarterly CSVs  : {len(csv_writes)} files")
    skipped = {}
    for c in (conv, ts_conv, ref_conv):
        for text, n in c.skipped.items():
            skipped[text] = skipped.get(text, 0) + n
    if skipped:
        print("non-numeric cells left as printed: "
              + ", ".join(f"{t!r} x{n}" for t, n in sorted(skipped.items())[:20]))
    if args.dry_run:
        print("(dry run, no files written)")
        return

    COMPLETE.write_text(json.dumps(complete, indent=2))
    REFERENCE.write_text(json.dumps(reference, indent=2))
    TS.write_text(json.dumps(ts, indent=2))
    wide = rebuild_wide_csv(ts)
    with open(TS_CSV, "w", newline="") as f:
        csv.writer(f).writerows(wide)
    SLIM.write_text(json.dumps(rebuild_slim(ts, json.loads(SLIM.read_text())),
                               separators=(",", ":")))
    for path, rows in csv_writes:
        with open(path, "w", newline="") as f:
            csv.writer(f).writerows(rows)
    print("wrote complete, reference, timeseries (json+csv), slim, quarterly CSVs")


if __name__ == "__main__":
    main()
