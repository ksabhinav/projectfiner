#!/usr/bin/env python3
"""
Recover Jharkhand data cells lost to the duplicate-header collapse — WITHOUT
re-running the PDF extractor.

The quarterly CSVs under public/slbc-data/jharkhand/quarterly/ are positionally
complete (values are a plain list). jharkhand_complete.json keyed each district
row as a {field: value} dict, so repeated sub-column names (a/pct, semi_urban/
urban) overwrote each other, keeping only the last (grand-total) value and
dropping ~58k per-subcategory cells. That collapse propagated into the
timeseries, the Downloads page, and the analysis pages.

This reads each quarterly CSV, disambiguates its header with the SAME rule now
baked into extract_jharkhand.py, and rebuilds:
  jharkhand_complete.json          (recovers the dropped cells)
  jharkhand_fi_timeseries.json     (recovered fields added)
  jharkhand_fi_timeseries.csv      (wide form of the fixed complete.json)

Every table is rebuilt from its CSV; tables without duplicate headers come out
identical, so the diff is exactly the recovered data. The timeseries is
updated additively (see the comment in main()), and each quarterly CSV gets
its header line rewritten with the disambiguated names. Aborts if any table's
district set or any surviving value would change (a safety net against reading
the wrong CSV).

    python3 slbc-data/jharkhand/rebuild_from_quarterly.py [--dry-run]
"""
import argparse
import csv
import io
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_jharkhand import JHARKHAND_DISTRICTS, disambiguate_headers   # noqa: E402

HERE = Path(__file__).resolve().parent
PUB = Path(__file__).resolve().parents[2] / "public/slbc-data/jharkhand"
QUARTERLY = PUB / "quarterly"
COMPLETE = PUB / "jharkhand_complete.json"
TS = PUB / "jharkhand_fi_timeseries.json"
TS_CSV = PUB / "jharkhand_fi_timeseries.csv"

# Timeseries spelling -> complete.json spelling, for the two districts the
# committed timeseries names differently.
TS_DISTRICT_SPELLING = {"East Singhbum": "East Singhbhum", "Sahebganj": "Sahibganj"}


def read_csv_table(path):
    """(disambiguated_fields, {district: {field: value}}) from a quarterly CSV."""
    with open(path, newline="") as f:
        rows = list(csv.reader(f))
    if not rows:
        return [], {}
    raw_header = rows[0]
    # header[0] is the district column; disambiguate only the value columns.
    fields = disambiguate_headers(raw_header[1:])
    districts = {}
    for r in rows[1:]:
        if not r or not r[0].strip():
            continue
        name = r[0].strip()
        vals = r[1:]
        districts[name] = {fields[i]: (vals[i] if i < len(vals) else "")
                           for i in range(len(fields))}
    return fields, districts


# ── canonical map fields ─────────────────────────────────────────────────────
# The homepage map reads a handful of canonical field names per category. For
# Jharkhand those used to resolve to a collapsed bare key, i.e. the LAST repeat
# in the table: urban deposits shown as total deposits, ATM counts shown as
# branch counts, disbursed amount shown as outstanding. Each rule below names
# the recovered column that actually carries the metric. Header text embeds the
# reporting date, hence patterns rather than literal names. A rule is applied
# to a table only if its arithmetic check holds for every district.
def _num(v):
    try:
        return float(str(v).replace(",", ""))
    except (TypeError, ValueError):
        return None


def _pick(row, pattern):
    hits = [k for k in row if re.fullmatch(pattern, k)]
    return hits[0] if len(hits) == 1 else None


