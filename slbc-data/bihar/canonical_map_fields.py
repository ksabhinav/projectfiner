#!/usr/bin/env python3
"""
Write the homepage map's canonical keys into Bihar's timeseries.

The indicator regenerator (db/regenerate_indicator_files_from_states.py) reads
a metric by trying a generic list of fallback names. For Bihar that guesswork
landed on the wrong column for several metrics:

  * Before the duplicate-header fix, a bare `amt` was whichever repeat came
    last in the table, so "women's loans outstanding" showed the amount
    disbursed, "KCC outstanding" showed an achievement percentage and "education
    loans" showed an NPA percentage.
  * After the fix the bare names are gone, so those metrics either vanished or
    fell through to an unrelated table (MUDRA total read the 25-account
    `mudra_outstanding` table).
  * Independently of that, "KCC cards" read the new-card TARGET, and PMEGP
    "disbursed" read the sanction percentage and the second-loan table.

This binds each affected metric to the one source column that means what the
map label says, per quarter, and writes it under the metric's primary key
(`<category>__<field>`), which the regenerator always tries first. It only ever
ADDS keys. Every source key stays in place, so nothing is lost for downloads.

    python3 slbc-data/bihar/canonical_map_fields.py [--check]

Run it after any Bihar re-extraction, before regenerating indicator files.
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

PUB = Path(__file__).resolve().parents[2] / "public/slbc-data/bihar"
TS = PUB / "bihar_fi_timeseries.json"
TS_CSV = PUB / "bihar_fi_timeseries.csv"

# canonical key -> source keys in priority order, or {period: source keys} when
# the right table differs by quarter. A string is an exact key, a compiled
# pattern must match exactly one key in the record. The date-stamped
# names ("..._as_on_30_06_2025_no") change every quarter, hence the patterns.
R = re.compile
CANONICAL = {
    # CD ratio: Dec 2024 and Jun 2025 spell the column "deposits".
    "credit_deposit_ratio__total_deposit": [
        "credit_deposit_ratio__deposit", "credit_deposit_ratio__deposits"],

    # KCC position comes from the outstanding table, not the target table.
    "kcc__total_no_of_kcc": [
        "kcc_outstanding__total_no_of_kcc_as_on_end_of_current_quarter",
        R(r"kcc_outstanding__kcc_outstanding_as_on_\d\d_\d\d_\d{4}_no")],
    "kcc__outstanding_amt": [
        "kcc_outstanding__outstanding_amount_as_on_end_of_current_quarter",
        R(r"kcc_outstanding__kcc_outstanding_as_on_\d\d_\d\d_\d{4}_amt")],
    "kcc__no_of_rupay_card_issued": [
        "kcc_outstanding__out_of_total_no_of_kcc_number_of_rupay_card_issued",
        "kcc_outstanding__rupay_card_issued_no"],
    "kcc__kcc_card_activated": [
        "kcc_outstanding__kcc_card_activated",
        "kcc_outstanding__rupay_card_activated_no"],

    # Stand Up India, TOTAL group (SC + ST + women), SINCE INCEPTION. The
    # booklet prints two district tables: this financial year and since
    # inception. Which one lands in `sui` vs `sui_2` differs by quarter, so the
    # binding is per period and has no default: a new quarter needs a look at
    # the booklet. Dec 2024's since-inception table was not extracted (both
    # slots hold the FY table), so that quarter gets no canonical key and the
    # regenerator falls back to the FY figure.
    "sui__sui_o_s_no": {
        "March 2025": ["sui_2__total_a_cs"],
        "June 2025": ["sui__total_no_of_a_cs"]},
    "sui__sui_o_s_amt": {
        "March 2025": ["sui_2__total_a_cs_disbursed_amt"],
        "June 2025": ["sui__total_no_of_a_cs_disbursement_amt"]},

    # Women: outstanding and current-year disbursement are separate columns.
    "women_finance__o_s_no": ["women_finance__outstanding_loans_to_women_a_c"],
    "women_finance__o_s_amt": ["women_finance__outstanding_loans_to_women_a_amt"],
    "women_finance__cy_disb_no": [
        "women_finance__loans_disbursed_to_women_a_c",
        "women_finance__loans_disbursed_to_women_from_01_april_to_end_of_current_qua",
        "women_finance__loans_disbursed_to_women_from_01_a_c"],
    "women_finance__cy_disb_amt": [
        "women_finance__loans_disbursed_to_women_a_amt",
        "women_finance__loans_disbursed_to_women_from_01_april_to_end_of_current_qua_amt",
        "women_finance__loans_disbursed_to_women_from_01_a_amt"],

    # MUDRA disbursement by category, from the disbursement table.
    "mudra__sishu_amt": ["mudra__shishu_account_amount"],
    "mudra__kishore_amt": ["mudra__kishor_account_amount"],
    "mudra__tarun_amt": ["mudra__tarun_account_amount"],
    "mudra__total_mudra_disb_amt": ["mudra__total_account_amount"],

    # PMEGP first loan: projects and margin money actually disbursed.
    "pmegp__cy_disbursed_no": [
        "pmegp__disbursement_made_by_banks_no_of_prj_l",
        "pmegp__disbursement_made_by_bank_no_of_prj_l",
        "pmegp__mm_disbursed_no_of_prj",
        "pmegp__disbursement_made_by_nodal_branches_no_of_prj"],
    "pmegp__cy_disbursed_amt": [
        "pmegp__mm_in_lakh_m",
        "pmegp__mm_disbursed_no_of_prj_mm_in_lakh",
        "pmegp__disbursement_made_by_nodal_branches_no_of_prj_mm_in_lakh"],
}


def _lookup(rec, source):
    if isinstance(source, str):
        value = rec.get(source)
        return value if value not in (None, "") else None
    hits = [k for k in rec if source.fullmatch(k) and rec[k] not in (None, "")]
    if len(hits) > 1:
        raise ValueError(f"{rec.get('district')}/{rec.get('period')}: "
                         f"{source.pattern} matches {hits}")
    return rec[hits[0]] if hits else None


def apply(ts):
    """Add canonical keys in place. Returns {canonical_key: cells_written}."""
    written = {}
    for period in ts["periods"]:
        for rec in period["districts"]:
            for canonical, sources in CANONICAL.items():
                if isinstance(sources, dict):
                    sources = sources.get(period["period"], [])
                value = next((v for v in (_lookup(rec, s) for s in sources)
                              if v is not None), None)
                if value is None:
                    continue
                existing = rec.get(canonical)
                if existing not in (None, "") and existing != value:
                    raise ValueError(
                        f"{rec.get('district')}/{rec.get('period')}: {canonical} "
                        f"is already {existing!r}, source says {value!r}")
                if existing != value:
                    rec[canonical] = value
                    written[canonical] = written.get(canonical, 0) + 1
    return written


def update_csv(ts):
    """Add the canonical columns to the wide CSV without touching other cells."""
    with open(TS_CSV, newline="") as f:
        rows = list(csv.reader(f))
    header, body = rows[0], rows[1:]
    values = {(rec["district"], rec["period"]): rec
              for p in ts["periods"] for rec in p["districts"]}
    d_col, p_col = header.index("district"), header.index("period")
    for canonical in CANONICAL:
        if canonical not in header:
            header.append(canonical)
            for row in body:
                row.append("")
        col = header.index(canonical)
        for row in body:
            rec = values.get((row[d_col], row[p_col]))
            if rec is not None and rec.get(canonical) not in (None, ""):
                row[col] = rec[canonical]
    with open(TS_CSV, "w", newline="") as f:
        csv.writer(f).writerows([header] + body)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if the committed timeseries is missing canonical keys")
    args = ap.parse_args()

    ts = json.loads(TS.read_text())
    written = apply(ts)
    for key in sorted(written):
        print(f"  {key}: {written[key]} cells")
    print(f"{sum(written.values())} canonical cells "
          f"{'missing' if args.check else 'written'}")
    if args.check:
        sys.exit(1 if written else 0)
    if written:
        TS.write_text(json.dumps(ts, indent=2))
        update_csv(ts)
        print(f"wrote {TS.name}, {TS_CSV.name}")


if __name__ == "__main__":
    main()