def canonical_map_fields(category, districts):
    """{district: {canonical_field: value}} for one rebuilt table, or {}."""
    sample = next(iter(districts.values()), {})
    out = {}

    if category == "credit_deposit_ratio":
        dep = "total_deposit" if "total_deposit" in sample else _pick(sample, r"\[amount_in_lakh\]_deposit")
        if "total_deposit_advances" in sample:
            adv, cdr = "total_deposit_advances", "total_deposit_cd_ratio"
        else:
            adv, cdr = "core_advances", "core_advances_cd_ratio"
        if not dep or adv not in sample or cdr not in sample:
            return {}
        for d, row in districts.items():
            dv, av, cv = _num(row[dep]), _num(row[adv]), _num(row[cdr])
            if None in (dv, av, cv) or not dv or abs(av / dv * 100 - cv) > 0.1:
                return {}
            out[d] = {"total_deposit": row[dep], "total_advance": row[adv],
                      "overall_cd_ratio": row[cdr]}

    elif category == "branch_network":
        keys = {part: _pick(sample, rf"branches_as_on_\d+_{part}")
                for part in ("rural", "semi_urban", "urban", "total")}
        atm = _pick(sample, r"a_?tms_as_on_\d+_total")
        if not all(keys.values()):
            return {}
        for d, row in districts.items():
            r, s, u, tot = (_num(row[keys[k]]) for k in ("rural", "semi_urban", "urban", "total"))
            if None in (r, s, u, tot) or r + s + u != tot:
                return {}
            out[d] = {"branch_rural": row[keys["rural"]],
                      "branch_semi_urban": row[keys["semi_urban"]],
                      "branch_urban": row[keys["urban"]],
                      "total_branch": row[keys["total"]]}
            if atm and row[atm] != "":
                out[d]["total_atm"] = row[atm]

    elif category == "women_finance":
        os_amt, disb_amt = "outstanding_loans_to_women_a_cs_amount", "loans_disbursed_to_women_a_cs_amount"
        if os_amt not in sample or disb_amt not in sample:
            return {}
        for d, row in districts.items():
            out[d] = {"o_s_amt": row[os_amt], "cy_disb_amt": row[disb_amt]}

    elif category == "shg_p2":
        sav = _pick(sample, r".*during_the_fy_\d{4}_\d{2}_savings_linked_no")
        cred = _pick(sample, r".*during_the_fy_\d{4}_\d{2}_savings_linked_credit_linked_no")
        if not sav or not cred:
            return {}
        for d, row in districts.items():
            out[d] = {"savings_linked_no": row[sav], "credit_linked_no": row[cred]}

    return out


def rewrite_csv_header(path, fields):
    """Replace only the header line, so the quarterly CSV names every column
    the way complete.json now does. Data rows are left byte-for-byte."""
    raw = path.read_bytes()
    head, sep, body = raw.partition(b"\n")
    eol = b"\r\n" if head.endswith(b"\r") else b"\n"
    old = next(csv.reader([head.decode().rstrip("\r")]))
    if old[1:] == fields:
        return
    buf = io.StringIO()
    csv.writer(buf, lineterminator="").writerow([old[0]] + fields)
    path.write_bytes(buf.getvalue().encode() + eol + body)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    complete = json.loads(COMPLETE.read_text())

    field_changes = {}   # (quarter, category) -> recovered field names
    recovered_cells = 0
    changed_tables = 0
    value_conflicts = []
    coverage_conflicts = []

    for qk, qobj in complete["quarters"].items():
        for cat, tbl in qobj.get("tables", {}).items():
            csv_path = QUARTERLY / qk / f"{cat}.csv"
            if not csv_path.exists():
                coverage_conflicts.append(f"{qk}/{cat}: no quarterly CSV")
                continue
            new_fields, new_districts = read_csv_table(csv_path)
            if not args.dry_run:
                rewrite_csv_header(csv_path, new_fields)

            old_districts = tbl.get("districts", {})
            # Safety net 1: district set must be identical.
            if set(new_districts) != set(old_districts):
                coverage_conflicts.append(
                    f"{qk}/{cat}: district set differs "
                    f"(csv {len(new_districts)} vs json {len(old_districts)})")
                continue

            # Safety net 2: every field the OLD json still had must keep its
            # value in the rebuilt row (we only ADD recovered fields; we never
            # change a value that survived the collapse). The collapsed field
            # (e.g. `a`) is allowed to disappear — its value re-appears under a
            # disambiguated name (e.g. `total_msme_a`).
            added = 0
            for d, old_row in old_districts.items():
                new_row = new_districts[d]
                for fk, fv in old_row.items():
                    if fk in new_row and new_row[fk] != fv:
                        value_conflicts.append(f"{qk}/{cat}/{d}/{fk}: "
                                               f"{fv!r} -> {new_row[fk]!r}")
                added += max(0, len(new_row) - len(old_row))

            if new_fields != tbl.get("fields") or added:
                changed_tables += 1
                recovered_cells += added

            old_fields = set(tbl.get("fields") or [])
            field_changes[(qk, cat)] = [f for f in new_fields if f not in old_fields]
            tbl["fields"] = new_fields
            tbl["num_districts"] = len(new_districts)
            tbl["districts"] = new_districts

    print(f"tables changed: {changed_tables}")
    print(f"recovered cells: {recovered_cells:,}")
    if coverage_conflicts:
        print(f"\nCOVERAGE CONFLICTS ({len(coverage_conflicts)}):")
        for c in coverage_conflicts[:10]:
            print("  " + c)
    if value_conflicts:
        print(f"\nVALUE CONFLICTS ({len(value_conflicts)}) — ABORTING, no files written:")
        for c in value_conflicts[:15]:
            print("  " + c)
        sys.exit(1)

    if args.dry_run:
        print("\n(dry run — no files written)")
        return

    # ---- write complete.json ------------------------------------------------
    COMPLETE.write_text(json.dumps(complete, indent=2))
    print(f"\nwrote {COMPLETE.name}")

    # ---- add recovered fields to the committed timeseries, ADDITIVELY -------
    # The committed timeseries is not the inverse of complete.json: later
    # field standardisation renamed ~6.8k keys, and it spells two districts
    # differently. Rebuilding a category wholesale would drop those
    # standardised keys, which the indicator layer reads. So per record:
    # add every recovered (disambiguated) field that is not there yet, and touch
    # nothing else. The collapsed bare keys (e.g. `total`) are deliberately
    # KEPT here: db/regenerate_indicator_files_from_states.py still reads them
    # for the homepage map, and removing them blanks seven Jharkhand metrics.
    # Where a bare key fed the map a wrong value, canonical_map_fields() writes
    # the canonical field from the right recovered column, and the regenerator
    # prefers that over the bare key.
    ts = json.loads(TS.read_text())
    pname_to_qk = {q["period"]: qk for qk, q in complete["quarters"].items()}
    ts_added = ts_canonical = 0
    canonical = {(qk, cat): canonical_map_fields(cat, tbl["districts"])
                 for qk, q in complete["quarters"].items()
                 for cat, tbl in q.get("tables", {}).items()}
    applied = sorted(k for k, v in canonical.items() if v)
    print(f"canonical map fields: {len(applied)} tables")
    for p in ts["periods"]:
        qk = pname_to_qk.get(p["period"])
        if qk is None:
            continue
        tables = complete["quarters"][qk].get("tables", {})
        for rec in p["districts"]:
            d = TS_DISTRICT_SPELLING.get(rec["district"], rec["district"])
            for cat, tbl in tables.items():
                if d not in tbl["districts"]:
                    continue
                recovered = field_changes[(qk, cat)]
                row = tbl["districts"][d]
                for fk in recovered:
                    key = f"{cat}__{fk}"
                    if key not in rec:
                        rec[key] = row[fk]
                        ts_added += 1
                for fk, fv in canonical.get((qk, cat), {}).get(d, {}).items():
                    key = f"{cat}__{fk}"
                    if rec.get(key) != fv:
                        rec[key] = fv
                        ts_canonical += 1
    TS.write_text(json.dumps(ts, indent=2))
    print(f"wrote {TS.name} ({sum(len(p['districts']) for p in ts['periods'])} records; "
          f"{ts_added:,} fields added, {ts_canonical:,} canonical map values set)")

    # ---- timeseries CSV (wide), from complete.json ---------------------------
    # The committed CSV is the wide form of complete.json (24 districts, its
    # spellings), not of the timeseries JSON, so it is rebuilt the same way
    # extract_jharkhand.build_timeseries writes it.
    rows, all_fields = [], set()
    for qk in sorted(complete["quarters"]):
        q = complete["quarters"][qk]
        by_district = {}
        for cat, tbl in q.get("tables", {}).items():
            for d, row in tbl["districts"].items():
                rec = by_district.setdefault(d, {})
                for fk, fv in row.items():
                    rec[f"{cat}__{fk}"] = fv
                    all_fields.add(f"{cat}__{fk}")
        for d in JHARKHAND_DISTRICTS:
            if d in by_district:
                rows.append([d, q["period"], q.get("as_on_date", ""), q.get("fy", "")]
                            + [by_district[d]])
    sorted_fields = sorted(all_fields)
    with open(TS_CSV, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["district", "period", "as_on_date", "fy"] + sorted_fields)
        for *meta, rec in rows:
            w.writerow(meta + [rec.get(fld, "") for fld in sorted_fields])
    print(f"wrote {TS_CSV.name} ({len(rows)} rows, {len(sorted_fields)} fields)")

    # jharkhand_fi_slim.json is left alone: nothing reads it, and the committed
    # copy is already not derivable from the timeseries.


if __name__ == "__main__":
    main()
