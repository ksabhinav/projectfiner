# Project FINER - Data Validation Report

Generated: 2026-08-30 15:19:18

States processed: 31
Total issues: **39286** (Critical: 29675, Warning: 1496, Info: 8115)

## Summary by State and Issue Type

| State | 10x_jump | column_shift | count_amount_confusion | duplicate_field | missing_district | outlier | period_gap | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| andhra-pradesh | 5 | - | - | - | 5 | 1 | 1 | 12 |
| arunachal-pradesh | 2109 | 39 | - | 121 | 1 | 1189 | 1 | 3460 |
| assam | 9270 | 54 | - | 84 | 2 | 3271 | - | 12681 |
| bihar | 2108 | 5 | 18 | 368 | - | - | 1 | 2500 |
| chhattisgarh | 874 | 124 | - | - | - | 456 | - | 1454 |
| delhi | - | - | - | - | - | 8 | - | 8 |
| goa | - | - | - | - | - | - | - | 0 |
| gujarat | 1434 | 2 | - | - | - | 369 | - | 1805 |
| haryana | 51 | - | 1 | - | - | 6 | 1 | 59 |
| himachal-pradesh | 19 | 1 | - | - | - | - | 1 | 21 |
| jammu-kashmir | - | - | - | - | - | - | 1 | 1 |
| jharkhand | 803 | 8 | 1 | 15 | - | 1 | - | 828 |
| karnataka | 134 | 1 | - | 1 | - | - | 1 | 137 |
| kerala | 94 | - | - | - | 5 | 10 | 1 | 110 |
| ladakh | - | - | - | - | - | - | - | 0 |
| madhya-pradesh | - | - | - | - | - | 6 | 1 | 7 |
| maharashtra | 129 | - | - | - | - | - | - | 129 |
| manipur | 2880 | 26 | - | 181 | - | 1030 | 1 | 4118 |
| meghalaya | 1717 | 12 | - | 182 | - | 635 | - | 2546 |
| mizoram | 1471 | 10 | - | 90 | - | 387 | 1 | 1959 |
| nagaland | 888 | 16 | - | 52 | 1 | 325 | 1 | 1283 |
| odisha | 419 | - | - | 79 | - | - | 1 | 499 |
| punjab | 23 | - | - | - | - | 23 | 1 | 47 |
| rajasthan | 238 | - | 1 | 1 | 14 | 75 | 1 | 330 |
| sikkim | 1 | - | - | - | - | - | 1 | 2 |
| tamil-nadu | 912 | - | - | 7 | - | - | - | 919 |
| telangana | 420 | 1 | - | 2 | - | 224 | - | 647 |
| tripura | 49 | - | - | 9 | - | 3 | 1 | 62 |
| uttar-pradesh | 1987 | - | 8 | 1 | 130 | - | 1 | 2127 |
| uttarakhand | 153 | - | 3 | 19 | - | - | 1 | 176 |
| west-bengal | 1187 | 1 | - | 74 | - | 96 | 1 | 1359 |

## Detailed Findings


### Andhra Pradesh


#### 10X Jump (5 issues)

- [**CRITICAL**] **East Godavari** | `priority_sector__agr_infra` @ June 2021: Value jumped 10.5x: 22.58 (September 2020) -> 236.33 (June 2021)
- [**CRITICAL**] **Visakhapatanam** | `branch_network__branch_urban` @ December 2021: Value dropped to 8.43%: 451.00 (September 2020) -> 38.00 (December 2021)
- [**CRITICAL**] **East Godavari** | `priority_sector__export` @ December 2021: Value dropped to 0.03%: 89.12 (June 2021) -> 0.03 (December 2021)
- [**CRITICAL**] **Spsr Nellore** | `priority_sector__export` @ December 2021: Value dropped to 4.58%: 27.49 (June 2021) -> 1.26 (December 2021)
- [**CRITICAL**] **Y.s.r.** | `priority_sector__ancillary` @ December 2021: Value dropped to 6.67%: 1,402.80 (June 2021) -> 93.50 (December 2021)

#### Missing District (5 issues)

- [WARNING] **Visakhapatanam** | `-` @ September 2023: District missing from this period but present in adjacent periods
- [WARNING] **Vizianagaram** | `-` @ September 2023: District missing from this period but present in adjacent periods
- [WARNING] **West Godavari** | `-` @ September 2023: District missing from this period but present in adjacent periods
- [WARNING] **Y.s.r.** | `-` @ September 2023: District missing from this period but present in adjacent periods
- [WARNING] **Anantapur** | `-` @ March 2022: District missing from this period but present in adjacent periods

#### Outlier (1 issues)

- [info] **Visakhapatanam** | `credit_deposit_ratio__cd_ratio` @ September 2020: Value 200.67 is 3.2 std devs from mean 127.44 (stddev=23.14)

#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 5 quarter(s): September 2018, June 2020, December 2020, March 2021, June 2022

### Arunachal Pradesh


#### 10X Jump (2109 issues)

- [**CRITICAL**] **Lower Subansiri** | `pmegp__sanctioned` @ March 2021: Value jumped 36.0x: 1.00 (March 2018) -> 36.00 (March 2021)
- [**CRITICAL**] **Lower Subansiri** | `pmegp__sanctioned` @ June 2022: Value dropped to 2.78%: 36.00 (March 2021) -> 1.00 (June 2022)
- [**CRITICAL**] **Lower Subansiri** | `pmegp__sanctioned` @ September 2022: Value jumped 26.0x: 1.00 (June 2022) -> 26.00 (September 2022)
- [**CRITICAL**] **Upper Subansiri** | `pmegp__sanctioned` @ September 2022: Value jumped 10.7x: 3.00 (June 2022) -> 32.00 (September 2022)
- [**CRITICAL**] **Papum Pare** | `flc_report__no_of_camps_conducted_during_the_quarter` @ September 2021: Value dropped to 7.69%: 13.00 (September 2020) -> 1.00 (September 2021)
- [**CRITICAL**] **Papum Pare** | `flc_report__no_of_camps_conducted_during_the_quarter` @ September 2024: Value dropped to 8.00%: 25.00 (September 2023) -> 2.00 (September 2024)
- [**CRITICAL**] **West Kameng** | `flc_report__no_of_camps_conducted_during_the_quarter` @ September 2023: Value jumped 14.0x: 1.00 (June 2023) -> 14.00 (September 2023)
- [**CRITICAL**] **Anjaw** | `digital_transactions__bhim_aadhaar_a_c` @ December 2023: Value dropped to 0.00%: 452,499.00 (September 2023) -> 7.00 (December 2023)
- [**CRITICAL**] **Anjaw** | `digital_transactions__bhim_aadhaar_amt` @ December 2023: Value dropped to 0.01%: 6,823.88 (September 2023) -> 0.97 (December 2023)
- [**CRITICAL**] **Anjaw** | `digital_transactions__bhim_upi_a_c` @ December 2023: Value jumped 105601.1x: 7.00 (September 2023) -> 739,208.00 (December 2023)
- [**CRITICAL**] **Anjaw** | `digital_transactions__bhim_upi_amt` @ December 2023: Value jumped 12564.0x: 0.87 (September 2023) -> 10,930.71 (December 2023)
- [**CRITICAL**] **Anjaw** | `digital_transactions__imps_amt` @ December 2022: Value jumped 21.0x: 0.01 (September 2022) -> 0.21 (December 2022)
- [**CRITICAL**] **Anjaw** | `digital_transactions__ussd_a_c` @ June 2024: Value dropped to 5.81%: 25,351.00 (March 2024) -> 1,473.00 (June 2024)
- [**CRITICAL**] **Anjaw** | `digital_transactions__ussd_amt` @ June 2024: Value dropped to 4.30%: 1,235.63 (March 2024) -> 53.16 (June 2024)
- [**CRITICAL**] **Anjaw** | `fi_kcc__inactive_csps` @ June 2021: Value dropped to 0.00%: 116,095.00 (March 2021) -> 1.00 (June 2021)
- [**CRITICAL**] **Anjaw** | `minority_disbursement__christians_amt` @ March 2022: Value jumped 10.9x: 3.34 (December 2021) -> 36.31 (March 2022)
- [**CRITICAL**] **Anjaw** | `minority_disbursement__christians_amt` @ June 2023: Value dropped to 1.19%: 33.73 (March 2023) -> 0.40 (June 2023)
- [**CRITICAL**] **Anjaw** | `minority_disbursement__christians_no` @ December 2023: Value dropped to 5.56%: 18.00 (September 2023) -> 1.00 (December 2023)
- [**CRITICAL**] **Anjaw** | `minority_disbursement__total_amt` @ June 2021: Value dropped to 5.75%: 66.05 (March 2021) -> 3.80 (June 2021)
- [**CRITICAL**] **Anjaw** | `minority_disbursement__total_no` @ December 2023: Value dropped to 8.33%: 36.00 (September 2023) -> 3.00 (December 2023)
- [**CRITICAL**] **Anjaw** | `sc_st_finance__sc_disbursement_amt` @ September 2020: Value jumped 202.2x: 0.09 (June 2020) -> 18.20 (September 2020)
- [**CRITICAL**] **Anjaw** | `sc_st_finance__sc_disbursement_amt` @ December 2022: Value jumped 10.7x: 0.98 (September 2022) -> 10.48 (December 2022)
- [**CRITICAL**] **Anjaw** | `sc_st_finance__sc_disbursement_amt` @ June 2023: Value dropped to 9.58%: 9.50 (March 2023) -> 0.91 (June 2023)
- [**CRITICAL**] **Anjaw** | `sc_st_finance__st_disbursement_amt` @ June 2021: Value dropped to 0.52%: 821.15 (March 2021) -> 4.26 (June 2021)
- [**CRITICAL**] **Anjaw** | `sc_st_finance__st_disbursement_amt` @ September 2021: Value jumped 67.1x: 4.26 (June 2021) -> 285.85 (September 2021)
- [**CRITICAL**] **Anjaw** | `sc_st_finance__st_disbursement_no` @ June 2021: Value dropped to 2.22%: 180.00 (March 2021) -> 4.00 (June 2021)
- [**CRITICAL**] **Anjaw** | `sc_st_finance__st_disbursement_no` @ September 2021: Value jumped 16.2x: 4.00 (June 2021) -> 65.00 (September 2021)
- [**CRITICAL**] **Anjaw** | `sc_st_finance__st_disbursement_no` @ September 2023: Value dropped to 8.55%: 234.00 (June 2023) -> 20.00 (September 2023)
- [**CRITICAL**] **Anjaw** | `shg__cy_savings_linked_amt` @ September 2025: Value dropped to 1.83%: 96.17 (June 2025) -> 1.76 (September 2025)
- [**CRITICAL**] **Anjaw** | `shg__cy_savings_linked_amt` @ December 2025: Value dropped to 6.25%: 1.76 (September 2025) -> 0.11 (December 2025)
- [**CRITICAL**] **Anjaw** | `shg__savings_linked_amt` @ September 2025: Value dropped to 3.49%: 96.17 (June 2025) -> 3.36 (September 2025)
- [**CRITICAL**] **Changlang** | `digital_transactions__bharat_qr_code_a_c` @ September 2023: Value jumped 11.0x: 3.00 (June 2023) -> 33.00 (September 2023)
- [**CRITICAL**] **Changlang** | `digital_transactions__bhim_aadhaar_a_c` @ December 2023: Value dropped to 0.01%: 5,153,321.00 (September 2023) -> 524.00 (December 2023)
- [**CRITICAL**] **Changlang** | `digital_transactions__bhim_aadhaar_a_c` @ June 2024: Value dropped to 6.51%: 538.00 (March 2024) -> 35.00 (June 2024)
- [**CRITICAL**] **Changlang** | `digital_transactions__bhim_aadhaar_amt` @ December 2023: Value dropped to 0.02%: 73,614.27 (September 2023) -> 18.18 (December 2023)
- [**CRITICAL**] **Changlang** | `digital_transactions__bhim_aadhaar_amt` @ September 2025: Value jumped 11.4x: 10.48 (June 2025) -> 119.25 (September 2025)
- [**CRITICAL**] **Changlang** | `digital_transactions__bhim_upi_a_c` @ December 2023: Value jumped 21020.3x: 400.00 (September 2023) -> 8,408,103.00 (December 2023)
- [**CRITICAL**] **Changlang** | `digital_transactions__bhim_upi_amt` @ December 2023: Value jumped 514.1x: 229.75 (September 2023) -> 118,120.21 (December 2023)
- [**CRITICAL**] **Changlang** | `digital_transactions__imps_a_c` @ December 2021: Value jumped 31.5x: 2.00 (September 2021) -> 63.00 (December 2021)
- [**CRITICAL**] **Changlang** | `digital_transactions__imps_a_c` @ June 2022: Value dropped to 7.69%: 65.00 (March 2022) -> 5.00 (June 2022)
- [**CRITICAL**] **Changlang** | `digital_transactions__imps_amt` @ June 2023: Value jumped 176.8x: 0.35 (March 2023) -> 61.87 (June 2023)
- [**CRITICAL**] **Changlang** | `digital_transactions__imps_amt` @ September 2023: Value jumped 233.1x: 61.87 (June 2023) -> 14,422.78 (September 2023)
- [**CRITICAL**] **Changlang** | `digital_transactions__ussd_a_c` @ June 2024: Value dropped to 9.04%: 187,907.00 (March 2024) -> 16,991.00 (June 2024)
- [**CRITICAL**] **Changlang** | `digital_transactions__ussd_amt` @ June 2024: Value dropped to 6.90%: 7,804.50 (March 2024) -> 538.34 (June 2024)
- [**CRITICAL**] **Changlang** | `fi_kcc__inactive_csps` @ June 2021: Value dropped to 0.00%: 1,297,095.00 (March 2021) -> 1.00 (June 2021)
- [**CRITICAL**] **Changlang** | `minority_disbursement__buddhists_amt` @ June 2021: Value dropped to 3.41%: 235.70 (March 2021) -> 8.03 (June 2021)
- [**CRITICAL**] **Changlang** | `minority_disbursement__buddhists_amt` @ September 2021: Value jumped 10.5x: 8.03 (June 2021) -> 83.94 (September 2021)
- [**CRITICAL**] **Changlang** | `minority_disbursement__christians_amt` @ June 2021: Value dropped to 1.30%: 975.08 (March 2021) -> 12.67 (June 2021)
- [**CRITICAL**] **Changlang** | `minority_disbursement__christians_amt` @ September 2021: Value jumped 42.1x: 12.67 (June 2021) -> 533.62 (September 2021)
- [**CRITICAL**] **Changlang** | `minority_disbursement__muslims_amt` @ December 2023: Value jumped 16.0x: 2.00 (September 2023) -> 31.93 (December 2023)

*...and 2059 more issues of this type (run with --verbose for full output)*


#### Column Shift (39 issues)

- [**CRITICAL**] **Anjaw** | `nrlm` @ June 2024: 1 field pair(s) in category 'nrlm' appear to have swapped values
- [**CRITICAL**] **Anjaw** | `govt_sponsored_npa` @ September 2024: 1 field pair(s) in category 'govt_sponsored_npa' appear to have swapped values
- [**CRITICAL**] **Anjaw** | `pmmy_mudra_os_npa` @ September 2022: 1 field pair(s) in category 'pmmy_mudra_os_npa' appear to have swapped values
- [**CRITICAL**] **Dibang Valley** | `pmmy_mudra_os_npa` @ June 2022: 1 field pair(s) in category 'pmmy_mudra_os_npa' appear to have swapped values
- [**CRITICAL**] **East Kameng** | `govt_sponsored_npa` @ September 2023: 1 field pair(s) in category 'govt_sponsored_npa' appear to have swapped values
- [**CRITICAL**] **East Kameng** | `weaker_section_os` @ September 2021: 1 field pair(s) in category 'weaker_section_os' appear to have swapped values
- [**CRITICAL**] **East Kameng** | `weaker_section_os` @ March 2022: 1 field pair(s) in category 'weaker_section_os' appear to have swapped values
- [**CRITICAL**] **East Siang** | `branch_network` @ March 2025: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Kra Daadi** | `branch_network` @ June 2022: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Kurung Kumey** | `weaker_section_os` @ March 2023: 1 field pair(s) in category 'weaker_section_os' appear to have swapped values
- [**CRITICAL**] **Lohit** | `acp_disbursement_non_ps` @ March 2022: 1 field pair(s) in category 'acp_disbursement_non_ps' appear to have swapped values
- [**CRITICAL**] **Lohit** | `msme_outstanding` @ December 2024: 1 field pair(s) in category 'msme_outstanding' appear to have swapped values
- [**CRITICAL**] **Lohit** | `other_ps_npa` @ June 2023: 1 field pair(s) in category 'other_ps_npa' appear to have swapped values
- [**CRITICAL**] **Lower Dibang Valley** | `pmegp` @ March 2024: 1 field pair(s) in category 'pmegp' appear to have swapped values
- [**CRITICAL**] **Namsai** | `branch_network` @ September 2020: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Namsai** | `branch_network` @ June 2022: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Namsai** | `branch_network` @ March 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Namsai** | `housing_pmay` @ March 2022: 1 field pair(s) in category 'housing_pmay' appear to have swapped values
- [**CRITICAL**] **Namsai** | `other_ps_npa` @ March 2023: 1 field pair(s) in category 'other_ps_npa' appear to have swapped values
- [**CRITICAL**] **Siang** | `housing_pmay` @ September 2023: 1 field pair(s) in category 'housing_pmay' appear to have swapped values
- [**CRITICAL**] **Tawang** | `branch_network` @ June 2021: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Tawang** | `branch_network` @ December 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Tawang** | `govt_sponsored_npa` @ December 2024: 1 field pair(s) in category 'govt_sponsored_npa' appear to have swapped values
- [**CRITICAL**] **Tirap** | `branch_network` @ June 2021: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Tirap** | `branch_network` @ June 2025: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Tirap** | `shg` @ March 2021: 1 field pair(s) in category 'shg' appear to have swapped values
- [**CRITICAL**] **Tirap** | `govt_sponsored_npa` @ March 2023: 1 field pair(s) in category 'govt_sponsored_npa' appear to have swapped values
- [**CRITICAL**] **Tirap** | `govt_sponsored_npa` @ September 2024: 2 field pair(s) in category 'govt_sponsored_npa' appear to have swapped values
- [**CRITICAL**] **Upper Siang** | `acp_disbursement_msme` @ December 2021: 1 field pair(s) in category 'acp_disbursement_msme' appear to have swapped values
- [**CRITICAL**] **Upper Subansiri** | `branch_network` @ June 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Upper Subansiri** | `branch_network` @ December 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Upper Subansiri** | `investment_credit_agri_outstanding` @ September 2022: 1 field pair(s) in category 'investment_credit_agri_outstanding' appear to have swapped values
- [**CRITICAL**] **West Kameng** | `branch_network` @ June 2021: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **West Kameng** | `nrlm` @ December 2023: 1 field pair(s) in category 'nrlm' appear to have swapped values
- [**CRITICAL**] **West Siang** | `govt_sponsored_npa` @ March 2023: 1 field pair(s) in category 'govt_sponsored_npa' appear to have swapped values
- [**CRITICAL**] **Leparada** | `pmegp` @ June 2023: 2 field pair(s) in category 'pmegp' appear to have swapped values
- [**CRITICAL**] **Lower Siang** | `govt_sponsored_npa` @ June 2022: 1 field pair(s) in category 'govt_sponsored_npa' appear to have swapped values
- [**CRITICAL**] **Shi Yomi** | `other_ps_outstanding` @ September 2022: 1 field pair(s) in category 'other_ps_outstanding' appear to have swapped values
- [**CRITICAL**] **Shi Yomi** | `pmegp` @ September 2025: 1 field pair(s) in category 'pmegp' appear to have swapped values

#### Duplicate Field (121 issues)

- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio_rural vs credit_deposit_ratio__cdr_rural` @ ALL: Fields are 97% identical across 299 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__dep_urban vs credit_deposit_ratio__cdr_urban` @ ALL: Fields are 95% identical across 93 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio_semi_urban vs credit_deposit_ratio__cdr_semi_urban` @ ALL: Fields are 95% identical across 230 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `pmegp__npa_no vs pmegp__npa` @ ALL: Fields are 96% identical across 226 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__npa_pct vs pmegp__pmegp_npa_pct` @ ALL: Fields are 98% identical across 206 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__os_no vs pmegp__outstanding` @ ALL: Fields are 93% identical across 226 data points in category 'pmegp'
- [WARNING] **ALL** | `uncategorized__application_received vs uncategorized__disbursed_amt` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__application_received vs uncategorized__disbursed_number` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__application_received vs uncategorized__pending_disbursement` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__application_received vs uncategorized__pending_sanction` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__application_received vs uncategorized__returned_rejected` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__application_received vs uncategorized__sanctioned_amt` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__application_received vs uncategorized__sanctioned_number` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__disbursed_amt vs uncategorized__disbursed_number` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__disbursed_amt vs uncategorized__pending_disbursement` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__disbursed_amt vs uncategorized__pending_sanction` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__disbursed_amt vs uncategorized__returned_rejected` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__disbursed_amt vs uncategorized__sanctioned_amt` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__disbursed_amt vs uncategorized__sanctioned_number` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__disbursed_number vs uncategorized__pending_disbursement` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__disbursed_number vs uncategorized__pending_sanction` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__disbursed_number vs uncategorized__returned_rejected` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__disbursed_number vs uncategorized__sanctioned_amt` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__disbursed_number vs uncategorized__sanctioned_number` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__pending_disbursement vs uncategorized__pending_sanction` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__pending_disbursement vs uncategorized__returned_rejected` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__pending_disbursement vs uncategorized__sanctioned_amt` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__pending_disbursement vs uncategorized__sanctioned_number` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__pending_sanction vs uncategorized__returned_rejected` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__pending_sanction vs uncategorized__sanctioned_amt` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__pending_sanction vs uncategorized__sanctioned_number` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__returned_rejected vs uncategorized__sanctioned_amt` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__returned_rejected vs uncategorized__sanctioned_number` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__sanctioned_amt vs uncategorized__sanctioned_number` @ ALL: Fields are 100% identical across 17 data points in category 'uncategorized'
- [WARNING] **ALL** | `branch_network__atm_urban vs branch_network__branch_urban` @ ALL: Fields are 98% identical across 548 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__atm_urban vs branch_network__adv_urban` @ ALL: Fields are 90% identical across 21 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__atm_urban vs branch_network__cdr_urban` @ ALL: Fields are 90% identical across 21 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__atm_urban vs branch_network__dep_urban` @ ALL: Fields are 90% identical across 21 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_fixed vs branch_network__out_of_total_csp_fixed_point_csp` @ ALL: Fields are 99% identical across 260 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_other vs branch_network__out_of_total_csp_outlet_other_csp_outlets` @ ALL: Fields are 95% identical across 44 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_other vs branch_network__out_of_total_csp_other_csp` @ ALL: Fields are 100% identical across 216 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_total vs branch_network__total_csp_outlet` @ ALL: Fields are 95% identical across 44 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_total vs branch_network__total_csp` @ ALL: Fields are 100% identical across 216 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__branch_urban vs branch_network__adv_urban` @ ALL: Fields are 90% identical across 21 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__branch_urban vs branch_network__cdr_urban` @ ALL: Fields are 90% identical across 21 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__branch_urban vs branch_network__dep_urban` @ ALL: Fields are 90% identical across 21 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__adv_urban vs branch_network__cdr_urban` @ ALL: Fields are 91% identical across 22 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__adv_urban vs branch_network__dep_urban` @ ALL: Fields are 91% identical across 22 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__cdr_urban vs branch_network__dep_urban` @ ALL: Fields are 91% identical across 22 data points in category 'branch_network'
- [WARNING] **ALL** | `digital_transactions__bharat_qr_code_a_c vs digital_transactions__bharat_qr_code` @ ALL: Fields are 99% identical across 309 data points in category 'digital_transactions'

*...and 71 more issues of this type (run with --verbose for full output)*


#### Missing District (1 issues)

- [WARNING] **Kamle** | `-` @ December 2020: District missing from this period but present in adjacent periods

#### Outlier (1189 issues)

- [info] **Dibang Valley** | `pmegp__sanctioned` @ March 2018: Value 12.00 is 3.2 std devs from mean 1.09 (stddev=3.45)
- [info] **East Kameng** | `flc_report__no_of_camps_conducted_during_the_quarter` @ December 2024: Value 33.00 is 3.4 std devs from mean 5.13 (stddev=8.17)
- [info] **Longding** | `flc_report__no_of_camps_conducted_during_the_quarter` @ December 2024: Value 7.00 is 3.0 std devs from mean 1.36 (stddev=1.87)
- [info] **Anjaw** | `aadhaar_authentication__no_of_operative_casa` @ September 2024: Value 60,464.00 is 4.7 std devs from mean 15,104.57 (stddev=9,681.69)
- [info] **Anjaw** | `branch_network__bc_other` @ September 2023: Value 2.00 is 3.2 std devs from mean 0.17 (stddev=0.56)
- [info] **Anjaw** | `branch_network__bc_other` @ December 2023: Value 2.00 is 3.2 std devs from mean 0.17 (stddev=0.56)
- [info] **Anjaw** | `digital_transactions__debit_credit_cards_a_c` @ March 2023: Value 21.00 is 3.1 std devs from mean 3.78 (stddev=5.59)
- [info] **Anjaw** | `digital_transactions__imps_a_c` @ March 2023: Value 5.00 is 3.5 std devs from mean 0.74 (stddev=1.22)
- [info] **Anjaw** | `digital_transactions__ussd_amt` @ March 2024: Value 1,235.63 is 4.4 std devs from mean 178.66 (stddev=240.42)
- [info] **Anjaw** | `minority_disbursement__christians_amt` @ December 2025: Value 99.11 is 3.6 std devs from mean 21.15 (stddev=21.74)
- [info] **Anjaw** | `minority_disbursement__muslims_amt` @ December 2025: Value 7.50 is 4.4 std devs from mean 0.70 (stddev=1.55)
- [info] **Anjaw** | `minority_disbursement__sikhs_amt` @ December 2025: Value 8.60 is 4.2 std devs from mean 0.63 (stddev=1.90)
- [info] **Anjaw** | `minority_disbursement__total_amt` @ December 2025: Value 138.52 is 3.5 std devs from mean 36.48 (stddev=29.00)
- [info] **Anjaw** | `nrlm__cy_shg_amt` @ December 2025: Value 49.48 is 3.3 std devs from mean 7.13 (stddev=12.81)
- [info] **Anjaw** | `nrlm__cy_shg_no` @ December 2025: Value 9.00 is 3.0 std devs from mean 1.69 (stddev=2.43)
- [info] **Anjaw** | `nrlm__irregular_no` @ December 2025: Value 5.00 is 3.0 std devs from mean 1.23 (stddev=1.25)
- [info] **Anjaw** | `nrlm__os_amt` @ December 2025: Value 65.57 is 3.1 std devs from mean 14.12 (stddev=16.50)
- [info] **Anjaw** | `sc_st_finance__sc_disbursement_amt` @ December 2025: Value 69.93 is 3.2 std devs from mean 15.04 (stddev=17.20)
- [info] **Anjaw** | `shg__credit_linked_amt` @ March 2025: Value 11.80 is 3.7 std devs from mean 1.40 (stddev=2.78)
- [info] **Anjaw** | `shg__credit_linked_no` @ December 2022: Value 8.00 is 3.6 std devs from mean 1.26 (stddev=1.89)
- [info] **Anjaw** | `shg__credit_linked_no_cy` @ March 2025: Value 4.00 is 3.1 std devs from mean 0.48 (stddev=1.14)
- [info] **Anjaw** | `shg__cy_credit_linked_amt` @ March 2025: Value 11.80 is 4.6 std devs from mean 0.68 (stddev=2.42)
- [info] **Anjaw** | `shg__os_amt` @ March 2025: Value 25.61 is 3.4 std devs from mean 3.38 (stddev=6.57)
- [info] **Anjaw** | `shg__savings_linked_no` @ March 2025: Value 480.00 is 3.3 std devs from mean 103.57 (stddev=112.97)
- [info] **Anjaw** | `shg__savings_linked_no_cy` @ March 2025: Value 480.00 is 3.3 std devs from mean 101.09 (stddev=114.34)
- [info] **Changlang** | `aadhaar_authentication__no_of_operative_casa` @ September 2024: Value 209,368.00 is 4.4 std devs from mean 131,014.48 (stddev=17,856.67)
- [info] **Changlang** | `digital_transactions__bharat_qr_code_amt` @ March 2025: Value 108.92 is 3.2 std devs from mean 18.49 (stddev=28.64)
- [info] **Changlang** | `digital_transactions__ussd_amt` @ March 2024: Value 7,804.50 is 3.2 std devs from mean 2,107.87 (stddev=1,785.10)
- [info] **Changlang** | `minority_disbursement__muslims_amt` @ December 2025: Value 157.87 is 3.3 std devs from mean 43.69 (stddev=34.69)
- [info] **Changlang** | `minority_disbursement__sikhs_no` @ June 2022: Value 8.00 is 3.1 std devs from mean 1.13 (stddev=2.21)
- [info] **Changlang** | `pmjdy__female_no` @ June 2020: Value 22,994.00 is 3.1 std devs from mean 25,391.04 (stddev=770.50)
- [info] **Changlang** | `pmjdy__rural_no` @ June 2020: Value 41,759.00 is 3.0 std devs from mean 45,707.39 (stddev=1,302.71)
- [info] **Changlang** | `sc_st_finance__sc_outstanding_no` @ March 2024: Value 333.00 is 3.8 std devs from mean 217.57 (stddev=30.08)
- [info] **Changlang** | `shg__credit_linked_amt` @ March 2025: Value 373.53 is 4.5 std devs from mean 28.40 (stddev=76.91)
- [info] **Changlang** | `shg__credit_linked_no` @ March 2025: Value 399.00 is 4.6 std devs from mean 27.78 (stddev=80.71)
- [info] **Changlang** | `shg__credit_linked_no_cy` @ March 2025: Value 188.00 is 4.5 std devs from mean 13.87 (stddev=38.66)
- [info] **Changlang** | `shg__cy_credit_linked_amt` @ March 2025: Value 205.61 is 4.5 std devs from mean 14.40 (stddev=42.07)
- [info] **Changlang** | `shg__cy_savings_linked_amt` @ March 2025: Value 1,185.90 is 4.5 std devs from mean 167.15 (stddev=225.56)
- [info] **Changlang** | `shg__npa_pct` @ December 2020: Value 100.00 is 3.3 std devs from mean 17.62 (stddev=24.99)
- [info] **Changlang** | `shg__savings_linked_amt` @ March 2025: Value 1,186.14 is 4.5 std devs from mean 167.41 (stddev=225.42)
- [info] **Changlang** | `shg__savings_linked_no` @ March 2025: Value 8,348.00 is 4.6 std devs from mean 1,188.35 (stddev=1,563.42)
- [info] **Changlang** | `shg__savings_linked_no_cy` @ March 2025: Value 8,338.00 is 4.6 std devs from mean 1,181.13 (stddev=1,565.81)
- [info] **Dibang Valley** | `aadhaar_authentication__no_of_operative_casa` @ September 2024: Value 25,853.00 is 4.6 std devs from mean 8,358.22 (stddev=3,778.28)
- [info] **Dibang Valley** | `branch_network__bc_total` @ March 2022: Value 25.00 is 4.6 std devs from mean 2.26 (stddev=4.95)
- [info] **Dibang Valley** | `credit_deposit_ratio__adv_urban` @ September 2022: Value 187.38 is 3.2 std devs from mean 24.31 (stddev=50.50)
- [info] **Dibang Valley** | `credit_deposit_ratio__cd_ratio_semi_urban` @ December 2021: Value 198.98 is 3.2 std devs from mean 44.24 (stddev=48.67)
- [info] **Dibang Valley** | `credit_deposit_ratio__dep_rural` @ December 2021: Value 70,512.55 is 3.0 std devs from mean 25,330.30 (stddev=14,916.24)
- [info] **Dibang Valley** | `credit_deposit_ratio__overall_cd_ratio` @ September 2021: Value 38.86 is 3.5 std devs from mean 15.36 (stddev=6.63)
- [info] **Dibang Valley** | `digital_transactions__ussd_amt` @ March 2024: Value 1,017.78 is 3.9 std devs from mean 206.91 (stddev=208.59)
- [info] **Dibang Valley** | `minority_disbursement__buddhists_amt` @ December 2022: Value 199.76 is 3.1 std devs from mean 34.14 (stddev=54.25)

*...and 1139 more issues of this type (run with --verbose for full output)*


#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 6 quarter(s): June 2018, September 2018, December 2018, March 2019, June 2019, March 2020

### Assam


#### 10X Jump (9270 issues)

- [**CRITICAL**] **Barpeta** | `mudra__cy_kishore_amt` @ June 2018: Value jumped 1955.2x: 93.91 (June 2017) -> 183,616.63 (June 2018)
- [**CRITICAL**] **Barpeta** | `mudra__cy_kishore_amt` @ September 2018: Value dropped to 0.81%: 183,616.63 (June 2018) -> 1,486.37 (September 2018)
- [**CRITICAL**] **Barpeta** | `mudra__cy_kishore_amt` @ June 2019: Value dropped to 5.98%: 12,003.84 (March 2019) -> 717.29 (June 2019)
- [**CRITICAL**] **Barpeta** | `mudra__cy_kishore_no` @ June 2018: Value jumped 75.3x: 77.00 (June 2017) -> 5,800.00 (June 2018)
- [**CRITICAL**] **Barpeta** | `mudra__cy_kishore_no` @ March 2019: Value jumped 17.9x: 837.00 (December 2018) -> 15,022.00 (March 2019)
- [**CRITICAL**] **Barpeta** | `mudra__cy_kishore_no` @ June 2019: Value dropped to 3.31%: 15,022.00 (March 2019) -> 497.00 (June 2019)
- [**CRITICAL**] **Barpeta** | `mudra__cy_sishu_amt` @ June 2018: Value jumped 43851.0x: 18.90 (June 2017) -> 828,784.26 (June 2018)
- [**CRITICAL**] **Barpeta** | `mudra__cy_sishu_amt` @ September 2018: Value dropped to 0.20%: 828,784.26 (June 2018) -> 1,639.77 (September 2018)
- [**CRITICAL**] **Barpeta** | `mudra__cy_sishu_amt` @ June 2019: Value dropped to 5.29%: 10,895.88 (March 2019) -> 576.25 (June 2019)
- [**CRITICAL**] **Barpeta** | `mudra__cy_sishu_no` @ June 2018: Value jumped 813.3x: 61.00 (June 2017) -> 49,610.00 (June 2018)
- [**CRITICAL**] **Barpeta** | `mudra__cy_sishu_no` @ June 2019: Value dropped to 5.90%: 28,977.00 (March 2019) -> 1,711.00 (June 2019)
- [**CRITICAL**] **Barpeta** | `mudra__cy_tarun_amt` @ June 2018: Value jumped 11.3x: 40.00 (June 2017) -> 451.67 (June 2018)
- [**CRITICAL**] **Barpeta** | `mudra__cy_tarun_no` @ June 2018: Value jumped 11.0x: 3.00 (June 2017) -> 33.00 (June 2018)
- [**CRITICAL**] **Barpeta** | `mudra__kishore_o_s_amt` @ September 2018: Value dropped to 6.36%: 185,458.00 (June 2018) -> 11,790.17 (September 2018)
- [**CRITICAL**] **Barpeta** | `mudra__sishu_o_s_amt` @ September 2018: Value dropped to 1.16%: 818,666.27 (June 2018) -> 9,471.12 (September 2018)
- [**CRITICAL**] **Barpeta** | `mudra__tarun_o_s_no` @ September 2018: Value jumped 24.4x: 150.00 (June 2018) -> 3,667.00 (September 2018)
- [**CRITICAL**] **Barpeta** | `mudra__total_o_s_amt` @ September 2018: Value dropped to 2.66%: 1,005,391.86 (June 2018) -> 26,760.03 (September 2018)
- [**CRITICAL**] **Barpeta** | `mudra__total_sanctioned_ac` @ June 2018: Value jumped 393.2x: 141.00 (June 2017) -> 55,443.00 (June 2018)
- [**CRITICAL**] **Barpeta** | `mudra__total_sanctioned_ac` @ June 2019: Value dropped to 5.13%: 44,256.00 (March 2019) -> 2,272.00 (June 2019)
- [**CRITICAL**] **Barpeta** | `mudra__total_sanctioned_amt` @ June 2018: Value jumped 6628.2x: 152.81 (June 2017) -> 1,012,852.56 (June 2018)
- [**CRITICAL**] **Barpeta** | `mudra__total_sanctioned_amt` @ September 2018: Value dropped to 0.38%: 1,012,852.56 (June 2018) -> 3,800.19 (September 2018)
- [**CRITICAL**] **Barpeta** | `mudra__total_sanctioned_amt` @ June 2019: Value dropped to 6.95%: 24,701.26 (March 2019) -> 1,716.95 (June 2019)
- [**CRITICAL**] **Dima Hasao** | `mudra__cy_kishore_no` @ June 2019: Value dropped to 8.95%: 257.00 (March 2019) -> 23.00 (June 2019)
- [**CRITICAL**] **Dima Hasao** | `mudra__cy_sishu_amt` @ June 2019: Value dropped to 3.00%: 187.33 (March 2019) -> 5.62 (June 2019)
- [**CRITICAL**] **Dima Hasao** | `mudra__cy_sishu_no` @ June 2019: Value dropped to 3.12%: 384.00 (March 2019) -> 12.00 (June 2019)
- [**CRITICAL**] **Dima Hasao** | `mudra__cy_tarun_amt` @ June 2018: Value jumped 11.0x: 5.40 (June 2017) -> 59.22 (June 2018)
- [**CRITICAL**] **Dima Hasao** | `mudra__cy_tarun_amt` @ June 2019: Value dropped to 3.16%: 221.67 (March 2019) -> 7.00 (June 2019)
- [**CRITICAL**] **Dima Hasao** | `mudra__cy_tarun_amt` @ September 2019: Value jumped 11.5x: 7.00 (June 2019) -> 80.23 (September 2019)
- [**CRITICAL**] **Dima Hasao** | `mudra__cy_tarun_no` @ June 2019: Value dropped to 3.12%: 32.00 (March 2019) -> 1.00 (June 2019)
- [**CRITICAL**] **Dima Hasao** | `mudra__kishore_o_s_amt` @ June 2018: Value jumped 25.2x: 16.41 (June 2017) -> 413.91 (June 2018)
- [**CRITICAL**] **Dima Hasao** | `mudra__kishore_o_s_no` @ June 2018: Value jumped 17.5x: 10.00 (June 2017) -> 175.00 (June 2018)
- [**CRITICAL**] **Dima Hasao** | `mudra__sishu_o_s_amt` @ June 2018: Value jumped 12.1x: 1.36 (June 2017) -> 16.46 (June 2018)
- [**CRITICAL**] **Dima Hasao** | `mudra__sishu_o_s_amt` @ March 2020: Value dropped to 5.99%: 1,596.21 (December 2019) -> 95.59 (March 2020)
- [**CRITICAL**] **Dima Hasao** | `mudra__sishu_o_s_no` @ June 2018: Value jumped 11.3x: 3.00 (June 2017) -> 34.00 (June 2018)
- [**CRITICAL**] **Dima Hasao** | `mudra__sishu_o_s_no` @ June 2019: Value jumped 11.1x: 427.00 (March 2019) -> 4,733.00 (June 2019)
- [**CRITICAL**] **Dima Hasao** | `mudra__sishu_o_s_no` @ March 2020: Value dropped to 9.16%: 5,055.00 (December 2019) -> 463.00 (March 2020)
- [**CRITICAL**] **Dima Hasao** | `mudra__tarun_o_s_amt` @ June 2018: Value jumped 23.9x: 5.40 (June 2017) -> 129.24 (June 2018)
- [**CRITICAL**] **Dima Hasao** | `mudra__tarun_o_s_amt` @ March 2020: Value jumped 12.0x: 259.34 (December 2019) -> 3,120.93 (March 2020)
- [**CRITICAL**] **Dima Hasao** | `mudra__tarun_o_s_no` @ June 2018: Value jumped 19.0x: 1.00 (June 2017) -> 19.00 (June 2018)
- [**CRITICAL**] **Dima Hasao** | `mudra__tarun_o_s_no` @ March 2020: Value jumped 17.9x: 36.00 (December 2019) -> 646.00 (March 2020)
- [**CRITICAL**] **Dima Hasao** | `mudra__total_o_s_ac` @ June 2018: Value jumped 16.3x: 14.00 (June 2017) -> 228.00 (June 2018)
- [**CRITICAL**] **Dima Hasao** | `mudra__total_o_s_amt` @ June 2018: Value jumped 24.2x: 23.17 (June 2017) -> 559.61 (June 2018)
- [**CRITICAL**] **Dima Hasao** | `mudra__total_sanctioned_ac` @ June 2019: Value dropped to 5.35%: 673.00 (March 2019) -> 36.00 (June 2019)
- [**CRITICAL**] **Dima Hasao** | `mudra__total_sanctioned_amt` @ June 2019: Value dropped to 7.03%: 868.67 (March 2019) -> 61.05 (June 2019)
- [**CRITICAL**] **Hojai** | `branch_network__urban_atm` @ June 2018: Value jumped 33.0x: 1.00 (March 2018) -> 33.00 (June 2018)
- [**CRITICAL**] **Hojai** | `branch_network__urban_atm` @ September 2018: Value dropped to 6.06%: 33.00 (June 2018) -> 2.00 (September 2018)
- [**CRITICAL**] **Kamrup** | `branch_network__urban_atm` @ March 2018: Value dropped to 5.71%: 35.00 (December 2017) -> 2.00 (March 2018)
- [**CRITICAL**] **Kamrup** | `branch_network__urban_atm` @ June 2018: Value jumped 15.0x: 2.00 (March 2018) -> 30.00 (June 2018)
- [**CRITICAL**] **Kamrup** | `branch_network__urban_atm` @ September 2019: Value dropped to 4.14%: 362.00 (June 2019) -> 15.00 (September 2019)
- [**CRITICAL**] **Kamrup Metro** | `branch_network__total_atm` @ September 2017: Value jumped 14.6x: 39.00 (June 2017) -> 569.00 (September 2017)

*...and 9220 more issues of this type (run with --verbose for full output)*


#### Column Shift (54 issues)

- [**CRITICAL**] **Baksa** | `kcc` @ March 2022: 1 field pair(s) in category 'kcc' appear to have swapped values
- [**CRITICAL**] **Baksa** | `kcc` @ March 2023: 2 field pair(s) in category 'kcc' appear to have swapped values
- [**CRITICAL**] **Baksa** | `acp_disbursement_msme` @ September 2024: 1 field pair(s) in category 'acp_disbursement_msme' appear to have swapped values
- [**CRITICAL**] **Baksa** | `govt_sponsored_npa` @ December 2022: 1 field pair(s) in category 'govt_sponsored_npa' appear to have swapped values
- [**CRITICAL**] **Barpeta** | `branch_network` @ March 2025: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Barpeta** | `sui` @ September 2023: 1 field pair(s) in category 'sui' appear to have swapped values
- [**CRITICAL**] **Biswanath** | `branch_network` @ June 2019: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Biswanath** | `acp_disbursement_msme` @ March 2023: 1 field pair(s) in category 'acp_disbursement_msme' appear to have swapped values
- [**CRITICAL**] **Bongaigaon** | `nulm` @ March 2022: 2 field pair(s) in category 'nulm' appear to have swapped values
- [**CRITICAL**] **Charaideo** | `minority` @ December 2019: 1 field pair(s) in category 'minority' appear to have swapped values
- [**CRITICAL**] **Charaideo** | `minority` @ March 2020: 1 field pair(s) in category 'minority' appear to have swapped values
- [**CRITICAL**] **Charaideo** | `sui` @ June 2025: 1 field pair(s) in category 'sui' appear to have swapped values
- [**CRITICAL**] **Charaideo** | `weaker_section_os` @ March 2025: 1 field pair(s) in category 'weaker_section_os' appear to have swapped values
- [**CRITICAL**] **Charaideo** | `non_ps_outstanding` @ June 2025: 1 field pair(s) in category 'non_ps_outstanding' appear to have swapped values
- [**CRITICAL**] **Chirang** | `branch_network` @ December 2019: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Chirang** | `sui` @ June 2024: 1 field pair(s) in category 'sui' appear to have swapped values
- [**CRITICAL**] **Darrang** | `minority` @ December 2018: 1 field pair(s) in category 'minority' appear to have swapped values
- [**CRITICAL**] **Dhemaji** | `branch_network` @ September 2018: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Dhemaji** | `branch_network` @ June 2022: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Dhubri** | `investment_credit_agri_outstanding` @ September 2023: 1 field pair(s) in category 'investment_credit_agri_outstanding' appear to have swapped values
- [**CRITICAL**] **Dima Hasao** | `education_loan` @ March 2023: 1 field pair(s) in category 'education_loan' appear to have swapped values
- [**CRITICAL**] **Dima Hasao** | `govt_sponsored_npa` @ September 2024: 1 field pair(s) in category 'govt_sponsored_npa' appear to have swapped values
- [**CRITICAL**] **Dima Hasao** | `non_ps_outstanding` @ September 2023: 1 field pair(s) in category 'non_ps_outstanding' appear to have swapped values
- [**CRITICAL**] **Goalpara** | `govt_sponsored_npa` @ September 2022: 1 field pair(s) in category 'govt_sponsored_npa' appear to have swapped values
- [**CRITICAL**] **Goalpara** | `sui` @ September 2021: 1 field pair(s) in category 'sui' appear to have swapped values
- [**CRITICAL**] **Goalpara** | `sui` @ September 2022: 1 field pair(s) in category 'sui' appear to have swapped values
- [**CRITICAL**] **Goalpara** | `kcc_crop` @ September 2025: 1 field pair(s) in category 'kcc_crop' appear to have swapped values
- [**CRITICAL**] **Golaghat** | `recovery_bakijai` @ March 2020: 2 field pair(s) in category 'recovery_bakijai' appear to have swapped values
- [**CRITICAL**] **Golaghat** | `sui` @ September 2022: 1 field pair(s) in category 'sui' appear to have swapped values
- [**CRITICAL**] **Hailakandi** | `minority_disbursement` @ September 2021: 1 field pair(s) in category 'minority_disbursement' appear to have swapped values
- [**CRITICAL**] **Hojai** | `acp_disbursement_non_ps` @ September 2025: 1 field pair(s) in category 'acp_disbursement_non_ps' appear to have swapped values
- [**CRITICAL**] **Jorhat** | `govt_sponsored_npa` @ September 2021: 1 field pair(s) in category 'govt_sponsored_npa' appear to have swapped values
- [**CRITICAL**] **Kamrup** | `branch_network` @ September 2019: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Kamrup Metro** | `branch_network` @ June 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Karbi Anglong** | `minority_disbursement` @ June 2022: 1 field pair(s) in category 'minority_disbursement' appear to have swapped values
- [**CRITICAL**] **Karbi Anglong** | `sui` @ December 2022: 1 field pair(s) in category 'sui' appear to have swapped values
- [**CRITICAL**] **Kokrajhar** | `nulm` @ June 2023: 1 field pair(s) in category 'nulm' appear to have swapped values
- [**CRITICAL**] **Lakhimpur** | `branch_network` @ March 2019: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Lakhimpur** | `sui` @ June 2023: 1 field pair(s) in category 'sui' appear to have swapped values
- [**CRITICAL**] **Majuli** | `branch_network` @ December 2017: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Majuli** | `investment_credit_agri_outstanding` @ June 2023: 1 field pair(s) in category 'investment_credit_agri_outstanding' appear to have swapped values
- [**CRITICAL**] **Nagaon** | `sui` @ March 2024: 1 field pair(s) in category 'sui' appear to have swapped values
- [**CRITICAL**] **Nalbari** | `nulm` @ March 2025: 1 field pair(s) in category 'nulm' appear to have swapped values
- [**CRITICAL**] **Sivasagar** | `branch_network` @ March 2022: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Sonitpur** | `branch_network` @ December 2019: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Sonitpur** | `sui` @ June 2024: 1 field pair(s) in category 'sui' appear to have swapped values
- [**CRITICAL**] **Tinsukia** | `branch_network` @ September 2020: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Tinsukia** | `branch_network` @ June 2025: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Tinsukia** | `acp_disbursement_non_ps` @ June 2023: 1 field pair(s) in category 'acp_disbursement_non_ps' appear to have swapped values
- [**CRITICAL**] **Udalguri** | `other_ps_npa` @ June 2024: 1 field pair(s) in category 'other_ps_npa' appear to have swapped values

*...and 4 more issues of this type (run with --verbose for full output)*


#### Duplicate Field (84 issues)

- [WARNING] **ALL** | `branch_network__total_branch vs branch_network__branch_network_as_on_30_09_2022` @ ALL: Fields are 100% identical across 7 data points in category 'branch_network'
- [WARNING] **ALL** | `credit_deposit_ratio__per_capita_credit vs credit_deposit_ratio__population` @ ALL: Fields are 100% identical across 30 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `kcc__o_s_position_limit_sanctioned vs kcc__cumilative_position_limit_sanctioned` @ ALL: Fields are 93% identical across 29 data points in category 'kcc'
- [WARNING] **ALL** | `kcc__o_s_position_number_of_cards_issued vs kcc__cumilative_position_number_of_cards_issued` @ ALL: Fields are 93% identical across 29 data points in category 'kcc'
- [WARNING] **ALL** | `pmegp__cy_disbursed_a_c_no vs pmegp__cy_disbursed_no` @ ALL: Fields are 96% identical across 619 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__cy_sanction_a_c_no vs pmegp__cy_sanction_no` @ ALL: Fields are 96% identical across 619 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__npa_amt vs pmegp__pmegp_npa_amt` @ ALL: Fields are 95% identical across 590 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__npa_no vs pmegp__pmegp_npa_no` @ ALL: Fields are 95% identical across 590 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__npa_pct vs pmegp__pmegp_npa_pct` @ ALL: Fields are 95% identical across 482 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__os_amt vs pmegp__pmegp_o_s_amt` @ ALL: Fields are 95% identical across 590 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__os_no vs pmegp__pmegp_o_s_no` @ ALL: Fields are 95% identical across 590 data points in category 'pmegp'
- [WARNING] **ALL** | `minority__lending_number_of_budhist vs minority__lending_number_of_buddhist` @ ALL: Fields are 96% identical across 174 data points in category 'minority'
- [WARNING] **ALL** | `minority__lending_number_of_zoroastrian vs minority__lending_no_of_zoroastrian` @ ALL: Fields are 97% identical across 29 data points in category 'minority'
- [WARNING] **ALL** | `minority__outstanding_amount_of_budhist vs minority__outstanding_amount_of_buddhist` @ ALL: Fields are 95% identical across 174 data points in category 'minority'
- [WARNING] **ALL** | `minority__outstanding_amount_of_jain vs minority__o_s_amt_of_jain` @ ALL: Fields are 97% identical across 29 data points in category 'minority'
- [WARNING] **ALL** | `minority__outstanding_amount_of_zoroastrian vs minority__o_s_amt_of_zoroastrian` @ ALL: Fields are 97% identical across 29 data points in category 'minority'
- [WARNING] **ALL** | `minority__outstanding_number_of_budhist vs minority__outstanding_number_of_buddhist` @ ALL: Fields are 95% identical across 174 data points in category 'minority'
- [WARNING] **ALL** | `minority__outstanding_number_of_jain vs minority__o_s_no_of_jain` @ ALL: Fields are 97% identical across 29 data points in category 'minority'
- [WARNING] **ALL** | `minority__outstanding_number_of_zoroastrian vs minority__o_s_no_of_zoroastrian` @ ALL: Fields are 97% identical across 29 data points in category 'minority'
- [WARNING] **ALL** | `nrlm__o_s_amt vs nrlm__cumilative_amt` @ ALL: Fields are 93% identical across 29 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__o_s_no vs nrlm__cumilative_no` @ ALL: Fields are 93% identical across 29 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__cy_shg_amt vs nrlm__shg_amt` @ ALL: Fields are 97% identical across 87 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__cy_shg_amt vs nrlm__current_year_self_help_group_amt` @ ALL: Fields are 95% identical across 387 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__cy_shg_no vs nrlm__shg_no` @ ALL: Fields are 97% identical across 87 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__cy_shg_no vs nrlm__current_year_self_help_group_no` @ ALL: Fields are 95% identical across 387 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__irregular_amt vs nrlm__nrlm_irregular_a_c_amt` @ ALL: Fields are 95% identical across 445 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__irregular_no vs nrlm__nrlm_irregular_a_c_no` @ ALL: Fields are 95% identical across 445 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__npa_amt vs nrlm__nrlm_npa_amt` @ ALL: Fields are 96% identical across 445 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__npa_no vs nrlm__nrlm_npa_no` @ ALL: Fields are 95% identical across 445 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__npa_pct vs nrlm__nrlm_npa_pct` @ ALL: Fields are 96% identical across 358 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__os_amt vs nrlm__nrlm_o_s_amt` @ ALL: Fields are 95% identical across 445 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__os_no vs nrlm__nrlm_o_s_no` @ ALL: Fields are 95% identical across 445 data points in category 'nrlm'
- [WARNING] **ALL** | `acp_disbursement_other_ps__export_credit_a_c vs acp_disbursement_other_ps__export_credit_amt` @ ALL: Fields are 99% identical across 610 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__agriculture_nps_amt vs acp_disbursement_other_ps__agriculture_nps_no` @ ALL: Fields are 93% identical across 30 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__agriculture_nps_amt vs acp_disbursement_other_ps__exp_credit_nps_a_c` @ ALL: Fields are 90% identical across 30 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__agriculture_nps_amt vs acp_disbursement_other_ps__exp_credit_nps_amt` @ ALL: Fields are 90% identical across 30 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__agriculture_nps_no vs acp_disbursement_other_ps__exp_credit_nps_a_c` @ ALL: Fields are 90% identical across 30 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__agriculture_nps_no vs acp_disbursement_other_ps__exp_credit_nps_amt` @ ALL: Fields are 90% identical across 30 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__exp_credit_nps_a_c vs acp_disbursement_other_ps__exp_credit_nps_amt` @ ALL: Fields are 100% identical across 30 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__exp_credit_nps_a_c vs acp_disbursement_other_ps__msme_nps_amt` @ ALL: Fields are 90% identical across 30 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__exp_credit_nps_a_c vs acp_disbursement_other_ps__msme_nps_no` @ ALL: Fields are 90% identical across 30 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__exp_credit_nps_amt vs acp_disbursement_other_ps__msme_nps_amt` @ ALL: Fields are 90% identical across 30 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__exp_credit_nps_amt vs acp_disbursement_other_ps__msme_nps_no` @ ALL: Fields are 90% identical across 30 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__msme_nps_amt vs acp_disbursement_other_ps__msme_nps_no` @ ALL: Fields are 90% identical across 30 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `crop_insurance__kharif_insurance_amount_others vs crop_insurance__kharif_insurance_number_others` @ ALL: Fields are 93% identical across 368 data points in category 'crop_insurance'
- [WARNING] **ALL** | `crop_insurance__kharif_insurance_amount_others vs crop_insurance__rabi_insurance_amount_others` @ ALL: Fields are 93% identical across 368 data points in category 'crop_insurance'
- [WARNING] **ALL** | `crop_insurance__kharif_insurance_amount_others vs crop_insurance__rabi_insurance_number_others` @ ALL: Fields are 93% identical across 368 data points in category 'crop_insurance'
- [WARNING] **ALL** | `crop_insurance__kharif_insurance_number_others vs crop_insurance__rabi_insurance_amount_others` @ ALL: Fields are 93% identical across 368 data points in category 'crop_insurance'
- [WARNING] **ALL** | `crop_insurance__kharif_insurance_number_others vs crop_insurance__rabi_insurance_number_others` @ ALL: Fields are 93% identical across 368 data points in category 'crop_insurance'
- [WARNING] **ALL** | `crop_insurance__rabi_insurance_amount_others vs crop_insurance__rabi_insurance_number_others` @ ALL: Fields are 100% identical across 368 data points in category 'crop_insurance'

*...and 34 more issues of this type (run with --verbose for full output)*


#### Missing District (2 issues)

- [WARNING] **Dima Hasao** | `-` @ September 2017: District missing from this period but present in adjacent periods
- [WARNING] **Dima Hasao** | `-` @ December 2017: District missing from this period but present in adjacent periods

#### Outlier (3271 issues)

- [info] **Charaideo** | `branch_network__total_atm` @ September 2022: Value 57.00 is 3.2 std devs from mean 26.11 (stddev=9.61)
- [info] **Chirang** | `branch_network__rural_atm` @ March 2018: Value 19.00 is 3.3 std devs from mean 7.33 (stddev=3.57)
- [info] **Dhemaji** | `branch_network__urban_atm` @ June 2017: Value 0.00 is 3.3 std devs from mean 0.92 (stddev=0.28)
- [info] **Dhemaji** | `branch_network__urban_br` @ June 2017: Value 0.00 is 3.3 std devs from mean 0.92 (stddev=0.28)
- [info] **Dhubri** | `branch_network__urban_atm` @ June 2017: Value 6.00 is 3.2 std devs from mean 0.83 (stddev=1.62)
- [info] **Goalpara** | `branch_network__total_atm` @ June 2021: Value 94.00 is 4.3 std devs from mean 68.54 (stddev=5.91)
- [info] **Hojai** | `branch_network__urban_atm` @ June 2018: Value 33.00 is 3.3 std devs from mean 4.25 (stddev=8.68)
- [info] **Hojai** | `credit_deposit_ratio__current_c_d_ratio` @ March 2018: Value 48.33 is 3.1 std devs from mean 38.56 (stddev=3.17)
- [info] **Kamrup** | `branch_network__total_atm` @ June 2019: Value 474.00 is 5.5 std devs from mean 175.34 (stddev=54.17)
- [info] **Kamrup** | `branch_network__urban_atm` @ June 2019: Value 362.00 is 3.3 std devs from mean 50.33 (stddev=95.55)
- [info] **Kamrup Metro** | `branch_network__total_atm` @ June 2017: Value 39.00 is 4.0 std devs from mean 785.51 (stddev=188.47)
- [info] **Kamrup Metro** | `branch_network__total_atm` @ December 2017: Value 212.00 is 3.0 std devs from mean 785.51 (stddev=188.47)
- [info] **Kamrup Metro** | `credit_deposit_ratio__current_c_d_ratio` @ June 2017: Value 127.44 is 3.3 std devs from mean 46.17 (stddev=24.67)
- [info] **Karbi Anglong** | `branch_network__total_atm` @ December 2020: Value 19.00 is 3.4 std devs from mean 37.71 (stddev=5.49)
- [info] **Karbi Anglong** | `branch_network__total_atm` @ March 2021: Value 19.00 is 3.4 std devs from mean 37.71 (stddev=5.49)
- [info] **Karbi Anglong** | `branch_network__urban_br` @ March 2020: Value 2.00 is 3.3 std devs from mean 1.08 (stddev=0.28)
- [info] **Karimganj** | `branch_network__total_atm` @ September 2024: Value 135.00 is 4.9 std devs from mean 91.83 (stddev=8.75)
- [info] **Lakhimpur** | `branch_network__rural_br` @ June 2017: Value 0.00 is 3.0 std devs from mean 39.25 (stddev=13.03)
- [info] **Lakhimpur** | `branch_network__semi_urban_br` @ June 2017: Value 4.00 is 3.1 std devs from mean 31.92 (stddev=9.08)
- [info] **Lakhimpur** | `branch_network__total_atm` @ June 2017: Value 7.00 is 5.1 std devs from mean 100.14 (stddev=18.33)
- [info] **Lakhimpur** | `branch_network__total_br` @ June 2017: Value 5.00 is 3.1 std devs from mean 72.42 (stddev=22.00)
- [info] **Lakhimpur** | `branch_network__urban_atm` @ March 2019: Value 2.00 is 3.3 std devs from mean 1.08 (stddev=0.28)
- [info] **Lakhimpur** | `credit_deposit_ratio__current_c_d_ratio` @ June 2017: Value 15.26 is 3.2 std devs from mean 65.18 (stddev=15.38)
- [info] **Lakhimpur** | `credit_deposit_ratio__deposit_amount_d` @ June 2017: Value 13,977.00 is 3.1 std devs from mean 214,617.88 (stddev=65,027.12)
- [info] **Udalguri** | `branch_network__urban_br` @ March 2018: Value 0.00 is 3.3 std devs from mean 0.92 (stddev=0.28)
- [info] **Dibrugarh** | `branch_network__total_atm` @ September 2017: Value 1.00 is 5.5 std devs from mean 265.00 (stddev=48.26)
- [info] **Nagaon** | `credit_deposit_ratio__overall_cd_ratio` @ December 2024: Value 102.59 is 3.1 std devs from mean 72.61 (stddev=9.74)
- [info] **Baksa** | `pmmy_mudra_os_npa__tarun_o_s_amt` @ September 2025: Value 3,075.40 is 3.2 std devs from mean 1,197.76 (stddev=577.81)
- [info] **Bongaigaon** | `pmmy_mudra_os_npa__sishu_o_s_no` @ June 2020: Value 4,112.00 is 3.0 std devs from mean 13,763.19 (stddev=3,189.07)
- [info] **Cachar** | `pmmy_mudra_os_npa__sishu_o_s_amt` @ June 2021: Value 17,292.11 is 3.0 std devs from mean 9,875.49 (stddev=2,441.29)
- [info] **Darrang** | `pmmy_mudra_os_npa__tarun_o_s_no` @ December 2018: Value 3,168.00 is 3.7 std devs from mean 1,010.81 (stddev=581.85)
- [info] **Dhemaji** | `pmmy_mudra_os_npa__sishu_o_s_no` @ December 2018: Value 915.00 is 3.2 std devs from mean 7,699.44 (stddev=2,120.22)
- [info] **Dhubri** | `pmmy_mudra_os_npa__sishu_o_s_no` @ June 2020: Value 3,754.00 is 3.2 std devs from mean 21,822.56 (stddev=5,708.17)
- [info] **Dibrugarh** | `pmmy_mudra_os_npa__sishu_o_s_amt` @ December 2018: Value 18,787.45 is 3.9 std devs from mean 6,654.60 (stddev=3,088.83)
- [info] **Dibrugarh** | `pmmy_mudra_os_npa__tarun_o_s_no` @ December 2018: Value 13,202.00 is 4.9 std devs from mean 2,627.26 (stddev=2,162.36)
- [info] **Golaghat** | `pmmy_mudra_os_npa__tarun_o_s_no` @ December 2018: Value 5,985.00 is 4.3 std devs from mean 1,322.93 (stddev=1,081.56)
- [info] **Jorhat** | `pmmy_mudra_os_npa__tarun_o_s_no` @ December 2018: Value 6,963.00 is 4.6 std devs from mean 1,619.85 (stddev=1,165.52)
- [info] **Kamrup Metro** | `pmmy_mudra_os_npa__tarun_o_s_no` @ December 2018: Value 10,040.00 is 4.6 std devs from mean 2,049.00 (stddev=1,732.10)
- [info] **Karimganj** | `pmmy_mudra_os_npa__tarun_o_s_no` @ December 2018: Value 3,892.00 is 4.1 std devs from mean 828.48 (stddev=753.31)
- [info] **Nagaon** | `pmmy_mudra_os_npa__tarun_o_s_no` @ December 2018: Value 7,266.00 is 3.2 std devs from mean 2,462.07 (stddev=1,521.36)
- [info] **Nalbari** | `pmmy_mudra_os_npa__sishu_o_s_amt` @ December 2018: Value 12,447.52 is 3.2 std devs from mean 4,809.06 (stddev=2,375.70)
- [info] **Nalbari** | `pmmy_mudra_os_npa__tarun_o_s_no` @ December 2018: Value 8,176.00 is 4.9 std devs from mean 924.81 (stddev=1,466.64)
- [info] **Sivasagar** | `pmmy_mudra_os_npa__sishu_o_s_amt` @ December 2018: Value 10,056.45 is 3.3 std devs from mean 3,582.51 (stddev=1,936.94)
- [info] **Sivasagar** | `pmmy_mudra_os_npa__tarun_o_s_no` @ December 2018: Value 5,715.00 is 4.1 std devs from mean 1,411.59 (stddev=1,044.06)
- [info] **Sonitpur** | `pmmy_mudra_os_npa__tarun_o_s_no` @ December 2018: Value 4,703.00 is 3.4 std devs from mean 1,633.19 (stddev=905.44)
- [info] **Tinsukia** | `pmmy_mudra_os_npa__sishu_o_s_amt` @ December 2018: Value 16,578.20 is 4.4 std devs from mean 4,384.05 (stddev=2,752.94)
- [info] **Tinsukia** | `pmmy_mudra_os_npa__tarun_o_s_no` @ December 2018: Value 13,058.00 is 4.7 std devs from mean 2,330.15 (stddev=2,284.27)
- [info] **Baksa** | `aadhaar_authentication__no_of_aadhaar_seeded_casa` @ December 2024: Value 1,026,744.00 is 3.7 std devs from mean 231,458.65 (stddev=217,493.89)
- [info] **Baksa** | `acp_disbursement_agri__ancillary_activities_a_c` @ March 2021: Value 2,200.00 is 3.3 std devs from mean 534.71 (stddev=508.92)
- [info] **Baksa** | `acp_disbursement_agri__animal_husbandry_a_c_no` @ March 2021: Value 1,372.00 is 3.0 std devs from mean 388.00 (stddev=324.04)

*...and 3221 more issues of this type (run with --verbose for full output)*


### Bihar


#### 10X Jump (2108 issues)

- [**CRITICAL**] **Araria** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 2.37%: 245,384.00 (March 2016) -> 5,818.08 (June 2024)
- [**CRITICAL**] **Araria** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 3.63%: 141,728.00 (March 2016) -> 5,150.02 (June 2024)
- [**CRITICAL**] **Araria** | `business_correspondents__bc_total` @ June 2024: Value jumped 70.7x: 17.00 (March 2016) -> 1,202.00 (June 2024)
- [**CRITICAL**] **Arwal** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 2.06%: 107,304.00 (March 2016) -> 2,214.88 (June 2024)
- [**CRITICAL**] **Arwal** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 2.41%: 42,036.00 (March 2016) -> 1,012.12 (June 2024)
- [**CRITICAL**] **Arwal** | `business_correspondents__bc_total` @ June 2024: Value jumped 14.2x: 13.00 (March 2016) -> 184.00 (June 2024)
- [**CRITICAL**] **Aurangabad** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 2.03%: 455,286.00 (March 2016) -> 9,244.63 (June 2024)
- [**CRITICAL**] **Aurangabad** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 3.22%: 179,176.00 (March 2016) -> 5,761.75 (June 2024)
- [**CRITICAL**] **Aurangabad** | `branch_network__branches_urban` @ June 2024: Value jumped 11.0x: 3.00 (March 2016) -> 33.00 (June 2024)
- [**CRITICAL**] **Aurangabad** | `business_correspondents__bc_total` @ June 2024: Value jumped 30.5x: 24.00 (March 2016) -> 732.00 (June 2024)
- [**CRITICAL**] **Banka** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 2.08%: 244,349.00 (March 2016) -> 5,091.01 (June 2024)
- [**CRITICAL**] **Banka** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 2.43%: 107,033.00 (March 2016) -> 2,597.14 (June 2024)
- [**CRITICAL**] **Banka** | `business_correspondents__bc_total` @ June 2024: Value jumped 34.0x: 16.00 (March 2016) -> 544.00 (June 2024)
- [**CRITICAL**] **Begusarai** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 2.00%: 593,130.00 (March 2016) -> 11,881.56 (June 2024)
- [**CRITICAL**] **Begusarai** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 2.98%: 295,641.00 (March 2016) -> 8,809.30 (June 2024)
- [**CRITICAL**] **Begusarai** | `business_correspondents__bc_total` @ June 2024: Value jumped 61.7x: 20.00 (March 2016) -> 1,234.00 (June 2024)
- [**CRITICAL**] **Bhagalpur** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 2.90%: 641,639.00 (March 2016) -> 18,585.66 (June 2024)
- [**CRITICAL**] **Bhagalpur** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 3.14%: 286,786.00 (March 2016) -> 9,007.98 (June 2024)
- [**CRITICAL**] **Bhagalpur** | `business_correspondents__bc_total` @ June 2024: Value jumped 48.3x: 22.00 (March 2016) -> 1,063.00 (June 2024)
- [**CRITICAL**] **Bhojpur** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 1.55%: 845,087.00 (March 2016) -> 13,135.45 (June 2024)
- [**CRITICAL**] **Bhojpur** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 2.25%: 243,249.00 (March 2016) -> 5,461.27 (June 2024)
- [**CRITICAL**] **Bhojpur** | `business_correspondents__bc_total` @ June 2024: Value jumped 53.4x: 16.00 (March 2016) -> 854.00 (June 2024)
- [**CRITICAL**] **Buxar** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 1.65%: 450,022.00 (March 2016) -> 7,426.88 (June 2024)
- [**CRITICAL**] **Buxar** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 2.17%: 153,917.00 (March 2016) -> 3,346.78 (June 2024)
- [**CRITICAL**] **Buxar** | `business_correspondents__bc_total` @ June 2024: Value jumped 15.0x: 39.00 (March 2016) -> 584.00 (June 2024)
- [**CRITICAL**] **Darbhanga** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 2.54%: 608,722.00 (March 2016) -> 15,454.58 (June 2024)
- [**CRITICAL**] **Darbhanga** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 3.43%: 232,776.00 (March 2016) -> 7,988.43 (June 2024)
- [**CRITICAL**] **Darbhanga** | `business_correspondents__bc_total` @ June 2024: Value jumped 58.6x: 26.00 (March 2016) -> 1,524.00 (June 2024)
- [**CRITICAL**] **Gaya** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 2.22%: 949,468.00 (March 2016) -> 21,040.29 (June 2024)
- [**CRITICAL**] **Gaya** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 3.35%: 344,817.00 (March 2016) -> 11,551.65 (June 2024)
- [**CRITICAL**] **Gaya** | `business_correspondents__bc_total` @ June 2024: Value jumped 399.5x: 22.00 (March 2016) -> 8,788.00 (June 2024)
- [**CRITICAL**] **Gaya** | `business_correspondents__bc_fixed_point` @ June 2024: Value jumped 19.5x: 520.00 (March 2016) -> 10,135.00 (June 2024)
- [**CRITICAL**] **Gopalganj** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 1.80%: 551,893.00 (March 2016) -> 9,938.50 (June 2024)
- [**CRITICAL**] **Gopalganj** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 2.73%: 176,097.00 (March 2016) -> 4,798.75 (June 2024)
- [**CRITICAL**] **Gopalganj** | `business_correspondents__bc_total` @ June 2024: Value jumped 84.3x: 12.00 (March 2016) -> 1,012.00 (June 2024)
- [**CRITICAL**] **Jamui** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 1.74%: 319,300.00 (March 2016) -> 5,561.84 (June 2024)
- [**CRITICAL**] **Jamui** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 2.60%: 105,535.00 (March 2016) -> 2,747.91 (June 2024)
- [**CRITICAL**] **Jamui** | `business_correspondents__bc_total` @ June 2024: Value jumped 42.7x: 12.00 (March 2016) -> 512.00 (June 2024)
- [**CRITICAL**] **Jehanabad** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 1.82%: 248,269.00 (March 2016) -> 4,510.03 (June 2024)
- [**CRITICAL**] **Jehanabad** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 2.32%: 84,765.00 (March 2016) -> 1,968.45 (June 2024)
- [**CRITICAL**] **Jehanabad** | `branch_network__branches_urban` @ June 2024: Value jumped 15.5x: 2.00 (March 2016) -> 31.00 (June 2024)
- [**CRITICAL**] **Jehanabad** | `business_correspondents__bc_total` @ June 2024: Value jumped 15.5x: 17.00 (March 2016) -> 264.00 (June 2024)
- [**CRITICAL**] **Kaimur (Bhabua)** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 1.87%: 254,990.00 (March 2016) -> 4,770.61 (June 2024)
- [**CRITICAL**] **Kaimur (Bhabua)** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 2.42%: 117,976.00 (March 2016) -> 2,855.19 (June 2024)
- [**CRITICAL**] **Kaimur (Bhabua)** | `business_correspondents__bc_total` @ June 2024: Value jumped 33.6x: 17.00 (March 2016) -> 572.00 (June 2024)
- [**CRITICAL**] **Katihar** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 2.30%: 366,470.00 (March 2016) -> 8,436.93 (June 2024)
- [**CRITICAL**] **Katihar** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 3.58%: 178,315.00 (March 2016) -> 6,391.44 (June 2024)
- [**CRITICAL**] **Katihar** | `business_correspondents__bc_total` @ June 2024: Value jumped 34.5x: 21.00 (March 2016) -> 724.00 (June 2024)
- [**CRITICAL**] **Khagaria** | `credit_deposit_ratio__deposit` @ June 2024: Value dropped to 2.28%: 204,693.00 (March 2016) -> 4,657.50 (June 2024)
- [**CRITICAL**] **Khagaria** | `credit_deposit_ratio__advances` @ June 2024: Value dropped to 2.32%: 123,831.00 (March 2016) -> 2,874.87 (June 2024)

*...and 2058 more issues of this type (run with --verbose for full output)*


#### Column Shift (5 issues)

- [**CRITICAL**] **Jamui** | `kcc_outstanding_2` @ December 2024: 4 field pair(s) in category 'kcc_outstanding_2' appear to have swapped values
- [**CRITICAL**] **Jehanabad** | `pmegp_2` @ March 2025: 2 field pair(s) in category 'pmegp_2' appear to have swapped values
- [**CRITICAL**] **Kishanganj** | `pmegp_2` @ March 2025: 2 field pair(s) in category 'pmegp_2' appear to have swapped values
- [**CRITICAL**] **Madhubani** | `rseti` @ March 2025: 2 field pair(s) in category 'rseti' appear to have swapped values
- [**CRITICAL**] **Pashchim Champaran** | `msme_other_finance` @ June 2025: 1 field pair(s) in category 'msme_other_finance' appear to have swapped values

#### Count Amount Confusion (18 issues)

- [WARNING] **ALL** | `sarfaesi__no_of_cases_pending_as_on_31_12_2024_amt` @ ALL: Amount field has small integer values (median=3), may contain counts
- [WARNING] **ALL** | `sarfaesi__no_of_cases_filed_during_the_quarter_march_2025_amt` @ ALL: Amount field has small integer values (median=2), may contain counts
- [WARNING] **ALL** | `sarfaesi__no_of_cases_disposed_during_the_quarter_march_2025_amt` @ ALL: Amount field has small integer values (median=1), may contain counts
- [WARNING] **ALL** | `sarfaesi__no_of_cases_pending_as_at_the_end_of_the_quarter_31_03_2025_amt` @ ALL: Amount field has small integer values (median=3), may contain counts
- [WARNING] **ALL** | `agri_infrastructure__target_amt` @ ALL: Amount field has small integer values (median=24), may contain counts
- [WARNING] **ALL** | `pm_surya_ghar__application_sourced_amount` @ ALL: Amount field has small integer values (median=11), may contain counts
- [WARNING] **ALL** | `pm_surya_ghar__disbursed_amount` @ ALL: Amount field has small integer values (median=89), may contain counts
- [WARNING] **ALL** | `pm_surya_ghar__pending_amount` @ ALL: Amount field has small integer values (median=17), may contain counts
- [WARNING] **ALL** | `recovery_bakijai__cases_filed_during_the_quarter_june_2025_amt` @ ALL: Amount field has small integer values (median=6), may contain counts
- [WARNING] **ALL** | `recovery_bakijai__cases_disposed_during_the_quarter_june_2025_amt` @ ALL: Amount field has small integer values (median=3), may contain counts
- [WARNING] **ALL** | `recovery_bakijai__cases_filed_during_the_quarter_sept_25_amt` @ ALL: Amount field has small integer values (median=11), may contain counts
- [WARNING] **ALL** | `recovery_bakijai__cases_disposed_during_the_quarter_sept_25_amt` @ ALL: Amount field has small integer values (median=3), may contain counts
- [WARNING] **ALL** | `education_loan__edu_target_amt` @ ALL: Amount field has small integer values (median=18), may contain counts
- [WARNING] **ALL** | `fisheries__amt_amt` @ ALL: Amount field has small integer values (median=27), may contain counts
- [WARNING] **ALL** | `housing_pmay__housing_target_amt` @ ALL: Amount field has small integer values (median=51), may contain counts
- [WARNING] **ALL** | `minority_outstanding__minority_disbursement_amt` @ ALL: Amount field has small integer values (median=40), may contain counts
- [WARNING] **ALL** | `pmjdy__pmjdy_aadhaar_seeded_no` @ ALL: Count field has large decimal values (median=1,431,925.00), may contain amounts
- [WARNING] **ALL** | `poultry__amt_amt` @ ALL: Amount field has small integer values (median=74), may contain counts

#### Duplicate Field (368 issues)

- [WARNING] **ALL** | `credit_deposit_ratio__deposit vs credit_deposit_ratio__deposits` @ ALL: Fields are 100% identical across 38 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__advances vs credit_deposit_ratio__total_advances` @ ALL: Fields are 100% identical across 76 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__advances vs credit_deposit_ratio__advance` @ ALL: Fields are 100% identical across 38 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__advances vs credit_deposit_ratio__total_advance` @ ALL: Fields are 100% identical across 36 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio vs credit_deposit_ratio__overall_cd_ratio` @ ALL: Fields are 100% identical across 36 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__branch vs credit_deposit_ratio__total_branch` @ ALL: Fields are 97% identical across 36 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__deposits vs credit_deposit_ratio__total_deposit` @ ALL: Fields are 100% identical across 36 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `branch_network__branches_rural vs branch_network__branch_rural` @ ALL: Fields are 97% identical across 36 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__branches_semi_urban vs branch_network__branch_semi_urban` @ ALL: Fields are 94% identical across 36 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__branches_urban vs branch_network__branch_urban` @ ALL: Fields are 100% identical across 36 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__branches_total vs branch_network__no_of_branches` @ ALL: Fields are 100% identical across 38 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__branches_total vs branch_network__branch` @ ALL: Fields are 100% identical across 152 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__branches_total vs branch_network__total_branch` @ ALL: Fields are 97% identical across 36 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__branch vs branch_network__total_branch` @ ALL: Fields are 97% identical across 36 data points in category 'branch_network'
- [WARNING] **ALL** | `pmjdy__total_pmjdy_no vs pmjdy__total_pmjdy` @ ALL: Fields are 100% identical across 38 data points in category 'pmjdy'
- [WARNING] **ALL** | `pmjdy__total_gram_pancha_yat vs pmjdy__total_gram_panchayat` @ ALL: Fields are 100% identical across 38 data points in category 'pmjdy'
- [WARNING] **ALL** | `pmjdy__gram_panchay_at_covered vs pmjdy__gram_panchayat_covered` @ ALL: Fields are 100% identical across 38 data points in category 'pmjdy'
- [WARNING] **ALL** | `pmjdy__nominati_ons_done_in_pmjdy_acc vs pmjdy__nominations_done_in_pmjdy_acc` @ ALL: Fields are 100% identical across 38 data points in category 'pmjdy'
- [WARNING] **ALL** | `pmjdy__nomination_s_done_other_than_pmjdy_acc vs pmjdy__nominations_done_other_than_pmjdy_acc` @ ALL: Fields are 100% identical across 38 data points in category 'pmjdy'
- [WARNING] **ALL** | `msme_outstanding__msme_disbursement_msme_micro_amt vs msme_outstanding__msme_micro_disbursement_msme_micro_disbursed_amt` @ ALL: Fields are 97% identical across 34 data points in category 'msme_outstanding'
- [WARNING] **ALL** | `msme_outstanding__msme_disbursement_msme_micro_no vs msme_outstanding__msme_micro_disbursement_msme_micro_disbursed_no` @ ALL: Fields are 97% identical across 34 data points in category 'msme_outstanding'
- [WARNING] **ALL** | `msme_outstanding__msme_disbursement_msme_small_amt vs msme_outstanding__msme_small_disbursement_msme_small_disbursed_amt` @ ALL: Fields are 94% identical across 34 data points in category 'msme_outstanding'
- [WARNING] **ALL** | `msme_outstanding__msme_disbursement_msme_small_no vs msme_outstanding__msme_small_disbursement_msme_small_disbursed_no` @ ALL: Fields are 97% identical across 34 data points in category 'msme_outstanding'
- [WARNING] **ALL** | `agri_disbursement__export_credit_target vs agri_disbursement__export_credit_achie` @ ALL: Fields are 100% identical across 76 data points in category 'agri_disbursement'
- [WARNING] **ALL** | `agri_disbursement__export_credit_target vs agri_disbursement__export_credit_achie_2` @ ALL: Fields are 100% identical across 76 data points in category 'agri_disbursement'
- [WARNING] **ALL** | `agri_disbursement__export_credit_achie vs agri_disbursement__export_credit_achie_2` @ ALL: Fields are 100% identical across 76 data points in category 'agri_disbursement'
- [WARNING] **ALL** | `agri_disbursement_2__export_credit_target vs agri_disbursement_2__export_credit_achie` @ ALL: Fields are 100% identical across 76 data points in category 'agri_disbursement_2'
- [WARNING] **ALL** | `agri_disbursement_2__export_credit_target vs agri_disbursement_2__export_credit_achie_2` @ ALL: Fields are 100% identical across 76 data points in category 'agri_disbursement_2'
- [WARNING] **ALL** | `agri_disbursement_2__export_credit_target vs agri_disbursement_2__export_credit_targe_t` @ ALL: Fields are 100% identical across 38 data points in category 'agri_disbursement_2'
- [WARNING] **ALL** | `agri_disbursement_2__export_credit_target vs agri_disbursement_2__export_credit_targe_achie` @ ALL: Fields are 100% identical across 38 data points in category 'agri_disbursement_2'
- [WARNING] **ALL** | `agri_disbursement_2__export_credit_target vs agri_disbursement_2__export_credit_targe_achie_2` @ ALL: Fields are 100% identical across 38 data points in category 'agri_disbursement_2'
- [WARNING] **ALL** | `agri_disbursement_2__export_credit_achie vs agri_disbursement_2__export_credit_achie_2` @ ALL: Fields are 100% identical across 76 data points in category 'agri_disbursement_2'
- [WARNING] **ALL** | `agri_disbursement_2__export_credit_targe_t vs agri_disbursement_2__export_credit_targe_achie` @ ALL: Fields are 100% identical across 38 data points in category 'agri_disbursement_2'
- [WARNING] **ALL** | `agri_disbursement_2__export_credit_targe_t vs agri_disbursement_2__export_credit_targe_achie_2` @ ALL: Fields are 100% identical across 38 data points in category 'agri_disbursement_2'
- [WARNING] **ALL** | `agri_disbursement_2__export_credit_targe_achie vs agri_disbursement_2__export_credit_targe_achie_2` @ ALL: Fields are 100% identical across 38 data points in category 'agri_disbursement_2'
- [WARNING] **ALL** | `agri_disbursement_2__non_priority_sector_agriculture_target vs agri_disbursement_2__non_priority_sector_agriculture_achie_2` @ ALL: Fields are 100% identical across 76 data points in category 'agri_disbursement_2'
- [WARNING] **ALL** | `agri_disbursement_3__non_priority_sector_agriculture_target vs agri_disbursement_3__non_priority_sector_agriculture_achie_2` @ ALL: Fields are 100% identical across 114 data points in category 'agri_disbursement_3'
- [WARNING] **ALL** | `sc_st_finance__sc_disbursement_during_quarter_no vs sc_st_finance__sc_ddisbursemedn_utrinugqae_rtr_isbursement_during_quarter_n` @ ALL: Fields are 100% identical across 37 data points in category 'sc_st_finance'
- [WARNING] **ALL** | `sc_st_finance__sc_disbursement_during_quarter_outstanding_at_the_end_of_quarter_no vs sc_st_finance__oaustnotdihnteeuga_nqae_tdo_rtr_f_utstanding_at_the_end_of_q` @ ALL: Fields are 95% identical across 37 data points in category 'sc_st_finance'
- [WARNING] **ALL** | `sc_st_finance__sc_disbursement_during_quarter_amt_2 vs sc_st_finance__amt_2` @ ALL: Fields are 95% identical across 37 data points in category 'sc_st_finance'
- [WARNING] **ALL** | `sc_st_finance__st_disbursement_during_quarter_no vs sc_st_finance__st_ddisbursemedn_utrinugqae_rtr_isbursement_during_quarter_n` @ ALL: Fields are 100% identical across 37 data points in category 'sc_st_finance'
- [WARNING] **ALL** | `sc_st_finance__st_disbursement_during_quarter_amt vs sc_st_finance__amt_3` @ ALL: Fields are 100% identical across 37 data points in category 'sc_st_finance'
- [WARNING] **ALL** | `sc_st_finance__st_disbursement_during_quarter_outstanding_at_the_end_of_quarter_no vs sc_st_finance__oaustnotdihnteeuga_nqae_tdo_rtr_f_utstanding_at_the_end_of_q_2` @ ALL: Fields are 97% identical across 37 data points in category 'sc_st_finance'
- [WARNING] **ALL** | `sc_st_finance__st_disbursement_during_quarter_amt_2 vs sc_st_finance__amt_4` @ ALL: Fields are 95% identical across 37 data points in category 'sc_st_finance'
- [WARNING] **ALL** | `minority_outstanding__christians_no vs minority_outstanding__minority_disbursement_amt` @ ALL: Fields are 100% identical across 38 data points in category 'minority_outstanding'
- [WARNING] **ALL** | `minority_outstanding__christians_amt vs minority_outstanding__minority_disbursement_muslmsi_muslims_no` @ ALL: Fields are 100% identical across 38 data points in category 'minority_outstanding'
- [WARNING] **ALL** | `minority_outstanding__muslims_no vs minority_outstanding__minority_disbursement_amt_2` @ ALL: Fields are 100% identical across 38 data points in category 'minority_outstanding'
- [WARNING] **ALL** | `minority_outstanding__muslims_amt vs minority_outstanding__minority_disbursement_buddhhists_ists_no` @ ALL: Fields are 100% identical across 38 data points in category 'minority_outstanding'
- [WARNING] **ALL** | `minority_outstanding__buddhists_no vs minority_outstanding__minority_disbursement_amt_3` @ ALL: Fields are 100% identical across 38 data points in category 'minority_outstanding'
- [WARNING] **ALL** | `minority_outstanding__buddhists_amt vs minority_outstanding__minority_disbursement_khsissikhs_no` @ ALL: Fields are 97% identical across 38 data points in category 'minority_outstanding'

*...and 318 more issues of this type (run with --verbose for full output)*


#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 32 quarter(s): June 2016, September 2016, December 2016, March 2017, June 2017, September 2017, December 2017, March 2018, June 2018, September 2018 ...and 22 more

### Chhattisgarh


#### 10X Jump (874 issues)

- [**CRITICAL**] **Balod** | `credit_deposit_ratio__total_deposit` @ December 2022: Value dropped to 0.77%: 4,156.36 (September 2022) -> 32.00 (December 2022)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__total_deposit` @ March 2023: Value jumped 141.7x: 32.00 (December 2022) -> 4,535.91 (March 2023)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__total_advance` @ December 2022: Value dropped to 2.48%: 1,852.55 (September 2022) -> 46.00 (December 2022)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__total_advance` @ March 2023: Value jumped 36.9x: 46.00 (December 2022) -> 1,695.96 (March 2023)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__deposits_prev_fy` @ December 2022: Value dropped to 0.68%: 3,976.99 (September 2022) -> 27.00 (December 2022)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__deposits_prev_fy` @ March 2023: Value jumped 147.3x: 27.00 (December 2022) -> 3,977.10 (March 2023)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__deposits_prev_quarter` @ December 2022: Value dropped to 0.67%: 4,037.19 (September 2022) -> 27.00 (December 2022)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__deposits_prev_quarter` @ March 2023: Value jumped 166.2x: 27.00 (December 2022) -> 4,487.60 (March 2023)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__deposits_growth_abs` @ December 2022: Value dropped to 2.79%: 179.37 (September 2022) -> 5.00 (December 2022)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__deposits_growth_abs` @ March 2023: Value jumped 111.8x: 5.00 (December 2022) -> 558.81 (March 2023)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__deposits_growth_abs` @ June 2024: Value dropped to -15.86%: 1,205.89 (March 2024) -> -191.31 (June 2024)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__deposits_growth_abs` @ December 2024: Value dropped to 9.34%: -332.03 (September 2024) -> -31.01 (December 2024)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__deposits_growth_abs` @ March 2025: Value dropped to -712.29%: -31.01 (December 2024) -> 220.88 (March 2025)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__deposits_growth_abs` @ June 2025: Value dropped to -37.99%: 220.88 (March 2025) -> -83.92 (June 2025)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__deposits_growth_abs` @ December 2025: Value dropped to -65.78%: -154.88 (September 2025) -> 101.88 (December 2025)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__advances_prev_fy` @ December 2022: Value dropped to 3.53%: 1,445.09 (September 2022) -> 51.00 (December 2022)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__advances_prev_fy` @ March 2023: Value jumped 28.3x: 51.00 (December 2022) -> 1,445.09 (March 2023)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__advances_prev_quarter` @ December 2022: Value dropped to 3.48%: 1,492.82 (September 2022) -> 52.00 (December 2022)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__advances_prev_quarter` @ March 2023: Value jumped 30.8x: 52.00 (December 2022) -> 1,602.20 (March 2023)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__advances_growth_abs` @ December 2022: Value dropped to -1.23%: 407.46 (September 2022) -> -5.00 (December 2022)
- [**CRITICAL**] **Balod** | `credit_deposit_ratio__advances_growth_abs` @ March 2023: Value dropped to -5017.40%: -5.00 (December 2022) -> 250.87 (March 2023)
- [**CRITICAL**] **Balod** | `branch_network__branch_semi_urban_growth_abs` @ June 2023: Value dropped to -100.00%: -1.00 (March 2023) -> 1.00 (June 2023)
- [**CRITICAL**] **Balod** | `atm_network__atm_semi_urban_growth_abs` @ June 2023: Value dropped to -40.00%: -5.00 (March 2023) -> 2.00 (June 2023)
- [**CRITICAL**] **Balod** | `atm_network__atm_semi_urban_growth_abs` @ June 2024: Value dropped to -100.00%: 2.00 (March 2024) -> -2.00 (June 2024)
- [**CRITICAL**] **Balod** | `atm_network__atm_total_growth_abs` @ June 2024: Value dropped to -66.67%: 3.00 (March 2024) -> -2.00 (June 2024)
- [**CRITICAL**] **Balod** | `atm_network__atm_total_growth_abs` @ December 2024: Value dropped to -200.00%: -2.00 (June 2024) -> 4.00 (December 2024)
- [**CRITICAL**] **Balod** | `atm_network__atm_total_growth_abs` @ June 2025: Value dropped to -25.00%: 4.00 (March 2025) -> -1.00 (June 2025)
- [**CRITICAL**] **Balod** | `atm_network__atm_total_growth_abs` @ September 2025: Value dropped to -100.00%: -1.00 (June 2025) -> 1.00 (September 2025)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__total_deposit` @ December 2022: Value dropped to 0.35%: 5,071.61 (September 2022) -> 18.00 (December 2022)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__total_deposit` @ March 2023: Value jumped 280.1x: 18.00 (December 2022) -> 5,042.48 (March 2023)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__total_advance` @ December 2022: Value dropped to 2.20%: 3,137.95 (September 2022) -> 69.00 (December 2022)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__total_advance` @ March 2023: Value jumped 42.5x: 69.00 (December 2022) -> 2,935.82 (March 2023)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__deposits_prev_fy` @ December 2022: Value dropped to 0.36%: 4,951.67 (September 2022) -> 18.00 (December 2022)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__deposits_prev_fy` @ March 2023: Value jumped 275.1x: 18.00 (December 2022) -> 4,952.02 (March 2023)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__deposits_prev_quarter` @ December 2022: Value dropped to 0.39%: 4,560.61 (September 2022) -> 18.00 (December 2022)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__deposits_prev_quarter` @ March 2023: Value jumped 300.3x: 18.00 (December 2022) -> 5,405.34 (March 2023)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__deposits_growth_abs` @ June 2023: Value dropped to -25.96%: 90.46 (March 2023) -> -23.48 (June 2023)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__deposits_growth_abs` @ September 2023: Value dropped to -997.10%: -23.48 (June 2023) -> 234.12 (September 2023)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__deposits_growth_abs` @ June 2024: Value dropped to -20.60%: 1,285.36 (March 2024) -> -264.84 (June 2024)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__deposits_growth_abs` @ December 2024: Value dropped to -8.43%: -372.33 (September 2024) -> 31.37 (December 2024)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__deposits_growth_abs` @ March 2025: Value jumped 16.2x: 31.37 (December 2024) -> 509.32 (March 2025)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__deposits_growth_abs` @ June 2025: Value dropped to -41.68%: 509.32 (March 2025) -> -212.28 (June 2025)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__deposits_growth_abs` @ March 2026: Value dropped to -293.72%: -129.48 (December 2025) -> 380.31 (March 2026)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__advances_prev_fy` @ December 2022: Value dropped to 2.65%: 2,601.57 (September 2022) -> 69.00 (December 2022)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__advances_prev_fy` @ March 2023: Value jumped 37.7x: 69.00 (December 2022) -> 2,601.57 (March 2023)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__advances_prev_quarter` @ December 2022: Value dropped to 2.71%: 2,511.39 (September 2022) -> 68.00 (December 2022)
- [**CRITICAL**] **Baloda Bazar** | `credit_deposit_ratio__advances_prev_quarter` @ March 2023: Value jumped 43.1x: 68.00 (December 2022) -> 2,927.50 (March 2023)
- [**CRITICAL**] **Baloda Bazar** | `branch_network__branch_rural_growth_abs` @ December 2022: Value dropped to -200.00%: 1.00 (September 2022) -> -2.00 (December 2022)
- [**CRITICAL**] **Baloda Bazar** | `atm_network__atm_semi_urban_growth_abs` @ June 2023: Value dropped to -33.33%: 3.00 (March 2023) -> -1.00 (June 2023)
- [**CRITICAL**] **Baloda Bazar** | `atm_network__atm_semi_urban_growth_abs` @ June 2025: Value dropped to -60.00%: 5.00 (March 2025) -> -3.00 (June 2025)

*...and 824 more issues of this type (run with --verbose for full output)*


#### Column Shift (124 issues)

- [**CRITICAL**] **Balod** | `branch_network` @ June 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Balod** | `atm_network` @ June 2024: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Baloda Bazar** | `branch_network` @ June 2024: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Baloda Bazar** | `branch_network` @ December 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Baloda Bazar** | `branch_network` @ March 2025: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Baloda Bazar** | `branch_network` @ December 2025: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Baloda Bazar** | `atm_network` @ December 2022: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Baloda Bazar** | `atm_network` @ June 2023: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Baloda Bazar** | `atm_network` @ December 2023: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Baloda Bazar** | `atm_network` @ March 2024: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Baloda Bazar** | `atm_network` @ December 2025: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Baloda Bazar** | `atm_network` @ March 2026: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Balrampur** | `atm_network` @ June 2023: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Balrampur** | `atm_network` @ September 2023: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Balrampur** | `atm_network` @ December 2023: 2 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Balrampur** | `atm_network` @ June 2024: 2 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Balrampur** | `atm_network` @ September 2024: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Balrampur** | `atm_network` @ December 2024: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Bastar** | `branch_network` @ June 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Bastar** | `atm_network` @ March 2025: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Bemetara** | `branch_network` @ June 2025: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Bemetara** | `atm_network` @ March 2024: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Bemetara** | `atm_network` @ June 2025: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Bijapur** | `branch_network` @ March 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Bijapur** | `branch_network` @ March 2024: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Bijapur** | `branch_network` @ March 2025: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Bijapur** | `branch_network` @ June 2025: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Bijapur** | `atm_network` @ March 2023: 2 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Bijapur** | `atm_network` @ June 2025: 3 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Bilaspur** | `branch_network` @ March 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Bilaspur** | `atm_network` @ June 2024: 3 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Bilaspur** | `atm_network` @ March 2025: 2 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Dantewada** | `branch_network` @ September 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Dantewada** | `branch_network` @ March 2024: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Dantewada** | `branch_network` @ June 2024: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Dantewada** | `branch_network` @ September 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Dantewada** | `atm_network` @ June 2024: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Dantewada** | `atm_network` @ June 2025: 1 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Dhamtari** | `branch_network` @ March 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Dhamtari** | `branch_network` @ June 2024: 3 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Dhamtari** | `branch_network` @ June 2025: 4 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Dhamtari** | `branch_network` @ March 2026: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Durg** | `branch_network` @ March 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Durg** | `branch_network` @ March 2025: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Durg** | `branch_network` @ June 2025: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Gariaband** | `branch_network` @ March 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Gariaband** | `branch_network` @ June 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Gariaband** | `branch_network` @ June 2025: 3 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Gariaband** | `atm_network` @ June 2024: 2 field pair(s) in category 'atm_network' appear to have swapped values
- [**CRITICAL**] **Gariaband** | `atm_network` @ March 2025: 1 field pair(s) in category 'atm_network' appear to have swapped values

*...and 74 more issues of this type (run with --verbose for full output)*


#### Outlier (456 issues)

- [info] **Balod** | `credit_deposit_ratio__total_deposit` @ December 2022: Value 32.00 is 3.4 std devs from mean 5,063.52 (stddev=1,482.40)
- [info] **Balod** | `credit_deposit_ratio__total_advance` @ December 2022: Value 46.00 is 3.4 std devs from mean 2,078.32 (stddev=604.42)
- [info] **Balod** | `credit_deposit_ratio__overall_cd_ratio` @ December 2022: Value 1.00 is 3.6 std devs from mean 38.45 (stddev=10.54)
- [info] **Balod** | `credit_deposit_ratio__deposits_prev_fy` @ December 2022: Value 27.00 is 3.2 std devs from mean 4,862.84 (stddev=1,490.21)
- [info] **Balod** | `credit_deposit_ratio__deposits_prev_quarter` @ December 2022: Value 27.00 is 3.4 std devs from mean 4,640.06 (stddev=1,375.83)
- [info] **Balod** | `credit_deposit_ratio__advances_prev_fy` @ December 2022: Value 51.00 is 3.3 std devs from mean 1,764.71 (stddev=525.03)
- [info] **Balod** | `credit_deposit_ratio__advances_prev_quarter` @ December 2022: Value 52.00 is 3.2 std devs from mean 1,887.32 (stddev=578.59)
- [info] **Balod** | `credit_deposit_ratio__cd_ratio_prev_fy` @ December 2022: Value 0.00 is 3.7 std devs from mean 33.88 (stddev=9.13)
- [info] **Balod** | `credit_deposit_ratio__cd_ratio_prev_quarter` @ December 2022: Value 0.00 is 3.6 std devs from mean 37.83 (stddev=10.53)
- [info] **Balod** | `credit_deposit_ratio__cd_ratio_benchmark` @ December 2022: Value 1.00 is 3.4 std devs from mean 38.73 (stddev=11.25)
- [info] **Balod** | `atm_network__atm_urban` @ September 2023: Value 3.00 is 3.3 std devs from mean 1.20 (stddev=0.54)
- [info] **Balod** | `atm_network__atm_urban_prev_q` @ September 2024: Value 3.00 is 3.2 std devs from mean 1.00 (stddev=0.63)
- [info] **Baloda Bazar** | `credit_deposit_ratio__total_deposit` @ December 2022: Value 18.00 is 3.4 std devs from mean 5,641.91 (stddev=1,651.92)
- [info] **Baloda Bazar** | `credit_deposit_ratio__total_advance` @ December 2022: Value 69.00 is 3.4 std devs from mean 3,546.95 (stddev=1,034.86)
- [info] **Baloda Bazar** | `credit_deposit_ratio__overall_cd_ratio` @ December 2022: Value 1.00 is 3.6 std devs from mean 58.74 (stddev=15.86)
- [info] **Baloda Bazar** | `credit_deposit_ratio__deposits_prev_fy` @ December 2022: Value 18.00 is 3.3 std devs from mean 5,516.77 (stddev=1,660.92)
- [info] **Baloda Bazar** | `credit_deposit_ratio__deposits_prev_quarter` @ December 2022: Value 18.00 is 3.4 std devs from mean 5,202.77 (stddev=1,509.36)
- [info] **Baloda Bazar** | `credit_deposit_ratio__deposits_growth_pct` @ March 2024: Value 25.49 is 3.0 std devs from mean 2.60 (stddev=7.59)
- [info] **Baloda Bazar** | `credit_deposit_ratio__advances_prev_fy` @ December 2022: Value 69.00 is 3.3 std devs from mean 3,107.91 (stddev=933.56)
- [info] **Baloda Bazar** | `credit_deposit_ratio__advances_prev_quarter` @ December 2022: Value 68.00 is 3.2 std devs from mean 3,221.43 (stddev=974.87)
- [info] **Baloda Bazar** | `credit_deposit_ratio__advances_growth_abs` @ December 2022: Value 0.00 is 3.2 std devs from mean 439.03 (stddev=138.90)
- [info] **Baloda Bazar** | `credit_deposit_ratio__cd_ratio_prev_fy` @ December 2022: Value 1.00 is 3.7 std devs from mean 52.55 (stddev=13.91)
- [info] **Baloda Bazar** | `credit_deposit_ratio__cd_ratio_prev_quarter` @ December 2022: Value 1.00 is 3.6 std devs from mean 57.64 (stddev=15.69)
- [info] **Baloda Bazar** | `credit_deposit_ratio__cd_ratio_benchmark` @ December 2022: Value 0.00 is 3.4 std devs from mean 38.67 (stddev=11.47)
- [info] **Baloda Bazar** | `branch_network__total_branch` @ September 2022: Value 125.00 is 3.1 std devs from mean 114.27 (stddev=3.49)
- [info] **Baloda Bazar** | `branch_network__branch_semi_urban` @ September 2022: Value 66.00 is 3.2 std devs from mean 64.00 (stddev=0.63)
- [info] **Baloda Bazar** | `branch_network__branch_rural_growth_abs` @ March 2023: Value -10.00 is 3.4 std devs from mean -0.29 (stddev=2.89)
- [info] **Baloda Bazar** | `branch_network__branch_rural_growth_pct` @ March 2023: Value -17.24 is 3.3 std devs from mean -0.33 (stddev=5.11)
- [info] **Baloda Bazar** | `branch_network__branch_total_growth_abs` @ March 2023: Value -8.00 is 3.0 std devs from mean 0.14 (stddev=2.70)
- [info] **Baloda Bazar** | `branch_network__branch_total_growth_pct` @ March 2023: Value -6.67 is 3.0 std devs from mean 0.14 (stddev=2.26)
- [info] **Baloda Bazar** | `atm_network__atm_semi_urban_prev_q` @ March 2026: Value 74.00 is 3.0 std devs from mean 69.87 (stddev=1.36)
- [info] **Balrampur** | `credit_deposit_ratio__total_deposit` @ December 2022: Value 16.00 is 3.2 std devs from mean 2,736.67 (stddev=857.48)
- [info] **Balrampur** | `credit_deposit_ratio__total_advance` @ December 2022: Value 15.00 is 3.2 std devs from mean 1,157.48 (stddev=357.14)
- [info] **Balrampur** | `credit_deposit_ratio__overall_cd_ratio` @ December 2022: Value 0.00 is 3.7 std devs from mean 39.56 (stddev=10.83)
- [info] **Balrampur** | `credit_deposit_ratio__deposits_prev_fy` @ December 2022: Value 15.00 is 3.1 std devs from mean 2,641.88 (stddev=847.91)
- [info] **Balrampur** | `credit_deposit_ratio__deposits_prev_quarter` @ December 2022: Value 15.00 is 3.2 std devs from mean 2,420.05 (stddev=760.71)
- [info] **Balrampur** | `credit_deposit_ratio__advances_prev_fy` @ December 2022: Value 12.00 is 3.1 std devs from mean 1,016.63 (stddev=325.49)
- [info] **Balrampur** | `credit_deposit_ratio__cd_ratio_prev_fy` @ December 2022: Value 0.00 is 3.7 std devs from mean 35.91 (stddev=9.67)
- [info] **Balrampur** | `credit_deposit_ratio__cd_ratio_prev_quarter` @ December 2022: Value 0.00 is 3.7 std devs from mean 39.52 (stddev=10.81)
- [info] **Balrampur** | `credit_deposit_ratio__cd_ratio_benchmark` @ December 2022: Value 0.00 is 3.4 std devs from mean 38.67 (stddev=11.47)
- [info] **Bastar** | `credit_deposit_ratio__total_deposit` @ December 2022: Value 17.00 is 3.3 std devs from mean 6,025.09 (stddev=1,847.77)
- [info] **Bastar** | `credit_deposit_ratio__total_advance` @ December 2022: Value 4.00 is 3.2 std devs from mean 3,921.55 (stddev=1,225.67)
- [info] **Bastar** | `credit_deposit_ratio__overall_cd_ratio` @ December 2022: Value 84.00 is 3.1 std devs from mean 66.32 (stddev=5.63)
- [info] **Bastar** | `credit_deposit_ratio__deposits_prev_fy` @ December 2022: Value 19.00 is 3.2 std devs from mean 5,768.23 (stddev=1,821.64)
- [info] **Bastar** | `credit_deposit_ratio__deposits_prev_quarter` @ December 2022: Value 19.00 is 3.2 std devs from mean 5,419.80 (stddev=1,678.58)
- [info] **Bastar** | `credit_deposit_ratio__advances_prev_fy` @ December 2022: Value 9.00 is 3.2 std devs from mean 3,557.43 (stddev=1,098.50)
- [info] **Bastar** | `credit_deposit_ratio__advances_growth_pct` @ December 2022: Value -55.56 is 3.5 std devs from mean 5.85 (stddev=17.38)
- [info] **Bastar** | `credit_deposit_ratio__cd_ratio_prev_fy` @ December 2022: Value 78.00 is 3.7 std devs from mean 62.89 (stddev=4.12)
- [info] **Bastar** | `credit_deposit_ratio__cd_ratio_benchmark` @ December 2022: Value 6.00 is 3.3 std devs from mean 39.07 (stddev=10.14)
- [info] **Bastar** | `branch_network__branch_semi_urban` @ September 2022: Value 3.00 is 3.7 std devs from mean 3.93 (stddev=0.25)

*...and 406 more issues of this type (run with --verbose for full output)*


### Delhi


#### Outlier (8 issues)

- [info] **East** | `credit_deposit_ratio__total_deposit` @ September 2023: Value 2,398,600.00 is 3.4 std devs from mean 7,285,182.47 (stddev=1,439,970.33)
- [info] **New Delhi** | `credit_deposit_ratio__total_advance` @ September 2023: Value 53,950,700.00 is 3.2 std devs from mean 103,797,938.56 (stddev=15,733,918.60)
- [info] **New Delhi** | `credit_deposit_ratio__total_deposit` @ September 2023: Value 98,204,700.00 is 3.1 std devs from mean 56,202,165.10 (stddev=13,538,489.19)
- [info] **North** | `credit_deposit_ratio__total_deposit` @ September 2023: Value 2,170,000.00 is 3.3 std devs from mean 5,540,937.88 (stddev=1,017,761.37)
- [info] **North West** | `credit_deposit_ratio__total_deposit` @ September 2023: Value 3,275,400.00 is 3.2 std devs from mean 8,768,861.37 (stddev=1,722,480.44)
- [info] **Shahdara** | `credit_deposit_ratio__total_advance` @ March 2023: Value 2,861,200.00 is 3.3 std devs from mean 1,612,896.08 (stddev=375,361.57)
- [info] **South** | `credit_deposit_ratio__total_deposit` @ September 2023: Value 5,279,600.00 is 3.2 std devs from mean 19,016,566.39 (stddev=4,241,721.41)
- [info] **West** | `credit_deposit_ratio__total_deposit` @ September 2023: Value 3,896,400.00 is 3.1 std devs from mean 12,743,012.91 (stddev=2,863,713.57)

### Gujarat


#### 10X Jump (1434 issues)

- [**CRITICAL**] **Ahmadabad** | `banking_parameter__agri_adv_amt` @ September 2021: Value dropped to 0.00%: 969,948.40 (June 2021) -> 3.91 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__agri_adv_amt` @ December 2022: Value jumped 291058.9x: 4.18 (September 2022) -> 1,216,626.00 (December 2022)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__dri_ac` @ September 2021: Value dropped to 2.68%: 23,740.00 (June 2021) -> 636.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__dri_amt` @ September 2021: Value dropped to 1.17%: 70,604.94 (June 2021) -> 829.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__minority_ac` @ September 2021: Value jumped 35.7x: 856.00 (June 2021) -> 30,530.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__minority_amt` @ September 2021: Value jumped 355.9x: 402.16 (June 2021) -> 143,115.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__msme_ac` @ September 2021: Value jumped 19.3x: 228,430.00 (June 2021) -> 4,410,908.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__msme_ac` @ December 2022: Value dropped to 3.79%: 5,511,366.00 (September 2022) -> 208,834.00 (December 2022)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__msme_amt` @ September 2021: Value dropped to 6.59%: 4,488,744.86 (June 2021) -> 295,963.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__msme_amt` @ December 2022: Value jumped 19.2x: 302,599.00 (September 2022) -> 5,807,200.00 (December 2022)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__sc_ac` @ September 2021: Value jumped 25.6x: 1,390.00 (June 2021) -> 35,604.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__sc_amt` @ September 2021: Value jumped 92.2x: 737.54 (June 2021) -> 68,009.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__shg_ac` @ September 2021: Value dropped to 2.54%: 42,267.00 (June 2021) -> 1,074.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__shg_amt` @ September 2021: Value dropped to 3.45%: 38,968.27 (June 2021) -> 1,343.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__small_marginal_farmers_ac` @ September 2021: Value jumped 63.4x: 2,177.00 (June 2021) -> 137,949.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__small_marginal_farmers_amt` @ September 2021: Value jumped 310.7x: 743.79 (June 2021) -> 231,066.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__st_amt` @ September 2021: Value dropped to 8.58%: 138,249.16 (June 2021) -> 11,860.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__total_advances` @ September 2021: Value dropped to 0.00%: 24,777,029.77 (June 2021) -> 29.28 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__total_advances` @ December 2022: Value jumped 884978.1x: 31.64 (September 2022) -> 28,000,707.00 (December 2022)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__total_priority_ac` @ September 2021: Value jumped 10.1x: 718,736.00 (June 2021) -> 7,255,729.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__total_priority_ac` @ December 2022: Value dropped to 8.80%: 8,860,695.00 (September 2022) -> 779,703.00 (December 2022)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__women_ac` @ September 2021: Value jumped 190.0x: 392.00 (June 2021) -> 74,498.00 (September 2021)
- [**CRITICAL**] **Ahmadabad** | `banking_parameter__women_amt` @ September 2021: Value jumped 12.2x: 2,055.89 (June 2021) -> 25,069.00 (September 2021)
- [**CRITICAL**] **Amreli** | `banking_parameter__agri_adv_amt` @ September 2021: Value dropped to 0.02%: 403,428.43 (June 2021) -> 72.61 (September 2021)
- [**CRITICAL**] **Amreli** | `banking_parameter__agri_adv_amt` @ December 2022: Value jumped 7017.3x: 68.62 (September 2022) -> 481,527.00 (December 2022)
- [**CRITICAL**] **Amreli** | `banking_parameter__dri_ac` @ September 2021: Value dropped to 9.75%: 5,530.00 (June 2021) -> 539.00 (September 2021)
- [**CRITICAL**] **Amreli** | `banking_parameter__dri_amt` @ September 2021: Value dropped to 7.19%: 7,275.59 (June 2021) -> 523.00 (September 2021)
- [**CRITICAL**] **Amreli** | `banking_parameter__minority_amt` @ September 2021: Value jumped 29.4x: 176.50 (June 2021) -> 5,181.00 (September 2021)
- [**CRITICAL**] **Amreli** | `banking_parameter__nri_deposit` @ September 2021: Value jumped 27.8x: 7,907.33 (June 2021) -> 219,852.00 (September 2021)
- [**CRITICAL**] **Amreli** | `banking_parameter__nri_deposit` @ December 2022: Value dropped to 5.24%: 175,178.00 (September 2022) -> 9,183.00 (December 2022)
- [**CRITICAL**] **Amreli** | `banking_parameter__sc_amt` @ September 2021: Value jumped 41.8x: 146.42 (June 2021) -> 6,119.00 (September 2021)
- [**CRITICAL**] **Amreli** | `banking_parameter__shg_ac` @ December 2020: Value jumped 63.2x: 674.00 (June 2020) -> 42,593.00 (December 2020)
- [**CRITICAL**] **Amreli** | `banking_parameter__shg_ac` @ March 2021: Value dropped to 2.30%: 42,593.00 (December 2020) -> 981.00 (March 2021)
- [**CRITICAL**] **Amreli** | `banking_parameter__small_marginal_farmers_ac` @ September 2021: Value jumped 147.3x: 511.00 (June 2021) -> 75,286.00 (September 2021)
- [**CRITICAL**] **Amreli** | `banking_parameter__small_marginal_farmers_amt` @ September 2021: Value jumped 321.9x: 388.00 (June 2021) -> 124,908.00 (September 2021)
- [**CRITICAL**] **Amreli** | `banking_parameter__st_ac` @ September 2021: Value dropped to 0.37%: 108,568.00 (June 2021) -> 399.00 (September 2021)
- [**CRITICAL**] **Amreli** | `banking_parameter__st_amt` @ September 2021: Value dropped to 0.50%: 132,212.42 (June 2021) -> 662.00 (September 2021)
- [**CRITICAL**] **Amreli** | `banking_parameter__total_advances` @ September 2021: Value dropped to 0.01%: 616,830.28 (June 2021) -> 90.10 (September 2021)
- [**CRITICAL**] **Amreli** | `banking_parameter__total_advances` @ December 2022: Value jumped 8096.6x: 87.69 (September 2022) -> 709,995.00 (December 2022)
- [**CRITICAL**] **Amreli** | `banking_parameter__women_ac` @ September 2021: Value jumped 88.9x: 48.00 (June 2021) -> 4,267.00 (September 2021)
- [**CRITICAL**] **Amreli** | `banking_parameter__women_amt` @ September 2021: Value jumped 25.3x: 158.95 (June 2021) -> 4,016.00 (September 2021)
- [**CRITICAL**] **Anand** | `banking_parameter__agri_adv_amt` @ September 2021: Value dropped to 0.01%: 278,968.03 (June 2021) -> 28.97 (September 2021)
- [**CRITICAL**] **Anand** | `banking_parameter__agri_adv_amt` @ December 2022: Value jumped 11217.5x: 30.03 (September 2022) -> 336,861.00 (December 2022)
- [**CRITICAL**] **Anand** | `banking_parameter__dri_ac` @ September 2021: Value dropped to 8.73%: 6,978.00 (June 2021) -> 609.00 (September 2021)
- [**CRITICAL**] **Anand** | `banking_parameter__dri_amt` @ September 2021: Value dropped to 7.15%: 14,441.15 (June 2021) -> 1,033.00 (September 2021)
- [**CRITICAL**] **Anand** | `banking_parameter__minority_ac` @ September 2021: Value jumped 18.7x: 694.00 (June 2021) -> 12,957.00 (September 2021)
- [**CRITICAL**] **Anand** | `banking_parameter__minority_amt` @ September 2021: Value jumped 25.2x: 726.10 (June 2021) -> 18,273.00 (September 2021)
- [**CRITICAL**] **Anand** | `banking_parameter__sc_amt` @ September 2021: Value jumped 12.8x: 777.74 (June 2021) -> 9,992.00 (September 2021)
- [**CRITICAL**] **Anand** | `banking_parameter__small_marginal_farmers_ac` @ September 2021: Value jumped 151.6x: 755.00 (June 2021) -> 114,475.00 (September 2021)
- [**CRITICAL**] **Anand** | `banking_parameter__small_marginal_farmers_amt` @ September 2021: Value jumped 779.3x: 181.74 (June 2021) -> 141,623.00 (September 2021)

*...and 1384 more issues of this type (run with --verbose for full output)*


#### Column Shift (2 issues)

- [**CRITICAL**] **Botad** | `branch_network` @ September 2021: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Gandhinagar** | `atm` @ March 2019: 1 field pair(s) in category 'atm' appear to have swapped values

#### Outlier (369 issues)

- [info] **Amreli** | `credit_deposit_ratio__total_branch` @ September 2021: Value 294.00 is 5.0 std devs from mean 255.62 (stddev=7.73)
- [info] **Porbandar** | `credit_deposit_ratio__total_branch` @ September 2020: Value 108.00 is 5.0 std devs from mean 91.15 (stddev=3.39)
- [info] **Rajkot** | `credit_deposit_ratio__overall_cd_ratio` @ March 2019: Value 126.85 is 3.1 std devs from mean 97.25 (stddev=9.67)
- [info] **Tapi** | `credit_deposit_ratio__total_branch` @ September 2020: Value 123.00 is 4.4 std devs from mean 83.35 (stddev=9.01)
- [info] **Ahmadabad** | `banking_parameter__shg_ac` @ June 2021: Value 42,267.00 is 4.4 std devs from mean 6,255.00 (stddev=8,099.56)
- [info] **Ahmadabad** | `banking_parameter__shg_amt` @ June 2021: Value 38,968.27 is 3.8 std devs from mean 8,842.88 (stddev=8,016.35)
- [info] **Amreli** | `banking_parameter__shg_ac` @ December 2020: Value 42,593.00 is 5.4 std devs from mean 2,162.97 (stddev=7,517.90)
- [info] **Amreli** | `banking_parameter__shg_amt` @ June 2018: Value 4,338.37 is 4.9 std devs from mean 699.78 (stddev=742.82)
- [info] **Anand** | `banking_parameter__shg_ac` @ June 2021: Value 15,008.00 is 3.6 std devs from mean 3,505.57 (stddev=3,157.81)
- [info] **Anand** | `banking_parameter__shg_amt` @ September 2021: Value 15,373.00 is 3.8 std devs from mean 3,622.39 (stddev=3,132.46)
- [info] **Arvalli** | `banking_parameter__shg_ac` @ June 2020: Value 9,709.00 is 3.2 std devs from mean 3,336.50 (stddev=2,019.71)
- [info] **Bharuch** | `banking_parameter__shg_ac` @ June 2021: Value 31,356.00 is 3.2 std devs from mean 7,130.17 (stddev=7,517.74)
- [info] **Bhavnagar** | `banking_parameter__nri_deposit` @ March 2022: Value 154,135.00 is 3.1 std devs from mean 61,993.48 (stddev=29,325.32)
- [info] **Bhavnagar** | `banking_parameter__shg_ac` @ June 2021: Value 16,125.00 is 5.3 std devs from mean 1,644.13 (stddev=2,734.99)
- [info] **Bhavnagar** | `banking_parameter__shg_amt` @ June 2021: Value 8,497.72 is 4.6 std devs from mean 1,568.74 (stddev=1,496.82)
- [info] **Botad** | `banking_parameter__shg_ac` @ June 2021: Value 6,262.00 is 5.0 std devs from mean 784.37 (stddev=1,101.18)
- [info] **Chhotaudepur** | `banking_parameter__dri_ac` @ September 2018: Value 8,010.00 is 3.4 std devs from mean 1,399.60 (stddev=1,955.37)
- [info] **Dang** | `banking_parameter__agri_adv_ac` @ September 2025: Value 10,937.00 is 3.5 std devs from mean 4,346.40 (stddev=1,897.98)
- [info] **Dang** | `banking_parameter__agri_adv_ac` @ December 2025: Value 10,980.00 is 3.5 std devs from mean 4,346.40 (stddev=1,897.98)
- [info] **Dang** | `banking_parameter__dri_ac` @ March 2020: Value 12,340.00 is 5.3 std devs from mean 720.13 (stddev=2,179.17)
- [info] **Dang** | `banking_parameter__nri_deposit` @ March 2025: Value 11,016.00 is 4.2 std devs from mean 1,200.61 (stddev=2,352.41)
- [info] **Dang** | `banking_parameter__sc_ac` @ June 2018: Value 239.00 is 3.2 std devs from mean 108.60 (stddev=40.79)
- [info] **Dang** | `banking_parameter__sc_ac` @ December 2018: Value 232.00 is 3.0 std devs from mean 108.60 (stddev=40.79)
- [info] **Dang** | `banking_parameter__total_priority_ac` @ September 2025: Value 13,876.00 is 3.3 std devs from mean 6,192.80 (stddev=2,301.31)
- [info] **Dang** | `banking_parameter__total_priority_ac` @ December 2025: Value 13,644.00 is 3.2 std devs from mean 6,192.80 (stddev=2,301.31)
- [info] **Dang** | `banking_parameter__women_ac` @ September 2025: Value 8,652.00 is 3.2 std devs from mean 1,607.73 (stddev=2,235.29)
- [info] **Dang** | `banking_parameter__women_ac` @ December 2025: Value 8,320.00 is 3.0 std devs from mean 1,607.73 (stddev=2,235.29)
- [info] **Dohad** | `banking_parameter__dri_ac` @ March 2020: Value 24,949.00 is 3.0 std devs from mean 10,162.92 (stddev=4,869.97)
- [info] **Dohad** | `banking_parameter__small_marginal_farmers_ac` @ September 2018: Value 360.00 is 3.3 std devs from mean 188.50 (stddev=52.68)
- [info] **Gandhinagar** | `banking_parameter__dri_ac` @ March 2020: Value 12,491.00 is 3.0 std devs from mean 2,805.83 (stddev=3,180.31)
- [info] **Gandhinagar** | `banking_parameter__nri_deposit` @ December 2022: Value 375,499.00 is 3.4 std devs from mean 176,487.96 (stddev=59,029.04)
- [info] **Gandhinagar** | `banking_parameter__shg_ac` @ March 2020: Value 3,344.00 is 4.0 std devs from mean 1,512.27 (stddev=461.99)
- [info] **Gir Somnath** | `banking_parameter__women_amt` @ December 2025: Value 5,402.00 is 3.4 std devs from mean 1,258.67 (stddev=1,214.10)
- [info] **Jamnagar** | `banking_parameter__shg_ac` @ December 2021: Value 4,921.00 is 3.6 std devs from mean 1,406.97 (stddev=971.29)
- [info] **Jamnagar** | `banking_parameter__shg_amt` @ December 2021: Value 8,428.00 is 4.4 std devs from mean 1,428.83 (stddev=1,580.43)
- [info] **Jamnagar** | `banking_parameter__women_amt` @ December 2025: Value 21,281.00 is 3.7 std devs from mean 4,638.19 (stddev=4,518.00)
- [info] **Junagadh** | `banking_parameter__shg_ac` @ December 2020: Value 167,050.00 is 5.4 std devs from mean 7,099.50 (stddev=29,715.39)
- [info] **Junagadh** | `banking_parameter__women_amt` @ December 2025: Value 10,755.00 is 3.1 std devs from mean 2,685.13 (stddev=2,562.33)
- [info] **Kachchh** | `banking_parameter__shg_ac` @ March 2020: Value 6,152.00 is 4.4 std devs from mean 2,077.57 (stddev=934.48)
- [info] **Kachchh** | `banking_parameter__women_amt` @ September 2025: Value 36,230.00 is 3.3 std devs from mean 10,274.60 (stddev=7,843.15)
- [info] **Kheda** | `banking_parameter__nri_deposit` @ December 2021: Value 147,576.00 is 3.2 std devs from mean 245,160.98 (stddev=30,801.94)
- [info] **Kheda** | `banking_parameter__shg_ac` @ June 2021: Value 31,578.00 is 4.2 std devs from mean 4,556.97 (stddev=6,372.48)
- [info] **Kheda** | `banking_parameter__shg_amt` @ June 2021: Value 13,906.44 is 3.1 std devs from mean 3,858.77 (stddev=3,272.82)
- [info] **Mahesana** | `banking_parameter__shg_ac` @ June 2021: Value 10,361.00 is 3.8 std devs from mean 4,313.83 (stddev=1,607.78)
- [info] **Mahesana** | `banking_parameter__shg_amt` @ June 2021: Value 6,735.21 is 3.4 std devs from mean 3,314.68 (stddev=1,009.03)
- [info] **Mahisagar** | `banking_parameter__other_ps_ac` @ December 2020: Value 32,321.00 is 3.3 std devs from mean 11,798.73 (stddev=6,254.20)
- [info] **Morbi** | `banking_parameter__shg_ac` @ June 2021: Value 1,688.00 is 3.3 std devs from mean 504.13 (stddev=358.88)
- [info] **Morbi** | `banking_parameter__women_amt` @ September 2021: Value 8,405.00 is 3.4 std devs from mean 2,370.20 (stddev=1,800.00)
- [info] **Navsari** | `banking_parameter__dri_ac` @ March 2020: Value 12,581.00 is 4.4 std devs from mean 1,609.17 (stddev=2,469.09)
- [info] **Panch Mahals** | `banking_parameter__minority_ac` @ June 2024: Value 12,832.00 is 3.3 std devs from mean 3,345.60 (stddev=2,900.53)

*...and 319 more issues of this type (run with --verbose for full output)*


### Haryana


#### 10X Jump (51 issues)

- [**CRITICAL**] **Nuh** | `credit_deposit_ratio__total_advance` @ June 2021: Value jumped 10.4x: 191,869.00 (March 2021) -> 1,991,869.00 (June 2021)
- [**CRITICAL**] **Nuh** | `credit_deposit_ratio__total_advance` @ September 2021: Value dropped to 9.42%: 1,991,869.00 (June 2021) -> 187,732.00 (September 2021)
- [**CRITICAL**] **Nuh** | `credit_deposit_ratio__total_deposit` @ June 2021: Value jumped 14.4x: 267,987.00 (March 2021) -> 3,872,296.00 (June 2021)
- [**CRITICAL**] **Nuh** | `credit_deposit_ratio__total_deposit` @ September 2021: Value dropped to 7.09%: 3,872,296.00 (June 2021) -> 274,476.00 (September 2021)
- [**CRITICAL**] **Ambala** | `sc_st_finance__sc_disbursement_no` @ June 2024: Value dropped to 3.26%: 92.00 (March 2024) -> 3.00 (June 2024)
- [**CRITICAL**] **Ambala** | `sc_st_finance__sc_sponsored_no` @ December 2025: Value dropped to 8.17%: 416.00 (September 2025) -> 34.00 (December 2025)
- [**CRITICAL**] **Bhiwani** | `sc_st_finance__sc_sponsored_no` @ June 2024: Value dropped to 8.71%: 1,435.00 (March 2024) -> 125.00 (June 2024)
- [**CRITICAL**] **Faridabad** | `sc_st_finance__sc_disbursement_no` @ June 2024: Value dropped to 8.97%: 78.00 (March 2024) -> 7.00 (June 2024)
- [**CRITICAL**] **Faridabad** | `sc_st_finance__sc_sponsored_no` @ December 2025: Value dropped to 7.42%: 391.00 (September 2025) -> 29.00 (December 2025)
- [**CRITICAL**] **Fatehabad** | `sc_st_finance__sc_sponsored_no` @ December 2025: Value dropped to 7.57%: 846.00 (September 2025) -> 64.00 (December 2025)
- [**CRITICAL**] **Gurugram** | `sc_st_finance__sc_disbursement_no` @ June 2024: Value dropped to 3.12%: 96.00 (March 2024) -> 3.00 (June 2024)
- [**CRITICAL**] **Gurugram** | `sc_st_finance__sc_sponsored_no` @ December 2025: Value dropped to 7.34%: 286.00 (September 2025) -> 21.00 (December 2025)
- [**CRITICAL**] **Hisar** | `sc_st_finance__sc_sponsored_no` @ June 2024: Value dropped to 2.78%: 1,078.00 (March 2024) -> 30.00 (June 2024)
- [**CRITICAL**] **Jhajjar** | `sc_st_finance__sc_sponsored_no` @ June 2024: Value dropped to 6.28%: 733.00 (March 2024) -> 46.00 (June 2024)
- [**CRITICAL**] **Jind** | `sc_st_finance__sc_disbursement_no` @ June 2024: Value dropped to 0.57%: 176.00 (March 2024) -> 1.00 (June 2024)
- [**CRITICAL**] **Jind** | `sc_st_finance__sc_disbursement_no` @ June 2025: Value jumped 20.0x: 1.00 (March 2025) -> 20.00 (June 2025)
- [**CRITICAL**] **Jind** | `sc_st_finance__sc_sponsored_no` @ December 2025: Value dropped to 3.45%: 928.00 (September 2025) -> 32.00 (December 2025)
- [**CRITICAL**] **Kaithal** | `sc_st_finance__sc_disbursement_no` @ June 2024: Value dropped to 5.84%: 154.00 (March 2024) -> 9.00 (June 2024)
- [**CRITICAL**] **Kaithal** | `sc_st_finance__sc_sponsored_no` @ December 2025: Value dropped to 4.97%: 785.00 (September 2025) -> 39.00 (December 2025)
- [**CRITICAL**] **Kurukshetra** | `sc_st_finance__sc_disbursement_no` @ June 2024: Value dropped to 2.61%: 115.00 (March 2024) -> 3.00 (June 2024)
- [**CRITICAL**] **Nuh** | `sc_st_finance__sc_sponsored_no` @ December 2025: Value dropped to 6.59%: 167.00 (September 2025) -> 11.00 (December 2025)
- [**CRITICAL**] **Palwal** | `sc_st_finance__sc_sponsored_no` @ June 2024: Value dropped to 0.59%: 339.00 (March 2024) -> 2.00 (June 2024)
- [**CRITICAL**] **Palwal** | `sc_st_finance__sc_sponsored_no` @ September 2024: Value jumped 20.5x: 2.00 (June 2024) -> 41.00 (September 2024)
- [**CRITICAL**] **Sirsa** | `sc_st_finance__sc_disbursement_no` @ June 2024: Value dropped to 1.06%: 283.00 (March 2024) -> 3.00 (June 2024)
- [**CRITICAL**] **Sirsa** | `sc_st_finance__sc_disbursement_no` @ June 2025: Value jumped 17.0x: 2.00 (March 2025) -> 34.00 (June 2025)
- [**CRITICAL**] **Sirsa** | `sc_st_finance__sc_sponsored_no` @ June 2024: Value dropped to 2.53%: 831.00 (March 2024) -> 21.00 (June 2024)
- [**CRITICAL**] **Sonipat** | `kcc__ah_applications_accepted` @ September 2023: Value jumped 23.7x: 93.00 (June 2023) -> 2,200.00 (September 2023)
- [**CRITICAL**] **Sonipat** | `kcc__ah_applications_received` @ September 2023: Value jumped 23.9x: 93.00 (June 2023) -> 2,224.00 (September 2023)
- [**CRITICAL**] **Sonipat** | `kcc__ah_applications_sanctioned` @ September 2023: Value jumped 23.4x: 93.00 (June 2023) -> 2,177.00 (September 2023)
- [**CRITICAL**] **Sonipat** | `sc_st_finance__sc_disbursement_no` @ June 2024: Value dropped to 0.99%: 101.00 (March 2024) -> 1.00 (June 2024)
- [**CRITICAL**] **Yamunanagar** | `sc_st_finance__sc_sponsored_no` @ December 2025: Value dropped to 4.69%: 426.00 (September 2025) -> 20.00 (December 2025)
- [**CRITICAL**] **Bhiwani** | `sc_st_finance__sc_applications_no` @ June 2024: Value dropped to 8.71%: 1,435.00 (March 2024) -> 125.00 (June 2024)
- [**CRITICAL**] **Faridabad** | `sc_st_finance__sc_applications_no` @ December 2025: Value dropped to 8.95%: 391.00 (September 2025) -> 35.00 (December 2025)
- [**CRITICAL**] **Fatehabad** | `shg__savings_linked_amt` @ December 2025: Value dropped to 3.58%: 210.34 (September 2023) -> 7.54 (December 2025)
- [**CRITICAL**] **Gurugram** | `sc_st_finance__sc_applications_no` @ December 2025: Value dropped to 7.34%: 286.00 (September 2025) -> 21.00 (December 2025)
- [**CRITICAL**] **Hisar** | `sc_st_finance__sc_applications_no` @ June 2024: Value dropped to 2.78%: 1,078.00 (March 2024) -> 30.00 (June 2024)
- [**CRITICAL**] **Jhajjar** | `sc_st_finance__sc_applications_no` @ June 2024: Value dropped to 6.28%: 733.00 (March 2024) -> 46.00 (June 2024)
- [**CRITICAL**] **Jhajjar** | `shg__savings_linked_amt` @ December 2025: Value dropped to 6.10%: 76.52 (September 2023) -> 4.67 (December 2025)
- [**CRITICAL**] **Jind** | `sc_st_finance__sc_applications_no` @ December 2025: Value dropped to 6.14%: 928.00 (September 2025) -> 57.00 (December 2025)
- [**CRITICAL**] **Kaithal** | `sc_st_finance__sc_applications_no` @ December 2025: Value dropped to 9.55%: 785.00 (September 2025) -> 75.00 (December 2025)
- [**CRITICAL**] **Karnal** | `shg__savings_linked_amt` @ December 2025: Value dropped to 8.25%: 507.93 (September 2023) -> 41.89 (December 2025)
- [**CRITICAL**] **Mahendragarh** | `shg__credit_linked_amt` @ December 2025: Value dropped to 0.00%: 15,710,027.31 (September 2023) -> 601.69 (December 2025)
- [**CRITICAL**] **Mahendragarh** | `shg__savings_linked_amt` @ December 2025: Value dropped to 0.00%: 114,488.13 (September 2023) -> 0.69 (December 2025)
- [**CRITICAL**] **Nuh** | `sc_st_finance__sc_applications_no` @ December 2025: Value dropped to 6.59%: 167.00 (September 2025) -> 11.00 (December 2025)
- [**CRITICAL**] **Palwal** | `sc_st_finance__sc_applications_no` @ June 2024: Value dropped to 0.59%: 339.00 (March 2024) -> 2.00 (June 2024)
- [**CRITICAL**] **Palwal** | `sc_st_finance__sc_applications_no` @ September 2024: Value jumped 20.5x: 2.00 (June 2024) -> 41.00 (September 2024)
- [**CRITICAL**] **Panipat** | `shg__savings_linked_amt` @ December 2025: Value dropped to 8.41%: 149.26 (September 2023) -> 12.56 (December 2025)
- [**CRITICAL**] **Rewari** | `shg__credit_linked_amt` @ December 2025: Value dropped to 0.01%: 6,900,073.33 (September 2023) -> 874.26 (December 2025)
- [**CRITICAL**] **Rewari** | `shg__savings_linked_amt` @ December 2025: Value dropped to 0.05%: 52,559.80 (September 2023) -> 27.60 (December 2025)
- [**CRITICAL**] **Rohtak** | `shg__credit_linked_no` @ December 2025: Value jumped 10.8x: 25.00 (September 2023) -> 269.00 (December 2025)

*...and 1 more issues of this type (run with --verbose for full output)*


#### Count Amount Confusion (1 issues)

- [WARNING] **ALL** | `pmjdy__target_no` @ ALL: Count field has large decimal values (median=472,595.00), may contain amounts

#### Outlier (6 issues)

- [info] **Nuh** | `credit_deposit_ratio__total_advance` @ June 2021: Value 1,991,869.00 is 5.8 std devs from mean 244,048.76 (stddev=299,524.06)
- [info] **Nuh** | `credit_deposit_ratio__total_deposit` @ June 2021: Value 3,872,296.00 is 5.9 std devs from mean 364,321.81 (stddev=592,116.32)
- [info] **Panchkula** | `credit_deposit_ratio__total_advance` @ September 2021: Value 9,528,000.00 is 4.3 std devs from mean 2,741,359.19 (stddev=1,564,882.97)
- [info] **Panchkula** | `credit_deposit_ratio__total_deposit` @ September 2021: Value 13,677,000.00 is 4.4 std devs from mean 3,803,620.56 (stddev=2,224,804.96)
- [info] **Charki Dadri** | `pmjdy__no_of_rupay_card_issued` @ September 2025: Value 103,847.00 is 3.0 std devs from mean 89,461.73 (stddev=4,754.05)
- [info] **Kaithal** | `sc_st_finance__sc_sponsored_no` @ December 2025: Value 39.00 is 3.0 std devs from mean 653.08 (stddev=201.89)

#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 8 quarter(s): September 2015, March 2016, June 2018, September 2018, December 2018, March 2019, September 2019, September 2020

### Himachal Pradesh


#### 10X Jump (19 issues)

- [**CRITICAL**] **Kinnaur** | `atm_network__atm_total` @ April 2023: Value jumped 12.3x: 3.00 (September 2018) -> 37.00 (April 2023)
- [**CRITICAL**] **Shimla** | `atm_network__atm_total` @ April 2023: Value jumped 12.7x: 26.00 (September 2018) -> 331.00 (April 2023)
- [**CRITICAL**] **Sirmaur** | `atm_network__atm_total` @ April 2023: Value jumped 15.4x: 9.00 (September 2018) -> 139.00 (April 2023)
- [**CRITICAL**] **Solan** | `atm_network__atm_total` @ April 2023: Value jumped 31.2x: 12.00 (September 2018) -> 375.00 (April 2023)
- [**CRITICAL**] **Una** | `atm_network__atm_total` @ April 2023: Value jumped 13.1x: 11.00 (September 2018) -> 144.00 (April 2023)
- [**CRITICAL**] **Bilaspur** | `shg__jlg_disbursement_amt` @ March 2026: Value dropped to 8.35%: 2,795.79 (December 2025) -> 233.33 (March 2026)
- [**CRITICAL**] **Bilaspur** | `shg__jlg_outstanding_no` @ March 2026: Value dropped to 7.88%: 2,803.00 (December 2025) -> 221.00 (March 2026)
- [**CRITICAL**] **Bilaspur** | `shg__jlg_outstanding_amt` @ March 2026: Value dropped to 4.44%: 5,172.32 (December 2025) -> 229.82 (March 2026)
- [**CRITICAL**] **Chamba** | `standup_india__st_sanctioned_amt` @ March 2026: Value dropped to 0.42%: 119.55 (December 2025) -> 0.50 (March 2026)
- [**CRITICAL**] **Hamirpur** | `kcc__kcc_fish_issued_during_quarter_amt` @ March 2026: Value dropped to 7.37%: 10.58 (December 2025) -> 0.78 (March 2026)
- [**CRITICAL**] **Kullu** | `kcc__kcc_fish_issued_during_quarter_amt` @ March 2026: Value jumped 11.2x: 0.95 (December 2025) -> 10.65 (March 2026)
- [**CRITICAL**] **Lahul and Spiti** | `shg__current_fy_savings_linked_amt` @ March 2026: Value jumped 11.6x: 0.79 (December 2025) -> 9.15 (March 2026)
- [**CRITICAL**] **Lahul and Spiti** | `shg__jlg_disbursement_no` @ March 2026: Value jumped 13.0x: 1.00 (December 2025) -> 13.00 (March 2026)
- [**CRITICAL**] **Mandi** | `kcc__kcc_fish_issued_during_quarter_amt` @ March 2026: Value dropped to 0.41%: 4.93 (December 2025) -> 0.02 (March 2026)
- [**CRITICAL**] **Shimla** | `kcc__kcc_fish_outstanding_amt` @ March 2026: Value dropped to 5.74%: 42.18 (December 2025) -> 2.42 (March 2026)
- [**CRITICAL**] **Sirmaur** | `kcc__kcc_fish_issued_during_quarter_amt` @ March 2026: Value dropped to 8.02%: 4.86 (December 2025) -> 0.39 (March 2026)
- [**CRITICAL**] **Sirmaur** | `kcc__kcc_fish_outstanding_amt` @ March 2026: Value dropped to 0.84%: 117.95 (December 2025) -> 0.99 (March 2026)
- [**CRITICAL**] **Solan** | `credit_deposit_ratio__total_deposit_no` @ March 2026: Value jumped 28.3x: 24,545,955.00 (December 2025) -> 693,649,296.00 (March 2026)
- [**CRITICAL**] **Una** | `shg__savings_linked_amt` @ March 2026: Value dropped to 3.42%: 26.89 (December 2025) -> 0.92 (March 2026)

#### Column Shift (1 issues)

- [**CRITICAL**] **Kullu** | `branch_network` @ March 2026: 1 field pair(s) in category 'branch_network' appear to have swapped values

#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 44 quarter(s): December 2013, March 2014, June 2014, December 2014, March 2015, June 2015, September 2015, December 2015, March 2016, June 2016 ...and 34 more

### Jammu Kashmir


#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 8 quarter(s): December 2022, March 2023, June 2023, June 2024, September 2024, December 2024, June 2025, September 2025

### Jharkhand


#### 10X Jump (803 issues)

- [**CRITICAL**] **Bokaro** | `acp_disbursement_msme__other_msme_no` @ June 2024: Value dropped to 4.62%: 65.00 (March 2024) -> 3.00 (June 2024)
- [**CRITICAL**] **Bokaro** | `pm_svanidhi__picked_up_status_pending_for_sanction` @ September 2023: Value jumped 18.9x: 30.00 (June 2023) -> 567.00 (September 2023)
- [**CRITICAL**] **Bokaro** | `pm_svanidhi__total_sanctioned_but_pending_for_disbursement` @ September 2023: Value jumped 15.6x: 46.00 (June 2023) -> 718.00 (September 2023)
- [**CRITICAL**] **Bokaro** | `pm_svanidhi_p2__returned_by_bank` @ December 2023: Value dropped to 1.08%: 462.00 (June 2023) -> 5.00 (December 2023)
- [**CRITICAL**] **Bokaro** | `pmegp__mm_in_lakh` @ March 2024: Value jumped 32.0x: 6.26 (December 2023) -> 200.58 (March 2024)
- [**CRITICAL**] **Bokaro** | `pmegp__pending_for_mm_disbursement_no_of_prj` @ March 2024: Value jumped 25.3x: 3.00 (December 2023) -> 76.00 (March 2024)
- [**CRITICAL**] **Bokaro** | `pmegp__returned_by_bank_no_of_prj` @ June 2024: Value dropped to 1.12%: 267.00 (March 2024) -> 3.00 (June 2024)
- [**CRITICAL**] **Bokaro** | `pmegp__returned_by_bank_no_of_prj` @ September 2024: Value jumped 20.0x: 3.00 (June 2024) -> 60.00 (September 2024)
- [**CRITICAL**] **Bokaro** | `pmegp__returned_by_bank_no_of_prj` @ September 2025: Value dropped to 4.00%: 225.00 (March 2025) -> 9.00 (September 2025)
- [**CRITICAL**] **Bokaro** | `pmegp__sanctioned_by_bank_no_of_prj` @ June 2024: Value dropped to 7.49%: 187.00 (March 2024) -> 14.00 (June 2024)
- [**CRITICAL**] **Bokaro** | `pmegp__sanctioned_by_bank_no_of_prj` @ June 2025: Value dropped to 0.82%: 122.00 (March 2025) -> 1.00 (June 2025)
- [**CRITICAL**] **Bokaro** | `pmjdy__o_s` @ June 2025: Value jumped 961.5x: 2.02 (March 2025) -> 1,942.28 (June 2025)
- [**CRITICAL**] **Chatra** | `acp_disbursement_agri_p2__agri_infrastructure_target_no` @ June 2025: Value dropped to 1.28%: 156.00 (March 2025) -> 2.00 (June 2025)
- [**CRITICAL**] **Chatra** | `acp_disbursement_non_ps__agriculture_no` @ September 2023: Value dropped to 5.38%: 93.00 (June 2023) -> 5.00 (September 2023)
- [**CRITICAL**] **Chatra** | `acp_disbursement_other_ps__amt` @ June 2025: Value dropped to 9.22%: 315.57 (March 2025) -> 29.11 (June 2025)
- [**CRITICAL**] **Chatra** | `agri_outstanding__agri_infrastructure_no` @ December 2024: Value dropped to 1.57%: 254.00 (September 2024) -> 4.00 (December 2024)
- [**CRITICAL**] **Chatra** | `credit_deposit_ratio__advances` @ September 2024: Value dropped to 3.68%: 146,447.61 (June 2024) -> 5,390.00 (September 2024)
- [**CRITICAL**] **Chatra** | `minority_disbursement__christians_no` @ June 2025: Value dropped to 7.40%: 1,703.00 (March 2025) -> 126.00 (June 2025)
- [**CRITICAL**] **Chatra** | `minority_outstanding__sikhs_no` @ March 2024: Value jumped 2519.7x: 63.00 (December 2023) -> 158,741.00 (March 2024)
- [**CRITICAL**] **Chatra** | `minority_outstanding__sikhs_no` @ June 2024: Value dropped to 0.04%: 158,741.00 (March 2024) -> 64.00 (June 2024)
- [**CRITICAL**] **Chatra** | `minority_outstanding__total_no` @ March 2024: Value jumped 18.5x: 9,079.00 (December 2023) -> 168,021.00 (March 2024)
- [**CRITICAL**] **Chatra** | `minority_outstanding__total_no` @ June 2024: Value dropped to 5.73%: 168,021.00 (March 2024) -> 9,633.00 (June 2024)
- [**CRITICAL**] **Chatra** | `pm_svanidhi_p2__returned_by_bank` @ December 2023: Value dropped to 1.28%: 235.00 (June 2023) -> 3.00 (December 2023)
- [**CRITICAL**] **Chatra** | `pmegp__mm_disbursed_no_of_prj` @ June 2024: Value dropped to 2.70%: 37.00 (March 2024) -> 1.00 (June 2024)
- [**CRITICAL**] **Chatra** | `pmegp__mm_disbursed_no_of_prj` @ March 2025: Value jumped 39.0x: 1.00 (December 2024) -> 39.00 (March 2025)
- [**CRITICAL**] **Chatra** | `pmegp__returned_by_bank_no_of_prj` @ June 2024: Value dropped to 1.38%: 218.00 (March 2024) -> 3.00 (June 2024)
- [**CRITICAL**] **Chatra** | `pmegp__returned_by_bank_no_of_prj` @ September 2024: Value jumped 11.0x: 3.00 (June 2024) -> 33.00 (September 2024)
- [**CRITICAL**] **Chatra** | `pmegp__sanctioned_by_bank_no_of_prj` @ June 2024: Value dropped to 7.61%: 92.00 (March 2024) -> 7.00 (June 2024)
- [**CRITICAL**] **Chatra** | `pmegp__sanctioned_by_bank_no_of_prj` @ June 2025: Value dropped to 2.78%: 36.00 (March 2025) -> 1.00 (June 2025)
- [**CRITICAL**] **Chatra** | `pmjdy__o_s` @ June 2025: Value jumped 2751.1x: 1.27 (March 2025) -> 3,493.94 (June 2025)
- [**CRITICAL**] **Chatra** | `pmjdy__overdraft_under_pmjdy_no_of_acc` @ June 2025: Value jumped 18.6x: 214.00 (March 2025) -> 3,984.00 (June 2025)
- [**CRITICAL**] **Chatra** | `weaker_section_os__loans_to_minority_communities_no` @ March 2024: Value jumped 23.6x: 7,037.00 (December 2023) -> 165,886.00 (March 2024)
- [**CRITICAL**] **Chatra** | `weaker_section_os__loans_to_minority_communities_no` @ September 2024: Value dropped to 3.46%: 165,880.00 (June 2024) -> 5,735.00 (September 2024)
- [**CRITICAL**] **Chatra** | `weaker_section_os__od_under_pmjdy_no` @ June 2025: Value jumped 18.6x: 214.00 (March 2025) -> 3,984.00 (June 2025)
- [**CRITICAL**] **Chatra** | `weaker_section_os__od_under_pmjdy_no` @ September 2025: Value dropped to 5.72%: 3,984.00 (June 2025) -> 228.00 (September 2025)
- [**CRITICAL**] **Deoghar** | `acp_disbursement_agri_p2__agri_infrastructure_target_no` @ June 2024: Value dropped to 0.70%: 12,741.00 (March 2024) -> 89.00 (June 2024)
- [**CRITICAL**] **Deoghar** | `acp_disbursement_msme__other_msme_no` @ June 2024: Value dropped to 5.26%: 19.00 (March 2024) -> 1.00 (June 2024)
- [**CRITICAL**] **Deoghar** | `acp_disbursement_msme__other_msme_no` @ September 2025: Value jumped 60.0x: 1.00 (June 2025) -> 60.00 (September 2025)
- [**CRITICAL**] **Deoghar** | `minority_disbursement__christians_no` @ June 2025: Value dropped to 7.29%: 3,978.00 (March 2025) -> 290.00 (June 2025)
- [**CRITICAL**] **Deoghar** | `minority_outstanding__sikhs_no` @ March 2024: Value jumped 785.0x: 315.00 (December 2023) -> 247,276.00 (March 2024)
- [**CRITICAL**] **Deoghar** | `minority_outstanding__sikhs_no` @ June 2024: Value dropped to 0.13%: 247,276.00 (March 2024) -> 321.00 (June 2024)
- [**CRITICAL**] **Deoghar** | `minority_outstanding__total_no` @ March 2024: Value jumped 10.8x: 26,389.00 (December 2023) -> 284,207.00 (March 2024)
- [**CRITICAL**] **Deoghar** | `pm_svanidhi__picked_up_status_pending_for_sanction` @ September 2023: Value jumped 31.1x: 14.00 (June 2023) -> 435.00 (September 2023)
- [**CRITICAL**] **Deoghar** | `pm_svanidhi__total_sanctioned_but_pending_for_disbursement` @ September 2023: Value jumped 24.5x: 38.00 (June 2023) -> 932.00 (September 2023)
- [**CRITICAL**] **Deoghar** | `pm_svanidhi_p2__returned_by_bank` @ December 2023: Value dropped to 0.49%: 409.00 (June 2023) -> 2.00 (December 2023)
- [**CRITICAL**] **Deoghar** | `pmegp__forwarded_to_bank_no_of_prj` @ June 2024: Value dropped to 9.03%: 598.00 (March 2024) -> 54.00 (June 2024)
- [**CRITICAL**] **Deoghar** | `pmegp__mm_disbursed_no_of_prj` @ June 2024: Value dropped to 6.32%: 95.00 (March 2024) -> 6.00 (June 2024)
- [**CRITICAL**] **Deoghar** | `pmegp__pending_for_mm_disbursement_no_of_prj` @ March 2024: Value jumped 11.0x: 8.00 (December 2023) -> 88.00 (March 2024)
- [**CRITICAL**] **Deoghar** | `pmegp__returned_by_bank_no_of_prj` @ June 2024: Value dropped to 1.20%: 332.00 (March 2024) -> 4.00 (June 2024)
- [**CRITICAL**] **Deoghar** | `pmegp__returned_by_bank_no_of_prj` @ September 2024: Value jumped 13.2x: 4.00 (June 2024) -> 53.00 (September 2024)

*...and 753 more issues of this type (run with --verbose for full output)*


#### Column Shift (8 issues)

- [**CRITICAL**] **Chatra** | `recovery_certificate` @ December 2023: 1 field pair(s) in category 'recovery_certificate' appear to have swapped values
- [**CRITICAL**] **Garhwa** | `msme_outstanding` @ September 2024: 1 field pair(s) in category 'msme_outstanding' appear to have swapped values
- [**CRITICAL**] **Garhwa** | `msme_outstanding` @ December 2024: 1 field pair(s) in category 'msme_outstanding' appear to have swapped values
- [**CRITICAL**] **Garhwa** | `recovery_certificate` @ September 2024: 1 field pair(s) in category 'recovery_certificate' appear to have swapped values
- [**CRITICAL**] **Gumla** | `minority_disbursement` @ June 2025: 1 field pair(s) in category 'minority_disbursement' appear to have swapped values
- [**CRITICAL**] **Jamtara** | `kcc_fishery` @ June 2025: 2 field pair(s) in category 'kcc_fishery' appear to have swapped values
- [**CRITICAL**] **Ranchi** | `sarfaesi` @ March 2025: 1 field pair(s) in category 'sarfaesi' appear to have swapped values
- [**CRITICAL**] **Simdega** | `minority_disbursement` @ September 2023: 2 field pair(s) in category 'minority_disbursement' appear to have swapped values

#### Count Amount Confusion (1 issues)

- [WARNING] **ALL** | `doubling_farmers_income_p2__growth_in_no_of_amount_in_agriculture_infrastructure_no_of_amt` @ ALL: Amount field has small integer values (median=10), may contain counts

#### Duplicate Field (15 issues)

- [WARNING] **ALL** | `education_loan__application_received_during_current_fiscal_no vs education_loan__sanctioned_during_the_year_including_application_received_during_previous_year_n` @ ALL: Fields are 100% identical across 207 data points in category 'education_loan'
- [WARNING] **ALL** | `education_loan__sanctioned_during_the_year_including_application_received_during_previous_year_n vs education_loan__applica_tion_receive_d_during_current_fiscal_no` @ ALL: Fields are 100% identical across 23 data points in category 'education_loan'
- [WARNING] **ALL** | `flc_report__contact_nos vs flc_report__flc_helpline` @ ALL: Fields are 100% identical across 26 data points in category 'flc_report'
- [WARNING] **ALL** | `sc_st_finance__total_a_cs vs sc_st_finance__male_sc_st_a_cs` @ ALL: Fields are 100% identical across 44 data points in category 'sc_st_finance'
- [WARNING] **ALL** | `women_finance__pct_coverage_aug_24 vs women_finance__pct_coverage_for_women_accounts_aug_24` @ ALL: Fields are 100% identical across 20 data points in category 'women_finance'
- [WARNING] **ALL** | `branch_network__branches_as_on_31032025_rural vs branch_network__rural_no_of_br` @ ALL: Fields are 100% identical across 23 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__rural_no_of_br vs branch_network__branches_as_on_30092025_rural` @ ALL: Fields are 100% identical across 23 data points in category 'branch_network'
- [WARNING] **ALL** | `pmfme__tar_q2 vs pmfme__tar_q3` @ ALL: Fields are 100% identical across 44 data points in category 'pmfme'
- [WARNING] **ALL** | `doubling_farmers_income_p2__growth_in_number_of_accounts_against_warehouse_receipts vs doubling_farmers_income_p2__growth_in_number_of_amount_against_warehouse_receiptsamount_in_rs_lacs` @ ALL: Fields are 100% identical across 14 data points in category 'doubling_farmers_income_p2'
- [WARNING] **ALL** | `doubling_farmers_income_p2__growth_in_number_of_accounts_against_warehouse_receipts vs doubling_farmers_income_p2__crop_insurance_growth_in_number_of_claims_received_and_settled` @ ALL: Fields are 100% identical across 12 data points in category 'doubling_farmers_income_p2'
- [WARNING] **ALL** | `doubling_farmers_income_p2__growth_in_number_of_amount_against_warehouse_receiptsamount_in_rs_lacs vs doubling_farmers_income_p2__crop_insurance_growth_in_number_of_claims_received_and_settled` @ ALL: Fields are 100% identical across 12 data points in category 'doubling_farmers_income_p2'
- [WARNING] **ALL** | `doubling_farmers_income_p3__crop_insurance_growth_in_number_of_claims_received_and_settled_ae vs doubling_farmers_income_p3__growth_in_number_of_accounts_against_warehouse_receipts_aj` @ ALL: Fields are 100% identical across 22 data points in category 'doubling_farmers_income_p3'
- [WARNING] **ALL** | `doubling_farmers_income_p3__crop_insurance_growth_in_number_of_claims_received_and_settled_ae vs doubling_farmers_income_p3__growth_in_number_of_amount_against_warehouse_receiptsamount_in_rs_lacs_ak` @ ALL: Fields are 100% identical across 22 data points in category 'doubling_farmers_income_p3'
- [WARNING] **ALL** | `doubling_farmers_income_p3__growth_in_number_of_accounts_against_warehouse_receipts_aj vs doubling_farmers_income_p3__growth_in_number_of_amount_against_warehouse_receiptsamount_in_rs_lacs_ak` @ ALL: Fields are 100% identical across 24 data points in category 'doubling_farmers_income_p3'
- [WARNING] **ALL** | `sui__male_sc_st_a_cs vs sui__total_a_cs` @ ALL: Fields are 100% identical across 88 data points in category 'sui'

#### Outlier (1 issues)

- [info] **Garhwa** | `acp_disbursement_msme__other_msme_no` @ September 2025: Value 8.00 is 3.0 std devs from mean 1.70 (stddev=2.10)

### Karnataka


#### 10X Jump (134 issues)

- [**CRITICAL**] **Bagalkote** | `pmfme__loan_sanctions` @ June 2025: Value dropped to 6.52%: 92.00 (March 2025) -> 6.00 (June 2025)
- [**CRITICAL**] **Ballari** | `pmfme__loan_rejections` @ June 2025: Value dropped to 3.12%: 32.00 (March 2025) -> 1.00 (June 2025)
- [**CRITICAL**] **Ballari** | `pmfme__loans_under_process` @ September 2024: Value jumped 11.0x: 1.00 (June 2024) -> 11.00 (September 2024)
- [**CRITICAL**] **Bengaluru Rural** | `pmfme__loan_sanctions` @ June 2025: Value dropped to 5.00%: 20.00 (March 2025) -> 1.00 (June 2025)
- [**CRITICAL**] **Bengaluru Urban** | `pmfme__loan_rejections` @ June 2025: Value dropped to 3.97%: 126.00 (March 2025) -> 5.00 (June 2025)
- [**CRITICAL**] **Bidar** | `pmfme__loan_rejections` @ June 2025: Value dropped to 9.30%: 129.00 (March 2025) -> 12.00 (June 2025)
- [**CRITICAL**] **Chikkaballapura** | `pmfme__loan_sanctions` @ June 2024: Value dropped to 8.33%: 12.00 (December 2023) -> 1.00 (June 2024)
- [**CRITICAL**] **Chikkaballapura** | `pmfme__loan_sanctions` @ June 2025: Value dropped to 9.09%: 11.00 (March 2025) -> 1.00 (June 2025)
- [**CRITICAL**] **Chikkamagaluru** | `pmfme__loan_rejections` @ March 2025: Value jumped 21.0x: 1.00 (September 2024) -> 21.00 (March 2025)
- [**CRITICAL**] **Chikkamagaluru** | `pmfme__loan_rejections` @ June 2025: Value dropped to 4.76%: 21.00 (March 2025) -> 1.00 (June 2025)
- [**CRITICAL**] **Gadag** | `pmfme__loan_sanctions` @ June 2025: Value dropped to 5.26%: 95.00 (March 2025) -> 5.00 (June 2025)
- [**CRITICAL**] **Hassan** | `pmfme__loan_sanctions` @ June 2024: Value dropped to 8.57%: 70.00 (December 2023) -> 6.00 (June 2024)
- [**CRITICAL**] **Haveri** | `pmfme__loan_sanctions` @ June 2025: Value dropped to 9.92%: 262.00 (March 2025) -> 26.00 (June 2025)
- [**CRITICAL**] **Haveri** | `pmfme__loans_under_process` @ September 2024: Value jumped 14.0x: 1.00 (June 2024) -> 14.00 (September 2024)
- [**CRITICAL**] **Koppal** | `pmfme__loan_rejections` @ June 2025: Value dropped to 3.85%: 78.00 (March 2025) -> 3.00 (June 2025)
- [**CRITICAL**] **Mandya** | `pmfme__loan_rejections` @ March 2025: Value jumped 11.5x: 2.00 (September 2024) -> 23.00 (March 2025)
- [**CRITICAL**] **Mysuru** | `pmfme__loan_rejections` @ June 2024: Value dropped to 5.00%: 20.00 (December 2023) -> 1.00 (June 2024)
- [**CRITICAL**] **Mysuru** | `pmfme__loan_rejections` @ March 2025: Value jumped 52.0x: 1.00 (September 2024) -> 52.00 (March 2025)
- [**CRITICAL**] **Mysuru** | `pmfme__loan_rejections` @ June 2025: Value dropped to 9.62%: 52.00 (March 2025) -> 5.00 (June 2025)
- [**CRITICAL**] **Raichur** | `pmfme__loan_rejections` @ June 2024: Value dropped to 2.63%: 38.00 (December 2023) -> 1.00 (June 2024)
- [**CRITICAL**] **Ramanagara** | `pmfme__loan_sanctions` @ June 2025: Value dropped to 8.70%: 23.00 (March 2025) -> 2.00 (June 2025)
- [**CRITICAL**] **Shivamogga** | `pmfme__loan_rejections` @ June 2025: Value dropped to 6.82%: 44.00 (March 2025) -> 3.00 (June 2025)
- [**CRITICAL**] **Tumakuru** | `pmfme__loan_rejections` @ June 2024: Value dropped to 3.51%: 57.00 (December 2023) -> 2.00 (June 2024)
- [**CRITICAL**] **Tumakuru** | `pmfme__loans_under_process` @ June 2024: Value dropped to 7.14%: 14.00 (December 2023) -> 1.00 (June 2024)
- [**CRITICAL**] **Tumakuru** | `pmfme__loans_under_process` @ September 2024: Value jumped 43.0x: 1.00 (June 2024) -> 43.00 (September 2024)
- [**CRITICAL**] **Udupi** | `pmfme__loan_sanctions` @ June 2025: Value dropped to 7.50%: 160.00 (March 2025) -> 12.00 (June 2025)
- [**CRITICAL**] **Uttara Kannada** | `pmfme__loan_sanctions` @ June 2024: Value dropped to 7.14%: 56.00 (December 2023) -> 4.00 (June 2024)
- [**CRITICAL**] **Vijayapura** | `pmfme__loan_sanctions` @ June 2025: Value dropped to 8.33%: 120.00 (March 2025) -> 10.00 (June 2025)
- [**CRITICAL**] **Yadgir** | `pmfme__loan_rejections` @ June 2025: Value dropped to 2.78%: 36.00 (March 2025) -> 1.00 (June 2025)
- [**CRITICAL**] **Yadgir** | `pmfme__loan_sanctions` @ June 2025: Value dropped to 8.82%: 34.00 (March 2025) -> 3.00 (June 2025)
- [**CRITICAL**] **Bagalkote** | `acp_target_achievement__achivement` @ December 2024: Value jumped 14.8x: 15.94 (June 2024) -> 236.03 (December 2024)
- [**CRITICAL**] **Bagalkote** | `acp_target_achievement__achivement` @ March 2025: Value jumped 54.2x: 236.03 (December 2024) -> 12,787.40 (March 2025)
- [**CRITICAL**] **Bagalkote** | `acp_target_achievement__target` @ September 2024: Value jumped 225.2x: 54.83 (June 2024) -> 12,346.32 (September 2024)
- [**CRITICAL**] **Bagalkote** | `pmfme__loan_disbursed` @ June 2025: Value dropped to 3.95%: 76.00 (March 2025) -> 3.00 (June 2025)
- [**CRITICAL**] **Ballari** | `acp_target_achievement__achivement` @ December 2024: Value jumped 3422.0x: 0.20 (June 2024) -> 684.41 (December 2024)
- [**CRITICAL**] **Ballari** | `acp_target_achievement__achivement` @ March 2025: Value jumped 16.0x: 684.41 (December 2024) -> 10,924.45 (March 2025)
- [**CRITICAL**] **Ballari** | `acp_target_achievement__target` @ September 2024: Value jumped 82394.5x: 0.15 (June 2024) -> 12,359.17 (September 2024)
- [**CRITICAL**] **Ballari** | `pmegp__131` @ December 2024: Value dropped to 2.59%: 193.00 (June 2024) -> 5.00 (December 2024)
- [**CRITICAL**] **Bengaluru Rural** | `acp_target_achievement__achivement` @ December 2024: Value jumped 9211.2x: 0.04 (June 2024) -> 368.45 (December 2024)
- [**CRITICAL**] **Bengaluru Rural** | `acp_target_achievement__achivement` @ March 2025: Value jumped 33.0x: 368.45 (December 2024) -> 12,160.22 (March 2025)
- [**CRITICAL**] **Bengaluru Rural** | `acp_target_achievement__target` @ September 2024: Value jumped 1036867.0x: 0.01 (June 2024) -> 10,368.67 (September 2024)
- [**CRITICAL**] **Bengaluru Rural** | `pmfme__loan_disbursed` @ June 2025: Value dropped to 6.67%: 15.00 (March 2025) -> 1.00 (June 2025)
- [**CRITICAL**] **Bengaluru Urban** | `acp_target_achievement__achivement` @ December 2024: Value jumped 9562.4x: 0.66 (June 2024) -> 6,311.20 (December 2024)
- [**CRITICAL**] **Bengaluru Urban** | `acp_target_achievement__achivement` @ March 2025: Value jumped 105.9x: 6,311.20 (December 2024) -> 668,492.97 (March 2025)
- [**CRITICAL**] **Bengaluru Urban** | `acp_target_achievement__target` @ September 2024: Value jumped 23601.1x: 29.29 (June 2024) -> 691,277.27 (September 2024)
- [**CRITICAL**] **Bengaluru Urban** | `acp_target_achievement__target` @ December 2024: Value dropped to 3.15%: 691,277.27 (September 2024) -> 21,791.80 (December 2024)
- [**CRITICAL**] **Bengaluru Urban** | `acp_target_achievement__target` @ March 2025: Value jumped 31.7x: 21,791.80 (December 2024) -> 691,277.00 (March 2025)
- [**CRITICAL**] **Bidar** | `acp_target_achievement__achivement` @ March 2025: Value jumped 79.6x: 72.22 (December 2024) -> 5,748.74 (March 2025)
- [**CRITICAL**] **Bidar** | `pmegp__131` @ December 2024: Value dropped to 2.05%: 195.00 (June 2024) -> 4.00 (December 2024)
- [**CRITICAL**] **Bidar** | `pmfme__loan_disbursed` @ June 2025: Value dropped to 6.90%: 29.00 (March 2025) -> 2.00 (June 2025)

*...and 84 more issues of this type (run with --verbose for full output)*


#### Column Shift (1 issues)

- [**CRITICAL**] **Bagalkote** | `pmfme` @ June 2024: 1 field pair(s) in category 'pmfme' appear to have swapped values

#### Duplicate Field (1 issues)

- [WARNING] **ALL** | `deaf__axis vs deaf__idbi` @ ALL: Fields are 93% identical across 27 data points in category 'deaf'

#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 2 quarter(s): September 2025, December 2025

### Kerala


#### 10X Jump (94 issues)

- [**CRITICAL**] **Kollam** | `credit_deposit_ratio__deposit` @ January 2013: Value jumped 10.6x: 1,280,845.00 (September 2012) -> 13,553,313.00 (January 2013)
- [**CRITICAL**] **Alappuzha** | `crop_loan__achievement` @ June 2023: Value dropped to 7.91%: 77,161,226.00 (March 2023) -> 6,105,962.00 (June 2023)
- [**CRITICAL**] **Alappuzha** | `crop_loan__achievement` @ June 2025: Value dropped to 0.00%: 82,587,416.00 (December 2024) -> 22.99 (June 2025)
- [**CRITICAL**] **Alappuzha** | `crop_loan__target` @ June 2023: Value dropped to 9.96%: 60,500,000.00 (March 2023) -> 6,027,800.00 (June 2023)
- [**CRITICAL**] **Alappuzha** | `crop_loan__target` @ September 2023: Value jumped 10.9x: 6,027,800.00 (June 2023) -> 65,800,000.00 (September 2023)
- [**CRITICAL**] **Alappuzha** | `rseti__sc` @ June 2024: Value dropped to 0.83%: 121.00 (March 2024) -> 1.00 (June 2024)
- [**CRITICAL**] **Alappuzha** | `rseti__sc` @ September 2024: Value jumped 27.0x: 1.00 (June 2024) -> 27.00 (September 2024)
- [**CRITICAL**] **Ernakulam** | `crop_loan__ach` @ June 2023: Value dropped to 5.72%: 157.00 (March 2023) -> 8.98 (June 2023)
- [**CRITICAL**] **Ernakulam** | `crop_loan__achievement` @ June 2023: Value dropped to 5.74%: 135,366,375.00 (March 2023) -> 7,772,559.00 (June 2023)
- [**CRITICAL**] **Ernakulam** | `crop_loan__achievement` @ June 2025: Value dropped to 0.00%: 149,904,219.00 (December 2024) -> 25.27 (June 2025)
- [**CRITICAL**] **Ernakulam** | `rseti__bpl` @ June 2021: Value dropped to 7.22%: 194.00 (March 2021) -> 14.00 (June 2021)
- [**CRITICAL**] **Ernakulam** | `rseti__bpl` @ December 2021: Value jumped 11.6x: 14.00 (September 2021) -> 163.00 (December 2021)
- [**CRITICAL**] **Ernakulam** | `rseti__sc` @ June 2021: Value dropped to 3.39%: 59.00 (March 2021) -> 2.00 (June 2021)
- [**CRITICAL**] **Ernakulam** | `rseti__sc` @ December 2021: Value jumped 20.0x: 2.00 (September 2021) -> 40.00 (December 2021)
- [**CRITICAL**] **Ernakulam** | `rseti__sc` @ June 2024: Value dropped to 7.31%: 342.00 (March 2024) -> 25.00 (June 2024)
- [**CRITICAL**] **Ernakulam** | `rseti__st` @ June 2024: Value dropped to 6.67%: 15.00 (March 2024) -> 1.00 (June 2024)
- [**CRITICAL**] **Ernakulam** | `rseti__women` @ June 2021: Value dropped to 4.29%: 303.00 (March 2021) -> 13.00 (June 2021)
- [**CRITICAL**] **Ernakulam** | `rseti__women` @ December 2021: Value jumped 14.5x: 13.00 (September 2021) -> 189.00 (December 2021)
- [**CRITICAL**] **Idukki** | `crop_loan__achievement` @ June 2023: Value dropped to 9.09%: 47,374,021.00 (March 2023) -> 4,307,638.00 (June 2023)
- [**CRITICAL**] **Idukki** | `crop_loan__achievement` @ June 2025: Value dropped to 0.00%: 50,539,945.00 (December 2024) -> 24.00 (June 2025)
- [**CRITICAL**] **Idukki** | `rseti__sc` @ December 2021: Value jumped 20.0x: 1.00 (September 2021) -> 20.00 (December 2021)
- [**CRITICAL**] **Idukki** | `rseti__st` @ June 2025: Value dropped to 9.09%: 88.00 (March 2025) -> 8.00 (June 2025)
- [**CRITICAL**] **Idukki** | `rseti__women` @ March 2021: Value jumped 12.3x: 20.00 (December 2020) -> 247.00 (March 2021)
- [**CRITICAL**] **Kannur** | `crop_loan__achievement` @ June 2023: Value dropped to 2.92%: 90,019,706.00 (March 2023) -> 2,632,042.00 (June 2023)
- [**CRITICAL**] **Kannur** | `crop_loan__achievement` @ September 2023: Value jumped 17.6x: 2,632,042.00 (June 2023) -> 46,208,861.00 (September 2023)
- [**CRITICAL**] **Kannur** | `crop_loan__achievement` @ June 2025: Value dropped to 0.00%: 90,417,787.00 (December 2024) -> 22.54 (June 2025)
- [**CRITICAL**] **Kannur** | `crop_loan__target` @ June 2023: Value dropped to 2.39%: 56,594,642.00 (March 2023) -> 1,350,600.00 (June 2023)
- [**CRITICAL**] **Kannur** | `crop_loan__target` @ September 2023: Value jumped 58.4x: 1,350,600.00 (June 2023) -> 78,873,700.00 (September 2023)
- [**CRITICAL**] **Kannur** | `rseti__bpl` @ June 2021: Value dropped to 7.36%: 326.00 (March 2021) -> 24.00 (June 2021)
- [**CRITICAL**] **Kannur** | `rseti__st` @ June 2024: Value dropped to 9.38%: 64.00 (March 2024) -> 6.00 (June 2024)
- [**CRITICAL**] **Kannur** | `rseti__women` @ March 2021: Value jumped 11.1x: 17.00 (December 2020) -> 188.00 (March 2021)
- [**CRITICAL**] **Kollam** | `crop_loan__achievement` @ June 2023: Value dropped to 5.46%: 99,606,837.00 (March 2023) -> 5,438,436.00 (June 2023)
- [**CRITICAL**] **Kollam** | `crop_loan__achievement` @ June 2025: Value dropped to 0.00%: 100,732,497.00 (December 2024) -> 24.97 (June 2025)
- [**CRITICAL**] **Kollam** | `rseti__bpl` @ June 2021: Value dropped to 6.73%: 312.00 (March 2021) -> 21.00 (June 2021)
- [**CRITICAL**] **Kollam** | `rseti__sc` @ June 2021: Value dropped to 3.12%: 64.00 (March 2021) -> 2.00 (June 2021)
- [**CRITICAL**] **Kollam** | `rseti__women` @ June 2021: Value dropped to 6.97%: 330.00 (March 2021) -> 23.00 (June 2021)
- [**CRITICAL**] **Kottayam** | `crop_loan__ach` @ June 2021: Value dropped to 9.86%: 142.00 (March 2021) -> 14.00 (June 2021)
- [**CRITICAL**] **Kottayam** | `crop_loan__achievement` @ June 2021: Value dropped to 9.99%: 95,433,003.00 (March 2021) -> 9,536,624.00 (June 2021)
- [**CRITICAL**] **Kottayam** | `crop_loan__achievement` @ June 2023: Value dropped to 5.50%: 92,677,427.00 (March 2023) -> 5,093,900.00 (June 2023)
- [**CRITICAL**] **Kottayam** | `crop_loan__achievement` @ June 2025: Value dropped to 0.00%: 85,297,220.00 (December 2024) -> 25.47 (June 2025)
- [**CRITICAL**] **Kottayam** | `crop_loan__target` @ June 2023: Value dropped to 2.91%: 66,600,000.00 (March 2023) -> 1,940,000.00 (June 2023)
- [**CRITICAL**] **Kottayam** | `crop_loan__target` @ September 2023: Value jumped 44.5x: 1,940,000.00 (June 2023) -> 86,250,000.00 (September 2023)
- [**CRITICAL**] **Kottayam** | `rseti__sc` @ June 2021: Value dropped to 8.06%: 62.00 (March 2021) -> 5.00 (June 2021)
- [**CRITICAL**] **Kottayam** | `rseti__st` @ June 2025: Value dropped to 8.70%: 23.00 (March 2025) -> 2.00 (June 2025)
- [**CRITICAL**] **Kottayam** | `rseti__women` @ June 2022: Value dropped to 7.06%: 510.00 (March 2022) -> 36.00 (June 2022)
- [**CRITICAL**] **Kozhikode** | `crop_loan__achievement` @ June 2023: Value dropped to 4.20%: 98,009,615.00 (March 2023) -> 4,114,272.00 (June 2023)
- [**CRITICAL**] **Kozhikode** | `crop_loan__achievement` @ September 2023: Value jumped 20.1x: 4,114,272.00 (June 2023) -> 82,894,682.00 (September 2023)
- [**CRITICAL**] **Kozhikode** | `crop_loan__achievement` @ June 2025: Value dropped to 0.00%: 101,813,001.00 (December 2024) -> 24.20 (June 2025)
- [**CRITICAL**] **Kozhikode** | `crop_loan__target` @ June 2023: Value dropped to 2.08%: 69,591,860.00 (March 2023) -> 1,444,524.00 (June 2023)
- [**CRITICAL**] **Kozhikode** | `crop_loan__target` @ September 2023: Value jumped 68.8x: 1,444,524.00 (June 2023) -> 99,453,814.00 (September 2023)

*...and 44 more issues of this type (run with --verbose for full output)*


#### Missing District (5 issues)

- [WARNING] **Kannur** | `-` @ March 2013: District missing from this period but present in adjacent periods
- [WARNING] **Malappuram** | `-` @ March 2013: District missing from this period but present in adjacent periods
- [WARNING] **Palakkad** | `-` @ March 2013: District missing from this period but present in adjacent periods
- [WARNING] **Thrissur** | `-` @ March 2013: District missing from this period but present in adjacent periods
- [WARNING] **Wayanad** | `-` @ March 2013: District missing from this period but present in adjacent periods

#### Outlier (10 issues)

- [info] **Ernakulam** | `rseti__bpl` @ March 2024: Value 1,463.00 is 3.3 std devs from mean 361.39 (stddev=332.52)
- [info] **Ernakulam** | `rseti__sc` @ March 2024: Value 342.00 is 3.5 std devs from mean 79.09 (stddev=74.38)
- [info] **Ernakulam** | `rseti__st` @ March 2024: Value 15.00 is 3.4 std devs from mean 2.48 (stddev=3.65)
- [info] **Ernakulam** | `rseti__women` @ March 2024: Value 1,596.00 is 3.4 std devs from mean 403.87 (stddev=353.28)
- [info] **Kannur** | `acp_achievement__target` @ June 2025: Value 250,022,199.00 is 3.0 std devs from mean 203,269,449.29 (stddev=15,410,403.10)
- [info] **Kannur** | `acp_achievement__target` @ September 2025: Value 250,022,199.00 is 3.0 std devs from mean 203,269,449.29 (stddev=15,410,403.10)
- [info] **Kannur** | `rseti__st` @ March 2024: Value 64.00 is 3.4 std devs from mean 13.70 (stddev=14.74)
- [info] **Kozhikode** | `rseti__st` @ March 2024: Value 36.00 is 3.4 std devs from mean 4.83 (stddev=9.09)
- [info] **Thrissur** | `rseti__st` @ March 2025: Value 62.00 is 3.9 std devs from mean 7.73 (stddev=13.81)
- [info] **Wayanad** | `crop_loan__target` @ June 2022: Value 88,850,000.00 is 3.2 std devs from mean 41,180,957.14 (stddev=15,128,149.85)

#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 32 quarter(s): June 2011, December 2011, March 2012, June 2012, December 2012, June 2013, December 2013, March 2014, June 2014, September 2014 ...and 22 more

### Madhya Pradesh


#### Outlier (6 issues)

- [info] **Barwani** | `credit_deposit_ratio__cd_ratio` @ December 2021: Value 135.20 is 3.0 std devs from mean 115.52 (stddev=6.51)
- [info] **Burhanpur** | `credit_deposit_ratio__cd_ratio` @ December 2021: Value 106.69 is 3.6 std devs from mean 86.33 (stddev=5.62)
- [info] **East Nimar** | `credit_deposit_ratio__cd_ratio` @ December 2021: Value 143.63 is 3.3 std devs from mean 112.16 (stddev=9.61)
- [info] **Khargone** | `credit_deposit_ratio__cd_ratio` @ December 2016: Value 76.90 is 3.3 std devs from mean 129.19 (stddev=16.00)
- [info] **Shajapur** | `credit_deposit_ratio__cd_ratio` @ March 2017: Value 120.75 is 3.2 std devs from mean 176.76 (stddev=17.40)
- [info] **Ujjain** | `credit_deposit_ratio__cd_ratio` @ March 2017: Value 66.93 is 3.1 std devs from mean 106.70 (stddev=12.93)

#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 22 quarter(s): June 2017, September 2017, December 2017, March 2018, June 2018, September 2018, December 2018, March 2019, June 2019, September 2019 ...and 12 more

### Maharashtra


#### 10X Jump (129 issues)

- [**CRITICAL**] **Ahmednagar** | `apamvm__apamvm_pending` @ December 2025: Value dropped to 5.70%: 3,000.00 (September 2025) -> 171.00 (December 2025)
- [**CRITICAL**] **Ahmednagar** | `apamvm__apamvm_rejected` @ December 2025: Value dropped to 8.53%: 375.00 (September 2025) -> 32.00 (December 2025)
- [**CRITICAL**] **Ahmednagar** | `apy__apy_cumulative` @ December 2025: Value dropped to 6.04%: 234,587.00 (September 2025) -> 14,161.00 (December 2025)
- [**CRITICAL**] **Ahmednagar** | `nwr__nwr_os_amt` @ September 2025: Value jumped 34.3x: 1,316.96 (June 2025) -> 45,200.00 (September 2025)
- [**CRITICAL**] **Akola** | `nwr__nwr_os_amt` @ September 2025: Value jumped 77.6x: 10.31 (June 2025) -> 800.00 (September 2025)
- [**CRITICAL**] **Akola** | `pmjjby__pmjjby_qoq_increase` @ December 2025: Value dropped to 2.67%: 599,000.00 (September 2025) -> 16,000.00 (December 2025)
- [**CRITICAL**] **Amravati** | `apamvm__apamvm_pending` @ December 2025: Value dropped to 4.33%: 300.00 (September 2025) -> 13.00 (December 2025)
- [**CRITICAL**] **Amravati** | `nwr__nwr_os_amt` @ September 2025: Value jumped 54.5x: 12.84 (June 2025) -> 700.00 (September 2025)
- [**CRITICAL**] **Aurangabad** | `apamvm__apamvm_pending` @ December 2025: Value dropped to 0.18%: 5,000.00 (September 2025) -> 9.00 (December 2025)
- [**CRITICAL**] **Beed** | `agriculture_npa__agri_npa_amt` @ September 2025: Value dropped to 6.83%: 146,400.00 (June 2025) -> 10,000.00 (September 2025)
- [**CRITICAL**] **Beed** | `nwr__nwr_disb_amt` @ September 2025: Value jumped 52.6x: 1.90 (June 2025) -> 100.00 (September 2025)
- [**CRITICAL**] **Bhandara** | `agriculture_npa__agri_npa_amt` @ September 2025: Value jumped 14.8x: 9,900.00 (June 2025) -> 146,800.00 (September 2025)
- [**CRITICAL**] **Bhandara** | `apamvm__apamvm_pending` @ December 2025: Value dropped to 5.67%: 300.00 (September 2025) -> 17.00 (December 2025)
- [**CRITICAL**] **Buldhana** | `apamvm__apamvm_pending` @ December 2025: Value dropped to 1.93%: 1,500.00 (September 2025) -> 29.00 (December 2025)
- [**CRITICAL**] **Buldhana** | `apamvm__apamvm_rejected` @ December 2025: Value dropped to 6.38%: 47.00 (September 2025) -> 3.00 (December 2025)
- [**CRITICAL**] **Buldhana** | `nwr__nwr_os_amt` @ September 2025: Value jumped 48333.3x: 0.06 (June 2025) -> 2,900.00 (September 2025)
- [**CRITICAL**] **Buldhana** | `pmjjby__pmjjby_qoq_increase` @ December 2025: Value dropped to 6.88%: 378,000.00 (September 2025) -> 26,000.00 (December 2025)
- [**CRITICAL**] **Chandrapur** | `apamvm__apamvm_pending` @ December 2025: Value dropped to 6.67%: 300.00 (September 2025) -> 20.00 (December 2025)
- [**CRITICAL**] **Chandrapur** | `nwr__nwr_os_amt` @ September 2025: Value jumped 17.4x: 11.52 (June 2025) -> 200.00 (September 2025)
- [**CRITICAL**] **Dhule** | `apamvm__apamvm_pending` @ December 2025: Value dropped to 0.80%: 500.00 (September 2025) -> 4.00 (December 2025)
- [**CRITICAL**] **Dhule** | `apamvm__apamvm_rejected` @ December 2025: Value dropped to 3.12%: 32.00 (September 2025) -> 1.00 (December 2025)
- [**CRITICAL**] **Dhule** | `nwr__nwr_os_amt` @ September 2025: Value jumped 66.5x: 7.52 (June 2025) -> 500.00 (September 2025)
- [**CRITICAL**] **Hingoli** | `nwr__nwr_disb_amt` @ September 2025: Value jumped 62.1x: 101.43 (June 2025) -> 6,300.00 (September 2025)
- [**CRITICAL**] **Hingoli** | `nwr__nwr_os_accounts` @ September 2025: Value dropped to 1.92%: 104.00 (June 2025) -> 2.00 (September 2025)
- [**CRITICAL**] **Hingoli** | `nwr__nwr_os_amt` @ September 2025: Value jumped 21.9x: 430.05 (June 2025) -> 9,400.00 (September 2025)
- [**CRITICAL**] **Hingoli** | `pmjjby__pmjjby_qoq_increase` @ December 2025: Value dropped to 5.00%: 220,000.00 (September 2025) -> 11,000.00 (December 2025)
- [**CRITICAL**] **Hingoli** | `shg__shg_credit_linked_amt_fy` @ December 2025: Value jumped 41.2x: 4,809.00 (September 2025) -> 198,000.00 (December 2025)
- [**CRITICAL**] **Hingoli** | `shg__shg_credit_linked_amt_quarter` @ December 2025: Value jumped 20.4x: 3,070.00 (September 2025) -> 62,700.00 (December 2025)
- [**CRITICAL**] **Hingoli** | `shg__shg_credit_linked_no_fy` @ December 2025: Value dropped to 0.15%: 1,362.00 (September 2025) -> 2.00 (December 2025)
- [**CRITICAL**] **Hingoli** | `shg__shg_credit_linked_no_quarter` @ December 2025: Value dropped to 0.11%: 878.00 (September 2025) -> 1.00 (December 2025)
- [**CRITICAL**] **Hingoli** | `shg__shg_savings_linked_no_fy` @ December 2025: Value dropped to 4.60%: 543.00 (September 2025) -> 25.00 (December 2025)
- [**CRITICAL**] **Jalgaon** | `apamvm__apamvm_pending` @ December 2025: Value dropped to 1.40%: 500.00 (September 2025) -> 7.00 (December 2025)
- [**CRITICAL**] **Jalgaon** | `apamvm__apamvm_rejected` @ September 2025: Value jumped 13.0x: 5.00 (June 2025) -> 65.00 (September 2025)
- [**CRITICAL**] **Jalgaon** | `apamvm__apamvm_rejected` @ December 2025: Value dropped to 1.54%: 65.00 (September 2025) -> 1.00 (December 2025)
- [**CRITICAL**] **Jalgaon** | `apy__apy_cumulative` @ December 2025: Value dropped to 5.73%: 175,610.00 (September 2025) -> 10,064.00 (December 2025)
- [**CRITICAL**] **Jalgaon** | `shg__shg_credit_linked_amt_fy` @ December 2025: Value jumped 18.0x: 19,807.00 (September 2025) -> 356,500.00 (December 2025)
- [**CRITICAL**] **Jalgaon** | `shg__shg_credit_linked_no_fy` @ December 2025: Value dropped to 0.06%: 5,269.00 (September 2025) -> 3.00 (December 2025)
- [**CRITICAL**] **Jalgaon** | `shg__shg_credit_linked_no_quarter` @ December 2025: Value dropped to 0.06%: 3,239.00 (September 2025) -> 2.00 (December 2025)
- [**CRITICAL**] **Jalgaon** | `shg__shg_savings_linked_amt_fy` @ December 2025: Value jumped 217.4x: 638.00 (September 2025) -> 138,700.00 (December 2025)
- [**CRITICAL**] **Jalgaon** | `shg__shg_savings_linked_amt_quarter` @ December 2025: Value jumped 81.3x: 572.00 (September 2025) -> 46,500.00 (December 2025)
- [**CRITICAL**] **Jalgaon** | `shg__shg_savings_linked_no_fy` @ December 2025: Value dropped to 2.67%: 1,910.00 (September 2025) -> 51.00 (December 2025)
- [**CRITICAL**] **Jalna** | `apamvm__apamvm_pending` @ December 2025: Value dropped to 0.72%: 2,500.00 (September 2025) -> 18.00 (December 2025)
- [**CRITICAL**] **Kolhapur** | `apamvm__apamvm_pending` @ December 2025: Value dropped to 6.10%: 4,000.00 (September 2025) -> 244.00 (December 2025)
- [**CRITICAL**] **Kolhapur** | `apy__apy_cumulative` @ December 2025: Value dropped to 9.71%: 186,201.00 (September 2025) -> 18,074.00 (December 2025)
- [**CRITICAL**] **Latur** | `apamvm__apamvm_pending` @ December 2025: Value dropped to 4.00%: 1,000.00 (September 2025) -> 40.00 (December 2025)
- [**CRITICAL**] **Latur** | `apamvm__apamvm_rejected` @ December 2025: Value dropped to 0.67%: 149.00 (September 2025) -> 1.00 (December 2025)
- [**CRITICAL**] **Latur** | `nwr__nwr_os_accounts` @ September 2025: Value dropped to 8.57%: 35.00 (June 2025) -> 3.00 (September 2025)
- [**CRITICAL**] **Latur** | `pmjjby__pmjjby_qoq_increase` @ December 2025: Value dropped to 7.49%: 427,000.00 (September 2025) -> 32,000.00 (December 2025)
- [**CRITICAL**] **Latur** | `shg__shg_credit_linked_amt_fy` @ December 2025: Value jumped 36.4x: 11,361.00 (September 2025) -> 413,300.00 (December 2025)
- [**CRITICAL**] **Latur** | `shg__shg_credit_linked_amt_quarter` @ December 2025: Value jumped 19.2x: 7,112.00 (September 2025) -> 136,200.00 (December 2025)

*...and 79 more issues of this type (run with --verbose for full output)*


### Manipur


#### 10X Jump (2880 issues)

- [**CRITICAL**] **Bishnupur** | `education_loan__kcc` @ December 2016: Value dropped to 2.25%: 8,900.00 (December 2015) -> 200.00 (December 2016)
- [**CRITICAL**] **Imphal East** | `acp_disbursement_other_ps__housing_loan` @ June 2017: Value jumped 10.7x: 150.00 (March 2017) -> 1,600.00 (June 2017)
- [**CRITICAL**] **Tamenglong** | `education_loan__kcc` @ December 2016: Value dropped to 9.68%: 6,200.00 (December 2015) -> 600.00 (December 2016)
- [**CRITICAL**] **Churachandpur** | `acp_disbursement_other_ps__social_infrastructure` @ June 2020: Value dropped to 0.78%: 128.00 (March 2018) -> 1.00 (June 2020)
- [**CRITICAL**] **Imphal East** | `acp_disbursement_other_ps__social_infrastructure` @ June 2020: Value jumped 61.6x: 9.00 (March 2018) -> 554.00 (June 2020)
- [**CRITICAL**] **Imphal West** | `acp_disbursement_other_ps__renewable_energy_no` @ June 2023: Value dropped to 0.43%: 235.00 (March 2018) -> 1.00 (June 2023)
- [**CRITICAL**] **Imphal West** | `acp_disbursement_other_ps__renewable_energy_no` @ June 2024: Value jumped 334.5x: 2.00 (March 2024) -> 669.00 (June 2024)
- [**CRITICAL**] **Imphal West** | `acp_disbursement_other_ps__social_infrastructure` @ June 2020: Value dropped to 1.07%: 280.00 (March 2018) -> 3.00 (June 2020)
- [**CRITICAL**] **Pherzawl** | `credit_deposit_ratio__total_deposit` @ June 2023: Value dropped to 2.00%: 123.28 (March 2023) -> 2.47 (June 2023)
- [**CRITICAL**] **Senapati** | `acp_disbursement_other_ps__social_infrastructure` @ June 2020: Value dropped to 1.25%: 160.00 (March 2018) -> 2.00 (June 2020)
- [**CRITICAL**] **Bishnupur** | `uncategorized__agri_infrastructure` @ March 2023: Value dropped to 0.50%: 199.70 (March 2020) -> 1.00 (March 2023)
- [**CRITICAL**] **Bishnupur** | `uncategorized__education` @ March 2020: Value jumped 41.6x: 1.01 (June 2019) -> 41.97 (March 2020)
- [**CRITICAL**] **Bishnupur** | `uncategorized__msm_e_working` @ March 2020: Value jumped 27.5x: 1.57 (June 2019) -> 43.12 (March 2020)
- [**CRITICAL**] **Chandel** | `branch_network__bc_total` @ September 2020: Value dropped to 7.69%: 65.00 (June 2020) -> 5.00 (September 2020)
- [**CRITICAL**] **Chandel** | `social_security__pmjdy_no` @ December 2019: Value jumped 64.4x: 163.00 (September 2019) -> 10,497.00 (December 2019)
- [**CRITICAL**] **Chandel** | `social_security__pmsby_no` @ December 2019: Value jumped 13.2x: 9.00 (September 2019) -> 119.00 (December 2019)
- [**CRITICAL**] **Chandel** | `uncategorized__services_total` @ March 2020: Value jumped 30.1x: 6.64 (June 2019) -> 199.64 (March 2020)
- [**CRITICAL**] **Churachandpur** | `social_security__pmjdy_no` @ December 2019: Value jumped 12.1x: 3,362.00 (September 2019) -> 40,603.00 (December 2019)
- [**CRITICAL**] **Churachandpur** | `social_security__pmjjby_no` @ December 2019: Value dropped to 0.91%: 5,061.00 (September 2019) -> 46.00 (December 2019)
- [**CRITICAL**] **Churachandpur** | `social_security__pmsby_no` @ December 2019: Value dropped to 8.13%: 4,487.00 (September 2019) -> 365.00 (December 2019)
- [**CRITICAL**] **Imphal East** | `branch_network__urban_br` @ September 2019: Value dropped to 7.14%: 14.00 (June 2019) -> 1.00 (September 2019)
- [**CRITICAL**] **Imphal East** | `social_security__pmjdy_no` @ December 2019: Value jumped 12.4x: 3,001.00 (September 2019) -> 37,172.00 (December 2019)
- [**CRITICAL**] **Imphal East** | `uncategorized__anciliary_activities` @ March 2020: Value jumped 23.0x: 33.59 (June 2019) -> 773.39 (March 2020)
- [**CRITICAL**] **Imphal East** | `uncategorized__animal_husbandry` @ March 2020: Value jumped 18.4x: 21.10 (June 2019) -> 388.87 (March 2020)
- [**CRITICAL**] **Imphal East** | `uncategorized__education` @ March 2020: Value jumped 22.7x: 7.38 (June 2019) -> 167.41 (March 2020)
- [**CRITICAL**] **Imphal East** | `uncategorized__msme_term` @ March 2020: Value jumped 13.7x: 560.44 (June 2019) -> 7,668.28 (March 2020)
- [**CRITICAL**] **Imphal East** | `uncategorized__msme_total` @ March 2020: Value jumped 13.1x: 625.05 (June 2019) -> 8,211.97 (March 2020)
- [**CRITICAL**] **Imphal East** | `uncategorized__service_others` @ March 2020: Value jumped 53.1x: 2.99 (June 2019) -> 158.69 (March 2020)
- [**CRITICAL**] **Imphal West** | `branch_network__urban_br` @ September 2019: Value dropped to 8.93%: 56.00 (June 2019) -> 5.00 (September 2019)
- [**CRITICAL**] **Imphal West** | `kcc__current_year_limit_sanctioned` @ March 2020: Value jumped 10.5x: 373.81 (December 2019) -> 3,917.91 (March 2020)
- [**CRITICAL**] **Imphal West** | `uncategorized__agri_infrastructure` @ March 2023: Value jumped 12.3x: 4.40 (March 2020) -> 54.00 (March 2023)
- [**CRITICAL**] **Imphal West** | `uncategorized__education` @ March 2020: Value jumped 16.7x: 97.62 (June 2019) -> 1,633.41 (March 2020)
- [**CRITICAL**] **Imphal West** | `uncategorized__service_others` @ March 2020: Value dropped to 5.64%: 124.22 (June 2019) -> 7.00 (March 2020)
- [**CRITICAL**] **Jiribam** | `branch_network__bc_total` @ March 2022: Value jumped 26.8x: 5.00 (December 2021) -> 134.00 (March 2022)
- [**CRITICAL**] **Jiribam** | `pmmy_mudra_os_npa__kishore_o_s_amt` @ December 2020: Value jumped 52.5x: 29.44 (June 2019) -> 1,544.28 (December 2020)
- [**CRITICAL**] **Jiribam** | `pmmy_mudra_os_npa__kishore_o_s_no` @ June 2020: Value jumped 17.7x: 11.00 (June 2019) -> 195.00 (June 2020)
- [**CRITICAL**] **Jiribam** | `pmmy_mudra_os_npa__kishore_o_s_no` @ December 2020: Value jumped 13.7x: 195.00 (June 2020) -> 2,669.00 (December 2020)
- [**CRITICAL**] **Jiribam** | `pmmy_mudra_os_npa__kishore_o_s_no` @ March 2024: Value dropped to 4.56%: 1,205.00 (December 2023) -> 55.00 (March 2024)
- [**CRITICAL**] **Jiribam** | `pmmy_mudra_os_npa__kishore_o_s_no` @ June 2024: Value jumped 10.9x: 55.00 (March 2024) -> 598.00 (June 2024)
- [**CRITICAL**] **Jiribam** | `pmmy_mudra_os_npa__sishu_o_s_amt` @ December 2020: Value jumped 36.7x: 21.38 (June 2019) -> 784.36 (December 2020)
- [**CRITICAL**] **Jiribam** | `pmmy_mudra_os_npa__sishu_o_s_no` @ June 2020: Value jumped 37.3x: 88.00 (June 2019) -> 3,282.00 (June 2020)
- [**CRITICAL**] **Jiribam** | `pmmy_mudra_os_npa__sishu_o_s_no` @ March 2024: Value dropped to 9.48%: 559.00 (December 2023) -> 53.00 (March 2024)
- [**CRITICAL**] **Jiribam** | `uncategorized__crop_production` @ March 2020: Value jumped 241.3x: 0.18 (June 2019) -> 43.43 (March 2020)
- [**CRITICAL**] **Jiribam** | `uncategorized__msme_term` @ March 2020: Value dropped to 3.84%: 1,149.02 (June 2019) -> 44.10 (March 2020)
- [**CRITICAL**] **Jiribam** | `uncategorized__msme_total` @ March 2020: Value dropped to 6.49%: 1,149.02 (June 2019) -> 74.60 (March 2020)
- [**CRITICAL**] **Kakching** | `social_security__pmjdy_no` @ December 2019: Value jumped 13.6x: 1,457.00 (September 2019) -> 19,752.00 (December 2019)
- [**CRITICAL**] **Kakching** | `uncategorized__education` @ March 2020: Value jumped 10.2x: 4.00 (June 2019) -> 40.68 (March 2020)
- [**CRITICAL**] **Kamjong** | `branch_network__bc_total` @ June 2023: Value dropped to 6.00%: 50.00 (March 2023) -> 3.00 (June 2023)
- [**CRITICAL**] **Kamjong** | `branch_network__bc_total` @ September 2025: Value jumped 12.2x: 4.00 (June 2025) -> 49.00 (September 2025)
- [**CRITICAL**] **Kamjong** | `social_security__pmjdy_no` @ December 2019: Value jumped 410.8x: 4.00 (September 2019) -> 1,643.00 (December 2019)

*...and 2830 more issues of this type (run with --verbose for full output)*


#### Column Shift (26 issues)

- [**CRITICAL**] **Bishnupur** | `branch_network` @ December 2022: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Chandel** | `branch_network` @ September 2020: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Chandel** | `branch_network` @ September 2025: 9 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Churachandpur** | `branch_network` @ September 2021: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Churachandpur** | `branch_network` @ December 2025: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Senapati** | `branch_network` @ June 2024: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Tamenglong** | `branch_network` @ March 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Tamenglong** | `branch_network` @ June 2024: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Ukhrul** | `branch_network` @ March 2022: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Ukhrul** | `branch_network` @ September 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Ukhrul** | `branch_network` @ June 2024: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Jiribam** | `housing_pmay` @ June 2023: 1 field pair(s) in category 'housing_pmay' appear to have swapped values
- [**CRITICAL**] **Jiribam** | `govt_sponsored_npa` @ September 2023: 1 field pair(s) in category 'govt_sponsored_npa' appear to have swapped values
- [**CRITICAL**] **Kakching** | `branch_network` @ June 2021: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Kangpokpi** | `branch_network` @ March 2021: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Kangpokpi** | `branch_network` @ June 2021: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Kangpokpi** | `branch_network` @ December 2021: 4 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Kangpokpi** | `kcc` @ March 2024: 1 field pair(s) in category 'kcc' appear to have swapped values
- [**CRITICAL**] **Noney** | `weaker_section_os` @ June 2023: 1 field pair(s) in category 'weaker_section_os' appear to have swapped values
- [**CRITICAL**] **Noney** | `govt_sponsored_npa` @ June 2025: 1 field pair(s) in category 'govt_sponsored_npa' appear to have swapped values
- [**CRITICAL**] **Tengnoupal** | `branch_network` @ September 2020: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Tengnoupal** | `branch_network` @ December 2022: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Tengnoupal** | `branch_network` @ June 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Tengnoupal** | `branch_network` @ September 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Tengnoupal** | `branch_network` @ December 2023: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Tengnoupal** | `branch_network` @ March 2024: 2 field pair(s) in category 'branch_network' appear to have swapped values

#### Duplicate Field (181 issues)

- [WARNING] **ALL** | `acp_disbursement_other_ps__renewable_energy_no vs acp_disbursement_other_ps__social_no` @ ALL: Fields are 94% identical across 16 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__export_credit_a_c vs acp_disbursement_other_ps__export_credit_amt` @ ALL: Fields are 100% identical across 32 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__social_no vs acp_disbursement_other_ps__export_credit_no` @ ALL: Fields are 96% identical across 48 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `branch_network__bc_total vs branch_network__total_csp` @ ALL: Fields are 100% identical across 16 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_total vs branch_network__bc_bc_total` @ ALL: Fields are 97% identical across 96 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__rural vs branch_network__rural_br` @ ALL: Fields are 100% identical across 31 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__semi_urban vs branch_network__semi_urban_br` @ ALL: Fields are 100% identical across 16 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__semi_urban vs branch_network__branch_semi_urban` @ ALL: Fields are 100% identical across 16 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__total_branch vs branch_network__total_r_su_u` @ ALL: Fields are 100% identical across 16 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__urban vs branch_network__branch_urban` @ ALL: Fields are 100% identical across 16 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__urban_br vs branch_network__urb` @ ALL: Fields are 100% identical across 11 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__atm_rural vs branch_network__atm_atm_rural` @ ALL: Fields are 100% identical across 96 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_fixed vs branch_network__fix` @ ALL: Fields are 100% identical across 16 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_fixed vs branch_network__out_of_total_csp_fixed_point_csp` @ ALL: Fields are 100% identical across 16 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_other vs branch_network__other` @ ALL: Fields are 100% identical across 16 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_other vs branch_network__out_of_total_csp_other_csp` @ ALL: Fields are 100% identical across 16 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__branch_rural vs branch_network__branch_branch_rural` @ ALL: Fields are 99% identical across 96 data points in category 'branch_network'
- [WARNING] **ALL** | `credit_deposit_ratio__total_advance vs credit_deposit_ratio__total` @ ALL: Fields are 94% identical across 16 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__overall_cd_ratio vs credit_deposit_ratio__overall_cd` @ ALL: Fields are 100% identical across 16 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__adv_semi_urban vs credit_deposit_ratio__adv_semi` @ ALL: Fields are 100% identical across 16 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio_semi_urban vs credit_deposit_ratio__cdr_semi` @ ALL: Fields are 100% identical across 9 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio_semi_urban vs credit_deposit_ratio__semi_urban` @ ALL: Fields are 100% identical across 10 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__dep_semi_urban vs credit_deposit_ratio__dep_semi` @ ALL: Fields are 100% identical across 16 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `shg__credit_linked_amt vs shg__current_fy_credit_linked_amt` @ ALL: Fields are 97% identical across 183 data points in category 'shg'
- [WARNING] **ALL** | `shg__credit_linked_no vs shg__current_fy_credit_linked_no` @ ALL: Fields are 100% identical across 167 data points in category 'shg'
- [WARNING] **ALL** | `shg__credit_linked_no_cy vs shg__during_the_quarter_credit_linked_no` @ ALL: Fields are 100% identical across 167 data points in category 'shg'
- [WARNING] **ALL** | `shg__cy_credit_linked_amt vs shg__during_the_quarter_credit_linked_amt` @ ALL: Fields are 97% identical across 183 data points in category 'shg'
- [WARNING] **ALL** | `shg__cy_savings_linked_amt vs shg__during_the_quarter_savings_linked_amt` @ ALL: Fields are 92% identical across 183 data points in category 'shg'
- [WARNING] **ALL** | `shg__npa_amt vs shg__shg_npa_amt` @ ALL: Fields are 93% identical across 183 data points in category 'shg'
- [WARNING] **ALL** | `shg__npa_no vs shg__shg_npa_no` @ ALL: Fields are 100% identical across 167 data points in category 'shg'
- [WARNING] **ALL** | `shg__npa_pct vs shg__shg_npa_pct` @ ALL: Fields are 100% identical across 183 data points in category 'shg'
- [WARNING] **ALL** | `shg__os_amt vs shg__shg_o_s_amt` @ ALL: Fields are 93% identical across 215 data points in category 'shg'
- [WARNING] **ALL** | `shg__os_no vs shg__shg_o_s_no` @ ALL: Fields are 100% identical across 199 data points in category 'shg'
- [WARNING] **ALL** | `shg__savings_linked_amt vs shg__current_fy_savings_linked_amt` @ ALL: Fields are 92% identical across 183 data points in category 'shg'
- [WARNING] **ALL** | `shg__savings_linked_no vs shg__current_fy_savings_linked_no` @ ALL: Fields are 100% identical across 167 data points in category 'shg'
- [WARNING] **ALL** | `shg__savings_linked_no_cy vs shg__during_the_quarter_savings_linked_no` @ ALL: Fields are 100% identical across 167 data points in category 'shg'
- [WARNING] **ALL** | `kcc__ah_card_activated vs kcc__ah_number_of_rupay_card` @ ALL: Fields are 98% identical across 48 data points in category 'kcc'
- [WARNING] **ALL** | `kcc__fishery_card_activated vs kcc__fishery_number_of_rupay_card_issued` @ ALL: Fields are 94% identical across 224 data points in category 'kcc'
- [WARNING] **ALL** | `kcc__clinic_no vs kcc__farm_production_no` @ ALL: Fields are 94% identical across 16 data points in category 'kcc'
- [WARNING] **ALL** | `kcc__clinic_no vs kcc__godown_no` @ ALL: Fields are 100% identical across 16 data points in category 'kcc'
- [WARNING] **ALL** | `kcc__farm_production_no vs kcc__godown_no` @ ALL: Fields are 94% identical across 16 data points in category 'kcc'
- [WARNING] **ALL** | `pmegp__cy_disbursed_no vs pmegp__disbursed_a_c` @ ALL: Fields are 93% identical across 28 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__cy_disbursed_no vs pmegp__cy_disbursed_a_c_no` @ ALL: Fields are 100% identical across 48 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__cy_disbursed_no vs pmegp__cy_disbursed` @ ALL: Fields are 100% identical across 16 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__cy_sanction_a_c_no vs pmegp__cy_sanction_no` @ ALL: Fields are 97% identical across 76 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__cy_sanction_no vs pmegp__cy_sanction` @ ALL: Fields are 100% identical across 16 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__npa_no vs pmegp__pmegp_npa_no` @ ALL: Fields are 100% identical across 48 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__npa_pct vs pmegp__pmegp_npa_pct` @ ALL: Fields are 100% identical across 32 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__os_no vs pmegp__pmegp_o_s_no` @ ALL: Fields are 100% identical across 48 data points in category 'pmegp'
- [WARNING] **ALL** | `uncategorized__agri_infrastructure vs uncategorized__export_credit` @ ALL: Fields are 93% identical across 15 data points in category 'uncategorized'

*...and 131 more issues of this type (run with --verbose for full output)*


#### Outlier (1030 issues)

- [info] **Chandel** | `credit_deposit_ratio__total_deposit` @ September 2025: Value 29,477.65 is 3.3 std devs from mean 12,966.70 (stddev=5,000.76)
- [info] **Chandel** | `credit_deposit_ratio__total_deposit` @ December 2025: Value 32,078.78 is 3.8 std devs from mean 12,966.70 (stddev=5,000.76)
- [info] **Tamenglong** | `credit_deposit_ratio__total_deposit` @ September 2018: Value 0.00 is 3.5 std devs from mean 12,453.81 (stddev=3,527.91)
- [info] **Imphal East** | `acp_disbursement_other_ps__renewable_energy_no` @ June 2024: Value 109.00 is 3.1 std devs from mean 22.92 (stddev=27.86)
- [info] **Chandel** | `branch_network__total_branch` @ June 2022: Value 12.00 is 4.4 std devs from mean 4.58 (stddev=1.69)
- [info] **Imphal West** | `branch_network__total_branch` @ December 2019: Value 175.00 is 4.9 std devs from mean 77.88 (stddev=19.94)
- [info] **Jiribam** | `branch_network__bc_total` @ March 2022: Value 134.00 is 3.0 std devs from mean 31.27 (stddev=33.72)
- [info] **Jiribam** | `credit_deposit_ratio__overall_cd_ratio` @ June 2019: Value 106.00 is 3.4 std devs from mean 42.81 (stddev=18.47)
- [info] **Jiribam** | `credit_deposit_ratio__overall_cd_ratio` @ December 2019: Value 99.00 is 3.0 std devs from mean 42.81 (stddev=18.47)
- [info] **Kamjong** | `pmmy_mudra_os_npa__kishore_o_s_no` @ June 2019: Value 20.00 is 3.0 std devs from mean 47.00 (stddev=8.91)
- [info] **Pherzawl** | `branch_network__bc_total` @ March 2023: Value 23.00 is 3.2 std devs from mean 5.42 (stddev=5.50)
- [info] **Pherzawl** | `pmmy_mudra_os_npa__kishore_o_s_no` @ March 2023: Value 12.00 is 3.1 std devs from mean 1.79 (stddev=3.34)
- [info] **Senapati** | `branch_network__total_atm` @ June 2019: Value 3.00 is 4.5 std devs from mean 16.29 (stddev=2.98)
- [info] **Tamenglong** | `branch_network__total_branch` @ December 2019: Value 2.00 is 3.2 std devs from mean 5.27 (stddev=1.02)
- [info] **Tengnoupal** | `branch_network__total_branch` @ June 2019: Value 6.00 is 3.5 std devs from mean 6.92 (stddev=0.27)
- [info] **Tengnoupal** | `branch_network__total_branch` @ December 2019: Value 6.00 is 3.5 std devs from mean 6.92 (stddev=0.27)
- [info] **Churachandpur** | `branch_network__total_atm` @ September 2019: Value 2.00 is 3.2 std devs from mean 28.00 (stddev=8.09)
- [info] **Churachandpur** | `branch_network__total_atm` @ December 2019: Value 2.00 is 3.2 std devs from mean 28.00 (stddev=8.09)
- [info] **Thoubal** | `branch_network__total_atm` @ September 2019: Value 0.00 is 3.3 std devs from mean 28.92 (stddev=8.81)
- [info] **Thoubal** | `branch_network__total_atm` @ December 2019: Value 0.00 is 3.3 std devs from mean 28.92 (stddev=8.81)
- [info] **Ukhrul** | `branch_network__total_atm` @ September 2019: Value 1.00 is 3.0 std devs from mean 7.48 (stddev=2.16)
- [info] **Ukhrul** | `branch_network__total_atm` @ December 2019: Value 1.00 is 3.0 std devs from mean 7.48 (stddev=2.16)
- [info] **Bishnupur** | `aadhaar_authentication__no_of_operative_casa` @ September 2024: Value 489,427.00 is 3.5 std devs from mean 283,324.09 (stddev=59,635.02)
- [info] **Bishnupur** | `acp_disbursement_non_ps__msme_nps_no` @ June 2023: Value 20.00 is 3.1 std devs from mean 2.46 (stddev=5.72)
- [info] **Bishnupur** | `branch_network__bc_other` @ September 2024: Value 376.00 is 4.6 std devs from mean 39.17 (stddev=72.94)
- [info] **Bishnupur** | `branch_network__branch_rural` @ June 2022: Value 8.00 is 3.7 std devs from mean 3.78 (stddev=1.14)
- [info] **Bishnupur** | `branch_network__branch_urban` @ June 2022: Value 1.00 is 4.7 std devs from mean 0.04 (stddev=0.20)
- [info] **Bishnupur** | `digital_transactions__bharat_qr_code_amt` @ March 2023: Value 25,672.06 is 4.5 std devs from mean 1,842.54 (stddev=5,282.20)
- [info] **Bishnupur** | `digital_transactions__bhim_aadhaar_a_c` @ March 2023: Value 3,804,705.00 is 3.2 std devs from mean 713,741.96 (stddev=961,652.82)
- [info] **Bishnupur** | `digital_transactions__bhim_aadhaar_amt` @ December 2021: Value 179,601.17 is 3.9 std devs from mean 25,531.70 (stddev=39,118.77)
- [info] **Bishnupur** | `digital_transactions__bhim_upi_a_c` @ September 2022: Value 31,406,911.00 is 3.2 std devs from mean 7,030,664.83 (stddev=7,670,936.02)
- [info] **Bishnupur** | `digital_transactions__bhim_upi_amt` @ March 2022: Value 131,263,910,641.36 is 4.7 std devs from mean 5,715,046,982.39 (stddev=26,767,131,915.11)
- [info] **Bishnupur** | `digital_transactions__debit_credit_cards_a_c` @ September 2023: Value 371,996.00 is 3.2 std devs from mean 134,006.91 (stddev=74,652.21)
- [info] **Bishnupur** | `digital_transactions__debit_credit_cards_amt` @ March 2023: Value 451,231,604.14 is 4.6 std devs from mean 23,245,683.07 (stddev=92,062,758.32)
- [info] **Bishnupur** | `digital_transactions__imps_amt` @ March 2022: Value 51,804,293,263.36 is 4.7 std devs from mean 2,261,712,219.97 (stddev=10,562,573,798.00)
- [info] **Bishnupur** | `digital_transactions__ussd_amt` @ March 2024: Value 6,169.43 is 3.6 std devs from mean 1,431.98 (stddev=1,329.29)
- [info] **Bishnupur** | `education_loan__of_which_girl_student_disb_amt` @ March 2025: Value 44.57 is 3.3 std devs from mean 9.08 (stddev=10.87)
- [info] **Bishnupur** | `education_loan__of_which_girl_student_o_s_no` @ September 2020: Value 1,073.00 is 3.7 std devs from mean 81.47 (stddev=265.03)
- [info] **Bishnupur** | `fi_kcc__inactive_csps` @ June 2020: Value 315,513.00 is 4.7 std devs from mean 13,722.09 (stddev=64,342.04)
- [info] **Bishnupur** | `fi_kcc__rupay_card_issued_in_kcc` @ March 2022: Value 12,181.00 is 3.7 std devs from mean 4,106.35 (stddev=2,178.29)
- [info] **Bishnupur** | `minority_disbursement__buddhists_amt` @ September 2022: Value 31.94 is 3.8 std devs from mean 3.74 (stddev=7.47)
- [info] **Bishnupur** | `minority_disbursement__buddhists_no` @ September 2022: Value 7.00 is 3.1 std devs from mean 1.61 (stddev=1.76)
- [info] **Bishnupur** | `minority_disbursement__christians_amt` @ March 2022: Value 3,078.60 is 3.3 std devs from mean 791.99 (stddev=696.00)
- [info] **Bishnupur** | `minority_disbursement__christians_no` @ March 2022: Value 957.00 is 3.0 std devs from mean 279.96 (stddev=223.52)
- [info] **Bishnupur** | `minority_disbursement__muslims_amt` @ March 2022: Value 752.73 is 3.1 std devs from mean 238.47 (stddev=164.81)
- [info] **Bishnupur** | `minority_disbursement__total_amt` @ March 2022: Value 4,160.54 is 3.3 std devs from mean 1,101.72 (stddev=934.89)
- [info] **Bishnupur** | `minority_disbursement__total_no` @ March 2022: Value 1,330.00 is 3.1 std devs from mean 423.35 (stddev=290.26)
- [info] **Bishnupur** | `nrlm__irregular_no` @ June 2020: Value 26.00 is 4.4 std devs from mean 2.35 (stddev=5.39)
- [info] **Bishnupur** | `nrlm__os_amt` @ December 2025: Value 17,647.21 is 4.7 std devs from mean 847.02 (stddev=3,583.49)
- [info] **Bishnupur** | `pmjdy__amt_deposits_held_in_the_a_c` @ June 2025: Value 155,320,085.00 is 3.9 std devs from mean 9,712,899.13 (stddev=37,595,613.97)

*...and 980 more issues of this type (run with --verbose for full output)*


#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 3 quarter(s): March 2016, June 2016, September 2016

### Meghalaya


#### 10X Jump (1717 issues)

- [**CRITICAL**] **East Garo Hills** | `acp_disbursement_msme__micro_tl_a_c` @ March 2022: Value dropped to 8.73%: 332.00 (December 2020) -> 29.00 (March 2022)
- [**CRITICAL**] **East Garo Hills** | `acp_disbursement_msme__micro_wc_amt` @ March 2024: Value jumped 15.9x: 43.30 (March 2022) -> 688.15 (March 2024)
- [**CRITICAL**] **East Garo Hills** | `acp_disbursement_other_ps__loans_to_weaker_amt` @ March 2022: Value jumped 2794.6x: 0.29 (June 2020) -> 810.44 (March 2022)
- [**CRITICAL**] **East Garo Hills** | `credit_deposit_ratio__dep_semi_urban` @ June 2021: Value jumped 60.1x: 27,354.90 (March 2021) -> 1,643,387.65 (June 2021)
- [**CRITICAL**] **East Garo Hills** | `credit_deposit_ratio__dep_semi_urban` @ September 2021: Value dropped to 1.61%: 1,643,387.65 (June 2021) -> 26,414.85 (September 2021)
- [**CRITICAL**] **East Garo Hills** | `credit_deposit_ratio__total_deposit` @ June 2021: Value jumped 34.5x: 48,031.40 (March 2021) -> 1,656,492.69 (June 2021)
- [**CRITICAL**] **East Garo Hills** | `credit_deposit_ratio__total_deposit` @ September 2021: Value dropped to 2.41%: 1,656,492.69 (June 2021) -> 39,914.96 (September 2021)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__bharat_qr_code_amt` @ September 2024: Value dropped to 2.53%: 460.11 (June 2024) -> 11.66 (September 2024)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__bhim_aadhaar_a_c` @ June 2024: Value dropped to 0.00%: 4,301,900.00 (March 2024) -> 27.00 (June 2024)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__bhim_aadhaar_amt` @ June 2024: Value dropped to 0.13%: 53,458.92 (March 2024) -> 69.61 (June 2024)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__bhim_upi_a_c` @ December 2022: Value dropped to 0.68%: 20,708,722.00 (September 2022) -> 141,410.00 (December 2022)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__bhim_upi_amt` @ March 2022: Value jumped 151908.8x: 1,114,462.53 (December 2021) -> 169,296,675,561.23 (March 2022)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__bhim_upi_amt` @ June 2022: Value dropped to 0.00%: 169,296,675,561.23 (March 2022) -> 680,668.30 (June 2022)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__bhim_upi_amt` @ December 2022: Value dropped to 0.60%: 1,055,029.31 (September 2022) -> 6,339.51 (December 2022)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__bhim_upi_amt` @ June 2024: Value jumped 8516.4x: 16,799.63 (March 2024) -> 143,072,196.78 (June 2024)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__bhim_upi_amt` @ September 2024: Value dropped to 0.03%: 143,072,196.78 (June 2024) -> 47,241.73 (September 2024)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__debit_credit_cards_amt` @ March 2022: Value jumped 58621.0x: 738.51 (December 2021) -> 43,292,179.40 (March 2022)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__debit_credit_cards_amt` @ June 2022: Value dropped to 0.00%: 43,292,179.40 (March 2022) -> 485.79 (June 2022)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__debit_credit_cards_amt` @ June 2024: Value jumped 3195.0x: 2,433.89 (March 2024) -> 7,776,184.82 (June 2024)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__debit_credit_cards_amt` @ September 2024: Value dropped to 0.01%: 7,776,184.82 (June 2024) -> 1,156.84 (September 2024)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__debit_credit_cards_amt` @ June 2025: Value jumped 40.0x: 2,487.85 (March 2025) -> 99,541.33 (June 2025)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__debit_credit_cards_amt` @ September 2025: Value dropped to 1.54%: 99,541.33 (June 2025) -> 1,531.71 (September 2025)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__imps_a_c` @ June 2023: Value dropped to 0.29%: 3,126,189.00 (March 2023) -> 9,112.00 (June 2023)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__imps_amt` @ March 2022: Value jumped 156554.7x: 713,310.29 (December 2021) -> 111,672,107,935.74 (March 2022)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__imps_amt` @ June 2022: Value dropped to 0.00%: 111,672,107,935.74 (March 2022) -> 457,057.41 (June 2022)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__imps_amt` @ June 2023: Value dropped to 0.23%: 693,879.03 (March 2023) -> 1,618.59 (June 2023)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__imps_amt` @ June 2024: Value jumped 2027.4x: 6,365.69 (March 2024) -> 12,905,773.98 (June 2024)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__imps_amt` @ September 2024: Value dropped to 0.03%: 12,905,773.98 (June 2024) -> 4,008.07 (September 2024)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__imps_amt` @ June 2025: Value jumped 2315.9x: 7,520.77 (March 2025) -> 17,417,589.99 (June 2025)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__imps_amt` @ September 2025: Value dropped to 0.03%: 17,417,589.99 (June 2025) -> 5,570.86 (September 2025)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__imps_amt` @ December 2025: Value jumped 18.1x: 5,570.86 (September 2025) -> 100,637.59 (December 2025)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__ussd_a_c` @ June 2023: Value dropped to 8.98%: 155,009.00 (March 2023) -> 13,922.00 (June 2023)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__ussd_a_c` @ June 2024: Value dropped to 5.87%: 139,802.00 (March 2024) -> 8,209.00 (June 2024)
- [**CRITICAL**] **East Garo Hills** | `digital_transactions__ussd_amt` @ June 2024: Value dropped to 3.78%: 5,876.27 (March 2024) -> 222.29 (June 2024)
- [**CRITICAL**] **East Garo Hills** | `education_loan__disbursed_amt` @ September 2023: Value dropped to 8.67%: 58.84 (March 2023) -> 5.10 (September 2023)
- [**CRITICAL**] **East Garo Hills** | `education_loan__girl_student_disbursed_amt` @ September 2023: Value dropped to 2.65%: 31.66 (March 2023) -> 0.84 (September 2023)
- [**CRITICAL**] **East Garo Hills** | `fi_kcc__inactive_csps` @ September 2020: Value dropped to 0.00%: 283,253.00 (June 2020) -> 4.00 (September 2020)
- [**CRITICAL**] **East Garo Hills** | `jlg__outstanding_amt` @ March 2022: Value dropped to 0.62%: 32.29 (September 2020) -> 0.20 (March 2022)
- [**CRITICAL**] **East Garo Hills** | `jlg__outstanding_amt` @ June 2022: Value jumped 1380.6x: 0.20 (March 2022) -> 276.12 (June 2022)
- [**CRITICAL**] **East Garo Hills** | `jlg__outstanding_amt` @ December 2024: Value jumped 27.6x: 14.67 (September 2024) -> 404.78 (December 2024)
- [**CRITICAL**] **East Garo Hills** | `jlg__outstanding_no` @ June 2022: Value jumped 124.0x: 2.00 (March 2022) -> 248.00 (June 2022)
- [**CRITICAL**] **East Garo Hills** | `minority_disbursement__christians_amt` @ March 2021: Value jumped 20.6x: 52.22 (December 2020) -> 1,077.68 (March 2021)
- [**CRITICAL**] **East Garo Hills** | `minority_disbursement__christians_amt` @ June 2021: Value dropped to 1.71%: 1,077.68 (March 2021) -> 18.41 (June 2021)
- [**CRITICAL**] **East Garo Hills** | `minority_disbursement__christians_no` @ March 2021: Value jumped 16.4x: 36.00 (December 2020) -> 589.00 (March 2021)
- [**CRITICAL**] **East Garo Hills** | `minority_disbursement__christians_no` @ June 2021: Value dropped to 2.21%: 589.00 (March 2021) -> 13.00 (June 2021)
- [**CRITICAL**] **East Garo Hills** | `minority_disbursement__christians_no` @ June 2023: Value dropped to 7.92%: 101.00 (March 2023) -> 8.00 (June 2023)
- [**CRITICAL**] **East Garo Hills** | `minority_disbursement__sikhs_amt` @ December 2023: Value jumped 12.7x: 0.47 (September 2023) -> 5.97 (December 2023)
- [**CRITICAL**] **East Garo Hills** | `minority_disbursement__sikhs_amt` @ June 2024: Value dropped to 1.68%: 5.97 (March 2024) -> 0.10 (June 2024)
- [**CRITICAL**] **East Garo Hills** | `minority_disbursement__total_amt` @ March 2021: Value jumped 14.0x: 81.11 (December 2020) -> 1,133.87 (March 2021)
- [**CRITICAL**] **East Garo Hills** | `minority_disbursement__total_amt` @ June 2021: Value dropped to 2.35%: 1,133.87 (March 2021) -> 26.67 (June 2021)

*...and 1667 more issues of this type (run with --verbose for full output)*


#### Column Shift (12 issues)

- [**CRITICAL**] **East Garo Hills** | `branch_network` @ March 2021: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **East Jaintia Hills** | `branch_network` @ June 2025: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **East Jaintia Hills** | `sui` @ September 2024: 1 field pair(s) in category 'sui' appear to have swapped values
- [**CRITICAL**] **Ri Bhoi** | `minority_outstanding` @ June 2025: 1 field pair(s) in category 'minority_outstanding' appear to have swapped values
- [**CRITICAL**] **South Garo Hills** | `branch_network` @ June 2021: 2 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **South Garo Hills** | `branch_network` @ September 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **West Garo Hills** | `branch_network` @ June 2021: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **West Garo Hills** | `branch_network` @ September 2021: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **West Garo Hills** | `branch_network` @ December 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **West Garo Hills** | `kcc` @ September 2025: 1 field pair(s) in category 'kcc' appear to have swapped values
- [**CRITICAL**] **West Khasi Hills** | `branch_network` @ September 2022: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **West Khasi Hills** | `branch_network` @ March 2025: 1 field pair(s) in category 'branch_network' appear to have swapped values

#### Duplicate Field (182 issues)

- [WARNING] **ALL** | `aadhaar_authentication__no_of_aadhaar_seeded_casa vs aadhaar_authentication__number_of_aadhaar_seed_ed_casa` @ ALL: Fields are 100% identical across 12 data points in category 'aadhaar_authentication'
- [WARNING] **ALL** | `aadhaar_authentication__no_of_aadhaar_seeded_casa vs aadhaar_authentication__number_of_aadhaar_seeded_casa` @ ALL: Fields are 100% identical across 12 data points in category 'aadhaar_authentication'
- [WARNING] **ALL** | `aadhaar_authentication__no_of_authenticated_casa vs aadhaar_authentication__number_of_authenticated_casa` @ ALL: Fields are 100% identical across 24 data points in category 'aadhaar_authentication'
- [WARNING] **ALL** | `aadhaar_authentication__no_of_operative_casa vs aadhaar_authentication__number_of_operative_casa` @ ALL: Fields are 100% identical across 24 data points in category 'aadhaar_authentication'
- [WARNING] **ALL** | `acp_disbursement_agri__source_water_nos_a/c_re vs acp_disbursement_agri__water_amount_resource` @ ALL: Fields are 100% identical across 12 data points in category 'acp_disbursement_agri'
- [WARNING] **ALL** | `acp_disbursement_agri__water_amount_resource vs acp_disbursement_agri__a/c_water_nos_resource` @ ALL: Fields are 100% identical across 12 data points in category 'acp_disbursement_agri'
- [WARNING] **ALL** | `acp_disbursement_other_ps__export_credit_no vs acp_disbursement_other_ps__renewable_energy_a_c` @ ALL: Fields are 91% identical across 11 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__export_credit_no vs acp_disbursement_other_ps__education_a_c_nps` @ ALL: Fields are 91% identical across 11 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__export_credit_no vs acp_disbursement_other_ps__education_amt_nps` @ ALL: Fields are 91% identical across 11 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__export_credit_no vs acp_disbursement_other_ps__export_credit_amt` @ ALL: Fields are 91% identical across 22 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__education_a_c_nps vs acp_disbursement_other_ps__education_amt_nps` @ ALL: Fields are 91% identical across 11 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__education_a_c_nps vs acp_disbursement_other_ps__export_credit_amt` @ ALL: Fields are 91% identical across 11 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__education_amt_nps vs acp_disbursement_other_ps__export_credit_amt` @ ALL: Fields are 91% identical across 11 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `branch_network__bc_fixed vs branch_network__out_of_total_csp_fixed_point_csp` @ ALL: Fields are 96% identical across 47 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_total vs branch_network__total_csp` @ ALL: Fields are 94% identical across 47 data points in category 'branch_network'
- [WARNING] **ALL** | `credit_deposit_ratio__adv_semi_urban vs credit_deposit_ratio__adv_semiurban` @ ALL: Fields are 100% identical across 12 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio_rural vs credit_deposit_ratio__rural_cdr` @ ALL: Fields are 100% identical across 12 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio_urban vs credit_deposit_ratio__cdr_urban` @ ALL: Fields are 100% identical across 8 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__total_advance vs credit_deposit_ratio__total_vances_ad` @ ALL: Fields are 100% identical across 12 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `digital_transactions__bharat_qr_code_a_c vs digital_transactions__code_bharat_a/c_qr` @ ALL: Fields are 100% identical across 23 data points in category 'digital_transactions'
- [WARNING] **ALL** | `digital_transactions__bharat_qr_code_amt vs digital_transactions__code_bharat_amt_qr` @ ALL: Fields are 100% identical across 23 data points in category 'digital_transactions'
- [WARNING] **ALL** | `digital_transactions__bhim_aadhaar_a_c vs digital_transactions__a/c_bhim_aadhaar` @ ALL: Fields are 100% identical across 23 data points in category 'digital_transactions'
- [WARNING] **ALL** | `digital_transactions__bhim_aadhaar_amt vs digital_transactions__haar_bhim_amt_aad` @ ALL: Fields are 100% identical across 23 data points in category 'digital_transactions'
- [WARNING] **ALL** | `digital_transactions__bhim_upi_a_c vs digital_transactions__a/c_bhim/upi` @ ALL: Fields are 100% identical across 23 data points in category 'digital_transactions'
- [WARNING] **ALL** | `digital_transactions__bhim_upi_amt vs digital_transactions__amt_bhim/upi` @ ALL: Fields are 100% identical across 23 data points in category 'digital_transactions'
- [WARNING] **ALL** | `digital_transactions__debit_credit_cards_a_c vs digital_transactions__cards_a/c_credit_debit` @ ALL: Fields are 100% identical across 11 data points in category 'digital_transactions'
- [WARNING] **ALL** | `digital_transactions__debit_credit_cards_a_c vs digital_transactions__cards_credit_a/c_debit` @ ALL: Fields are 100% identical across 12 data points in category 'digital_transactions'
- [WARNING] **ALL** | `digital_transactions__debit_credit_cards_amt vs digital_transactions__amt_credit_debit_cards` @ ALL: Fields are 100% identical across 11 data points in category 'digital_transactions'
- [WARNING] **ALL** | `digital_transactions__debit_credit_cards_amt vs digital_transactions__it_cards_amt_credit_deb` @ ALL: Fields are 100% identical across 12 data points in category 'digital_transactions'
- [WARNING] **ALL** | `digital_transactions__imps_a_c vs digital_transactions__a/c_imps` @ ALL: Fields are 100% identical across 11 data points in category 'digital_transactions'
- [WARNING] **ALL** | `digital_transactions__imps_a_c vs digital_transactions__imps_a/c` @ ALL: Fields are 100% identical across 12 data points in category 'digital_transactions'
- [WARNING] **ALL** | `digital_transactions__ussd_a_c vs digital_transactions__a/c_ussd` @ ALL: Fields are 100% identical across 23 data points in category 'digital_transactions'
- [WARNING] **ALL** | `digital_transactions__ussd_amt vs digital_transactions__amt_ussd` @ ALL: Fields are 100% identical across 23 data points in category 'digital_transactions'
- [WARNING] **ALL** | `fi_kcc__aadhaar_authenticated_sb_accounts vs fi_kcc__aadhaar_authenti_cated_sb_accounts` @ ALL: Fields are 100% identical across 24 data points in category 'fi_kcc'
- [WARNING] **ALL** | `fi_kcc__inactive_csps vs fi_kcc__inactive_bc` @ ALL: Fields are 100% identical across 22 data points in category 'fi_kcc'
- [WARNING] **ALL** | `fi_kcc__inactive_csps vs fi_kcc__inactive_csp` @ ALL: Fields are 100% identical across 143 data points in category 'fi_kcc'
- [WARNING] **ALL** | `fi_village_banking__no_of_allotted_village vs fi_village_banking__none` @ ALL: Fields are 92% identical across 12 data points in category 'fi_village_banking'
- [WARNING] **ALL** | `investment_credit_agri_disbursement__godown_amt vs investment_credit_agri_disbursement__godown_no` @ ALL: Fields are 91% identical across 22 data points in category 'investment_credit_agri_disbursement'
- [WARNING] **ALL** | `minority_disbursement__buddhists_amt vs minority_disbursement__amt_bud_dhists` @ ALL: Fields are 100% identical across 9 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__buddhists_no vs minority_disbursement__no_bud_dhists` @ ALL: Fields are 100% identical across 9 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__christians_amt vs minority_disbursement__amt_tians_chris` @ ALL: Fields are 100% identical across 9 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__christians_no vs minority_disbursement__no_tians_chris` @ ALL: Fields are 100% identical across 9 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__jains_no vs minority_disbursement__no_jains` @ ALL: Fields are 100% identical across 9 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__muslims_amt vs minority_disbursement__amt_lims_mus` @ ALL: Fields are 100% identical across 9 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__muslims_no vs minority_disbursement__no_lims_mus` @ ALL: Fields are 100% identical across 9 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__sikhs_amt vs minority_disbursement__amt_sikhs` @ ALL: Fields are 100% identical across 9 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__sikhs_no vs minority_disbursement__no_sikhs` @ ALL: Fields are 100% identical across 9 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__total_amt vs minority_disbursement__total_minority_disbursement_amt` @ ALL: Fields are 98% identical across 100 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__total_amt vs minority_disbursement__tot_disb_amt_minority` @ ALL: Fields are 100% identical across 9 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__total_no vs minority_disbursement__total_minority_disbursement_no` @ ALL: Fields are 98% identical across 100 data points in category 'minority_disbursement'

*...and 132 more issues of this type (run with --verbose for full output)*


#### Outlier (635 issues)

- [info] **East Garo Hills** | `aadhaar_authentication__no_of_operative_casa` @ June 2020: Value 62,950.00 is 3.6 std devs from mean 105,167.74 (stddev=11,832.60)
- [info] **East Garo Hills** | `branch_network__atm_rural` @ December 2020: Value 5.00 is 3.1 std devs from mean 1.65 (stddev=1.09)
- [info] **East Garo Hills** | `branch_network__bc_other` @ March 2022: Value 38.00 is 4.5 std devs from mean 3.13 (stddev=7.73)
- [info] **East Garo Hills** | `credit_deposit_ratio__cd_ratio_semi_urban` @ June 2021: Value 0.83 is 4.2 std devs from mean 58.99 (stddev=13.93)
- [info] **East Garo Hills** | `credit_deposit_ratio__dep_semi_urban` @ June 2021: Value 1,643,387.65 is 4.7 std devs from mean 102,553.28 (stddev=328,568.05)
- [info] **East Garo Hills** | `credit_deposit_ratio__overall_cd_ratio` @ June 2021: Value 1.32 is 4.0 std devs from mean 59.72 (stddev=14.51)
- [info] **East Garo Hills** | `credit_deposit_ratio__total_deposit` @ June 2021: Value 1,656,492.69 is 4.7 std devs from mean 118,881.32 (stddev=327,887.57)
- [info] **East Garo Hills** | `digital_transactions__bhim_aadhaar_a_c` @ March 2024: Value 4,301,900.00 is 3.5 std devs from mean 701,685.26 (stddev=1,031,301.12)
- [info] **East Garo Hills** | `digital_transactions__bhim_aadhaar_amt` @ March 2024: Value 53,458.92 is 3.2 std devs from mean 10,142.61 (stddev=13,488.55)
- [info] **East Garo Hills** | `digital_transactions__bhim_upi_amt` @ March 2022: Value 169,296,675,561.23 is 4.7 std devs from mean 7,367,206,484.63 (stddev=34,523,491,062.44)
- [info] **East Garo Hills** | `digital_transactions__debit_credit_cards_amt` @ March 2022: Value 43,292,179.40 is 4.6 std devs from mean 2,225,749.04 (stddev=8,897,363.42)
- [info] **East Garo Hills** | `digital_transactions__imps_amt` @ March 2022: Value 111,672,107,935.74 is 4.7 std devs from mean 4,856,888,159.26 (stddev=22,773,081,768.85)
- [info] **East Garo Hills** | `digital_transactions__ussd_amt` @ March 2024: Value 5,876.27 is 4.3 std devs from mean 901.85 (stddev=1,154.80)
- [info] **East Garo Hills** | `fi_kcc__inactive_csps` @ June 2020: Value 283,253.00 is 4.7 std devs from mean 12,320.00 (stddev=57,763.11)
- [info] **East Garo Hills** | `minority_disbursement__buddhists_amt` @ March 2025: Value 31.01 is 3.2 std devs from mean 4.13 (stddev=8.49)
- [info] **East Garo Hills** | `minority_disbursement__buddhists_no` @ March 2025: Value 3.00 is 3.5 std devs from mean 0.35 (stddev=0.76)
- [info] **East Garo Hills** | `minority_disbursement__christians_amt` @ March 2021: Value 1,077.68 is 4.3 std devs from mean 160.22 (stddev=214.06)
- [info] **East Garo Hills** | `minority_disbursement__christians_no` @ March 2021: Value 589.00 is 4.3 std devs from mean 83.30 (stddev=117.55)
- [info] **East Garo Hills** | `minority_disbursement__jains_amt` @ December 2024: Value 1.00 is 4.7 std devs from mean 0.04 (stddev=0.20)
- [info] **East Garo Hills** | `minority_disbursement__jains_no` @ December 2024: Value 1.00 is 4.7 std devs from mean 0.04 (stddev=0.20)
- [info] **East Garo Hills** | `minority_disbursement__zorastrians_amt` @ December 2021: Value 4.00 is 3.2 std devs from mean 0.35 (stddev=1.13)
- [info] **East Garo Hills** | `minority_disbursement__zorastrians_amt` @ March 2022: Value 4.00 is 3.2 std devs from mean 0.35 (stddev=1.13)
- [info] **East Garo Hills** | `minority_disbursement__zorastrians_no` @ December 2021: Value 1.00 is 3.2 std devs from mean 0.09 (stddev=0.28)
- [info] **East Garo Hills** | `minority_disbursement__zorastrians_no` @ March 2022: Value 1.00 is 3.2 std devs from mean 0.09 (stddev=0.28)
- [info] **East Garo Hills** | `nrlm__irregular_amt` @ December 2025: Value 193.88 is 3.7 std devs from mean 30.21 (stddev=44.66)
- [info] **East Garo Hills** | `nrlm__irregular_no` @ December 2025: Value 171.00 is 3.2 std devs from mean 39.35 (stddev=40.94)
- [info] **East Garo Hills** | `pmjdy__female_no` @ June 2020: Value 8,512.00 is 3.2 std devs from mean 17,492.09 (stddev=2,809.86)
- [info] **East Garo Hills** | `pmjdy__rural_no` @ June 2020: Value 8,022.00 is 3.0 std devs from mean 22,004.83 (stddev=4,588.38)
- [info] **East Garo Hills** | `pmjdy__total_pmjdy_no` @ June 2020: Value 14,029.00 is 3.0 std devs from mean 29,635.52 (stddev=5,196.90)
- [info] **East Garo Hills** | `sc_st_finance__sc_disbursement_no` @ March 2021: Value 34.00 is 3.1 std devs from mean 11.29 (stddev=7.21)
- [info] **East Garo Hills** | `shg__credit_linked_amt` @ December 2025: Value 786.75 is 3.3 std devs from mean 160.08 (stddev=187.63)
- [info] **East Garo Hills** | `shg__cy_credit_linked_amt` @ December 2025: Value 398.08 is 3.2 std devs from mean 84.74 (stddev=98.21)
- [info] **East Garo Hills** | `shg__npa_amt` @ March 2025: Value 37.51 is 3.5 std devs from mean 10.17 (stddev=7.82)
- [info] **East Garo Hills** | `shg__npa_no` @ March 2025: Value 57.00 is 3.7 std devs from mean 16.96 (stddev=10.88)
- [info] **East Garo Hills** | `shg__npa_pct` @ December 2020: Value 29.43 is 3.4 std devs from mean 8.29 (stddev=6.23)
- [info] **East Garo Hills** | `shg__os_amt` @ March 2025: Value 359.78 is 3.1 std devs from mean 142.74 (stddev=69.64)
- [info] **East Garo Hills** | `shg__os_no` @ September 2021: Value 610.00 is 3.1 std devs from mean 193.65 (stddev=135.41)
- [info] **East Garo Hills** | `shg__savings_linked_amt` @ June 2025: Value 2,126.76 is 4.7 std devs from mean 170.78 (stddev=418.84)
- [info] **East Garo Hills** | `shg__savings_linked_no_cy` @ June 2022: Value 1,701.00 is 3.2 std devs from mean 636.48 (stddev=329.90)
- [info] **East Jaintia Hills** | `branch_network__atm_rural` @ June 2020: Value 10.00 is 3.2 std devs from mean 14.65 (stddev=1.43)
- [info] **East Jaintia Hills** | `branch_network__atm_urban` @ September 2024: Value 1.00 is 4.7 std devs from mean 0.04 (stddev=0.20)
- [info] **East Jaintia Hills** | `branch_network__branch_urban` @ June 2020: Value 1.00 is 3.2 std devs from mean 0.09 (stddev=0.28)
- [info] **East Jaintia Hills** | `branch_network__branch_urban` @ December 2024: Value 1.00 is 3.2 std devs from mean 0.09 (stddev=0.28)
- [info] **East Jaintia Hills** | `branch_network__total_atm` @ June 2020: Value 10.00 is 3.0 std devs from mean 16.91 (stddev=2.30)
- [info] **East Jaintia Hills** | `credit_deposit_ratio__adv_semi_urban` @ March 2022: Value 14,249.98 is 4.5 std devs from mean 5,089.39 (stddev=2,038.54)
- [info] **East Jaintia Hills** | `credit_deposit_ratio__adv_urban` @ September 2024: Value 4,668.83 is 3.2 std devs from mean 828.30 (stddev=1,211.37)
- [info] **East Jaintia Hills** | `credit_deposit_ratio__cd_ratio_rural` @ June 2021: Value 0.80 is 3.0 std devs from mean 17.61 (stddev=5.59)
- [info] **East Jaintia Hills** | `credit_deposit_ratio__cd_ratio_semi_urban` @ March 2022: Value 48.34 is 4.5 std devs from mean 17.76 (stddev=6.85)
- [info] **East Jaintia Hills** | `credit_deposit_ratio__dep_rural` @ June 2021: Value 1,697,541.21 is 4.7 std devs from mean 193,590.81 (stddev=321,312.23)
- [info] **East Jaintia Hills** | `credit_deposit_ratio__overall_cd_ratio` @ June 2021: Value 1.03 is 3.2 std devs from mean 18.09 (stddev=5.38)

*...and 585 more issues of this type (run with --verbose for full output)*


### Mizoram


#### 10X Jump (1471 issues)

- [**CRITICAL**] **Champhai** | `shg__shg_bl` @ December 2017: Value jumped 79.5x: 0.44 (September 2016) -> 35.00 (December 2017)
- [**CRITICAL**] **Aizawl** | `flc_report__flc_code` @ March 2021: Value dropped to 1.07%: 3,001.00 (March 2017) -> 32.00 (March 2021)
- [**CRITICAL**] **Lunglei** | `flc_report__flc_code` @ March 2021: Value dropped to 1.00%: 3,201.00 (March 2017) -> 32.00 (March 2021)
- [**CRITICAL**] **Mamit** | `flc_report__flc_code` @ March 2021: Value dropped to 0.97%: 3,301.00 (March 2017) -> 32.00 (March 2021)
- [**CRITICAL**] **Serchhip** | `flc_report__flc_code` @ March 2021: Value dropped to 0.04%: 89,701.00 (March 2017) -> 32.00 (March 2021)
- [**CRITICAL**] **Serchhip** | `flc_report__noofparticipants` @ March 2021: Value dropped to 2.90%: 861.00 (March 2017) -> 25.00 (March 2021)
- [**CRITICAL**] **Aizawl** | `shg__sep_g_no` @ December 2020: Value dropped to 6.67%: 30.00 (December 2017) -> 2.00 (December 2020)
- [**CRITICAL**] **Aizawl** | `branch_network__bc_other` @ March 2024: Value dropped to 8.13%: 123.00 (December 2023) -> 10.00 (March 2024)
- [**CRITICAL**] **Aizawl** | `branch_network__bc_other` @ June 2024: Value jumped 14.8x: 10.00 (March 2024) -> 148.00 (June 2024)
- [**CRITICAL**] **Aizawl** | `credit_deposit_ratio__adv_semi_urban` @ December 2021: Value dropped to 1.97%: 1,910.84 (September 2021) -> 37.59 (December 2021)
- [**CRITICAL**] **Aizawl** | `credit_deposit_ratio__adv_semi_urban` @ December 2022: Value jumped 34.3x: 35.78 (September 2022) -> 1,227.54 (December 2022)
- [**CRITICAL**] **Aizawl** | `credit_deposit_ratio__adv_semi_urban` @ March 2023: Value dropped to 6.00%: 1,227.54 (December 2022) -> 73.66 (March 2023)
- [**CRITICAL**] **Aizawl** | `credit_deposit_ratio__adv_semi_urban` @ September 2023: Value jumped 42.1x: 270.74 (June 2023) -> 11,403.45 (September 2023)
- [**CRITICAL**] **Aizawl** | `credit_deposit_ratio__adv_semi_urban` @ December 2023: Value dropped to 0.86%: 11,403.45 (September 2023) -> 97.51 (December 2023)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bharat_qr_code_a_c` @ September 2021: Value jumped 1770.6x: 472.00 (June 2021) -> 835,714.00 (September 2021)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bharat_qr_code_a_c` @ March 2022: Value dropped to 0.21%: 2,220,318.00 (December 2021) -> 4,711.00 (March 2022)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bharat_qr_code_a_c` @ September 2022: Value dropped to 8.63%: 42,571.00 (June 2022) -> 3,673.00 (September 2022)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bharat_qr_code_amt` @ June 2021: Value jumped 2913.0x: 102.86 (March 2021) -> 299,633.40 (June 2021)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bharat_qr_code_amt` @ September 2021: Value dropped to 7.84%: 299,633.40 (June 2021) -> 23,487.57 (September 2021)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bharat_qr_code_amt` @ June 2022: Value dropped to 1.54%: 241,659.01 (March 2022) -> 3,726.97 (June 2022)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_a_c` @ December 2020: Value jumped 123.3x: 19,317.00 (September 2020) -> 2,381,721.00 (December 2020)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_a_c` @ June 2021: Value dropped to 0.01%: 3,453,029.00 (March 2021) -> 323.00 (June 2021)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_a_c` @ September 2021: Value dropped to 4.33%: 323.00 (June 2021) -> 14.00 (September 2021)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_a_c` @ December 2021: Value jumped 17600.9x: 14.00 (September 2021) -> 246,412.00 (December 2021)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_a_c` @ June 2022: Value dropped to 0.28%: 738,106.00 (March 2022) -> 2,082.00 (June 2022)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_a_c` @ September 2022: Value jumped 3069.3x: 2,082.00 (June 2022) -> 6,390,243.00 (September 2022)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_a_c` @ December 2023: Value dropped to 0.04%: 11,657,652.00 (September 2023) -> 4,216.00 (December 2023)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_a_c` @ June 2024: Value dropped to 3.96%: 4,441.00 (March 2024) -> 176.00 (June 2024)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_amt` @ December 2020: Value jumped 1948.0x: 35.01 (September 2020) -> 68,200.94 (December 2020)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_amt` @ June 2021: Value dropped to 0.03%: 98,875.94 (March 2021) -> 28.01 (June 2021)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_amt` @ December 2021: Value jumped 197.9x: 32.00 (September 2021) -> 6,332.49 (December 2021)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_amt` @ June 2022: Value dropped to 0.47%: 19,147.47 (March 2022) -> 90.88 (June 2022)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_amt` @ December 2022: Value jumped 3166.4x: 83.61 (September 2022) -> 264,744.40 (December 2022)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_amt` @ December 2023: Value dropped to 4.19%: 274,452.69 (September 2023) -> 11,512.19 (December 2023)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_aadhaar_amt` @ June 2024: Value dropped to 2.88%: 11,320.42 (March 2024) -> 326.30 (June 2024)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_upi_a_c` @ December 2022: Value dropped to 1.80%: 330,450,322.00 (September 2022) -> 5,944,699.00 (December 2022)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_upi_amt` @ September 2020: Value jumped 188.4x: 17,313.99 (June 2020) -> 3,262,738.95 (September 2020)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_upi_amt` @ March 2022: Value jumped 148817.0x: 17,621,421.26 (December 2021) -> 2,622,366,324,408.61 (March 2022)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_upi_amt` @ June 2022: Value dropped to 0.00%: 2,622,366,324,408.61 (March 2022) -> 10,671,133.20 (June 2022)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_upi_amt` @ December 2022: Value dropped to 1.11%: 15,578,524.36 (September 2022) -> 173,537.12 (December 2022)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_upi_amt` @ September 2023: Value jumped 807.2x: 148,872.05 (June 2023) -> 120,170,824.28 (September 2023)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_upi_amt` @ March 2024: Value dropped to 0.55%: 195,781,035.43 (December 2023) -> 1,069,633.97 (March 2024)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_upi_amt` @ June 2024: Value jumped 76.3x: 1,069,633.97 (March 2024) -> 81,560,997.99 (June 2024)
- [**CRITICAL**] **Aizawl** | `digital_transactions__bhim_upi_amt` @ September 2024: Value dropped to 0.36%: 81,560,997.99 (June 2024) -> 294,501.49 (September 2024)
- [**CRITICAL**] **Aizawl** | `digital_transactions__debit_credit_cards_amt` @ September 2020: Value jumped 36849.3x: 9,797.88 (June 2020) -> 361,044,787.45 (September 2020)
- [**CRITICAL**] **Aizawl** | `digital_transactions__debit_credit_cards_amt` @ December 2020: Value dropped to 0.01%: 361,044,787.45 (September 2020) -> 44,666.13 (December 2020)
- [**CRITICAL**] **Aizawl** | `digital_transactions__debit_credit_cards_amt` @ June 2021: Value jumped 764.6x: 41,095.85 (March 2021) -> 31,422,786.73 (June 2021)
- [**CRITICAL**] **Aizawl** | `digital_transactions__debit_credit_cards_amt` @ September 2021: Value dropped to 0.04%: 31,422,786.73 (June 2021) -> 13,402.72 (September 2021)
- [**CRITICAL**] **Aizawl** | `digital_transactions__debit_credit_cards_amt` @ March 2022: Value jumped 40652.0x: 20,595.92 (December 2021) -> 837,265,254.92 (March 2022)
- [**CRITICAL**] **Aizawl** | `digital_transactions__debit_credit_cards_amt` @ June 2022: Value dropped to 0.00%: 837,265,254.92 (March 2022) -> 10,239.91 (June 2022)

*...and 1421 more issues of this type (run with --verbose for full output)*


#### Column Shift (10 issues)

- [**CRITICAL**] **Aizawl** | `investment_credit_agri_disbursement` @ December 2021: 1 field pair(s) in category 'investment_credit_agri_disbursement' appear to have swapped values
- [**CRITICAL**] **Champhai** | `branch_network` @ December 2020: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Champhai** | `branch_network` @ December 2025: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Champhai** | `pmegp` @ September 2022: 1 field pair(s) in category 'pmegp' appear to have swapped values
- [**CRITICAL**] **Champhai** | `msme_outstanding` @ September 2025: 1 field pair(s) in category 'msme_outstanding' appear to have swapped values
- [**CRITICAL**] **Kolasib** | `branch_network` @ December 2021: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Mamit** | `msme_outstanding` @ September 2024: 1 field pair(s) in category 'msme_outstanding' appear to have swapped values
- [**CRITICAL**] **Serchhip** | `branch_network` @ December 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Hnahthial** | `branch_network` @ June 2021: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Hnahthial** | `branch_network` @ March 2022: 2 field pair(s) in category 'branch_network' appear to have swapped values

#### Duplicate Field (90 issues)

- [WARNING] **ALL** | `uncategorized__agri_infrastructure_no vs uncategorized__ancillary_activities_no` @ ALL: Fields are 91% identical across 11 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__agri_infrastructure_no vs uncategorized__farm_mechanization_no` @ ALL: Fields are 100% identical across 11 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__agri_infrastructure_no vs uncategorized__fishery_no` @ ALL: Fields are 91% identical across 11 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__agri_infrastructure_no vs uncategorized__forestry_wastelan_no` @ ALL: Fields are 100% identical across 11 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__agri_infrastructure_no vs uncategorized__plantation_horticulture_no` @ ALL: Fields are 91% identical across 11 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__agri_infrastructure_no vs uncategorized__water_resource_no` @ ALL: Fields are 100% identical across 11 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__farm_mechanization_no vs uncategorized__forestry_wastelan_no` @ ALL: Fields are 91% identical across 22 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__farm_mechanization_no vs uncategorized__water_resource_no` @ ALL: Fields are 91% identical across 22 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__forestry_wastelan_no vs uncategorized__water_resource_no` @ ALL: Fields are 100% identical across 33 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__forestry_wastelan_no vs uncategorized__agri_infra_no` @ ALL: Fields are 95% identical across 22 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__forestry_wastelan_no vs uncategorized__farm_mech_no` @ ALL: Fields are 100% identical across 11 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__water_resource_no vs uncategorized__agri_infra_no` @ ALL: Fields are 95% identical across 22 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__water_resource_no vs uncategorized__farm_mech_no` @ ALL: Fields are 100% identical across 11 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__agri_infra_no vs uncategorized__farm_mech_no` @ ALL: Fields are 91% identical across 11 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__disbursement_no vs uncategorized__sanction_no` @ ALL: Fields are 91% identical across 11 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__jains vs uncategorized__zoroastrians` @ ALL: Fields are 91% identical across 11 data points in category 'uncategorized'
- [WARNING] **ALL** | `flc_report__noofparticipants vs flc_report__dateofcamp` @ ALL: Fields are 100% identical across 5 data points in category 'flc_report'
- [WARNING] **ALL** | `flc_report__s_no_of_camp vs flc_report__dateofcamp` @ ALL: Fields are 100% identical across 5 data points in category 'flc_report'
- [WARNING] **ALL** | `branch_network__atm_semi_urban vs branch_network__semi_urban` @ ALL: Fields are 95% identical across 154 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__atm_urban vs branch_network__urban` @ ALL: Fields are 97% identical across 154 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_fixed vs branch_network__csp_outlet_fixed` @ ALL: Fields are 100% identical across 11 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_other vs branch_network__others` @ ALL: Fields are 94% identical across 154 data points in category 'branch_network'
- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio_semi_urban vs credit_deposit_ratio__semi_urban` @ ALL: Fields are 98% identical across 41 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__overall_cd_ratio vs credit_deposit_ratio__overall` @ ALL: Fields are 100% identical across 44 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__total_advance vs credit_deposit_ratio__total` @ ALL: Fields are 98% identical across 44 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `minority_disbursement__jains_amt vs minority_disbursement__jains_no` @ ALL: Fields are 97% identical across 253 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__jains_amt vs minority_disbursement__zorastrians_amt` @ ALL: Fields are 95% identical across 253 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__jains_amt vs minority_disbursement__zorastrians_no` @ ALL: Fields are 95% identical across 253 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__jains_amt vs minority_disbursement__jains` @ ALL: Fields are 100% identical across 11 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__jains_amt vs minority_disbursement__zoroastrians` @ ALL: Fields are 100% identical across 11 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__jains_no vs minority_disbursement__zorastrians_amt` @ ALL: Fields are 95% identical across 253 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__jains_no vs minority_disbursement__zorastrians_no` @ ALL: Fields are 96% identical across 253 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__jains_no vs minority_disbursement__jains` @ ALL: Fields are 100% identical across 11 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__jains_no vs minority_disbursement__zoroastrians` @ ALL: Fields are 100% identical across 11 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__zorastrians_amt vs minority_disbursement__zorastrians_no` @ ALL: Fields are 97% identical across 253 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__zorastrians_amt vs minority_disbursement__jains` @ ALL: Fields are 100% identical across 11 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__zorastrians_amt vs minority_disbursement__zoroastrians` @ ALL: Fields are 100% identical across 11 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__zorastrians_no vs minority_disbursement__jains` @ ALL: Fields are 100% identical across 11 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__zorastrians_no vs minority_disbursement__zoroastrians` @ ALL: Fields are 100% identical across 11 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `minority_disbursement__jains vs minority_disbursement__zoroastrians` @ ALL: Fields are 100% identical across 11 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `nrlm__disbursement_target vs nrlm__outstanding_target` @ ALL: Fields are 100% identical across 10 data points in category 'nrlm'
- [WARNING] **ALL** | `education_loan__education_no vs education_loan__agriculture_no` @ ALL: Fields are 100% identical across 11 data points in category 'education_loan'
- [WARNING] **ALL** | `education_loan__education_no vs education_loan__export_cr_no` @ ALL: Fields are 100% identical across 11 data points in category 'education_loan'
- [WARNING] **ALL** | `education_loan__education_no vs education_loan__msme_no` @ ALL: Fields are 100% identical across 11 data points in category 'education_loan'
- [WARNING] **ALL** | `education_loan__disbursed vs education_loan__sanctioned` @ ALL: Fields are 91% identical across 11 data points in category 'education_loan'
- [WARNING] **ALL** | `education_loan__agriculture_no vs education_loan__export_cr_no` @ ALL: Fields are 100% identical across 11 data points in category 'education_loan'
- [WARNING] **ALL** | `education_loan__agriculture_no vs education_loan__msme_no` @ ALL: Fields are 100% identical across 11 data points in category 'education_loan'
- [WARNING] **ALL** | `education_loan__export_cr_no vs education_loan__msme_no` @ ALL: Fields are 100% identical across 11 data points in category 'education_loan'
- [WARNING] **ALL** | `acp_disbursement_agri__agri_infra vs acp_disbursement_agri__farm_mechanization` @ ALL: Fields are 91% identical across 11 data points in category 'acp_disbursement_agri'
- [WARNING] **ALL** | `acp_disbursement_agri__agri_infra vs acp_disbursement_agri__forestry_wasteland_dev` @ ALL: Fields are 91% identical across 11 data points in category 'acp_disbursement_agri'

*...and 40 more issues of this type (run with --verbose for full output)*


#### Outlier (387 issues)

- [info] **Champhai** | `uncategorized__percentage` @ December 2017: Value 404.32 is 3.2 std devs from mean 51.03 (stddev=110.49)
- [info] **Kolasib** | `uncategorized__percentage` @ March 2017: Value 272.98 is 3.2 std devs from mean 44.60 (stddev=71.15)
- [info] **Aizawl** | `branch_network__branch_semi_urban` @ June 2020: Value 26.00 is 4.5 std devs from mean 2.09 (stddev=5.32)
- [info] **Aizawl** | `credit_deposit_ratio__adv_semi_urban` @ September 2023: Value 11,403.45 is 3.2 std devs from mean 1,865.88 (stddev=3,024.64)
- [info] **Aizawl** | `credit_deposit_ratio__dep_rural` @ September 2025: Value 97,559.02 is 3.7 std devs from mean 51,859.11 (stddev=12,470.06)
- [info] **Aizawl** | `credit_deposit_ratio__dep_semi_urban` @ June 2020: Value 35,649.25 is 3.8 std devs from mean 4,044.83 (stddev=8,270.33)
- [info] **Aizawl** | `digital_transactions__bharat_qr_code_a_c` @ December 2021: Value 2,220,318.00 is 4.4 std devs from mean 148,575.87 (stddev=472,531.85)
- [info] **Aizawl** | `digital_transactions__bharat_qr_code_amt` @ June 2021: Value 299,633.40 is 3.6 std devs from mean 28,582.31 (stddev=76,281.11)
- [info] **Aizawl** | `digital_transactions__bhim_aadhaar_amt` @ March 2023: Value 367,407.20 is 3.0 std devs from mean 54,815.98 (stddev=103,137.36)
- [info] **Aizawl** | `digital_transactions__bhim_upi_a_c` @ March 2022: Value 575,047,462.00 is 3.1 std devs from mean 115,723,253.52 (stddev=147,274,549.17)
- [info] **Aizawl** | `digital_transactions__bhim_upi_amt` @ March 2022: Value 2,622,366,324,408.61 is 4.7 std devs from mean 114,037,774,382.87 (stddev=534,777,445,733.86)
- [info] **Aizawl** | `digital_transactions__debit_credit_cards_amt` @ March 2022: Value 837,265,254.92 is 4.3 std devs from mean 57,648,784.17 (stddev=181,694,022.65)
- [info] **Aizawl** | `digital_transactions__imps_amt` @ March 2022: Value 1,592,829,558,914.04 is 4.7 std devs from mean 69,278,179,084.25 (stddev=324,822,249,541.99)
- [info] **Aizawl** | `fi_kcc__aadhaar_authenticated_sb_accounts` @ June 2020: Value 243,328.00 is 3.3 std devs from mean 128,900.65 (stddev=35,106.02)
- [info] **Aizawl** | `fi_kcc__rupay_card_issued_in_kcc` @ March 2024: Value 7,895.00 is 4.2 std devs from mean 2,257.30 (stddev=1,343.65)
- [info] **Aizawl** | `minority_disbursement__christians_amt` @ June 2024: Value 20,658,934.51 is 4.7 std devs from mean 950,640.55 (stddev=4,201,993.53)
- [info] **Aizawl** | `minority_disbursement__jains_amt` @ December 2025: Value 68.00 is 4.7 std devs from mean 3.15 (stddev=13.86)
- [info] **Aizawl** | `minority_disbursement__jains_no` @ December 2025: Value 2.00 is 4.2 std devs from mean 0.13 (stddev=0.45)
- [info] **Aizawl** | `minority_disbursement__total_amt` @ June 2024: Value 20,659,639.59 is 4.7 std devs from mean 952,145.55 (stddev=4,201,832.35)
- [info] **Aizawl** | `minority_disbursement__zorastrians_amt` @ December 2025: Value 0.77 is 4.4 std devs from mean 0.04 (stddev=0.16)
- [info] **Aizawl** | `minority_disbursement__zorastrians_no` @ December 2025: Value 2.00 is 4.2 std devs from mean 0.13 (stddev=0.45)
- [info] **Aizawl** | `nrlm__irregular_no` @ December 2025: Value 105.00 is 3.1 std devs from mean 30.39 (stddev=24.38)
- [info] **Aizawl** | `nrlm__npa_pct` @ September 2022: Value 3.25 is 3.1 std devs from mean 0.85 (stddev=0.76)
- [info] **Aizawl** | `pmjdy__deposits_held_in_a_c_amt` @ December 2025: Value 2,863,620.47 is 4.1 std devs from mean 255,060.23 (stddev=636,907.28)
- [info] **Aizawl** | `pmjdy__no_of_rupay_card_issued` @ September 2023: Value 269,004.00 is 4.6 std devs from mean 57,876.00 (stddev=46,351.73)
- [info] **Aizawl** | `pmjdy__no_of_zero_balance_a_c` @ September 2023: Value 31,524.00 is 3.1 std devs from mean 13,601.35 (stddev=5,839.65)
- [info] **Aizawl** | `pmjdy__rural_no` @ March 2021: Value 52,541.00 is 4.1 std devs from mean 25,992.39 (stddev=6,449.69)
- [info] **Aizawl** | `sc_st_finance__sc_disbursement_no` @ December 2023: Value 557.00 is 4.6 std devs from mean 49.70 (stddev=109.77)
- [info] **Aizawl** | `shg__cy_credit_linked_amt` @ March 2023: Value 707.86 is 3.0 std devs from mean 194.76 (stddev=170.58)
- [info] **Aizawl** | `shg__cy_savings_linked_amt` @ December 2022: Value 706.15 is 4.5 std devs from mean 51.61 (stddev=144.53)
- [info] **Aizawl** | `shg__savings_linked_amt` @ March 2023: Value 1,662.53 is 3.8 std devs from mean 186.22 (stddev=388.16)
- [info] **Champhai** | `branch_network__atm_urban` @ June 2025: Value 1.00 is 4.7 std devs from mean 0.04 (stddev=0.20)
- [info] **Champhai** | `branch_network__branch_semi_urban` @ June 2020: Value 8.00 is 3.1 std devs from mean 12.22 (stddev=1.38)
- [info] **Champhai** | `branch_network__branch_urban` @ June 2020: Value 2.00 is 3.5 std devs from mean 0.22 (stddev=0.51)
- [info] **Champhai** | `credit_deposit_ratio__adv_urban` @ June 2025: Value 5,628.59 is 4.6 std devs from mean 466.44 (stddev=1,120.00)
- [info] **Champhai** | `credit_deposit_ratio__dep_urban` @ June 2025: Value 9,575.04 is 4.7 std devs from mean 416.31 (stddev=1,952.65)
- [info] **Champhai** | `digital_transactions__bharat_qr_code_a_c` @ December 2021: Value 118,462.00 is 4.4 std devs from mean 7,317.39 (stddev=25,251.69)
- [info] **Champhai** | `digital_transactions__bharat_qr_code_amt` @ December 2021: Value 3,825.05 is 4.4 std devs from mean 295.33 (stddev=801.20)
- [info] **Champhai** | `digital_transactions__bhim_aadhaar_amt` @ March 2023: Value 22,279.37 is 3.0 std devs from mean 3,312.43 (stddev=6,281.17)
- [info] **Champhai** | `digital_transactions__bhim_upi_a_c` @ March 2022: Value 43,121,586.00 is 3.1 std devs from mean 8,830,840.96 (stddev=11,093,173.00)
- [info] **Champhai** | `digital_transactions__bhim_upi_amt` @ March 2022: Value 204,555,011,150.84 is 4.7 std devs from mean 8,894,008,826.19 (stddev=41,715,065,860.34)
- [info] **Champhai** | `digital_transactions__debit_credit_cards_amt` @ March 2022: Value 33,405,025.42 is 3.6 std devs from mean 2,590,381.08 (stddev=8,457,515.36)
- [info] **Champhai** | `digital_transactions__imps_amt` @ March 2022: Value 208,348,570,896.71 is 4.7 std devs from mean 9,059,217,905.25 (stddev=42,488,632,822.40)
- [info] **Champhai** | `digital_transactions__ussd_amt` @ March 2024: Value 1,976.45 is 3.7 std devs from mean 339.61 (stddev=441.56)
- [info] **Champhai** | `fi_kcc__aadhaar_authenticated_sb_accounts` @ June 2020: Value 27,068.00 is 3.8 std devs from mean 12,729.13 (stddev=3,805.51)
- [info] **Champhai** | `fi_kcc__inactive_csps` @ March 2021: Value 73,380.00 is 3.1 std devs from mean 8,034.26 (stddev=20,944.89)
- [info] **Champhai** | `minority_disbursement__christians_amt` @ March 2022: Value 42,383.04 is 4.5 std devs from mean 5,730.03 (stddev=8,141.54)
- [info] **Champhai** | `minority_disbursement__sikhs_amt` @ December 2020: Value 3.66 is 3.2 std devs from mean 0.37 (stddev=1.04)
- [info] **Champhai** | `minority_disbursement__sikhs_amt` @ March 2021: Value 3.66 is 3.2 std devs from mean 0.37 (stddev=1.04)
- [info] **Champhai** | `minority_disbursement__total_amt` @ March 2022: Value 42,393.54 is 4.5 std devs from mean 5,734.73 (stddev=8,143.42)

*...and 337 more issues of this type (run with --verbose for full output)*


#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 15 quarter(s): June 2015, September 2015, December 2015, March 2016, June 2016, December 2016, March 2018, June 2018, September 2018, December 2018 ...and 5 more

### Nagaland


#### 10X Jump (888 issues)

- [**CRITICAL**] **Dimapur** | `housing_pmay__disbursed_amt` @ June 2019: Value dropped to 1.74%: 2,340.61 (March 2019) -> 40.67 (June 2019)
- [**CRITICAL**] **Dimapur** | `housing_pmay__disbursed_no` @ June 2019: Value dropped to 6.67%: 120.00 (March 2019) -> 8.00 (June 2019)
- [**CRITICAL**] **Dimapur** | `housing_pmay__sanctioned_amt` @ June 2019: Value dropped to 3.00%: 3,239.61 (March 2019) -> 97.17 (June 2019)
- [**CRITICAL**] **Dimapur** | `housing_pmay__sanctioned_no` @ June 2019: Value dropped to 6.67%: 120.00 (March 2019) -> 8.00 (June 2019)
- [**CRITICAL**] **Dimapur** | `kcc__current_year_limit_sanctioned` @ June 2019: Value dropped to 8.36%: 1,699.50 (March 2019) -> 142.10 (June 2019)
- [**CRITICAL**] **Dimapur** | `kcc__current_year_number_of_cards_issued` @ June 2019: Value dropped to 5.93%: 2,835.00 (March 2019) -> 168.00 (June 2019)
- [**CRITICAL**] **Dimapur** | `nrlm__demand_raised` @ June 2019: Value dropped to 9.54%: 29.97 (March 2019) -> 2.86 (June 2019)
- [**CRITICAL**] **Dimapur** | `nrlm__recovery_amt` @ June 2019: Value dropped to 2.58%: 26.00 (March 2019) -> 0.67 (June 2019)
- [**CRITICAL**] **Kiphire** | `kcc__current_year_limit_sanctioned` @ June 2019: Value dropped to 5.20%: 255.32 (March 2019) -> 13.28 (June 2019)
- [**CRITICAL**] **Kiphire** | `kcc__current_year_number_of_cards_issued` @ June 2019: Value dropped to 8.78%: 467.00 (March 2019) -> 41.00 (June 2019)
- [**CRITICAL**] **Kohima** | `housing_pmay__disbursed_amt` @ June 2019: Value dropped to 8.93%: 607.38 (March 2019) -> 54.23 (June 2019)
- [**CRITICAL**] **Kohima** | `housing_pmay__sanctioned_amt` @ June 2019: Value dropped to 9.10%: 780.83 (March 2019) -> 71.06 (June 2019)
- [**CRITICAL**] **Kohima** | `kcc__current_year_limit_sanctioned` @ June 2019: Value dropped to 0.80%: 842.24 (March 2019) -> 6.70 (June 2019)
- [**CRITICAL**] **Kohima** | `kcc__current_year_number_of_cards_issued` @ June 2019: Value dropped to 2.85%: 1,124.00 (March 2019) -> 32.00 (June 2019)
- [**CRITICAL**] **Kohima** | `nrlm__total_outstanding` @ June 2019: Value dropped to 6.68%: 32.35 (March 2019) -> 2.16 (June 2019)
- [**CRITICAL**] **Longleng** | `kcc__current_year_limit_sanctioned` @ June 2019: Value dropped to 2.26%: 52.31 (March 2019) -> 1.18 (June 2019)
- [**CRITICAL**] **Longleng** | `kcc__current_year_number_of_cards_issued` @ June 2019: Value dropped to 1.68%: 119.00 (March 2019) -> 2.00 (June 2019)
- [**CRITICAL**] **Longleng** | `pmegp__demand_raised` @ June 2019: Value dropped to 4.37%: 150.00 (March 2019) -> 6.55 (June 2019)
- [**CRITICAL**] **Longleng** | `pmegp__overdues` @ June 2019: Value dropped to 3.48%: 149.04 (March 2019) -> 5.19 (June 2019)
- [**CRITICAL**] **Longleng** | `social_security__pmjjby_no` @ September 2019: Value jumped 22.0x: 3.00 (March 2019) -> 66.00 (September 2019)
- [**CRITICAL**] **Longleng** | `social_security__pmsby_no` @ September 2019: Value jumped 107.0x: 1.00 (March 2019) -> 107.00 (September 2019)
- [**CRITICAL**] **Mokokchung** | `housing_pmay__sanctioned_amt` @ June 2019: Value dropped to 9.25%: 132.95 (March 2019) -> 12.30 (June 2019)
- [**CRITICAL**] **Mokokchung** | `kcc__current_year_limit_sanctioned` @ June 2019: Value dropped to 7.59%: 4,552.65 (March 2019) -> 345.41 (June 2019)
- [**CRITICAL**] **Mokokchung** | `kcc__current_year_number_of_cards_issued` @ June 2019: Value dropped to 5.75%: 7,091.00 (March 2019) -> 408.00 (June 2019)
- [**CRITICAL**] **Mon** | `kcc__current_year_limit_sanctioned` @ June 2019: Value dropped to 5.57%: 107.73 (March 2019) -> 6.00 (June 2019)
- [**CRITICAL**] **Mon** | `kcc__current_year_limit_sanctioned` @ September 2019: Value jumped 12.9x: 6.00 (June 2019) -> 77.36 (September 2019)
- [**CRITICAL**] **Mon** | `kcc__current_year_number_of_cards_issued` @ June 2019: Value dropped to 9.30%: 215.00 (March 2019) -> 20.00 (June 2019)
- [**CRITICAL**] **Mon** | `pmegp__demand_raised` @ June 2019: Value dropped to 2.11%: 566.00 (March 2019) -> 11.95 (June 2019)
- [**CRITICAL**] **Mon** | `pmegp__overdues` @ June 2019: Value dropped to 1.77%: 562.20 (March 2019) -> 9.95 (June 2019)
- [**CRITICAL**] **Mon** | `social_security__pmjjby_cumml_no` @ September 2019: Value dropped to 7.48%: 5,455.00 (March 2019) -> 408.00 (September 2019)
- [**CRITICAL**] **Peren** | `kcc__current_year_limit_sanctioned` @ June 2019: Value dropped to 3.93%: 1,503.99 (March 2019) -> 59.12 (June 2019)
- [**CRITICAL**] **Peren** | `kcc__current_year_number_of_cards_issued` @ June 2019: Value dropped to 3.73%: 2,334.00 (March 2019) -> 87.00 (June 2019)
- [**CRITICAL**] **Peren** | `social_security__pmjjby_no` @ September 2019: Value dropped to 8.20%: 61.00 (March 2019) -> 5.00 (September 2019)
- [**CRITICAL**] **Peren** | `social_security__pmsby_no` @ September 2019: Value dropped to 9.69%: 258.00 (March 2019) -> 25.00 (September 2019)
- [**CRITICAL**] **Phek** | `nrlm__total_outstanding` @ June 2019: Value dropped to 0.44%: 13.50 (March 2019) -> 0.06 (June 2019)
- [**CRITICAL**] **Wokha** | `pmegp__demand_raised` @ September 2019: Value dropped to 0.62%: 303.20 (June 2019) -> 1.88 (September 2019)
- [**CRITICAL**] **Wokha** | `pmegp__overdues` @ September 2019: Value dropped to 0.57%: 303.12 (June 2019) -> 1.74 (September 2019)
- [**CRITICAL**] **Wokha** | `pmegp__recovery_amt` @ June 2019: Value dropped to 0.75%: 10.72 (March 2019) -> 0.08 (June 2019)
- [**CRITICAL**] **Zunheboto** | `pmegp__demand_raised` @ June 2019: Value dropped to 7.24%: 250.00 (March 2019) -> 18.11 (June 2019)
- [**CRITICAL**] **Zunheboto** | `pmegp__overdues` @ June 2019: Value dropped to 6.64%: 246.40 (March 2019) -> 16.36 (June 2019)
- [**CRITICAL**] **Zunheboto** | `social_security__pmjdy_no` @ September 2019: Value jumped 15.9x: 71.00 (March 2019) -> 1,132.00 (September 2019)
- [**CRITICAL**] **Dimapur** | `branch_network__bc_other` @ December 2022: Value jumped 27.4x: 17.00 (September 2022) -> 466.00 (December 2022)
- [**CRITICAL**] **Dimapur** | `branch_network__bc_other` @ March 2023: Value dropped to 3.22%: 466.00 (December 2022) -> 15.00 (March 2023)
- [**CRITICAL**] **Dimapur** | `digital_transactions__bharat_qr_code_a_c` @ September 2021: Value jumped 54.9x: 59.00 (June 2021) -> 3,242.00 (September 2021)
- [**CRITICAL**] **Dimapur** | `digital_transactions__bharat_qr_code_amt` @ September 2020: Value dropped to 0.12%: 125,714.16 (June 2020) -> 147.78 (September 2020)
- [**CRITICAL**] **Dimapur** | `digital_transactions__bharat_qr_code_amt` @ June 2021: Value dropped to 4.43%: 74.95 (March 2021) -> 3.32 (June 2021)
- [**CRITICAL**] **Dimapur** | `digital_transactions__bharat_qr_code_amt` @ September 2021: Value jumped 1076.1x: 3.32 (June 2021) -> 3,572.80 (September 2021)
- [**CRITICAL**] **Dimapur** | `digital_transactions__bharat_qr_code_amt` @ March 2022: Value jumped 120.7x: 7,490.76 (December 2021) -> 903,865.57 (March 2022)
- [**CRITICAL**] **Dimapur** | `digital_transactions__bharat_qr_code_amt` @ June 2022: Value dropped to 0.47%: 903,865.57 (March 2022) -> 4,265.09 (June 2022)
- [**CRITICAL**] **Dimapur** | `digital_transactions__bharat_qr_code_amt` @ March 2023: Value jumped 12.6x: 2,562.14 (December 2022) -> 32,285.97 (March 2023)

*...and 838 more issues of this type (run with --verbose for full output)*


#### Column Shift (16 issues)

- [**CRITICAL**] **Kiphire** | `branch_network` @ September 2020: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Kiphire** | `branch_network` @ September 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Kiphire** | `branch_network` @ March 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Kiphire** | `branch_network` @ December 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Kiphire** | `minority_disbursement` @ March 2022: 1 field pair(s) in category 'minority_disbursement' appear to have swapped values
- [**CRITICAL**] **Kiphire** | `sc_st_finance` @ December 2022: 1 field pair(s) in category 'sc_st_finance' appear to have swapped values
- [**CRITICAL**] **Kohima** | `minority_disbursement` @ September 2020: 1 field pair(s) in category 'minority_disbursement' appear to have swapped values
- [**CRITICAL**] **Mokokchung** | `branch_network` @ June 2021: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Mokokchung** | `branch_network` @ March 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Mon** | `branch_network` @ March 2022: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Mon** | `branch_network` @ September 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Tuensang** | `sc_st_finance` @ September 2020: 1 field pair(s) in category 'sc_st_finance' appear to have swapped values
- [**CRITICAL**] **Wokha** | `branch_network` @ March 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Wokha** | `branch_network` @ June 2024: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Zunheboto** | `branch_network` @ March 2021: 1 field pair(s) in category 'branch_network' appear to have swapped values
- [**CRITICAL**] **Niuland** | `branch_network` @ June 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values

#### Duplicate Field (52 issues)

- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio_rural vs credit_deposit_ratio__cdr_rural` @ ALL: Fields are 100% identical across 16 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio_semi_urban vs credit_deposit_ratio__cdr_semi_urban` @ ALL: Fields are 100% identical across 14 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `housing_pmay__disbursed_no vs housing_pmay__sanctioned_no` @ ALL: Fields are 95% identical across 22 data points in category 'housing_pmay'
- [WARNING] **ALL** | `housing_pmay__current_year_disbursed_under_pmay_amt vs housing_pmay__current_year_disbursed_under_pmay_no` @ ALL: Fields are 100% identical across 16 data points in category 'housing_pmay'
- [WARNING] **ALL** | `housing_pmay__housing_loan_eligible_under_pmay_o_s_amt vs housing_pmay__pmay_o_s_amt` @ ALL: Fields are 100% identical across 16 data points in category 'housing_pmay'
- [WARNING] **ALL** | `housing_pmay__housing_loan_eligible_under_pmay_o_s_no vs housing_pmay__pmay_o_s_no` @ ALL: Fields are 100% identical across 16 data points in category 'housing_pmay'
- [WARNING] **ALL** | `nrlm__cy_shg_amt vs nrlm__current_year_self_help_group_amt` @ ALL: Fields are 100% identical across 16 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__cy_shg_no vs nrlm__current_year_self_help_group_no` @ ALL: Fields are 100% identical across 16 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__irregular_amt vs nrlm__nrlm_irregular_a_c_amt` @ ALL: Fields are 100% identical across 16 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__irregular_no vs nrlm__nrlm_irregular_a_c_no` @ ALL: Fields are 100% identical across 16 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__npa_amt vs nrlm__nrlm_npa_amt` @ ALL: Fields are 100% identical across 16 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__npa_no vs nrlm__nrlm_npa_no` @ ALL: Fields are 100% identical across 16 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__npa_pct vs nrlm__nrlm_npa_pct` @ ALL: Fields are 100% identical across 16 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__os_amt vs nrlm__nrlm_o_s_amt` @ ALL: Fields are 100% identical across 16 data points in category 'nrlm'
- [WARNING] **ALL** | `nrlm__os_no vs nrlm__nrlm_o_s_no` @ ALL: Fields are 100% identical across 16 data points in category 'nrlm'
- [WARNING] **ALL** | `pmegp__cy_disbursed_no vs pmegp__cy_disbursed_a_c_no` @ ALL: Fields are 100% identical across 16 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__cy_sanction_no vs pmegp__cy_sanction_a_c_no` @ ALL: Fields are 100% identical across 16 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__npa_amt vs pmegp__pmegp_npa_amt` @ ALL: Fields are 100% identical across 16 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__npa_no vs pmegp__pmegp_npa_no` @ ALL: Fields are 100% identical across 16 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__npa_pct vs pmegp__pmegp_npa_pct` @ ALL: Fields are 100% identical across 16 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__os_amt vs pmegp__pmegp_o_s_amt` @ ALL: Fields are 100% identical across 16 data points in category 'pmegp'
- [WARNING] **ALL** | `pmegp__os_no vs pmegp__pmegp_o_s_no` @ ALL: Fields are 100% identical across 16 data points in category 'pmegp'
- [WARNING] **ALL** | `recovery_bakijai__amount_of_cases_add_during_the_quarter vs recovery_bakijai__number_of_cases_add_during_the_quarter` @ ALL: Fields are 94% identical across 33 data points in category 'recovery_bakijai'
- [WARNING] **ALL** | `branch_network__bc_fixed vs branch_network__out_of_total_csp_fixed_point_csp` @ ALL: Fields are 100% identical across 16 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_other vs branch_network__out_of_total_csp_other_csp` @ ALL: Fields are 100% identical across 16 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__bc_total vs branch_network__total_csp` @ ALL: Fields are 100% identical across 16 data points in category 'branch_network'
- [WARNING] **ALL** | `minority_disbursement__zorastrians_amt vs minority_disbursement__zorastrians_no` @ ALL: Fields are 94% identical across 315 data points in category 'minority_disbursement'
- [WARNING] **ALL** | `pmjdy__deposits_held_in_a_c_amt vs pmjdy__amt_deposits_held_in_the_a_c` @ ALL: Fields are 100% identical across 16 data points in category 'pmjdy'
- [WARNING] **ALL** | `pmjdy__rupay_card_activated vs pmjdy__no_of_rupay_card_activated` @ ALL: Fields are 100% identical across 16 data points in category 'pmjdy'
- [WARNING] **ALL** | `shg__credit_linked_amt vs shg__current_fy_credit_linked_amt` @ ALL: Fields are 100% identical across 16 data points in category 'shg'
- [WARNING] **ALL** | `shg__credit_linked_no vs shg__current_fy_credit_linked_no` @ ALL: Fields are 100% identical across 16 data points in category 'shg'
- [WARNING] **ALL** | `shg__credit_linked_no_cy vs shg__during_the_quarter_credit_linked_no` @ ALL: Fields are 100% identical across 16 data points in category 'shg'
- [WARNING] **ALL** | `shg__cy_credit_linked_amt vs shg__during_the_quarter_credit_linked_amt` @ ALL: Fields are 100% identical across 16 data points in category 'shg'
- [WARNING] **ALL** | `shg__cy_savings_linked_amt vs shg__during_the_quarter_savings_linked_amt` @ ALL: Fields are 100% identical across 16 data points in category 'shg'
- [WARNING] **ALL** | `shg__npa_amt vs shg__shg_npa_amt` @ ALL: Fields are 100% identical across 16 data points in category 'shg'
- [WARNING] **ALL** | `shg__npa_no vs shg__shg_npa_no` @ ALL: Fields are 100% identical across 16 data points in category 'shg'
- [WARNING] **ALL** | `shg__npa_pct vs shg__shg_npa_pct` @ ALL: Fields are 100% identical across 16 data points in category 'shg'
- [WARNING] **ALL** | `shg__os_amt vs shg__shg_o_s_amt` @ ALL: Fields are 100% identical across 16 data points in category 'shg'
- [WARNING] **ALL** | `shg__os_no vs shg__shg_o_s_no` @ ALL: Fields are 100% identical across 16 data points in category 'shg'
- [WARNING] **ALL** | `shg__savings_linked_amt vs shg__current_fy_savings_linked_amt` @ ALL: Fields are 100% identical across 16 data points in category 'shg'
- [WARNING] **ALL** | `shg__savings_linked_no vs shg__current_fy_savings_linked_no` @ ALL: Fields are 100% identical across 16 data points in category 'shg'
- [WARNING] **ALL** | `shg__savings_linked_no_cy vs shg__during_the_quarter_savings_linked_no` @ ALL: Fields are 100% identical across 16 data points in category 'shg'
- [WARNING] **ALL** | `non_ps_npa__agri_nps_amt vs non_ps_npa__agri_nps_no` @ ALL: Fields are 93% identical across 28 data points in category 'non_ps_npa'
- [WARNING] **ALL** | `non_ps_npa__education_nps_amt vs non_ps_npa__education_nps_no` @ ALL: Fields are 96% identical across 28 data points in category 'non_ps_npa'
- [WARNING] **ALL** | `acp_disbursement_other_ps__renewable_amt vs acp_disbursement_other_ps__renewable_no` @ ALL: Fields are 100% identical across 16 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__renewable_amt vs acp_disbursement_other_ps__social_infra_amt` @ ALL: Fields are 100% identical across 16 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__renewable_amt vs acp_disbursement_other_ps__social_infra_no` @ ALL: Fields are 100% identical across 16 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__renewable_no vs acp_disbursement_other_ps__social_infra_amt` @ ALL: Fields are 100% identical across 16 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__renewable_no vs acp_disbursement_other_ps__social_infra_no` @ ALL: Fields are 100% identical across 16 data points in category 'acp_disbursement_other_ps'
- [WARNING] **ALL** | `acp_disbursement_other_ps__social_infra_amt vs acp_disbursement_other_ps__social_infra_no` @ ALL: Fields are 100% identical across 16 data points in category 'acp_disbursement_other_ps'

*...and 2 more issues of this type (run with --verbose for full output)*


#### Missing District (1 issues)

- [WARNING] **Noklak** | `-` @ September 2021: District missing from this period but present in adjacent periods

#### Outlier (325 issues)

- [info] **Dimapur** | `branch_network__bc_other` @ December 2022: Value 466.00 is 3.0 std devs from mean 107.04 (stddev=119.51)
- [info] **Dimapur** | `digital_transactions__bharat_qr_code_amt` @ March 2022: Value 903,865.57 is 4.6 std devs from mean 49,293.01 (stddev=183,957.14)
- [info] **Dimapur** | `digital_transactions__bhim_aadhaar_amt` @ June 2020: Value 26,892,758.90 is 4.7 std devs from mean 1,260,158.78 (stddev=5,465,838.07)
- [info] **Dimapur** | `digital_transactions__bhim_upi_amt` @ March 2022: Value 2,306,114,838,138.49 is 4.7 std devs from mean 100,337,198,362.25 (stddev=470,273,415,574.43)
- [info] **Dimapur** | `digital_transactions__debit_credit_cards_amt` @ March 2022: Value 1,023,740,748.94 is 4.2 std devs from mean 78,167,343.54 (stddev=224,464,194.80)
- [info] **Dimapur** | `digital_transactions__imps_amt` @ March 2022: Value 1,366,514,269,927.37 is 4.7 std devs from mean 59,464,083,641.81 (stddev=278,664,065,976.88)
- [info] **Dimapur** | `digital_transactions__ussd_amt` @ June 2020: Value 6,532,145.00 is 4.7 std devs from mean 294,285.18 (stddev=1,329,943.33)
- [info] **Dimapur** | `minority_disbursement__buddhists_amt` @ March 2025: Value 1,740.00 is 3.3 std devs from mean 376.68 (stddev=410.09)
- [info] **Dimapur** | `minority_disbursement__buddhists_no` @ March 2025: Value 46.00 is 3.2 std devs from mean 19.00 (stddev=8.42)
- [info] **Dimapur** | `minority_disbursement__jains_no` @ December 2020: Value 176.00 is 4.1 std devs from mean 40.52 (stddev=33.21)
- [info] **Dimapur** | `minority_disbursement__muslims_amt` @ December 2020: Value 9,210.91 is 3.9 std devs from mean 2,066.17 (stddev=1,849.15)
- [info] **Dimapur** | `minority_disbursement__sikhs_amt` @ December 2020: Value 714.50 is 3.4 std devs from mean 188.69 (stddev=153.52)
- [info] **Dimapur** | `nrlm__cy_shg_amt` @ December 2025: Value 1,379.74 is 3.1 std devs from mean 277.17 (stddev=360.51)
- [info] **Dimapur** | `nrlm__irregular_no` @ December 2025: Value 76.00 is 3.1 std devs from mean 16.17 (stddev=19.11)
- [info] **Dimapur** | `pmjdy__deposits_held_in_a_c_amt` @ June 2020: Value 2,553,823.64 is 3.7 std devs from mean 232,914.13 (stddev=628,624.24)
- [info] **Dimapur** | `pmjdy__female_no` @ September 2022: Value 78,966.00 is 3.0 std devs from mean 53,512.22 (stddev=8,432.14)
- [info] **Dimapur** | `pmjdy__male_no` @ September 2022: Value 63,408.00 is 3.1 std devs from mean 42,702.91 (stddev=6,746.61)
- [info] **Dimapur** | `pmjdy__no_of_zero_balance_a_c` @ March 2024: Value 23,187.00 is 3.0 std devs from mean 12,005.74 (stddev=3,678.78)
- [info] **Dimapur** | `pmjdy__total_pmjdy_no` @ September 2022: Value 142,374.00 is 3.1 std devs from mean 96,215.13 (stddev=15,126.09)
- [info] **Dimapur** | `sc_st_finance__sc_outstanding_no` @ September 2024: Value 3,667.00 is 3.6 std devs from mean 1,214.00 (stddev=679.32)
- [info] **Dimapur** | `sc_st_finance__st_disbursement_no` @ March 2021: Value 8,508.00 is 3.3 std devs from mean 2,535.65 (stddev=1,797.83)
- [info] **Dimapur** | `shg__credit_linked_no` @ June 2020: Value 843.00 is 3.0 std devs from mean 232.74 (stddev=202.52)
- [info] **Dimapur** | `shg__savings_linked_no` @ June 2020: Value 3,205.00 is 3.0 std devs from mean 749.43 (stddev=815.02)
- [info] **Dimapur** | `shg__savings_linked_no` @ December 2020: Value 3,416.00 is 3.3 std devs from mean 749.43 (stddev=815.02)
- [info] **Kiphire** | `branch_network__bc_other` @ September 2023: Value 1.00 is 3.2 std devs from mean 0.09 (stddev=0.28)
- [info] **Kiphire** | `branch_network__bc_other` @ December 2023: Value 1.00 is 3.2 std devs from mean 0.09 (stddev=0.28)
- [info] **Kiphire** | `credit_deposit_ratio__adv_urban` @ June 2024: Value 35.25 is 3.2 std devs from mean 6.72 (stddev=8.85)
- [info] **Kiphire** | `credit_deposit_ratio__dep_semi_urban` @ June 2025: Value 39,922.80 is 4.6 std devs from mean 10,831.20 (stddev=6,326.33)
- [info] **Kiphire** | `credit_deposit_ratio__total_deposit` @ June 2025: Value 43,787.99 is 4.5 std devs from mean 12,971.11 (stddev=6,785.56)
- [info] **Kiphire** | `digital_transactions__debit_credit_cards_a_c` @ March 2023: Value 42,464.00 is 3.8 std devs from mean 6,297.87 (stddev=9,493.99)
- [info] **Kiphire** | `digital_transactions__imps_a_c` @ December 2025: Value 137.00 is 3.3 std devs from mean 29.22 (stddev=32.89)
- [info] **Kiphire** | `digital_transactions__ussd_amt` @ March 2024: Value 2,982.77 is 4.4 std devs from mean 387.01 (stddev=590.46)
- [info] **Kiphire** | `fi_kcc__rupay_card_issued_in_kcc` @ June 2020: Value 0.00 is 3.5 std devs from mean 630.00 (stddev=182.25)
- [info] **Kiphire** | `minority_disbursement__buddhists_amt` @ December 2025: Value 16.50 is 4.7 std devs from mean 0.77 (stddev=3.36)
- [info] **Kiphire** | `minority_disbursement__christians_amt` @ December 2025: Value 54.80 is 4.1 std devs from mean 4.40 (stddev=12.18)
- [info] **Kiphire** | `minority_disbursement__christians_no` @ December 2025: Value 21.00 is 4.4 std devs from mean 1.43 (stddev=4.47)
- [info] **Kiphire** | `minority_disbursement__total_amt` @ December 2025: Value 86.36 is 4.0 std devs from mean 17.36 (stddev=17.26)
- [info] **Kiphire** | `minority_disbursement__total_no` @ December 2025: Value 30.00 is 3.2 std devs from mean 9.52 (stddev=6.42)
- [info] **Kiphire** | `nrlm__cy_shg_amt` @ December 2025: Value 120.50 is 4.5 std devs from mean 12.32 (stddev=24.02)
- [info] **Kiphire** | `nrlm__cy_shg_no` @ December 2025: Value 42.00 is 3.6 std devs from mean 7.91 (stddev=9.42)
- [info] **Kiphire** | `nrlm__irregular_amt` @ March 2024: Value 8.34 is 3.4 std devs from mean 1.34 (stddev=2.04)
- [info] **Kiphire** | `nrlm__os_amt` @ December 2025: Value 132.56 is 4.0 std devs from mean 25.57 (stddev=26.88)
- [info] **Kiphire** | `pmegp__npa_amt` @ March 2024: Value 624.84 is 3.7 std devs from mean 90.97 (stddev=144.60)
- [info] **Kiphire** | `pmegp__npa_no` @ March 2024: Value 299.00 is 4.6 std devs from mean 35.48 (stddev=57.59)
- [info] **Kiphire** | `pmegp__npa_pct` @ March 2024: Value 94.82 is 3.4 std devs from mean 14.82 (stddev=23.50)
- [info] **Kiphire** | `pmegp__os_amt` @ March 2021: Value 2.44 is 3.9 std devs from mean 600.68 (stddev=153.08)
- [info] **Kiphire** | `pmegp__os_no` @ March 2021: Value 3.00 is 4.2 std devs from mean 292.78 (stddev=68.95)
- [info] **Kiphire** | `pmjdy__male_no` @ September 2025: Value 8,072.00 is 3.6 std devs from mean 7,522.83 (stddev=152.82)
- [info] **Kiphire** | `pmjdy__no_of_aadhaar_seeded` @ September 2025: Value 16,677.00 is 3.7 std devs from mean 9,639.83 (stddev=1,890.82)
- [info] **Kiphire** | `pmjdy__no_of_rupay_card_issued` @ September 2025: Value 6,039.00 is 4.1 std devs from mean 12,817.78 (stddev=1,664.58)

*...and 275 more issues of this type (run with --verbose for full output)*


#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 2 quarter(s): December 2019, March 2020

### Odisha


#### 10X Jump (419 issues)

- [**CRITICAL**] **Balangir** | `acp_district_agri__a` @ September 2024: Value dropped to 2.49%: 943.18 (March 2024) -> 23.46 (September 2024)
- [**CRITICAL**] **Balangir** | `acp_district_ancillary__others_t` @ September 2024: Value jumped 15.1x: 12.43 (March 2024) -> 187.46 (September 2024)
- [**CRITICAL**] **Balangir** | `mudra__sanctioned_amt` @ June 2025: Value dropped to 0.18%: 451.04 (December 2024) -> 0.82 (June 2025)
- [**CRITICAL**] **Balangir** | `rseti__bank_finance` @ June 2025: Value dropped to 2.51%: 3,342.00 (March 2025) -> 84.00 (June 2025)
- [**CRITICAL**] **Baleshwar** | `acp_district_agri_allied__agriculture_infrastructure_storage_facilities_t` @ June 2025: Value jumped 32.8x: 1.47 (March 2025) -> 48.28 (June 2025)
- [**CRITICAL**] **Baleshwar** | `acp_district_ancillary__micro_services_t` @ June 2025: Value dropped to 8.61%: 1,159.64 (March 2025) -> 99.88 (June 2025)
- [**CRITICAL**] **Baleshwar** | `mudra__sanctioned_amt` @ June 2025: Value dropped to 0.23%: 642.45 (December 2024) -> 1.50 (June 2025)
- [**CRITICAL**] **Baleshwar** | `rseti__bank_finance` @ June 2025: Value dropped to 4.28%: 3,734.00 (March 2025) -> 160.00 (June 2025)
- [**CRITICAL**] **Bargarh** | `acp_district_agri_allied__allied_advance_fishery_t` @ September 2024: Value jumped 11.3x: 36.56 (March 2024) -> 413.26 (September 2024)
- [**CRITICAL**] **Bargarh** | `mudra__sanctioned_amt` @ June 2025: Value dropped to 0.13%: 430.47 (December 2024) -> 0.56 (June 2025)
- [**CRITICAL**] **Bargarh** | `rseti__bank_finance` @ June 2025: Value dropped to 1.89%: 4,644.00 (March 2025) -> 88.00 (June 2025)
- [**CRITICAL**] **Bhadrak** | `mudra__sanctioned_amt` @ June 2025: Value dropped to 0.26%: 512.43 (December 2024) -> 1.34 (June 2025)
- [**CRITICAL**] **Bhadrak** | `rseti__bank_finance` @ June 2025: Value dropped to 4.58%: 4,261.00 (March 2025) -> 195.00 (June 2025)
- [**CRITICAL**] **Boudh** | `acp_district_agri__a` @ September 2024: Value dropped to 4.79%: 40.88 (March 2024) -> 1.96 (September 2024)
- [**CRITICAL**] **Boudh** | `bharatnet__no_of_acitve_connectivity_bhqs_gps` @ September 2024: Value jumped 16.0x: 2.00 (March 2024) -> 32.00 (September 2024)
- [**CRITICAL**] **Boudh** | `bharatnet__no_of_gps` @ September 2024: Value jumped 10.3x: 6.00 (March 2024) -> 62.00 (September 2024)
- [**CRITICAL**] **Boudh** | `bharatnet_p2__no_of_gps` @ September 2024: Value dropped to 9.68%: 62.00 (March 2024) -> 6.00 (September 2024)
- [**CRITICAL**] **Boudh** | `mudra__sanctioned_amt` @ June 2025: Value dropped to 0.36%: 128.22 (December 2024) -> 0.46 (June 2025)
- [**CRITICAL**] **Boudh** | `rseti__bank_finance` @ June 2025: Value dropped to 2.82%: 3,439.00 (March 2025) -> 97.00 (June 2025)
- [**CRITICAL**] **Cuttack** | `acp_district_agri_allied__a` @ June 2025: Value dropped to 4.35%: 597.20 (March 2025) -> 26.00 (June 2025)
- [**CRITICAL**] **Cuttack** | `acp_district_ancillary__others_t` @ June 2025: Value jumped 25.4x: 53.65 (March 2025) -> 1,361.62 (June 2025)
- [**CRITICAL**] **Cuttack** | `bharatnet__no_of_gps` @ September 2024: Value jumped 11.0x: 31.00 (March 2024) -> 342.00 (September 2024)
- [**CRITICAL**] **Cuttack** | `bharatnet_p2__no_of_gps` @ September 2024: Value dropped to 9.06%: 342.00 (March 2024) -> 31.00 (September 2024)
- [**CRITICAL**] **Cuttack** | `mudra__sanctioned_amt` @ June 2025: Value dropped to 0.12%: 974.49 (December 2024) -> 1.21 (June 2025)
- [**CRITICAL**] **Deogarh** | `acp_district_agri__a` @ September 2024: Value dropped to 3.40%: 17.35 (March 2024) -> 0.59 (September 2024)
- [**CRITICAL**] **Deogarh** | `acp_district_agri_allied__a` @ June 2025: Value dropped to 2.90%: 3.79 (March 2025) -> 0.11 (June 2025)
- [**CRITICAL**] **Deogarh** | `acp_district_agri_allied__a` @ September 2025: Value jumped 12.4x: 0.11 (June 2025) -> 1.36 (September 2025)
- [**CRITICAL**] **Deogarh** | `mudra__sanctioned_amt` @ June 2025: Value dropped to 0.35%: 56.82 (December 2024) -> 0.20 (June 2025)
- [**CRITICAL**] **Dhenkanal** | `acp_district_agri__a` @ September 2024: Value dropped to 4.69%: 146.85 (March 2024) -> 6.88 (September 2024)
- [**CRITICAL**] **Dhenkanal** | `acp_district_agri__plantation_and_horticulture_t` @ June 2025: Value dropped to 4.94%: 152.61 (March 2025) -> 7.54 (June 2025)
- [**CRITICAL**] **Dhenkanal** | `acp_district_total__export_credit_t` @ September 2024: Value jumped 25.0x: 1.00 (March 2024) -> 25.00 (September 2024)
- [**CRITICAL**] **Dhenkanal** | `acp_district_total__social_infra_t` @ June 2025: Value dropped to 0.87%: 78.27 (March 2025) -> 0.68 (June 2025)
- [**CRITICAL**] **Dhenkanal** | `bharatnet__no_of_gps` @ September 2024: Value jumped 13.1x: 15.00 (March 2024) -> 197.00 (September 2024)
- [**CRITICAL**] **Dhenkanal** | `bharatnet_p2__no_of_gps` @ September 2024: Value dropped to 7.61%: 197.00 (March 2024) -> 15.00 (September 2024)
- [**CRITICAL**] **Dhenkanal** | `mudra__sanctioned_amt` @ June 2025: Value dropped to 0.27%: 346.06 (December 2024) -> 0.94 (June 2025)
- [**CRITICAL**] **Dhenkanal** | `rseti__bank_finance` @ June 2025: Value dropped to 2.89%: 4,467.00 (March 2025) -> 129.00 (June 2025)
- [**CRITICAL**] **Gajapati** | `acp_district_total__others_t` @ June 2025: Value dropped to 1.82%: 313.35 (March 2025) -> 5.70 (June 2025)
- [**CRITICAL**] **Gajapati** | `acp_district_total__social_infra_t` @ September 2024: Value jumped 18.1x: 5.22 (March 2024) -> 94.35 (September 2024)
- [**CRITICAL**] **Gajapati** | `mudra__sanctioned_amt` @ June 2025: Value dropped to 0.24%: 113.44 (December 2024) -> 0.27 (June 2025)
- [**CRITICAL**] **Gajapati** | `suy__amount_in_rs_lakhs` @ June 2025: Value jumped 23.5x: 1.00 (March 2024) -> 23.50 (June 2025)
- [**CRITICAL**] **Ganjam** | `acp_district_total__export_credit_t` @ September 2024: Value jumped 52.5x: 0.80 (March 2024) -> 42.00 (September 2024)
- [**CRITICAL**] **Ganjam** | `acp_district_total__export_credit_t` @ June 2025: Value dropped to 6.07%: 42.00 (March 2025) -> 2.55 (June 2025)
- [**CRITICAL**] **Ganjam** | `acp_district_total__others_t` @ June 2025: Value dropped to 0.23%: 645.00 (March 2025) -> 1.46 (June 2025)
- [**CRITICAL**] **Ganjam** | `acp_district_total__renewable_energy_t` @ June 2025: Value jumped 58.5x: 1.20 (March 2025) -> 70.21 (June 2025)
- [**CRITICAL**] **Ganjam** | `acp_district_total__social_infra_t` @ June 2025: Value jumped 32.2x: 24.68 (March 2025) -> 793.48 (June 2025)
- [**CRITICAL**] **Ganjam** | `bharatnet__no_of_acitve_connectivity_bhqs_gps` @ September 2024: Value jumped 10.5x: 22.00 (March 2024) -> 231.00 (September 2024)
- [**CRITICAL**] **Ganjam** | `bharatnet__no_of_gps` @ September 2024: Value jumped 16.9x: 28.00 (March 2024) -> 474.00 (September 2024)
- [**CRITICAL**] **Ganjam** | `bharatnet_p2__no_of_gps` @ September 2024: Value dropped to 5.91%: 474.00 (March 2024) -> 28.00 (September 2024)
- [**CRITICAL**] **Ganjam** | `kcc__no_of_applications_pending` @ September 2024: Value jumped 36.7x: 15.00 (March 2024) -> 550.00 (September 2024)
- [**CRITICAL**] **Ganjam** | `kcc__no_of_applications_pending` @ March 2025: Value dropped to 3.09%: 356.00 (December 2024) -> 11.00 (March 2025)

*...and 369 more issues of this type (run with --verbose for full output)*


#### Duplicate Field (79 issues)

- [WARNING] **ALL** | `district_misc__city_union_bank vs district_misc__dbs` @ ALL: Fields are 93% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__city_union_bank vs district_misc__kvb` @ ALL: Fields are 96% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__city_union_bank vs district_misc__rbl_bank` @ ALL: Fields are 96% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__city_union_bank vs district_misc__sib` @ ALL: Fields are 96% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__city_union_bank vs district_misc__tmb` @ ALL: Fields are 93% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__dbs vs district_misc__kvb` @ ALL: Fields are 96% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__dbs vs district_misc__rbl_bank` @ ALL: Fields are 96% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__dbs vs district_misc__tmb` @ ALL: Fields are 93% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__karnataka_bank vs district_misc__kotak_mahindra_bank_ltd` @ ALL: Fields are 96% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__karnataka_bank vs district_misc__kvb` @ ALL: Fields are 93% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__karnataka_bank vs district_misc__rbl_bank` @ ALL: Fields are 93% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__karnataka_bank vs district_misc__yes_bank` @ ALL: Fields are 100% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__kotak_mahindra_bank_ltd vs district_misc__yes_bank` @ ALL: Fields are 96% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__kvb vs district_misc__rbl_bank` @ ALL: Fields are 100% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__kvb vs district_misc__sib` @ ALL: Fields are 93% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__kvb vs district_misc__tmb` @ ALL: Fields are 96% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__kvb vs district_misc__yes_bank` @ ALL: Fields are 93% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__rbl_bank vs district_misc__sib` @ ALL: Fields are 93% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__rbl_bank vs district_misc__tmb` @ ALL: Fields are 96% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__rbl_bank vs district_misc__yes_bank` @ ALL: Fields are 93% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `district_misc__sib vs district_misc__tmb` @ ALL: Fields are 93% identical across 27 data points in category 'district_misc'
- [WARNING] **ALL** | `bharatnet__no_of_bhqs vs bharatnet__no_of_service_ready_bhqs` @ ALL: Fields are 100% identical across 27 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet__no_of_blocks vs bharatnet__no_of_bhq_lit` @ ALL: Fields are 100% identical across 90 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet__no_of_gps vs bharatnet__no_of_service_ready_gps` @ ALL: Fields are 100% identical across 27 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet__no_of_gps vs bharatnet__no_of_gp_lit` @ ALL: Fields are 93% identical across 90 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet__no_of_service_ready_bhqs_gps vs bharatnet__total_gps_bhqs` @ ALL: Fields are 100% identical across 27 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet__no_of_gps_and_bhqs vs bharatnet__no_of_gps_bhq_service_ready` @ ALL: Fields are 93% identical across 90 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet__no_of_gps_and_bhqs vs bharatnet__no_of_gps_bhqs_where_ofc_has_been_laid` @ ALL: Fields are 93% identical across 90 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet__no_of_gps_and_bhqs vs bharatnet__no_of_gps_bhqs_with_ofc_e_e_tested` @ ALL: Fields are 93% identical across 90 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet__no_of_gps_and_bhqs vs bharatnet__no_of_gps_inclu_bhq_lit_service_opened` @ ALL: Fields are 93% identical across 90 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet__no_of_gps_bhq_service_ready vs bharatnet__no_of_gps_bhqs_where_ofc_has_been_laid` @ ALL: Fields are 100% identical across 90 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet__no_of_gps_bhq_service_ready vs bharatnet__no_of_gps_bhqs_with_ofc_e_e_tested` @ ALL: Fields are 100% identical across 90 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet__no_of_gps_bhq_service_ready vs bharatnet__no_of_gps_inclu_bhq_lit_service_opened` @ ALL: Fields are 100% identical across 90 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet__no_of_gps_bhqs_where_ofc_has_been_laid vs bharatnet__no_of_gps_bhqs_with_ofc_e_e_tested` @ ALL: Fields are 100% identical across 90 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet__no_of_gps_bhqs_where_ofc_has_been_laid vs bharatnet__no_of_gps_inclu_bhq_lit_service_opened` @ ALL: Fields are 100% identical across 90 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet__no_of_gps_bhqs_with_ofc_e_e_tested vs bharatnet__no_of_gps_inclu_bhq_lit_service_opened` @ ALL: Fields are 100% identical across 90 data points in category 'bharatnet'
- [WARNING] **ALL** | `bharatnet_p4__no_of_bhqs vs bharatnet_p4__no_of_service_ready_bhqs` @ ALL: Fields are 100% identical across 27 data points in category 'bharatnet_p4'
- [WARNING] **ALL** | `bharatnet_p4__no_of_gps vs bharatnet_p4__no_of_service_ready_gps` @ ALL: Fields are 100% identical across 27 data points in category 'bharatnet_p4'
- [WARNING] **ALL** | `bharatnet_p4__no_of_service_ready_bhqs_gps vs bharatnet_p4__total_gps_bhqs` @ ALL: Fields are 100% identical across 27 data points in category 'bharatnet_p4'
- [WARNING] **ALL** | `pmegp__axis_bank_ltd vs pmegp__hdfc_bank` @ ALL: Fields are 100% identical across 27 data points in category 'pmegp'
- [WARNING] **ALL** | `pmjdy_p2__karnataka vs pmjdy_p2__yes` @ ALL: Fields are 93% identical across 27 data points in category 'pmjdy_p2'
- [WARNING] **ALL** | `pmjdy_p2__lvb vs pmjdy_p2__tmb` @ ALL: Fields are 93% identical across 27 data points in category 'pmjdy_p2'
- [WARNING] **ALL** | `pmjdy_p2__rbl vs pmjdy_p2__scb` @ ALL: Fields are 93% identical across 27 data points in category 'pmjdy_p2'
- [WARNING] **ALL** | `pmjdy_p2__scb vs pmjdy_p2__sib` @ ALL: Fields are 93% identical across 27 data points in category 'pmjdy_p2'
- [WARNING] **ALL** | `pmjdy_p2__scb vs pmjdy_p2__tmb` @ ALL: Fields are 93% identical across 27 data points in category 'pmjdy_p2'
- [WARNING] **ALL** | `pmjdy_p2__sib vs pmjdy_p2__tmb` @ ALL: Fields are 93% identical across 27 data points in category 'pmjdy_p2'
- [WARNING] **ALL** | `suy__forwarded_to_bank_as_on_30062025_including_the_pending_applications_of_2024_25_n vs suy__pending_as_on_30062025_no_of_a_c` @ ALL: Fields are 93% identical across 27 data points in category 'suy'
- [WARNING] **ALL** | `suy__rejected_as_on_30062025_no_of_a_c vs suy__sanctioned_by_bank_from_01042025_to_30062025_no_of_a_c` @ ALL: Fields are 93% identical across 27 data points in category 'suy'
- [WARNING] **ALL** | `bharatnet_p2__no_of_bhq_lit vs bharatnet_p2__no_of_blocks` @ ALL: Fields are 100% identical across 15 data points in category 'bharatnet_p2'
- [WARNING] **ALL** | `bharatnet_p2__no_of_gp_lit vs bharatnet_p2__no_of_gps` @ ALL: Fields are 93% identical across 15 data points in category 'bharatnet_p2'

*...and 29 more issues of this type (run with --verbose for full output)*


#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 1 quarter(s): June 2024

### Punjab


#### 10X Jump (23 issues)

- [**CRITICAL**] **Barnala** | `priority_sector__ops_achievement_amt` @ June 2024: Value dropped to 2.71%: 55,484.48 (December 2023) -> 1,502.56 (June 2024)
- [**CRITICAL**] **Bathinda** | `priority_sector__ops_achievement_amt` @ June 2024: Value dropped to 9.40%: 126,732.66 (December 2023) -> 11,916.56 (June 2024)
- [**CRITICAL**] **Bathinda** | `priority_sector__ops_target_amt` @ June 2023: Value dropped to 8.86%: 264,580.88 (March 2023) -> 23,439.75 (June 2023)
- [**CRITICAL**] **Faridkot** | `priority_sector__ops_achievement_amt` @ June 2022: Value dropped to 7.90%: 29,543.07 (March 2022) -> 2,334.44 (June 2022)
- [**CRITICAL**] **Fatehgarh Sahib** | `priority_sector__ops_achievement_amt` @ June 2023: Value dropped to 9.87%: 22,370.65 (March 2023) -> 2,208.88 (June 2023)
- [**CRITICAL**] **Fatehgarh Sahib** | `priority_sector__ops_achievement_amt` @ June 2024: Value dropped to 9.83%: 19,251.66 (December 2023) -> 1,893.27 (June 2024)
- [**CRITICAL**] **Fatehgarh Sahib** | `priority_sector__ops_target_amt` @ June 2023: Value dropped to 7.57%: 81,686.30 (March 2023) -> 6,185.75 (June 2023)
- [**CRITICAL**] **Ferozepur** | `priority_sector__ops_achievement_amt` @ June 2024: Value dropped to 8.38%: 18,978.27 (December 2023) -> 1,589.82 (June 2024)
- [**CRITICAL**] **Ferozepur** | `priority_sector__ops_achievement_amt` @ September 2024: Value jumped 14.0x: 1,589.82 (June 2024) -> 22,200.00 (September 2024)
- [**CRITICAL**] **Hoshiarpur** | `priority_sector__ops_achievement_amt` @ September 2021: Value dropped to 6.35%: 277,072.12 (March 2021) -> 17,603.82 (September 2021)
- [**CRITICAL**] **Jalandhar** | `priority_sector__ops_target_amt` @ June 2023: Value dropped to 7.28%: 315,957.29 (March 2023) -> 23,016.50 (June 2023)
- [**CRITICAL**] **Ludhiana** | `priority_sector__ops_achievement_amt` @ June 2022: Value dropped to 8.96%: 1,015,396.24 (March 2022) -> 90,942.64 (June 2022)
- [**CRITICAL**] **Ludhiana** | `priority_sector__ops_target_amt` @ June 2023: Value dropped to 4.84%: 1,481,068.65 (March 2023) -> 71,729.00 (June 2023)
- [**CRITICAL**] **Mansa** | `priority_sector__ops_achievement_amt` @ June 2023: Value dropped to 3.56%: 28,528.84 (March 2023) -> 1,015.04 (June 2023)
- [**CRITICAL**] **Moga** | `priority_sector__ops_achievement_amt` @ June 2023: Value dropped to 4.63%: 29,466.04 (March 2023) -> 1,365.38 (June 2023)
- [**CRITICAL**] **Moga** | `priority_sector__ops_achievement_amt` @ June 2025: Value dropped to 4.64%: 64,369.09 (March 2025) -> 2,988.29 (June 2025)
- [**CRITICAL**] **Moga** | `priority_sector__ops_target_amt` @ June 2023: Value dropped to 9.49%: 85,881.31 (March 2023) -> 8,147.50 (June 2023)
- [**CRITICAL**] **Pathankot** | `priority_sector__ops_achievement_amt` @ June 2024: Value dropped to 7.38%: 20,097.26 (December 2023) -> 1,483.92 (June 2024)
- [**CRITICAL**] **Patiala** | `priority_sector__ops_achievement_amt` @ June 2024: Value dropped to 2.60%: 727,446.39 (December 2023) -> 18,919.85 (June 2024)
- [**CRITICAL**] **Patiala** | `priority_sector__ops_target_amt` @ June 2024: Value dropped to 8.54%: 715,418.25 (December 2023) -> 61,100.00 (June 2024)
- [**CRITICAL**] **Rupnagar** | `priority_sector__ops_target_amt` @ June 2023: Value dropped to 9.99%: 43,745.61 (March 2023) -> 4,368.25 (June 2023)
- [**CRITICAL**] **Malerkotla** | `priority_sector__agri_target_amt` @ June 2023: Value dropped to 8.92%: 240,769.87 (March 2023) -> 21,486.50 (June 2023)
- [**CRITICAL**] **Malerkotla** | `priority_sector__ops_target_amt` @ June 2023: Value dropped to 3.34%: 24,654.65 (March 2023) -> 824.25 (June 2023)

#### Outlier (23 issues)

- [info] **Amritsar** | `priority_sector__msme_achievement_amt` @ December 2025: Value 1,858,025.10 is 3.1 std devs from mean 594,239.97 (stddev=402,360.63)
- [info] **Bathinda** | `priority_sector__total_ps_achievement_pct` @ June 2023: Value 178.26 is 3.2 std devs from mean 92.07 (stddev=27.08)
- [info] **Fatehgarh Sahib** | `priority_sector__msme_achievement_pct` @ June 2023: Value 431.81 is 3.0 std devs from mean 151.86 (stddev=93.04)
- [info] **Fatehgarh Sahib** | `priority_sector__ops_achievement_pct` @ December 2025: Value 169.46 is 3.3 std devs from mean 39.55 (stddev=39.54)
- [info] **Fatehgarh Sahib** | `priority_sector__total_ps_achievement_pct` @ June 2023: Value 234.16 is 3.2 std devs from mean 92.64 (stddev=44.80)
- [info] **Ferozepur** | `priority_sector__ops_achievement_pct` @ September 2024: Value 249.38 is 3.6 std devs from mean 74.02 (stddev=48.11)
- [info] **Hoshiarpur** | `priority_sector__ops_achievement_amt` @ March 2021: Value 277,072.12 is 3.8 std devs from mean 46,831.63 (stddev=60,388.32)
- [info] **Hoshiarpur** | `priority_sector__ops_achievement_pct` @ March 2021: Value 248.79 is 3.6 std devs from mean 67.48 (stddev=49.93)
- [info] **Jalandhar** | `priority_sector__agri_achievement_pct` @ June 2023: Value 153.72 is 3.0 std devs from mean 66.60 (stddev=28.62)
- [info] **Jalandhar** | `priority_sector__total_ps_achievement_pct` @ June 2023: Value 258.13 is 3.3 std devs from mean 92.20 (stddev=50.08)
- [info] **Kapurthala** | `priority_sector__agri_achievement_pct` @ June 2023: Value 157.36 is 3.1 std devs from mean 69.05 (stddev=28.95)
- [info] **Kapurthala** | `priority_sector__msme_achievement_amt` @ March 2022: Value 248,022.81 is 3.1 std devs from mean 99,103.29 (stddev=48,395.62)
- [info] **Ludhiana** | `priority_sector__ops_achievement_amt` @ March 2022: Value 1,015,396.24 is 3.3 std devs from mean 214,146.38 (stddev=240,497.27)
- [info] **Ludhiana** | `priority_sector__total_ps_achievement_pct` @ June 2023: Value 205.51 is 3.4 std devs from mean 90.17 (stddev=34.07)
- [info] **Mansa** | `priority_sector__ops_achievement_pct` @ September 2024: Value 356.27 is 3.2 std devs from mean 81.42 (stddev=84.87)
- [info] **Moga** | `priority_sector__ops_achievement_amt` @ March 2025: Value 64,369.09 is 3.3 std devs from mean 14,852.62 (stddev=14,998.04)
- [info] **Moga** | `priority_sector__ops_achievement_pct` @ March 2025: Value 435.04 is 4.2 std devs from mean 48.99 (stddev=92.20)
- [info] **Pathankot** | `priority_sector__agri_achievement_pct` @ March 2023: Value 152.87 is 3.1 std devs from mean 72.00 (stddev=25.78)
- [info] **Pathankot** | `priority_sector__ops_target_amt` @ December 2023: Value 30,904.50 is 3.1 std devs from mean 12,228.26 (stddev=6,121.28)
- [info] **Sangrur** | `priority_sector__ops_achievement_amt` @ March 2023: Value 39,370.45 is 3.0 std devs from mean 13,556.10 (stddev=8,600.42)
- [info] **Sri Muktsar Sahib** | `priority_sector__agri_achievement_pct` @ June 2023: Value 245.21 is 3.3 std devs from mean 89.44 (stddev=47.35)
- [info] **Sri Muktsar Sahib** | `priority_sector__total_ps_achievement_pct` @ June 2023: Value 235.13 is 3.3 std devs from mean 94.24 (stddev=42.95)
- [info] **Tarn Taran** | `priority_sector__msme_achievement_pct` @ June 2023: Value 221.81 is 3.2 std devs from mean 84.23 (stddev=42.51)

#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 3 quarter(s): June 2021, March 2024, September 2025

### Rajasthan


#### 10X Jump (238 issues)

- [**CRITICAL**] **Banswara** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 11.4x: 5,786.00 (June 2018) -> 65,751.19 (September 2025)
- [**CRITICAL**] **Baran** | `acp_summary__acp_mse_target` @ September 2025: Value jumped 15.1x: 9,950.00 (June 2018) -> 149,880.00 (September 2025)
- [**CRITICAL**] **Bundi** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 14.9x: 4,239.00 (June 2018) -> 63,095.31 (September 2025)
- [**CRITICAL**] **Chittorgarh** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 11.4x: 16,500.00 (June 2018) -> 187,799.40 (September 2025)
- [**CRITICAL**] **Churu** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 14.9x: 8,265.00 (June 2018) -> 123,351.73 (September 2025)
- [**CRITICAL**] **Dausa** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 18.1x: 4,866.00 (June 2018) -> 88,027.81 (September 2025)
- [**CRITICAL**] **Dholpur** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 15.0x: 3,277.00 (June 2018) -> 49,139.20 (September 2025)
- [**CRITICAL**] **Dungarpur** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 11.3x: 4,189.00 (June 2018) -> 47,481.21 (September 2025)
- [**CRITICAL**] **Ganganagar** | `acp_summary__acp_ops_achievement` @ June 2016: Value dropped to 6.41%: 53,383.00 (March 2016) -> 3,421.00 (June 2016)
- [**CRITICAL**] **Jaisalmer** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 27.0x: 2,114.00 (June 2018) -> 57,162.43 (September 2025)
- [**CRITICAL**] **Jalore** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 16.9x: 5,291.00 (June 2018) -> 89,629.66 (September 2025)
- [**CRITICAL**] **Jhalawar** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 10.6x: 6,383.00 (June 2018) -> 67,660.00 (September 2025)
- [**CRITICAL**] **Jhunjhunu** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 13.5x: 11,092.00 (June 2018) -> 150,165.30 (September 2025)
- [**CRITICAL**] **Karauli** | `acp_summary__acp_mse_target` @ September 2025: Value jumped 13.1x: 4,987.00 (June 2018) -> 65,400.00 (September 2025)
- [**CRITICAL**] **Rajsamand** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 19.6x: 5,529.00 (June 2018) -> 108,590.73 (September 2025)
- [**CRITICAL**] **Rajsamand** | `acp_summary__acp_total_ps_achievement` @ September 2025: Value jumped 10.1x: 17,332.00 (June 2018) -> 174,785.10 (September 2025)
- [**CRITICAL**] **Sikar** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 10.7x: 22,243.00 (June 2018) -> 238,527.52 (September 2025)
- [**CRITICAL**] **Sirohi** | `acp_summary__acp_mse_target` @ September 2014: Value dropped to 0.80%: 1,879.00 (December 2013) -> 15.00 (September 2014)
- [**CRITICAL**] **Sirohi** | `acp_summary__acp_mse_target` @ June 2015: Value jumped 570.7x: 15.00 (December 2014) -> 8,560.00 (June 2015)
- [**CRITICAL**] **Sirohi** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 16.2x: 6,040.00 (June 2018) -> 97,563.65 (September 2025)
- [**CRITICAL**] **Tonk** | `acp_summary__acp_ops_target` @ June 2016: Value dropped to 2.78%: 22,470.00 (March 2016) -> 624.00 (June 2016)
- [**CRITICAL**] **Tonk** | `acp_summary__acp_ops_target` @ June 2018: Value jumped 41.1x: 840.00 (March 2018) -> 34,518.00 (June 2018)
- [**CRITICAL**] **Udaipur** | `acp_summary__acp_mse_achievement` @ September 2025: Value jumped 11.7x: 56,642.00 (June 2018) -> 663,130.85 (September 2025)
- [**CRITICAL**] **Udaipur** | `acp_summary__acp_total_ps_achievement` @ September 2025: Value jumped 11.2x: 87,556.00 (June 2018) -> 982,528.16 (September 2025)
- [**CRITICAL**] **Ajmer** | `acp_summary__acp_me_target` @ September 2025: Value jumped 22.2x: 5,950.00 (June 2018) -> 131,900.00 (September 2025)
- [**CRITICAL**] **Ajmer** | `acp_summary__acp_me_achievement` @ September 2025: Value jumped 19.3x: 4,439.00 (June 2018) -> 85,611.10 (September 2025)
- [**CRITICAL**] **Alwar** | `acp_summary__acp_me_target` @ June 2016: Value jumped 26.7x: 1,205.00 (March 2016) -> 32,185.00 (June 2016)
- [**CRITICAL**] **Alwar** | `acp_summary__acp_me_achievement` @ September 2025: Value jumped 11.6x: 4,895.00 (June 2018) -> 57,020.58 (September 2025)
- [**CRITICAL**] **Banswara** | `acp_summary__acp_me_achievement` @ September 2017: Value dropped to 9.65%: 622.00 (March 2017) -> 60.00 (September 2017)
- [**CRITICAL**] **Banswara** | `acp_summary__acp_me_achievement` @ June 2018: Value jumped 14.7x: 86.00 (March 2018) -> 1,266.00 (June 2018)
- [**CRITICAL**] **Barmer** | `acp_summary__acp_me_target` @ September 2025: Value jumped 13.2x: 1,100.00 (June 2018) -> 14,509.01 (September 2025)
- [**CRITICAL**] **Barmer** | `acp_summary__acp_me_achievement` @ September 2025: Value jumped 20.3x: 561.00 (June 2018) -> 11,399.31 (September 2025)
- [**CRITICAL**] **Bharatpur** | `acp_summary__acp_me_target` @ March 2017: Value dropped to 2.58%: 12,000.00 (September 2016) -> 310.00 (March 2017)
- [**CRITICAL**] **Bharatpur** | `acp_summary__acp_me_target` @ September 2025: Value jumped 18.5x: 292.00 (June 2018) -> 5,398.00 (September 2025)
- [**CRITICAL**] **Bharatpur** | `acp_summary__acp_me_achievement` @ June 2016: Value dropped to 8.50%: 4,495.00 (March 2016) -> 382.00 (June 2016)
- [**CRITICAL**] **Bharatpur** | `acp_summary__acp_me_achievement` @ March 2018: Value jumped 10.3x: 430.00 (September 2017) -> 4,421.00 (March 2018)
- [**CRITICAL**] **Bhilwara** | `acp_summary__acp_me_achievement` @ September 2025: Value jumped 28.2x: 7,632.00 (June 2018) -> 215,112.40 (September 2025)
- [**CRITICAL**] **Bikaner** | `acp_summary__acp_me_target` @ March 2017: Value jumped 19.9x: 1,670.00 (September 2016) -> 33,170.00 (March 2017)
- [**CRITICAL**] **Bikaner** | `acp_summary__acp_me_achievement` @ September 2025: Value jumped 26.9x: 1,835.00 (June 2018) -> 49,362.84 (September 2025)
- [**CRITICAL**] **Bundi** | `acp_summary__acp_me_achievement` @ September 2017: Value jumped 11.0x: 74.00 (March 2017) -> 813.00 (September 2017)
- [**CRITICAL**] **Chittorgarh** | `acp_summary__acp_me_achievement` @ September 2025: Value jumped 17.6x: 1,197.00 (June 2018) -> 21,106.41 (September 2025)
- [**CRITICAL**] **Churu** | `acp_summary__acp_me_achievement` @ June 2016: Value dropped to 9.76%: 41.00 (March 2016) -> 4.00 (June 2016)
- [**CRITICAL**] **Churu** | `acp_summary__acp_me_achievement` @ September 2016: Value jumped 17.0x: 4.00 (June 2016) -> 68.00 (September 2016)
- [**CRITICAL**] **Churu** | `acp_summary__acp_me_achievement` @ March 2017: Value jumped 34.0x: 68.00 (September 2016) -> 2,310.00 (March 2017)
- [**CRITICAL**] **Dausa** | `acp_summary__acp_me_achievement` @ September 2025: Value jumped 11.1x: 320.00 (June 2018) -> 3,561.53 (September 2025)
- [**CRITICAL**] **Dholpur** | `acp_summary__acp_me_target` @ September 2025: Value jumped 262.2x: 10.00 (June 2018) -> 2,622.00 (September 2025)
- [**CRITICAL**] **Dholpur** | `acp_summary__acp_me_achievement` @ September 2016: Value jumped 18.6x: 5.00 (June 2016) -> 93.00 (September 2016)
- [**CRITICAL**] **Dungarpur** | `acp_summary__acp_me_achievement` @ June 2018: Value jumped 25.0x: 32.00 (March 2018) -> 800.00 (June 2018)
- [**CRITICAL**] **Ganganagar** | `acp_summary__acp_me_target` @ September 2025: Value jumped 10.9x: 8,100.00 (June 2018) -> 88,300.00 (September 2025)
- [**CRITICAL**] **Ganganagar** | `acp_summary__acp_me_achievement` @ September 2025: Value jumped 15.6x: 2,335.00 (June 2018) -> 36,474.06 (September 2025)

*...and 188 more issues of this type (run with --verbose for full output)*


#### Count Amount Confusion (1 issues)

- [WARNING] **ALL** | `acp_other_priority__acp_social_infra_amt` @ ALL: Amount field has small integer values (median=1), may contain counts

#### Duplicate Field (1 issues)

- [WARNING] **ALL** | `nrlm__nrlm_disbursed vs nrlm__nrlm_sanctioned` @ ALL: Fields are 100% identical across 66 data points in category 'nrlm'

#### Missing District (14 issues)

- [WARNING] **Ganganagar** | `-` @ March 2021: District missing from this period but present in adjacent periods
- [WARNING] **Karauli** | `-` @ June 2021: District missing from this period but present in adjacent periods
- [WARNING] **Kota** | `-` @ March 2021: District missing from this period but present in adjacent periods
- [WARNING] **Kota** | `-` @ June 2021: District missing from this period but present in adjacent periods
- [WARNING] **Nagaur** | `-` @ March 2021: District missing from this period but present in adjacent periods
- [WARNING] **Nagaur** | `-` @ June 2021: District missing from this period but present in adjacent periods
- [WARNING] **Pali** | `-` @ March 2021: District missing from this period but present in adjacent periods
- [WARNING] **Pratapgarh** | `-` @ March 2021: District missing from this period but present in adjacent periods
- [WARNING] **Rajsamand** | `-` @ March 2021: District missing from this period but present in adjacent periods
- [WARNING] **Sawai Madhopur** | `-` @ March 2021: District missing from this period but present in adjacent periods
- [WARNING] **Sikar** | `-` @ March 2021: District missing from this period but present in adjacent periods
- [WARNING] **Sirohi** | `-` @ March 2021: District missing from this period but present in adjacent periods
- [WARNING] **Tonk** | `-` @ March 2021: District missing from this period but present in adjacent periods
- [WARNING] **Udaipur** | `-` @ March 2021: District missing from this period but present in adjacent periods

#### Outlier (75 issues)

- [info] **Baran** | `acp_summary__acp_ops_achievement` @ December 2025: Value 8,580.04 is 3.4 std devs from mean 2,187.90 (stddev=1,875.66)
- [info] **Bharatpur** | `acp_summary__acp_ops_achievement` @ December 2013: Value 28,733.00 is 3.4 std devs from mean 6,904.22 (stddev=6,456.55)
- [info] **Bikaner** | `acp_summary__acp_ops_achievement` @ December 2025: Value 60,927.47 is 3.2 std devs from mean 15,572.19 (stddev=14,105.77)
- [info] **Bundi** | `acp_summary__acp_mse_achievement` @ December 2025: Value 89,547.70 is 3.0 std devs from mean 18,001.89 (stddev=23,792.93)
- [info] **Dholpur** | `acp_summary__acp_ops_achievement` @ December 2013: Value 5,921.00 is 3.1 std devs from mean 1,634.22 (stddev=1,392.09)
- [info] **Jhalawar** | `acp_summary__acp_mse_achievement` @ December 2025: Value 101,263.39 is 3.1 std devs from mean 19,616.45 (stddev=26,523.11)
- [info] **Jhunjhunu** | `acp_summary__acp_mse_achievement` @ December 2025: Value 230,344.37 is 3.1 std devs from mean 35,782.17 (stddev=62,587.62)
- [info] **Jhunjhunu** | `acp_summary__acp_total_ps_achievement` @ December 2025: Value 842,855.79 is 3.1 std devs from mean 227,278.90 (stddev=201,661.92)
- [info] **Pratapgarh** | `acp_summary__acp_mse_achievement` @ December 2025: Value 38,502.94 is 3.0 std devs from mean 8,056.81 (stddev=10,121.76)
- [info] **Sikar** | `acp_summary__acp_mse_achievement` @ December 2025: Value 350,769.94 is 3.1 std devs from mean 63,735.39 (stddev=93,580.76)
- [info] **Sikar** | `acp_summary__acp_ops_achievement` @ December 2025: Value 27,346.89 is 3.0 std devs from mean 8,994.63 (stddev=6,079.69)
- [info] **Sikar** | `acp_summary__acp_total_ps_achievement` @ December 2025: Value 1,108,384.59 is 3.0 std devs from mean 327,261.62 (stddev=257,846.10)
- [info] **Ajmer** | `acp_accounts__acp_me_ac` @ December 2025: Value 1,581.00 is 3.2 std devs from mean 438.25 (stddev=361.48)
- [info] **Banswara** | `acp_accounts__acp_me_ac` @ December 2025: Value 301.00 is 3.8 std devs from mean 44.55 (stddev=67.59)
- [info] **Banswara** | `acp_accounts__acp_me_amt` @ December 2024: Value 29,963.00 is 4.2 std devs from mean 5,481.55 (stddev=5,878.69)
- [info] **Banswara** | `acp_accounts__acp_msme_amt` @ December 2024: Value 144,485.00 is 3.1 std devs from mean 54,274.90 (stddev=29,345.87)
- [info] **Banswara** | `acp_accounts__acp_ops_ac` @ March 2023: Value 13,252.00 is 3.2 std devs from mean 4,379.15 (stddev=2,792.09)
- [info] **Banswara** | `acp_accounts__acp_ops_amt` @ March 2023: Value 30,495.00 is 3.6 std devs from mean 8,434.60 (stddev=6,120.08)
- [info] **Baran** | `acp_accounts__acp_me_ac` @ December 2025: Value 223.00 is 4.0 std devs from mean 42.40 (stddev=44.66)
- [info] **Baran** | `acp_accounts__acp_ops_ac` @ March 2023: Value 15,267.00 is 3.2 std devs from mean 4,793.00 (stddev=3,296.52)
- [info] **Barmer** | `acp_accounts__acp_me_ac` @ December 2025: Value 461.00 is 3.5 std devs from mean 119.85 (stddev=96.57)
- [info] **Bharatpur** | `acp_accounts__acp_me_ac` @ December 2025: Value 276.00 is 3.3 std devs from mean 74.05 (stddev=60.68)
- [info] **Bhilwara** | `acp_accounts__acp_me_ac` @ December 2025: Value 1,694.00 is 3.6 std devs from mean 431.35 (stddev=352.31)
- [info] **Bikaner** | `acp_accounts__acp_me_ac` @ December 2025: Value 1,870.00 is 3.7 std devs from mean 362.75 (stddev=406.73)
- [info] **Bikaner** | `acp_accounts__acp_ops_amt` @ December 2025: Value 60,928.00 is 3.4 std devs from mean 19,961.05 (stddev=12,222.25)
- [info] **Bundi** | `acp_accounts__acp_me_ac` @ December 2025: Value 197.00 is 3.6 std devs from mean 36.15 (stddev=44.70)
- [info] **Chittorgarh** | `acp_accounts__acp_me_ac` @ December 2025: Value 1,485.00 is 3.8 std devs from mean 215.55 (stddev=337.32)
- [info] **Churu** | `acp_accounts__acp_me_ac` @ December 2025: Value 1,324.00 is 4.0 std devs from mean 115.70 (stddev=301.66)
- [info] **Churu** | `acp_accounts__acp_me_amt` @ December 2025: Value 3,310.00 is 3.5 std devs from mean 887.70 (stddev=698.95)
- [info] **Dausa** | `acp_accounts__acp_mse_ac` @ December 2025: Value 30,814.00 is 3.4 std devs from mean 9,917.45 (stddev=6,125.89)
- [info] **Dausa** | `acp_accounts__acp_me_ac` @ December 2025: Value 473.00 is 3.8 std devs from mean 46.50 (stddev=112.40)
- [info] **Dausa** | `acp_accounts__acp_msme_ac` @ December 2025: Value 31,287.00 is 3.4 std devs from mean 9,963.95 (stddev=6,223.42)
- [info] **Dholpur** | `acp_accounts__acp_me_ac` @ December 2025: Value 192.00 is 3.5 std devs from mean 28.85 (stddev=46.52)
- [info] **Dholpur** | `acp_accounts__acp_me_amt` @ December 2025: Value 5,085.00 is 3.7 std devs from mean 1,017.35 (stddev=1,100.06)
- [info] **Dungarpur** | `acp_accounts__acp_mse_ac` @ March 2021: Value 46,276.00 is 3.3 std devs from mean 9,565.20 (stddev=11,277.55)
- [info] **Dungarpur** | `acp_accounts__acp_me_ac` @ December 2025: Value 245.00 is 3.8 std devs from mean 30.90 (stddev=56.03)
- [info] **Dungarpur** | `acp_accounts__acp_msme_ac` @ March 2021: Value 46,287.00 is 3.3 std devs from mean 9,596.10 (stddev=11,281.21)
- [info] **Hanumangarh** | `acp_accounts__acp_mse_ac` @ March 2021: Value 42,074.00 is 3.0 std devs from mean 13,730.35 (stddev=9,361.15)
- [info] **Hanumangarh** | `acp_accounts__acp_me_ac` @ December 2025: Value 2,131.00 is 3.7 std devs from mean 253.25 (stddev=508.66)
- [info] **Jaisalmer** | `acp_accounts__acp_me_ac` @ December 2025: Value 124.00 is 3.2 std devs from mean 23.75 (stddev=31.41)
- [info] **Jaisalmer** | `acp_accounts__acp_ops_ac` @ December 2025: Value 2,584.00 is 3.6 std devs from mean 524.90 (stddev=574.83)
- [info] **Jalore** | `acp_accounts__acp_mse_ac` @ March 2021: Value 50,000.00 is 3.4 std devs from mean 9,283.90 (stddev=12,081.49)
- [info] **Jalore** | `acp_accounts__acp_me_ac` @ December 2025: Value 244.00 is 3.6 std devs from mean 42.20 (stddev=55.62)
- [info] **Jalore** | `acp_accounts__acp_me_amt` @ December 2024: Value 9,642.00 is 3.0 std devs from mean 2,676.65 (stddev=2,304.29)
- [info] **Jalore** | `acp_accounts__acp_msme_ac` @ March 2021: Value 50,069.00 is 3.4 std devs from mean 9,326.10 (stddev=12,093.51)
- [info] **Jhalawar** | `acp_accounts__acp_me_ac` @ December 2025: Value 363.00 is 4.0 std devs from mean 40.30 (stddev=81.50)
- [info] **Jhalawar** | `acp_accounts__acp_me_amt` @ December 2024: Value 9,711.00 is 3.6 std devs from mean 2,033.30 (stddev=2,115.95)
- [info] **Jhalawar** | `acp_accounts__acp_msme_ac` @ December 2025: Value 19,243.00 is 3.0 std devs from mean 7,437.20 (stddev=3,915.01)
- [info] **Jhunjhunu** | `acp_accounts__acp_mse_amt` @ December 2024: Value 501,143.00 is 3.7 std devs from mean 121,619.55 (stddev=101,685.76)
- [info] **Jhunjhunu** | `acp_accounts__acp_me_ac` @ December 2025: Value 1,971.00 is 4.0 std devs from mean 222.05 (stddev=437.14)

*...and 25 more issues of this type (run with --verbose for full output)*


#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 16 quarter(s): March 2014, June 2014, March 2015, December 2016, June 2017, December 2017, September 2018, December 2018, March 2019, June 2019 ...and 6 more

### Sikkim


#### 10X Jump (1 issues)

- [**CRITICAL**] **Namchi** | `digital_transactions__digital_coverage_current_a_c` @ June 2024: Value jumped 19.7x: 469.00 (September 2023) -> 9,230.00 (June 2024)

#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 3 quarter(s): December 2023, March 2024, December 2024

### Tamil Nadu


#### 10X Jump (912 issues)

- [**CRITICAL**] **Ariyalur** | `acp_achievement__a_c` @ December 2023: Value jumped 172.7x: 1,758.00 (September 2023) -> 303,606.00 (December 2023)
- [**CRITICAL**] **Ariyalur** | `acp_achievement__a_c` @ March 2025: Value dropped to 1.30%: 303,606.00 (December 2023) -> 3,933.00 (March 2025)
- [**CRITICAL**] **Ariyalur** | `acp_achievement__amt` @ December 2023: Value jumped 35.7x: 105.23 (September 2023) -> 3,757.88 (December 2023)
- [**CRITICAL**] **Ariyalur** | `acp_achievement__amt` @ March 2025: Value dropped to 7.62%: 3,757.88 (December 2023) -> 286.53 (March 2025)
- [**CRITICAL**] **Ariyalur** | `apy__annual_target` @ September 2024: Value dropped to 2.83%: 4,600.00 (December 2023) -> 130.00 (September 2024)
- [**CRITICAL**] **Ariyalur** | `apy__annual_target` @ December 2025: Value jumped 54.5x: 130.00 (September 2024) -> 7,085.00 (December 2025)
- [**CRITICAL**] **Ariyalur** | `apy__no_of_branches` @ September 2024: Value dropped to 4.35%: 46.00 (December 2023) -> 2.00 (September 2024)
- [**CRITICAL**] **Ariyalur** | `apy__no_of_branches` @ December 2025: Value jumped 43.0x: 2.00 (September 2024) -> 86.00 (December 2025)
- [**CRITICAL**] **Ariyalur** | `kcc_fisheries__no_of_kcc_issued` @ June 2024: Value dropped to 7.69%: 26.00 (March 2024) -> 2.00 (June 2024)
- [**CRITICAL**] **Ariyalur** | `shg__amount` @ December 2024: Value jumped 11.2x: 6.00 (September 2023) -> 67.47 (December 2024)
- [**CRITICAL**] **Ariyalur** | `shg__no_of_shgs` @ December 2024: Value jumped 34.9x: 2.00 (September 2023) -> 69.73 (December 2024)
- [**CRITICAL**] **Ariyalur** | `uyegp__loan` @ December 2023: Value jumped 25.3x: 6.75 (September 2023) -> 170.54 (December 2023)
- [**CRITICAL**] **Ariyalur** | `uyegp__sdy` @ December 2023: Value jumped 19.9x: 2.26 (September 2023) -> 44.88 (December 2023)
- [**CRITICAL**] **Chengalpattu** | `acp_achievement__a_c` @ December 2023: Value jumped 18.9x: 24,154.00 (September 2023) -> 457,222.00 (December 2023)
- [**CRITICAL**] **Chengalpattu** | `kcc_fisheries__no_of_kcc_issued` @ September 2025: Value dropped to 9.74%: 267.00 (June 2025) -> 26.00 (September 2025)
- [**CRITICAL**] **Chengalpattu** | `shg__no_of_shgs` @ December 2024: Value jumped 26.0x: 3.00 (September 2023) -> 77.98 (December 2024)
- [**CRITICAL**] **Chennai** | `apy__annual_target` @ September 2024: Value dropped to 3.72%: 78,700.00 (December 2023) -> 2,925.00 (September 2024)
- [**CRITICAL**] **Chennai** | `apy__annual_target` @ December 2025: Value jumped 41.7x: 2,925.00 (September 2024) -> 122,015.00 (December 2025)
- [**CRITICAL**] **Chennai** | `apy__no_of_branches` @ September 2024: Value dropped to 5.72%: 787.00 (December 2023) -> 45.00 (September 2024)
- [**CRITICAL**] **Chennai** | `apy__no_of_branches` @ December 2025: Value jumped 36.2x: 45.00 (September 2024) -> 1,627.00 (December 2025)
- [**CRITICAL**] **Chennai** | `kcc_fisheries__no_of_kcc_issued` @ June 2024: Value dropped to 7.24%: 2,264.00 (March 2024) -> 164.00 (June 2024)
- [**CRITICAL**] **Chennai** | `kcc_fisheries__no_of_kcc_issued` @ June 2025: Value dropped to 8.02%: 885.00 (March 2025) -> 71.00 (June 2025)
- [**CRITICAL**] **Chennai** | `needs__18` @ March 2024: Value jumped 10.8x: 4.00 (September 2023) -> 43.00 (March 2024)
- [**CRITICAL**] **Chennai** | `uyegp__loan` @ December 2023: Value jumped 14.6x: 20.83 (September 2023) -> 304.21 (December 2023)
- [**CRITICAL**] **Coimbatore** | `aabcs__loan` @ September 2024: Value dropped to 0.27%: 1,358.74 (March 2024) -> 3.68 (September 2024)
- [**CRITICAL**] **Coimbatore** | `aabcs__no` @ September 2024: Value dropped to 2.50%: 40.00 (March 2024) -> 1.00 (September 2024)
- [**CRITICAL**] **Coimbatore** | `aabcs__sdy` @ September 2024: Value dropped to 0.30%: 588.19 (March 2024) -> 1.77 (September 2024)
- [**CRITICAL**] **Coimbatore** | `acp_achievement__a_c` @ December 2023: Value jumped 32.6x: 28,322.00 (September 2023) -> 923,664.00 (December 2023)
- [**CRITICAL**] **Coimbatore** | `apy__annual_target` @ September 2024: Value dropped to 5.50%: 44,900.00 (December 2023) -> 2,470.00 (September 2024)
- [**CRITICAL**] **Coimbatore** | `apy__annual_target` @ December 2025: Value jumped 28.1x: 2,470.00 (September 2024) -> 69,520.00 (December 2025)
- [**CRITICAL**] **Coimbatore** | `apy__no_of_branches` @ September 2024: Value dropped to 8.46%: 449.00 (December 2023) -> 38.00 (September 2024)
- [**CRITICAL**] **Coimbatore** | `apy__no_of_branches` @ December 2025: Value jumped 23.5x: 38.00 (September 2024) -> 894.00 (December 2025)
- [**CRITICAL**] **Coimbatore** | `uyegp__loan` @ June 2024: Value dropped to 5.02%: 432.40 (March 2024) -> 21.72 (June 2024)
- [**CRITICAL**] **Coimbatore** | `uyegp__loan` @ December 2024: Value jumped 15.0x: 21.72 (June 2024) -> 326.80 (December 2024)
- [**CRITICAL**] **Coimbatore** | `uyegp__nos` @ June 2024: Value dropped to 6.35%: 63.00 (March 2024) -> 4.00 (June 2024)
- [**CRITICAL**] **Coimbatore** | `uyegp__nos` @ December 2024: Value jumped 16.0x: 4.00 (June 2024) -> 64.00 (December 2024)
- [**CRITICAL**] **Coimbatore** | `uyegp__sdy` @ June 2024: Value dropped to 8.29%: 69.00 (March 2024) -> 5.72 (June 2024)
- [**CRITICAL**] **Coimbatore** | `uyegp__sdy` @ December 2024: Value jumped 15.1x: 5.72 (June 2024) -> 86.10 (December 2024)
- [**CRITICAL**] **Cuddalore** | `aabcs__loan` @ December 2023: Value jumped 48.1x: 6.91 (September 2023) -> 332.22 (December 2023)
- [**CRITICAL**] **Cuddalore** | `aabcs__loan` @ December 2025: Value jumped 46.8x: 3.90 (September 2025) -> 182.49 (December 2025)
- [**CRITICAL**] **Cuddalore** | `aabcs__no` @ December 2023: Value jumped 22.0x: 1.00 (September 2023) -> 22.00 (December 2023)
- [**CRITICAL**] **Cuddalore** | `aabcs__sdy` @ December 2023: Value jumped 61.8x: 2.58 (September 2023) -> 159.34 (December 2023)
- [**CRITICAL**] **Cuddalore** | `aabcs__sdy` @ December 2025: Value jumped 43.4x: 2.10 (September 2025) -> 91.15 (December 2025)
- [**CRITICAL**] **Cuddalore** | `acp_achievement__a_c` @ December 2023: Value jumped 90.9x: 9,766.00 (September 2023) -> 887,971.00 (December 2023)
- [**CRITICAL**] **Cuddalore** | `acp_achievement__a_c` @ March 2025: Value dropped to 2.99%: 887,971.00 (December 2023) -> 26,583.00 (March 2025)
- [**CRITICAL**] **Cuddalore** | `acp_achievement__amt` @ December 2023: Value jumped 14.8x: 719.99 (September 2023) -> 10,670.86 (December 2023)
- [**CRITICAL**] **Cuddalore** | `apy__annual_target` @ September 2024: Value dropped to 8.56%: 16,700.00 (December 2023) -> 1,430.00 (September 2024)
- [**CRITICAL**] **Cuddalore** | `apy__annual_target` @ December 2025: Value jumped 18.0x: 1,430.00 (September 2024) -> 25,760.00 (December 2025)
- [**CRITICAL**] **Cuddalore** | `apy__no_of_branches` @ December 2025: Value jumped 14.2x: 22.00 (September 2024) -> 313.00 (December 2025)
- [**CRITICAL**] **Cuddalore** | `kcc_fisheries__no_of_kcc_issued` @ September 2025: Value jumped 21.7x: 257.00 (June 2025) -> 5,568.00 (September 2025)

*...and 862 more issues of this type (run with --verbose for full output)*


#### Duplicate Field (7 issues)

- [WARNING] **ALL** | `shg__amount vs shg__no_of_plf` @ ALL: Fields are 100% identical across 32 data points in category 'shg'
- [WARNING] **ALL** | `shg__13 vs shg__13_00` @ ALL: Fields are 100% identical across 11 data points in category 'shg'
- [WARNING] **ALL** | `uncategorized__5 vs uncategorized__7` @ ALL: Fields are 92% identical across 13 data points in category 'uncategorized'
- [WARNING] **ALL** | `uncategorized__6 vs uncategorized__8` @ ALL: Fields are 92% identical across 13 data points in category 'uncategorized'
- [WARNING] **ALL** | `tahdco__disbursed_subsidy_amt vs tahdco__uc_pending_amt` @ ALL: Fields are 100% identical across 33 data points in category 'tahdco'
- [WARNING] **ALL** | `tahdco__23 vs tahdco__51_39` @ ALL: Fields are 100% identical across 11 data points in category 'tahdco'
- [WARNING] **ALL** | `plf_bulk_loan__3 vs plf_bulk_loan__4` @ ALL: Fields are 100% identical across 127 data points in category 'plf_bulk_loan'

### Telangana


#### 10X Jump (420 issues)

- [**CRITICAL**] **Jangoan** | `branch_network__branch_urban` @ June 2018: Value dropped to 2.86%: 35.00 (March 2018) -> 1.00 (June 2018)
- [**CRITICAL**] **Kamareddy** | `branch_network__branch_urban` @ March 2018: Value jumped 12.7x: 3.00 (December 2017) -> 38.00 (March 2018)
- [**CRITICAL**] **Kamareddy** | `branch_network__branch_urban` @ June 2018: Value dropped to 7.89%: 38.00 (March 2018) -> 3.00 (June 2018)
- [**CRITICAL**] **Mancherial** | `branch_network__branch_urban` @ March 2020: Value jumped 10.2x: 8.00 (December 2019) -> 82.00 (March 2020)
- [**CRITICAL**] **Mancherial** | `branch_network__branch_urban` @ June 2020: Value dropped to 4.88%: 82.00 (March 2020) -> 4.00 (June 2020)
- [**CRITICAL**] **Medak** | `branch_network__branch_urban` @ December 2018: Value jumped 30.0x: 2.00 (September 2018) -> 60.00 (December 2018)
- [**CRITICAL**] **Medak** | `branch_network__branch_urban` @ March 2019: Value dropped to 3.33%: 60.00 (December 2018) -> 2.00 (March 2019)
- [**CRITICAL**] **Rajanna Sircilla** | `branch_network__branch_urban` @ December 2019: Value jumped 11.4x: 7.00 (September 2019) -> 80.00 (December 2019)
- [**CRITICAL**] **Rajanna Sircilla** | `branch_network__branch_urban` @ March 2020: Value dropped to 1.25%: 80.00 (December 2019) -> 1.00 (March 2020)
- [**CRITICAL**] **Adilabad** | `non_priority_sector__col_10` @ June 2024: Value dropped to 4.25%: 711.51 (March 2024) -> 30.24 (June 2024)
- [**CRITICAL**] **Adilabad** | `non_priority_sector__col_13` @ June 2024: Value dropped to 3.88%: 500.25 (March 2024) -> 19.42 (June 2024)
- [**CRITICAL**] **Adilabad** | `non_priority_sector__col_16` @ June 2024: Value dropped to 4.65%: 1,060.47 (March 2024) -> 49.30 (June 2024)
- [**CRITICAL**] **Adilabad** | `non_priority_sector__col_19` @ June 2024: Value dropped to 5.88%: 648.70 (March 2024) -> 38.12 (June 2024)
- [**CRITICAL**] **Adilabad** | `priority_sector__col_12` @ March 2023: Value jumped 123.6x: 0.20 (December 2022) -> 24.73 (March 2023)
- [**CRITICAL**] **Adilabad** | `priority_sector__col_13` @ March 2023: Value jumped 123.6x: 0.89 (December 2022) -> 109.96 (March 2023)
- [**CRITICAL**] **Adilabad** | `priority_sector__col_15` @ March 2025: Value jumped 11.3x: 0.25 (December 2024) -> 2.82 (March 2025)
- [**CRITICAL**] **Adilabad** | `priority_sector__col_16` @ March 2025: Value jumped 11.3x: 2.85 (December 2024) -> 32.16 (March 2025)
- [**CRITICAL**] **Adilabad** | `priority_sector__col_2` @ December 2025: Value jumped 82.4x: 5.00 (March 2025) -> 412.00 (December 2025)
- [**CRITICAL**] **Bhadradri Kothagudem** | `credit_deposit_ratio__deposits_urban` @ December 2023: Value dropped to 4.61%: 36.41 (September 2023) -> 1.68 (December 2023)
- [**CRITICAL**] **Bhadradri Kothagudem** | `non_priority_sector__col_10` @ June 2024: Value dropped to 1.62%: 1,663.00 (March 2024) -> 26.91 (June 2024)
- [**CRITICAL**] **Bhadradri Kothagudem** | `non_priority_sector__col_13` @ June 2024: Value dropped to 0.38%: 2,983.40 (March 2024) -> 11.33 (June 2024)
- [**CRITICAL**] **Bhadradri Kothagudem** | `non_priority_sector__col_16` @ June 2024: Value dropped to 0.43%: 7,268.77 (March 2024) -> 31.26 (June 2024)
- [**CRITICAL**] **Bhadradri Kothagudem** | `non_priority_sector__col_19` @ June 2024: Value dropped to 0.72%: 3,239.90 (March 2024) -> 23.44 (June 2024)
- [**CRITICAL**] **Bhadradri Kothagudem** | `non_priority_sector__col_7` @ June 2024: Value dropped to 9.67%: 255.00 (March 2024) -> 24.66 (June 2024)
- [**CRITICAL**] **Bhadradri Kothagudem** | `non_priority_sector__housing` @ June 2024: Value jumped 17.4x: 12.55 (March 2024) -> 218.02 (June 2024)
- [**CRITICAL**] **Bhadradri Kothagudem** | `non_priority_sector__others` @ June 2024: Value jumped 70.4x: 19.98 (March 2024) -> 1,406.28 (June 2024)
- [**CRITICAL**] **Bhadradri Kothagudem** | `non_priority_sector__personal_loan_under_nps` @ June 2024: Value jumped 42.6x: 23.22 (March 2024) -> 989.94 (June 2024)
- [**CRITICAL**] **Bhadradri Kothagudem** | `non_priority_sector__total_non_priority` @ June 2024: Value jumped 35.8x: 73.71 (March 2024) -> 2,637.86 (June 2024)
- [**CRITICAL**] **Bhadradri Kothagudem** | `priority_sector__col_10` @ December 2025: Value jumped 32.4x: 2.54 (March 2025) -> 82.40 (December 2025)
- [**CRITICAL**] **Bhadradri Kothagudem** | `priority_sector__col_13` @ December 2025: Value jumped 100.0x: 0.10 (March 2025) -> 10.00 (December 2025)
- [**CRITICAL**] **Bhadradri Kothagudem** | `priority_sector__col_15` @ June 2024: Value dropped to 4.42%: 1.13 (March 2024) -> 0.05 (June 2024)
- [**CRITICAL**] **Bhadradri Kothagudem** | `priority_sector__col_16` @ June 2024: Value dropped to 3.12%: 4.81 (March 2024) -> 0.15 (June 2024)
- [**CRITICAL**] **Bhadradri Kothagudem** | `priority_sector__col_16` @ December 2025: Value jumped 34.0x: 11.23 (March 2025) -> 381.80 (December 2025)
- [**CRITICAL**] **Bhadradri Kothagudem** | `priority_sector__col_2` @ December 2025: Value jumped 341.5x: 2.00 (March 2025) -> 683.00 (December 2025)
- [**CRITICAL**] **Bhadradri Kothagudem** | `priority_sector__col_9` @ June 2024: Value dropped to 9.03%: 18.06 (March 2024) -> 1.63 (June 2024)
- [**CRITICAL**] **Bhadradri Kothagudem** | `priority_sector__education` @ December 2025: Value dropped to 9.03%: 143.92 (March 2025) -> 13.00 (December 2025)
- [**CRITICAL**] **Bhadradri Kothagudem** | `priority_sector__housing` @ December 2025: Value dropped to 7.50%: 350.83 (March 2025) -> 26.30 (December 2025)
- [**CRITICAL**] **Bhadradri Kothagudem** | `priority_sector__renewable_energy` @ December 2025: Value dropped to 9.65%: 33.57 (March 2025) -> 3.24 (December 2025)
- [**CRITICAL**] **Bhadradri Kothagudem** | `priority_sector__social_infrastructure` @ December 2025: Value dropped to 6.79%: 48.62 (March 2025) -> 3.30 (December 2025)
- [**CRITICAL**] **Hanumakonda** | `non_priority_sector__agricuture` @ June 2024: Value jumped 13.3x: 31.34 (March 2024) -> 417.59 (June 2024)
- [**CRITICAL**] **Hanumakonda** | `non_priority_sector__col_10` @ June 2023: Value dropped to 8.74%: 1,625.49 (March 2023) -> 142.14 (June 2023)
- [**CRITICAL**] **Hanumakonda** | `non_priority_sector__col_10` @ June 2024: Value dropped to 3.62%: 1,162.10 (March 2024) -> 42.02 (June 2024)
- [**CRITICAL**] **Hanumakonda** | `non_priority_sector__col_13` @ June 2024: Value dropped to 3.57%: 874.54 (March 2024) -> 31.23 (June 2024)
- [**CRITICAL**] **Hanumakonda** | `non_priority_sector__col_16` @ June 2024: Value dropped to 1.31%: 2,047.04 (March 2024) -> 26.85 (June 2024)
- [**CRITICAL**] **Hanumakonda** | `non_priority_sector__col_19` @ June 2024: Value dropped to 2.45%: 1,281.00 (March 2024) -> 31.39 (June 2024)
- [**CRITICAL**] **Hanumakonda** | `non_priority_sector__col_3` @ December 2023: Value jumped 17.7x: 21.48 (September 2023) -> 379.61 (December 2023)
- [**CRITICAL**] **Hanumakonda** | `non_priority_sector__col_4` @ December 2023: Value jumped 17.7x: 68.54 (September 2023) -> 1,211.00 (December 2023)
- [**CRITICAL**] **Hanumakonda** | `non_priority_sector__col_4` @ June 2024: Value dropped to 3.30%: 1,347.00 (March 2024) -> 44.45 (June 2024)
- [**CRITICAL**] **Hanumakonda** | `non_priority_sector__col_4` @ December 2025: Value dropped to 9.21%: 115.80 (March 2025) -> 10.66 (December 2025)
- [**CRITICAL**] **Hanumakonda** | `non_priority_sector__others` @ June 2024: Value jumped 18.4x: 132.41 (March 2024) -> 2,436.31 (June 2024)

*...and 370 more issues of this type (run with --verbose for full output)*


#### Column Shift (1 issues)

- [**CRITICAL**] **Narayanpet** | `branch_network` @ December 2023: 1 field pair(s) in category 'branch_network' appear to have swapped values

#### Duplicate Field (2 issues)

- [WARNING] **ALL** | `priority_sector__col_3 vs priority_sector__col_4` @ ALL: Fields are 94% identical across 363 data points in category 'priority_sector'
- [WARNING] **ALL** | `priority_sector__col_4 vs priority_sector__export_credit` @ ALL: Fields are 93% identical across 363 data points in category 'priority_sector'

#### Outlier (224 issues)

- [info] **Bhadradri Kothagudem** | `credit_deposit_ratio__total_deposit` @ December 2016: Value 4,178.62 is 3.3 std devs from mean 6,923.01 (stddev=821.15)
- [info] **Medak** | `credit_deposit_ratio__total_deposit` @ June 2017: Value 4,522.24 is 3.5 std devs from mean 2,231.56 (stddev=646.57)
- [info] **Nirmal** | `credit_deposit_ratio__total_deposit` @ March 2021: Value 4,646.08 is 3.4 std devs from mean 2,718.63 (stddev=569.22)
- [info] **Peddapalli** | `credit_deposit_ratio__total_deposit` @ September 2019: Value 15,863.57 is 4.4 std devs from mean 6,242.55 (stddev=2,194.08)
- [info] **Warangal** | `credit_deposit_ratio__total_advance` @ September 2021: Value 18,856.66 is 3.1 std devs from mean 10,170.52 (stddev=2,760.88)
- [info] **Warangal** | `credit_deposit_ratio__cd_ratio` @ March 2022: Value 215.75 is 3.3 std devs from mean 103.82 (stddev=33.79)
- [info] **Bhadradri Kothagudem** | `branch_network__branch_urban` @ December 2021: Value 14.00 is 4.5 std devs from mean 1.24 (stddev=2.85)
- [info] **Hyderabad** | `branch_network__branch_rural` @ March 2018: Value 33.00 is 5.2 std devs from mean 4.09 (stddev=5.53)
- [info] **Jangoan** | `branch_network__branch_urban` @ March 2018: Value 35.00 is 5.7 std devs from mean 1.79 (stddev=5.79)
- [info] **Jayashankar Bhupalapally** | `branch_network__branch_urban` @ March 2018: Value 5.00 is 4.9 std devs from mean 0.56 (stddev=0.91)
- [info] **Jogulamba Gadwal** | `branch_network__branch_urban` @ March 2018: Value 6.00 is 4.4 std devs from mean 0.59 (stddev=1.24)
- [info] **Kamareddy** | `branch_network__branch_urban` @ March 2018: Value 38.00 is 5.7 std devs from mean 3.00 (stddev=6.19)
- [info] **Karimnagar** | `branch_network__branch_semi_urban` @ March 2018: Value 52.00 is 3.8 std devs from mean 39.41 (stddev=3.30)
- [info] **Karimnagar** | `branch_network__branch_urban` @ September 2017: Value 75.00 is 3.6 std devs from mean 89.09 (stddev=3.90)
- [info] **Mahabubnagar** | `branch_network__branch_rural` @ September 2017: Value 75.00 is 4.2 std devs from mean 51.94 (stddev=5.52)
- [info] **Mahabubnagar** | `branch_network__branch_semi_urban` @ September 2017: Value 46.00 is 3.1 std devs from mean 29.00 (stddev=5.54)
- [info] **Mahabubnagar** | `branch_network__total_branch` @ September 2017: Value 181.00 is 4.5 std devs from mean 136.15 (stddev=10.01)
- [info] **Mancherial** | `branch_network__branch_urban` @ March 2020: Value 82.00 is 5.6 std devs from mean 9.18 (stddev=12.92)
- [info] **Mancherial** | `branch_network__total_branch` @ March 2020: Value 192.00 is 4.6 std devs from mean 118.18 (stddev=16.08)
- [info] **Medak** | `branch_network__branch_urban` @ December 2018: Value 60.00 is 5.6 std devs from mean 4.18 (stddev=9.89)
- [info] **Medak** | `branch_network__total_branch` @ December 2018: Value 146.00 is 3.9 std devs from mean 104.88 (stddev=10.62)
- [info] **Nagarkurnool** | `branch_network__branch_urban` @ June 2019: Value 5.00 is 3.5 std devs from mean 0.79 (stddev=1.21)
- [info] **Nagarkurnool** | `branch_network__branch_urban` @ September 2019: Value 5.00 is 3.5 std devs from mean 0.79 (stddev=1.21)
- [info] **Peddapalli** | `branch_network__branch_urban` @ September 2019: Value 65.00 is 4.4 std devs from mean 26.68 (stddev=8.80)
- [info] **Rajanna Sircilla** | `branch_network__branch_semi_urban` @ December 2019: Value 40.00 is 3.7 std devs from mean 26.71 (stddev=3.63)
- [info] **Rajanna Sircilla** | `branch_network__branch_urban` @ December 2019: Value 80.00 is 5.7 std devs from mean 5.94 (stddev=13.09)
- [info] **Rajanna Sircilla** | `branch_network__total_branch` @ December 2019: Value 172.00 is 5.3 std devs from mean 69.21 (stddev=19.58)
- [info] **Ranga Reddy** | `branch_network__branch_rural` @ March 2018: Value 185.00 is 3.2 std devs from mean 144.68 (stddev=12.71)
- [info] **Sangareddy** | `branch_network__branch_rural` @ December 2019: Value 77.00 is 3.5 std devs from mean 86.82 (stddev=2.77)
- [info] **Wanaparthy** | `branch_network__branch_urban` @ June 2019: Value 5.00 is 3.6 std devs from mean 0.79 (stddev=1.18)
- [info] **Wanaparthy** | `branch_network__branch_urban` @ September 2019: Value 5.00 is 3.6 std devs from mean 0.79 (stddev=1.18)
- [info] **Narayanpet** | `branch_network__branch_urban` @ September 2019: Value 6.00 is 3.3 std devs from mean 1.00 (stddev=1.52)
- [info] **Hanumakonda** | `branch_network__branch_rural` @ March 2022: Value 29.00 is 3.1 std devs from mean 36.06 (stddev=2.31)
- [info] **Adilabad** | `priority_sector__col_12` @ March 2023: Value 24.73 is 3.2 std devs from mean 2.34 (stddev=7.08)
- [info] **Adilabad** | `priority_sector__col_13` @ March 2023: Value 109.96 is 3.2 std devs from mean 10.42 (stddev=31.48)
- [info] **Adilabad** | `priority_sector__col_14` @ December 2025: Value 555.00 is 3.0 std devs from mean 164.09 (stddev=129.74)
- [info] **Adilabad** | `priority_sector__col_19` @ December 2025: Value 94.20 is 3.2 std devs from mean 8.56 (stddev=27.08)
- [info] **Adilabad** | `priority_sector__col_2` @ December 2025: Value 412.00 is 3.2 std devs from mean 54.27 (stddev=113.56)
- [info] **Adilabad** | `priority_sector__col_3` @ March 2023: Value 0.05 is 3.2 std devs from mean 0.00 (stddev=0.01)
- [info] **Adilabad** | `priority_sector__others` @ December 2025: Value 25.86 is 3.2 std devs from mean 2.35 (stddev=7.43)
- [info] **Bhadradri Kothagudem** | `non_priority_sector__agricuture` @ December 2025: Value 24.56 is 3.1 std devs from mean 10.67 (stddev=4.50)
- [info] **Bhadradri Kothagudem** | `priority_sector__col_10` @ December 2025: Value 82.40 is 3.2 std devs from mean 9.46 (stddev=23.09)
- [info] **Bhadradri Kothagudem** | `priority_sector__col_13` @ December 2025: Value 10.00 is 3.2 std devs from mean 1.03 (stddev=2.84)
- [info] **Bhadradri Kothagudem** | `priority_sector__col_14` @ December 2025: Value 919.00 is 3.0 std devs from mean 287.00 (stddev=209.95)
- [info] **Bhadradri Kothagudem** | `priority_sector__col_15` @ December 2025: Value 12.37 is 3.0 std devs from mean 2.01 (stddev=3.41)
- [info] **Bhadradri Kothagudem** | `priority_sector__col_16` @ December 2025: Value 381.80 is 3.2 std devs from mean 37.98 (stddev=108.76)
- [info] **Bhadradri Kothagudem** | `priority_sector__col_19` @ December 2025: Value 41.20 is 3.2 std devs from mean 3.75 (stddev=11.84)
- [info] **Bhadradri Kothagudem** | `priority_sector__col_2` @ December 2025: Value 683.00 is 3.2 std devs from mean 73.91 (stddev=192.74)
- [info] **Bhadradri Kothagudem** | `priority_sector__col_7` @ December 2025: Value 74.60 is 3.1 std devs from mean 10.48 (stddev=20.37)
- [info] **Bhadradri Kothagudem** | `priority_sector__others` @ December 2025: Value 152.40 is 3.2 std devs from mean 13.85 (stddev=43.81)

*...and 174 more issues of this type (run with --verbose for full output)*


### Tripura


#### 10X Jump (49 issues)

- [**CRITICAL**] **Dhalai** | `financial_literacy__quarterly_report_out_of_persons_participated_no_of_persons_opened_bank_a_c_after_attending_the_camp` @ December 2020: Value jumped 10.1x: 45.00 (June 2018) -> 454.00 (December 2020)
- [**CRITICAL**] **Khowai** | `shg__nerlp_rs_in_lakhs_deposit_linkage_amt` @ December 2018: Value dropped to 6.92%: 4,285.58 (June 2018) -> 296.77 (December 2018)
- [**CRITICAL**] **Sepahijala** | `shg__nerlp_rs_in_lakhs_rf_amt` @ June 2019: Value jumped 19.8x: 69.14 (March 2019) -> 1,369.60 (June 2019)
- [**CRITICAL**] **Dhalai** | `pradhan_mantri_fasal__no_of_farmers_enrolled` @ June 2021: Value jumped 21.2x: 1,308.00 (March 2021) -> 27,700.00 (June 2021)
- [**CRITICAL**] **North Tripura** | `pradhan_mantri_fasal__no_of_farmers_enrolled` @ June 2021: Value jumped 60.8x: 364.00 (March 2021) -> 22,147.00 (June 2021)
- [**CRITICAL**] **Dhalai** | `financial_literacy__financial_status_of_trainees_bpl` @ June 2025: Value dropped to 8.00%: 800.00 (March 2025) -> 64.00 (June 2025)
- [**CRITICAL**] **Dhalai** | `financial_literacy__financial_status_of_trainees_total` @ June 2025: Value dropped to 8.00%: 800.00 (March 2025) -> 64.00 (June 2025)
- [**CRITICAL**] **Dhalai** | `financial_literacy__no_of_participants_female` @ June 2025: Value dropped to 7.86%: 763.00 (March 2025) -> 60.00 (June 2025)
- [**CRITICAL**] **Dhalai** | `financial_literacy__no_of_participants_total` @ June 2025: Value dropped to 8.00%: 800.00 (March 2025) -> 64.00 (June 2025)
- [**CRITICAL**] **Dhalai** | `financial_literacy__no_of_program_me` @ June 2025: Value dropped to 7.41%: 27.00 (March 2025) -> 2.00 (June 2025)
- [**CRITICAL**] **Dhalai** | `financial_literacy__no_of_trainees_employed_total` @ June 2025: Value dropped to 1.00%: 499.00 (March 2025) -> 5.00 (June 2025)
- [**CRITICAL**] **Dhalai** | `financial_literacy__no_of_trainees_employed_with_bank_loan` @ June 2025: Value dropped to 0.33%: 307.00 (March 2025) -> 1.00 (June 2025)
- [**CRITICAL**] **Dhalai** | `financial_literacy__no_of_trainees_employed_with_owned_fund` @ June 2025: Value dropped to 2.08%: 192.00 (March 2025) -> 4.00 (June 2025)
- [**CRITICAL**] **Dhalai** | `financial_literacy__out_of_total_participants_obc` @ June 2025: Value dropped to 7.84%: 153.00 (March 2025) -> 12.00 (June 2025)
- [**CRITICAL**] **Dhalai** | `financial_literacy__out_of_total_participants_st` @ June 2025: Value dropped to 5.88%: 510.00 (March 2025) -> 30.00 (June 2025)
- [**CRITICAL**] **Dhalai** | `kcc__kharif_non_loanee_farmers` @ September 2025: Value jumped 14.2x: 377.00 (March 2025) -> 5,346.00 (September 2025)
- [**CRITICAL**] **Gomati** | `financial_literacy__out_of_total_participants_st` @ June 2025: Value dropped to 6.56%: 305.00 (March 2025) -> 20.00 (June 2025)
- [**CRITICAL**] **Gomati** | `kcc__kharif_non_loanee_farmers` @ September 2025: Value jumped 821.6x: 11.00 (March 2025) -> 9,038.00 (September 2025)
- [**CRITICAL**] **Gomati** | `kcc__rabi_non_loanee_farmers` @ December 2025: Value jumped 66.0x: 130.00 (March 2025) -> 8,583.00 (December 2025)
- [**CRITICAL**] **Khowai** | `kcc__kharif_non_loanee_farmers` @ September 2025: Value jumped 75.9x: 50.00 (March 2025) -> 3,793.00 (September 2025)
- [**CRITICAL**] **Khowai** | `kcc__rabi_non_loanee_farmers` @ December 2025: Value jumped 12.4x: 62.00 (March 2025) -> 766.00 (December 2025)
- [**CRITICAL**] **North Tripura** | `kcc__kharif_non_loanee_farmers` @ September 2025: Value jumped 77.6x: 104.00 (March 2025) -> 8,071.00 (September 2025)
- [**CRITICAL**] **Sepahijala** | `financial_literacy__financial_status_of_trainees_bpl` @ June 2025: Value dropped to 4.74%: 843.00 (March 2025) -> 40.00 (June 2025)
- [**CRITICAL**] **Sepahijala** | `financial_literacy__financial_status_of_trainees_total` @ June 2025: Value dropped to 4.74%: 843.00 (March 2025) -> 40.00 (June 2025)
- [**CRITICAL**] **Sepahijala** | `financial_literacy__no_of_participants_female` @ June 2025: Value dropped to 4.99%: 802.00 (March 2025) -> 40.00 (June 2025)
- [**CRITICAL**] **Sepahijala** | `financial_literacy__no_of_participants_total` @ June 2025: Value dropped to 4.74%: 843.00 (March 2025) -> 40.00 (June 2025)
- [**CRITICAL**] **Sepahijala** | `financial_literacy__no_of_program_me` @ June 2025: Value dropped to 7.69%: 26.00 (March 2025) -> 2.00 (June 2025)
- [**CRITICAL**] **Sepahijala** | `financial_literacy__out_of_total_participants_mc` @ June 2025: Value dropped to 4.95%: 101.00 (March 2025) -> 5.00 (June 2025)
- [**CRITICAL**] **Sepahijala** | `financial_literacy__out_of_total_participants_obc` @ June 2025: Value dropped to 2.36%: 297.00 (March 2025) -> 7.00 (June 2025)
- [**CRITICAL**] **Sepahijala** | `financial_literacy__out_of_total_participants_sc` @ June 2025: Value dropped to 6.59%: 258.00 (March 2025) -> 17.00 (June 2025)
- [**CRITICAL**] **Sepahijala** | `financial_literacy__out_of_total_participants_st` @ June 2025: Value dropped to 0.74%: 135.00 (March 2025) -> 1.00 (June 2025)
- [**CRITICAL**] **Sepahijala** | `kcc__kharif_non_loanee_farmers` @ September 2025: Value jumped 21.0x: 187.00 (March 2025) -> 3,934.00 (September 2025)
- [**CRITICAL**] **South Tripura** | `kcc__kharif_non_loanee_farmers` @ September 2025: Value jumped 17.4x: 523.00 (March 2025) -> 9,120.00 (September 2025)
- [**CRITICAL**] **South Tripura** | `kcc__rabi_non_loanee_farmers` @ December 2025: Value jumped 30.1x: 80.00 (March 2025) -> 2,408.00 (December 2025)
- [**CRITICAL**] **Unakoti** | `financial_literacy__no_of_participants_male` @ June 2025: Value dropped to 0.56%: 179.00 (March 2025) -> 1.00 (June 2025)
- [**CRITICAL**] **Unakoti** | `financial_literacy__no_of_trainees_employed_with_bank_loan` @ June 2025: Value dropped to 6.69%: 239.00 (March 2025) -> 16.00 (June 2025)
- [**CRITICAL**] **Unakoti** | `financial_literacy__out_of_total_participants_st` @ June 2025: Value dropped to 7.27%: 289.00 (March 2025) -> 21.00 (June 2025)
- [**CRITICAL**] **Unakoti** | `kcc__kharif_non_loanee_farmers` @ September 2025: Value jumped 13.3x: 205.00 (March 2025) -> 2,729.00 (September 2025)
- [**CRITICAL**] **West Tripura** | `financial_literacy__financial_status_of_trainees_bpl` @ June 2025: Value dropped to 7.06%: 822.00 (March 2025) -> 58.00 (June 2025)
- [**CRITICAL**] **West Tripura** | `financial_literacy__financial_status_of_trainees_total` @ June 2025: Value dropped to 7.34%: 831.00 (March 2025) -> 61.00 (June 2025)
- [**CRITICAL**] **West Tripura** | `financial_literacy__no_of_participants_female` @ June 2025: Value dropped to 6.21%: 757.00 (March 2025) -> 47.00 (June 2025)
- [**CRITICAL**] **West Tripura** | `financial_literacy__no_of_participants_total` @ June 2025: Value dropped to 7.34%: 831.00 (March 2025) -> 61.00 (June 2025)
- [**CRITICAL**] **West Tripura** | `financial_literacy__no_of_program_me` @ June 2025: Value dropped to 6.06%: 33.00 (March 2025) -> 2.00 (June 2025)
- [**CRITICAL**] **West Tripura** | `financial_literacy__no_of_trainees_employed_with_bank_loan` @ June 2025: Value dropped to 5.59%: 161.00 (March 2025) -> 9.00 (June 2025)
- [**CRITICAL**] **West Tripura** | `financial_literacy__out_of_total_participants_obc` @ June 2025: Value dropped to 7.62%: 210.00 (March 2025) -> 16.00 (June 2025)
- [**CRITICAL**] **West Tripura** | `financial_literacy__out_of_total_participants_sc` @ June 2025: Value dropped to 5.97%: 201.00 (March 2025) -> 12.00 (June 2025)
- [**CRITICAL**] **West Tripura** | `financial_literacy__out_of_total_participants_st` @ June 2025: Value dropped to 8.58%: 338.00 (March 2025) -> 29.00 (June 2025)
- [**CRITICAL**] **West Tripura** | `kcc__kharif_non_loanee_farmers` @ September 2025: Value jumped 233.8x: 29.00 (March 2025) -> 6,779.00 (September 2025)
- [**CRITICAL**] **West Tripura** | `kcc__rabi_non_loanee_farmers` @ December 2025: Value jumped 15.9x: 195.00 (March 2025) -> 3,105.00 (December 2025)

#### Duplicate Field (9 issues)

- [WARNING] **ALL** | `credit_deposit_ratio__overall_cd_ratio vs credit_deposit_ratio__district` @ ALL: Fields are 100% identical across 8 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `financial_literacy__financial_status_of_trainees_total vs financial_literacy__no_of_participants_total` @ ALL: Fields are 100% identical across 10 data points in category 'financial_literacy'
- [WARNING] **ALL** | `pmjdy__pmjdy_accounts_population_no_of_pmjdy_no_of_pmjdy_no_of_pmjdy_per_one_lakh_sl_district_census_accounts_as_on_accoun vs pmjdy__no_of_pmjdy_population_no_of_no_of_no_of_accounts_per_pmjdy_sl_district_census_pmjdy_one_lakh_accounts` @ ALL: Fields are 100% identical across 16 data points in category 'pmjdy'
- [WARNING] **ALL** | `rseti__state_tripura_financial_status_of_trainees_total vs rseti__state_tripura_no_of_participants_total` @ ALL: Fields are 90% identical across 10 data points in category 'rseti'
- [WARNING] **ALL** | `branch_network__coverage_percentage_pct_of_eligible_current_accounts_through_anyone_digital_mode vs branch_network__coverage_percentage_pct_of_eligible_savings_accounts_through_anyone_digital_mode` @ ALL: Fields are 100% identical across 8 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__coverage_percentage_pct_of_eligible_current_accounts vs branch_network__coverage_percentage_pct_of_eligible_savings_accounts` @ ALL: Fields are 100% identical across 16 data points in category 'branch_network'
- [WARNING] **ALL** | `paddy_kharif_season__central_premium_rates_rs_hectare vs paddy_kharif_season__state_premium_rates_rs_hectare` @ ALL: Fields are 100% identical across 8 data points in category 'paddy_kharif_season'
- [WARNING] **ALL** | `digital_transactions__digital_coverage_sb_a_c vs digital_transactions__total_operative_sb_a_c` @ ALL: Fields are 100% identical across 8 data points in category 'digital_transactions'
- [WARNING] **ALL** | `digital_transactions__digital_coverage_sb_a_c vs digital_transactions__eligible_operative_savings_accounts_no_of_accounts` @ ALL: Fields are 98% identical across 40 data points in category 'digital_transactions'

#### Outlier (3 issues)

- [info] **Gomati** | `credit_deposit_ratio__overall_cd_ratio` @ December 2018: Value 164.00 is 5.2 std devs from mean 71.37 (stddev=17.88)
- [info] **Khowai** | `credit_deposit_ratio__overall_cd_ratio` @ March 2021: Value 52.00 is 3.1 std devs from mean 63.94 (stddev=3.90)
- [info] **Gomati** | `credit_deposit_ratio__total_advances` @ December 2018: Value 309,794.98 is 3.7 std devs from mean 160,998.99 (stddev=40,273.23)

#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 1 quarter(s): June 2017

### Uttar Pradesh


#### 10X Jump (1987 issues)

- [**CRITICAL**] **Agra** | `social_security__enrolment_under_pmjjby` @ March 2022: Value dropped to 1.07%: 216,868.00 (December 2020) -> 2,328.00 (March 2022)
- [**CRITICAL**] **Aligarh** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.01%: 163,969.00 (December 2020) -> 1,657.00 (June 2021)
- [**CRITICAL**] **Ambedkar Nagar** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.52%: 70,340.00 (December 2020) -> 1,068.00 (June 2021)
- [**CRITICAL**] **Amethi** | `social_security__enrolment_under_pmjjby` @ March 2022: Value dropped to 0.49%: 71,192.00 (December 2020) -> 350.00 (March 2022)
- [**CRITICAL**] **Amroha** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 0.33%: 77,387.00 (December 2020) -> 256.00 (June 2021)
- [**CRITICAL**] **Auraiya** | `social_security__enrolment_under_pmjjby` @ March 2022: Value dropped to 3.16%: 32,109.00 (December 2020) -> 1,015.00 (March 2022)
- [**CRITICAL**] **Ayodhya** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.41%: 130,273.00 (December 2020) -> 1,837.00 (June 2021)
- [**CRITICAL**] **Azamgarh** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 2.00%: 78,927.00 (December 2020) -> 1,578.00 (June 2021)
- [**CRITICAL**] **Baghpat** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 2.79%: 41,118.00 (December 2020) -> 1,149.00 (June 2021)
- [**CRITICAL**] **Bahraich** | `social_security__enrolment_under_pmjjby` @ March 2022: Value dropped to 0.83%: 133,704.00 (December 2020) -> 1,105.00 (March 2022)
- [**CRITICAL**] **Ballia** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.94%: 94,782.00 (September 2020) -> 1,836.00 (June 2021)
- [**CRITICAL**] **Balrampur** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 3.25%: 47,407.00 (December 2020) -> 1,543.00 (June 2021)
- [**CRITICAL**] **Banda** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.19%: 84,027.00 (December 2020) -> 996.00 (June 2021)
- [**CRITICAL**] **Bareilly** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 0.95%: 168,054.00 (December 2020) -> 1,593.00 (June 2021)
- [**CRITICAL**] **Basti** | `social_security__enrolment_under_pmjjby` @ March 2022: Value dropped to 3.93%: 58,528.00 (December 2020) -> 2,299.00 (March 2022)
- [**CRITICAL**] **Bhadohi** | `social_security__enrolment_under_pmjjby` @ June 2022: Value dropped to 2.75%: 40,015.00 (December 2020) -> 1,099.00 (June 2022)
- [**CRITICAL**] **Bijnor** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.29%: 103,702.00 (December 2020) -> 1,334.00 (June 2021)
- [**CRITICAL**] **Budaun** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 3.72%: 72,867.00 (December 2020) -> 2,714.00 (June 2021)
- [**CRITICAL**] **Budaun** | `social_security__enrolment_under_pmsby` @ March 2020: Value jumped 11.3x: 38,805.00 (June 2019) -> 439,632.00 (March 2020)
- [**CRITICAL**] **Bulandshahr** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 2.51%: 71,134.00 (December 2020) -> 1,785.00 (June 2021)
- [**CRITICAL**] **Chandauli** | `social_security__enrolment_under_pmjjby` @ March 2022: Value dropped to 2.31%: 47,826.00 (December 2020) -> 1,106.00 (March 2022)
- [**CRITICAL**] **Chitrakoot** | `social_security__enrolment_under_pmjjby` @ March 2022: Value dropped to 2.23%: 39,630.00 (December 2020) -> 882.00 (March 2022)
- [**CRITICAL**] **Deoria** | `social_security__enrolment_under_pmjjby` @ June 2022: Value dropped to 1.87%: 75,238.00 (December 2020) -> 1,409.00 (June 2022)
- [**CRITICAL**] **Etah** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.44%: 80,783.00 (December 2020) -> 1,162.00 (June 2021)
- [**CRITICAL**] **Etawah** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 3.21%: 37,961.00 (December 2020) -> 1,217.00 (June 2021)
- [**CRITICAL**] **Farrukhabad** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.33%: 87,389.00 (December 2020) -> 1,164.00 (June 2021)
- [**CRITICAL**] **Fatehpur** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.13%: 110,216.00 (December 2020) -> 1,249.00 (June 2021)
- [**CRITICAL**] **Firozabad** | `social_security__enrolment_under_pmjjby` @ March 2022: Value dropped to 1.83%: 76,082.00 (December 2020) -> 1,391.00 (March 2022)
- [**CRITICAL**] **Gautam Buddha Nagar** | `social_security__enrolment_under_pmjjby` @ March 2022: Value dropped to 1.03%: 141,580.00 (September 2020) -> 1,461.00 (March 2022)
- [**CRITICAL**] **Ghaziabad** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.06%: 164,603.00 (December 2020) -> 1,739.00 (June 2021)
- [**CRITICAL**] **Ghazipur** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 2.17%: 70,851.00 (December 2020) -> 1,535.00 (June 2021)
- [**CRITICAL**] **Gonda** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.68%: 96,096.00 (December 2020) -> 1,614.00 (June 2021)
- [**CRITICAL**] **Gorakhpur** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 2.79%: 140,914.00 (December 2020) -> 3,934.00 (June 2021)
- [**CRITICAL**] **Hamirpur** | `social_security__enrolment_under_pmjjby` @ March 2022: Value dropped to 2.45%: 47,119.00 (December 2020) -> 1,154.00 (March 2022)
- [**CRITICAL**] **Hapur** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 0.57%: 35,882.00 (December 2020) -> 204.00 (June 2021)
- [**CRITICAL**] **Hardoi** | `social_security__enrolment_under_pmjjby` @ March 2022: Value dropped to 0.88%: 152,803.00 (December 2020) -> 1,340.00 (March 2022)
- [**CRITICAL**] **Jalaun** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.51%: 65,831.00 (December 2020) -> 995.00 (June 2021)
- [**CRITICAL**] **Jaunpur** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.60%: 83,951.00 (December 2020) -> 1,340.00 (June 2021)
- [**CRITICAL**] **Jhansi** | `social_security__enrolment_under_pmjjby` @ March 2022: Value dropped to 3.66%: 58,963.00 (December 2020) -> 2,157.00 (March 2022)
- [**CRITICAL**] **Kannauj** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.40%: 71,163.00 (December 2020) -> 995.00 (June 2021)
- [**CRITICAL**] **Kanpur Dehat** | `social_security__enrolment_under_pmjjby` @ March 2022: Value dropped to 2.09%: 60,924.00 (December 2020) -> 1,272.00 (March 2022)
- [**CRITICAL**] **Kanpur Nagar** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.64%: 190,124.00 (December 2020) -> 3,113.00 (June 2021)
- [**CRITICAL**] **Kasganj** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 0.25%: 49,188.00 (December 2020) -> 125.00 (June 2021)
- [**CRITICAL**] **Kaushambi** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 2.62%: 40,462.00 (September 2020) -> 1,060.00 (June 2021)
- [**CRITICAL**] **Kheri** | `social_security__enrolment_under_pmjjby` @ June 2022: Value dropped to 2.17%: 76,023.00 (December 2020) -> 1,648.00 (June 2022)
- [**CRITICAL**] **Kushinagar** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 2.37%: 59,826.00 (December 2020) -> 1,419.00 (June 2021)
- [**CRITICAL**] **Lalitpur** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 3.98%: 29,006.00 (December 2020) -> 1,153.00 (June 2021)
- [**CRITICAL**] **Lucknow** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.30%: 258,995.00 (December 2020) -> 3,379.00 (June 2021)
- [**CRITICAL**] **Maharajganj** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 4.54%: 52,398.00 (December 2020) -> 2,381.00 (June 2021)
- [**CRITICAL**] **Mahoba** | `social_security__enrolment_under_pmjjby` @ June 2021: Value dropped to 1.80%: 49,186.00 (December 2020) -> 887.00 (June 2021)

*...and 1937 more issues of this type (run with --verbose for full output)*


#### Count Amount Confusion (8 issues)

- [WARNING] **ALL** | `pmjdy__active_no` @ ALL: Count field has large decimal values (median=682,427.00), may contain amounts
- [WARNING] **ALL** | `pmjdy__female_no` @ ALL: Count field has large decimal values (median=550,005.00), may contain amounts
- [WARNING] **ALL** | `pmjdy__male_no` @ ALL: Count field has large decimal values (median=497,967.00), may contain amounts
- [WARNING] **ALL** | `pmjdy__rupay_issued_no` @ ALL: Count field has large decimal values (median=567,989.00), may contain amounts
- [WARNING] **ALL** | `pmjdy__total_pmjdy_no` @ ALL: Count field has large decimal values (median=866,366.00), may contain amounts
- [WARNING] **ALL** | `pmjdy__urban_no` @ ALL: Count field has large decimal values (median=244,804.00), may contain amounts
- [WARNING] **ALL** | `pmjdy__zero_balance_no` @ ALL: Count field has large decimal values (median=155,458.00), may contain amounts
- [WARNING] **ALL** | `pmjdy__rupay_active_no` @ ALL: Count field has large decimal values (median=1,007,666.00), may contain amounts

#### Duplicate Field (1 issues)

- [WARNING] **ALL** | `branch_network__total_bc vs branch_network__total_csp` @ ALL: Fields are 100% identical across 182 data points in category 'branch_network'

#### Missing District (130 issues)

- [WARNING] **Agra** | `-` @ June 2021: District missing from this period but present in adjacent periods
- [WARNING] **Agra** | `-` @ December 2022: District missing from this period but present in adjacent periods
- [WARNING] **Agra** | `-` @ September 2024: District missing from this period but present in adjacent periods
- [WARNING] **Aligarh** | `-` @ December 2021: District missing from this period but present in adjacent periods
- [WARNING] **Aligarh** | `-` @ June 2023: District missing from this period but present in adjacent periods
- [WARNING] **Aligarh** | `-` @ December 2023: District missing from this period but present in adjacent periods
- [WARNING] **Ambedkar Nagar** | `-` @ September 2022: District missing from this period but present in adjacent periods
- [WARNING] **Ambedkar Nagar** | `-` @ December 2023: District missing from this period but present in adjacent periods
- [WARNING] **Ambedkar Nagar** | `-` @ September 2024: District missing from this period but present in adjacent periods
- [WARNING] **Ambedkar Nagar** | `-` @ December 2024: District missing from this period but present in adjacent periods
- [WARNING] **Amethi** | `-` @ June 2019: District missing from this period but present in adjacent periods
- [WARNING] **Amethi** | `-` @ June 2021: District missing from this period but present in adjacent periods
- [WARNING] **Amethi** | `-` @ December 2021: District missing from this period but present in adjacent periods
- [WARNING] **Amethi** | `-` @ June 2023: District missing from this period but present in adjacent periods
- [WARNING] **Amethi** | `-` @ December 2024: District missing from this period but present in adjacent periods
- [WARNING] **Amroha** | `-` @ December 2021: District missing from this period but present in adjacent periods
- [WARNING] **Amroha** | `-` @ September 2023: District missing from this period but present in adjacent periods
- [WARNING] **Amroha** | `-` @ December 2023: District missing from this period but present in adjacent periods
- [WARNING] **Amroha** | `-` @ June 2024: District missing from this period but present in adjacent periods
- [WARNING] **Auraiya** | `-` @ June 2021: District missing from this period but present in adjacent periods
- [WARNING] **Auraiya** | `-` @ June 2024: District missing from this period but present in adjacent periods
- [WARNING] **Azamgarh** | `-` @ June 2022: District missing from this period but present in adjacent periods
- [WARNING] **Azamgarh** | `-` @ September 2022: District missing from this period but present in adjacent periods
- [WARNING] **Azamgarh** | `-` @ June 2023: District missing from this period but present in adjacent periods
- [WARNING] **Baghpat** | `-` @ September 2021: District missing from this period but present in adjacent periods
- [WARNING] **Baghpat** | `-` @ September 2022: District missing from this period but present in adjacent periods
- [WARNING] **Bahraich** | `-` @ June 2019: District missing from this period but present in adjacent periods
- [WARNING] **Bahraich** | `-` @ June 2021: District missing from this period but present in adjacent periods
- [WARNING] **Bahraich** | `-` @ December 2021: District missing from this period but present in adjacent periods
- [WARNING] **Bahraich** | `-` @ December 2023: District missing from this period but present in adjacent periods
- [WARNING] **Bahraich** | `-` @ March 2024: District missing from this period but present in adjacent periods
- [WARNING] **Ballia** | `-` @ June 2022: District missing from this period but present in adjacent periods
- [WARNING] **Ballia** | `-` @ March 2024: District missing from this period but present in adjacent periods
- [WARNING] **Balrampur** | `-` @ June 2022: District missing from this period but present in adjacent periods
- [WARNING] **Banda** | `-` @ December 2021: District missing from this period but present in adjacent periods
- [WARNING] **Barabanki** | `-` @ March 2019: District missing from this period but present in adjacent periods
- [WARNING] **Barabanki** | `-` @ June 2019: District missing from this period but present in adjacent periods
- [WARNING] **Barabanki** | `-` @ June 2021: District missing from this period but present in adjacent periods
- [WARNING] **Barabanki** | `-` @ December 2021: District missing from this period but present in adjacent periods
- [WARNING] **Bareilly** | `-` @ September 2021: District missing from this period but present in adjacent periods
- [WARNING] **Bareilly** | `-` @ June 2022: District missing from this period but present in adjacent periods
- [WARNING] **Basti** | `-` @ June 2019: District missing from this period but present in adjacent periods
- [WARNING] **Basti** | `-` @ June 2021: District missing from this period but present in adjacent periods
- [WARNING] **Bhadohi** | `-` @ June 2021: District missing from this period but present in adjacent periods
- [WARNING] **Bhadohi** | `-` @ December 2021: District missing from this period but present in adjacent periods
- [WARNING] **Bhadohi** | `-` @ March 2022: District missing from this period but present in adjacent periods
- [WARNING] **Bijnor** | `-` @ June 2019: District missing from this period but present in adjacent periods
- [WARNING] **Bijnor** | `-` @ December 2021: District missing from this period but present in adjacent periods
- [WARNING] **Budaun** | `-` @ December 2021: District missing from this period but present in adjacent periods
- [WARNING] **Budaun** | `-` @ September 2022: District missing from this period but present in adjacent periods

*...and 80 more issues of this type (run with --verbose for full output)*


#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 3 quarter(s): March 2023, March 2025, June 2025

### Uttarakhand


#### 10X Jump (153 issues)

- [**CRITICAL**] **Almora** | `banks_namely_punjab__no_of_beneficiaries_i_male` @ June 2021: Value dropped to 0.25%: 396.00 (March 2021) -> 1.00 (June 2021)
- [**CRITICAL**] **Almora** | `banks_namely_punjab__out_of_i_no_of_bank_credit_linked_ii_female` @ June 2021: Value dropped to 4.65%: 172.00 (March 2021) -> 8.00 (June 2021)
- [**CRITICAL**] **Almora** | `kcc__total_no_of_kcc_issued_amt_o_s` @ December 2022: Value dropped to 0.79%: 18,340.00 (March 2022) -> 144.21 (December 2022)
- [**CRITICAL**] **Almora** | `kcc__total_no_of_kcc_issued_amt_o_s` @ March 2023: Value jumped 103.3x: 144.21 (December 2022) -> 14,898.00 (March 2023)
- [**CRITICAL**] **Almora** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ December 2022: Value dropped to 0.79%: 18,340.00 (March 2022) -> 144.21 (December 2022)
- [**CRITICAL**] **Almora** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ March 2023: Value jumped 103.3x: 144.21 (December 2022) -> 14,898.00 (March 2023)
- [**CRITICAL**] **Bageshwar** | `banks_namely_punjab__out_of_i_no_of_bank_credit_linked_ii_female` @ June 2021: Value dropped to 1.88%: 266.00 (March 2021) -> 5.00 (June 2021)
- [**CRITICAL**] **Bageshwar** | `banks_namely_punjab__out_of_i_no_of_bank_credit_linked_ii_male` @ June 2021: Value dropped to 6.51%: 215.00 (March 2021) -> 14.00 (June 2021)
- [**CRITICAL**] **Bageshwar** | `kcc__total_no_of_kcc_issued_amt_o_s` @ December 2022: Value dropped to 1.18%: 4,310.00 (March 2022) -> 50.74 (December 2022)
- [**CRITICAL**] **Bageshwar** | `kcc__total_no_of_kcc_issued_amt_o_s` @ March 2023: Value jumped 101.0x: 50.74 (December 2022) -> 5,124.00 (March 2023)
- [**CRITICAL**] **Bageshwar** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ December 2022: Value dropped to 1.18%: 4,310.00 (March 2022) -> 50.74 (December 2022)
- [**CRITICAL**] **Bageshwar** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ March 2023: Value jumped 101.0x: 50.74 (December 2022) -> 5,124.00 (March 2023)
- [**CRITICAL**] **Bageshwar** | `rseti__out_of_i_no_of_bank_credit_linked_ii_female` @ March 2020: Value jumped 22.8x: 16.00 (March 2019) -> 365.00 (March 2020)
- [**CRITICAL**] **Chamoli** | `banks_namely_punjab__out_of_i_no_of_bank_credit_linked_ii_female` @ June 2021: Value dropped to 1.29%: 232.00 (March 2021) -> 3.00 (June 2021)
- [**CRITICAL**] **Chamoli** | `financial_literacy__no_of_financial_literacy_camps_conducted_by_flcs_and_no_of_beneficiaries_no_of_flc_ii_no` @ June 2021: Value dropped to 3.85%: 52.00 (March 2021) -> 2.00 (June 2021)
- [**CRITICAL**] **Chamoli** | `kcc__total_no_of_kcc_issued_amt_o_s` @ December 2022: Value dropped to 0.90%: 8,075.00 (March 2022) -> 72.42 (December 2022)
- [**CRITICAL**] **Chamoli** | `kcc__total_no_of_kcc_issued_amt_o_s` @ March 2023: Value jumped 101.5x: 72.42 (December 2022) -> 7,352.00 (March 2023)
- [**CRITICAL**] **Chamoli** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ December 2022: Value dropped to 0.90%: 8,075.00 (March 2022) -> 72.42 (December 2022)
- [**CRITICAL**] **Chamoli** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ March 2023: Value jumped 101.5x: 72.42 (December 2022) -> 7,352.00 (March 2023)
- [**CRITICAL**] **Champawat** | `banks_namely_punjab__out_of_i_no_of_bank_credit_linked_ii_female` @ June 2021: Value dropped to 3.32%: 211.00 (March 2021) -> 7.00 (June 2021)
- [**CRITICAL**] **Champawat** | `financial_literacy__no_of_financial_literacy_camps_conducted_by_flcs_and_no_of_beneficiaries_no_of_flc_ii_no` @ June 2021: Value dropped to 6.45%: 31.00 (March 2021) -> 2.00 (June 2021)
- [**CRITICAL**] **Champawat** | `kcc__total_no_of_kcc_issued_amt_o_s` @ December 2022: Value dropped to 1.21%: 8,966.00 (March 2022) -> 108.34 (December 2022)
- [**CRITICAL**] **Champawat** | `kcc__total_no_of_kcc_issued_amt_o_s` @ March 2023: Value jumped 101.4x: 108.34 (December 2022) -> 10,984.00 (March 2023)
- [**CRITICAL**] **Champawat** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ December 2022: Value dropped to 1.21%: 8,966.00 (March 2022) -> 108.34 (December 2022)
- [**CRITICAL**] **Champawat** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ March 2023: Value jumped 101.4x: 108.34 (December 2022) -> 10,984.00 (March 2023)
- [**CRITICAL**] **Champawat** | `shg__no_of_beneficiaries_i_female` @ December 2023: Value dropped to 2.70%: 2,260.00 (March 2023) -> 61.00 (December 2023)
- [**CRITICAL**] **Dehradun** | `banks_namely_punjab__out_of_i_no_of_bank_credit_linked_ii_female` @ March 2021: Value dropped to 2.44%: 164.00 (March 2020) -> 4.00 (March 2021)
- [**CRITICAL**] **Dehradun** | `financial_literacy__no_of_financial_literacy_camps_conducted_by_flcs_and_no_of_beneficiaries_no_of_flc_ii_no` @ June 2021: Value dropped to 5.41%: 222.00 (March 2021) -> 12.00 (June 2021)
- [**CRITICAL**] **Dehradun** | `kcc__total_no_of_kcc_issued_amt_o_s` @ December 2022: Value dropped to 0.98%: 51,152.00 (March 2022) -> 501.04 (December 2022)
- [**CRITICAL**] **Dehradun** | `kcc__total_no_of_kcc_issued_amt_o_s` @ March 2023: Value jumped 104.1x: 501.04 (December 2022) -> 52,164.00 (March 2023)
- [**CRITICAL**] **Dehradun** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ December 2022: Value dropped to 0.98%: 46,153.00 (March 2022) -> 452.19 (December 2022)
- [**CRITICAL**] **Dehradun** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ March 2023: Value jumped 101.4x: 452.19 (December 2022) -> 45,852.00 (March 2023)
- [**CRITICAL**] **Haridwar** | `financial_literacy__no_of_financial_literacy_camps_conducted_by_flcs_and_no_of_beneficiaries_no_of_flc_ii_no` @ June 2021: Value dropped to 5.77%: 52.00 (March 2021) -> 3.00 (June 2021)
- [**CRITICAL**] **Haridwar** | `kcc__total_no_of_kcc_issued_amt_o_s` @ December 2022: Value dropped to 0.93%: 163,354.00 (March 2022) -> 1,513.29 (December 2022)
- [**CRITICAL**] **Haridwar** | `kcc__total_no_of_kcc_issued_amt_o_s` @ March 2023: Value jumped 95.2x: 1,513.29 (December 2022) -> 144,138.00 (March 2023)
- [**CRITICAL**] **Haridwar** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ December 2022: Value dropped to 0.93%: 134,901.00 (March 2022) -> 1,255.26 (December 2022)
- [**CRITICAL**] **Haridwar** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ March 2023: Value jumped 106.8x: 1,255.26 (December 2022) -> 134,025.00 (March 2023)
- [**CRITICAL**] **Nainital** | `banks_namely_punjab__out_of_i_no_of_bank_credit_linked_ii_female` @ June 2021: Value dropped to 3.36%: 119.00 (March 2021) -> 4.00 (June 2021)
- [**CRITICAL**] **Nainital** | `financial_literacy__no_of_financial_literacy_camps_conducted_by_flcs_and_no_of_beneficiaries_no_of_flc_ii_no` @ June 2021: Value dropped to 5.33%: 75.00 (March 2021) -> 4.00 (June 2021)
- [**CRITICAL**] **Nainital** | `kcc__total_no_of_kcc_issued_amt_o_s` @ December 2022: Value dropped to 0.64%: 88,246.00 (March 2022) -> 562.26 (December 2022)
- [**CRITICAL**] **Nainital** | `kcc__total_no_of_kcc_issued_amt_o_s` @ March 2023: Value jumped 99.9x: 562.26 (December 2022) -> 56,169.00 (March 2023)
- [**CRITICAL**] **Nainital** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ December 2022: Value dropped to 0.66%: 75,125.00 (March 2022) -> 499.57 (December 2022)
- [**CRITICAL**] **Nainital** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ March 2023: Value jumped 150.2x: 499.57 (December 2022) -> 75,025.00 (March 2023)
- [**CRITICAL**] **Pauri Garhwal** | `banks_namely_punjab__no_of_beneficiaries_i_male` @ March 2021: Value dropped to 2.04%: 49.00 (March 2020) -> 1.00 (March 2021)
- [**CRITICAL**] **Pauri Garhwal** | `banks_namely_punjab__out_of_i_no_of_bank_credit_linked_ii_male` @ March 2020: Value jumped 11.0x: 1.00 (March 2019) -> 11.00 (March 2020)
- [**CRITICAL**] **Pauri Garhwal** | `kcc__total_no_of_kcc_issued_amt_o_s` @ December 2022: Value dropped to 1.17%: 6,818.00 (March 2022) -> 79.71 (December 2022)
- [**CRITICAL**] **Pauri Garhwal** | `kcc__total_no_of_kcc_issued_amt_o_s` @ March 2023: Value jumped 101.6x: 79.71 (December 2022) -> 8,101.00 (March 2023)
- [**CRITICAL**] **Pauri Garhwal** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ December 2022: Value dropped to 1.17%: 6,818.00 (March 2022) -> 79.71 (December 2022)
- [**CRITICAL**] **Pauri Garhwal** | `kcc__total_no_of_kcc_issued_to_sf_mf_amt_o_s` @ March 2023: Value jumped 101.6x: 79.71 (December 2022) -> 8,101.00 (March 2023)
- [**CRITICAL**] **Pithoragarh** | `financial_literacy__no_of_financial_literacy_camps_conducted_by_flcs_and_no_of_beneficiaries_no_of_flc_ii_no` @ June 2021: Value dropped to 6.90%: 29.00 (March 2021) -> 2.00 (June 2021)

*...and 103 more issues of this type (run with --verbose for full output)*


#### Count Amount Confusion (3 issues)

- [WARNING] **ALL** | `nulm__credit_to_medium_enterprises_manufacturing_sector_amt` @ ALL: Amount field has small integer values (median=9), may contain counts
- [WARNING] **ALL** | `nulm__rcs_pending_3_years_to_5_years_3_years_to_5_years_amt` @ ALL: Amount field has small integer values (median=22), may contain counts
- [WARNING] **ALL** | `nulm__rcs_pending_more_than_5_years_more_than_5_years_amt` @ ALL: Amount field has small integer values (median=22), may contain counts

#### Duplicate Field (19 issues)

- [WARNING] **ALL** | `branch_network__no_of_atms_per_one_lakh_population_iii_no vs branch_network__no_of_atms_per_one_lakh_population_iii` @ ALL: Fields are 92% identical across 26 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__no_of_bank_branches_per_one_lakh_population_i_no vs branch_network__no_of_bank_branches_per_lakh` @ ALL: Fields are 100% identical across 26 data points in category 'branch_network'
- [WARNING] **ALL** | `branch_network__no_of_bc_csp_outlets_per_one_lakh_population_ii_no vs branch_network__no_of_bc_outlets_per_one_lakh_population_ii` @ ALL: Fields are 96% identical across 26 data points in category 'branch_network'
- [WARNING] **ALL** | `financial_literacy__no_of_financial_literacy_centres_flcs_i_no vs financial_literacy__no_of_financial_literacy_centres_flcs` @ ALL: Fields are 100% identical across 26 data points in category 'financial_literacy'
- [WARNING] **ALL** | `kcc__average_ticket_size_of_shg_loan_o_s_total_credit_o_s_of_shg_no_of_credit_linked_shgs vs kcc__average_ticket_size_of_shg_loan_o_s_total_credit_o_s_to_shg_no_of_credit_linked_shgs` @ ALL: Fields are 100% identical across 13 data points in category 'kcc'
- [WARNING] **ALL** | `kcc__out_of_i_no_of_shgs_credit_linked vs kcc__shg_credit_linked_no` @ ALL: Fields are 100% identical across 13 data points in category 'kcc'
- [WARNING] **ALL** | `pmjdy__no_of_pmjdy_a_c_per_on_e_lakh_popu_lation_ii_no vs pmjdy__no_of_pm_jdy_a_c_p_er_one_lak_h_population_ii_no` @ ALL: Fields are 92% identical across 26 data points in category 'pmjdy'
- [WARNING] **ALL** | `shg__average_ticket_size_of_jlg_loan_o_s_total_credit_o_s_to_jlg_no_of_jlgs vs shg__average_ticket_size_of_jlg_loan_o_s_total_credit_o_s_of_jlg_no_of_jlgs` @ ALL: Fields are 100% identical across 13 data points in category 'shg'
- [WARNING] **ALL** | `credit_deposit_ratio__total_deposit vs credit_deposit_ratio__slbc_1_p1_contd_in_crores_deposits_total_amt` @ ALL: Fields are 100% identical across 13 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__authorisat_ion_6m vs credit_deposit_ratio__no_of_branches_m` @ ALL: Fields are 100% identical across 13 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__no_of_br vs credit_deposit_ratio__no_of_branches_total` @ ALL: Fields are 100% identical across 13 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `digital_transactions__no_of_aeps_subscribers_mar_20_iv_no vs digital_transactions__no_of_mobile_banking_subscribers_mar_20_iii_no` @ ALL: Fields are 100% identical across 13 data points in category 'digital_transactions'
- [WARNING] **ALL** | `nulm__contd_s_n_o vs nulm__s_n_o` @ ALL: Fields are 100% identical across 13 data points in category 'nulm'
- [WARNING] **ALL** | `nulm__contd_s_n_o vs nulm__s_no` @ ALL: Fields are 100% identical across 13 data points in category 'nulm'
- [WARNING] **ALL** | `nulm__crop_loan_achievements_no vs nulm__disbursement_loans_issued_1_crop_loan_no` @ ALL: Fields are 100% identical across 13 data points in category 'nulm'
- [WARNING] **ALL** | `nulm__disbursement_loans_issued_1_term_loan_no vs nulm__term_loan_including_agri_infrastructure_and_ancillary_activities_achievement_no` @ ALL: Fields are 100% identical across 13 data points in category 'nulm'
- [WARNING] **ALL** | `nulm__disbursement_loans_issued_1_total_loan_no vs nulm__total_agriculture_achievements_no` @ ALL: Fields are 100% identical across 13 data points in category 'nulm'
- [WARNING] **ALL** | `nulm__s_n_o vs nulm__s_no` @ ALL: Fields are 100% identical across 13 data points in category 'nulm'
- [WARNING] **ALL** | `slbc_contd_in__agriculture_s_no vs slbc_contd_in__contd_s_no` @ ALL: Fields are 100% identical across 11 data points in category 'slbc_contd_in'

#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 6 quarter(s): June 2019, September 2019, December 2019, June 2020, September 2020, December 2021

### West Bengal


#### 10X Jump (1187 issues)

- [**CRITICAL**] **Jalpaiguri** | `credit_deposit_ratio__variation_over_june_2015` @ June 2016: Value jumped 16.0x: 2.00 (March 2016) -> 32.00 (June 2016)
- [**CRITICAL**] **Purulia** | `credit_deposit_ratio__variation_over_june_2015` @ March 2016: Value dropped to -100.00%: 2.00 (December 2015) -> -2.00 (March 2016)
- [**CRITICAL**] **24 Paraganas South** | `unknown_2__amt` @ June 2017: Value dropped to 8.45%: 121.54 (March 2017) -> 10.27 (June 2017)
- [**CRITICAL**] **24 Paraganas South** | `unknown_2__amt` @ June 2018: Value dropped to 3.77%: 106.76 (March 2018) -> 4.03 (June 2018)
- [**CRITICAL**] **Alipurduar** | `svskp__disbursement_no` @ December 2018: Value dropped to 4.19%: 3,296.00 (March 2016) -> 138.00 (December 2018)
- [**CRITICAL**] **Alipurduar** | `svskp__subsidy_released_no` @ December 2018: Value dropped to 9.68%: 3,801.00 (March 2016) -> 368.00 (December 2018)
- [**CRITICAL**] **Alipurduar** | `unknown_2__achievement_no` @ June 2019: Value jumped 95.0x: 22.00 (June 2016) -> 2,089.00 (June 2019)
- [**CRITICAL**] **Alipurduar** | `unknown_2__amt` @ June 2018: Value dropped to 6.83%: 112.71 (March 2018) -> 7.70 (June 2018)
- [**CRITICAL**] **Bankura** | `svskp__disbursement_no` @ December 2018: Value dropped to 4.64%: 10,313.00 (March 2016) -> 479.00 (December 2018)
- [**CRITICAL**] **Bankura** | `svskp__subsidy_released_no` @ December 2018: Value dropped to 7.65%: 11,916.00 (March 2016) -> 912.00 (December 2018)
- [**CRITICAL**] **Bankura** | `svskp__subsidy_released_no` @ September 2020: Value dropped to 0.39%: 1,289.00 (March 2020) -> 5.00 (September 2020)
- [**CRITICAL**] **Bankura** | `unknown_2__achievement_no` @ June 2016: Value dropped to 9.23%: 130.00 (March 2016) -> 12.00 (June 2016)
- [**CRITICAL**] **Bankura** | `unknown_2__achievement_no` @ June 2019: Value jumped 172.8x: 12.00 (June 2016) -> 2,074.00 (June 2019)
- [**CRITICAL**] **Bankura** | `unknown_2__amt` @ June 2016: Value dropped to 9.26%: 108.00 (March 2016) -> 10.00 (June 2016)
- [**CRITICAL**] **Bankura** | `unknown_2__amt` @ June 2018: Value dropped to 5.94%: 102.40 (March 2018) -> 6.08 (June 2018)
- [**CRITICAL**] **Bankura** | `unknown_2__amt_rs_in_lac` @ December 2016: Value jumped 10.2x: 2,244.19 (June 2016) -> 22,937.42 (December 2016)
- [**CRITICAL**] **Birbhum** | `svskp__disbursement_no` @ December 2018: Value dropped to 8.85%: 14,041.00 (March 2016) -> 1,242.00 (December 2018)
- [**CRITICAL**] **Birbhum** | `svskp__subsidy_released_no` @ December 2018: Value dropped to 9.47%: 15,323.00 (March 2016) -> 1,451.00 (December 2018)
- [**CRITICAL**] **Birbhum** | `svskp__subsidy_released_no` @ September 2020: Value dropped to 9.55%: 1,781.00 (March 2020) -> 170.00 (September 2020)
- [**CRITICAL**] **Birbhum** | `unknown_2__achievement_no` @ June 2016: Value dropped to 6.74%: 89.00 (March 2016) -> 6.00 (June 2016)
- [**CRITICAL**] **Birbhum** | `unknown_2__achievement_no` @ June 2019: Value jumped 650.5x: 6.00 (June 2016) -> 3,903.00 (June 2019)
- [**CRITICAL**] **Birbhum** | `unknown_2__amt` @ June 2016: Value dropped to 6.20%: 129.00 (March 2016) -> 8.00 (June 2016)
- [**CRITICAL**] **Birbhum** | `unknown_2__amt` @ June 2018: Value dropped to 9.74%: 111.55 (March 2018) -> 10.87 (June 2018)
- [**CRITICAL**] **Birbhum** | `unknown_2__amt_rs_in_lac` @ December 2016: Value jumped 18.7x: 3,250.03 (June 2016) -> 60,819.69 (December 2016)
- [**CRITICAL**] **Coochbehar** | `svskp__disbursement_no` @ December 2018: Value dropped to 5.10%: 9,873.00 (March 2016) -> 504.00 (December 2018)
- [**CRITICAL**] **Coochbehar** | `unknown_2__achievement_no` @ June 2019: Value jumped 193.1x: 12.00 (June 2016) -> 2,317.00 (June 2019)
- [**CRITICAL**] **Coochbehar** | `unknown_2__amt` @ June 2018: Value dropped to 6.73%: 100.99 (March 2018) -> 6.80 (June 2018)
- [**CRITICAL**] **Darjeeling** | `svskp__disbursement_no` @ December 2018: Value dropped to 3.24%: 2,472.00 (March 2016) -> 80.00 (December 2018)
- [**CRITICAL**] **Darjeeling** | `svskp__no_of_cases` @ December 2018: Value dropped to 7.77%: 9,012.00 (March 2016) -> 700.00 (December 2018)
- [**CRITICAL**] **Darjeeling** | `svskp__subsidy_released_no` @ December 2018: Value dropped to 4.23%: 2,834.00 (March 2016) -> 120.00 (December 2018)
- [**CRITICAL**] **Darjeeling** | `unknown_2__amt` @ June 2017: Value dropped to 4.11%: 107.78 (March 2017) -> 4.43 (June 2017)
- [**CRITICAL**] **Darjeeling** | `unknown_2__amt` @ March 2018: Value jumped 42.0x: 2.86 (September 2017) -> 120.18 (March 2018)
- [**CRITICAL**] **Darjeeling** | `unknown_2__amt` @ June 2018: Value dropped to 5.48%: 120.18 (March 2018) -> 6.58 (June 2018)
- [**CRITICAL**] **Hooghly** | `unknown_2__achievement_no` @ June 2016: Value dropped to 9.52%: 126.00 (March 2016) -> 12.00 (June 2016)
- [**CRITICAL**] **Hooghly** | `unknown_2__achievement_no` @ June 2019: Value jumped 204.3x: 12.00 (June 2016) -> 2,452.00 (June 2019)
- [**CRITICAL**] **Hooghly** | `unknown_2__amt` @ June 2016: Value dropped to 6.45%: 124.00 (March 2016) -> 8.00 (June 2016)
- [**CRITICAL**] **Hooghly** | `unknown_2__amt` @ June 2018: Value dropped to 5.60%: 127.98 (March 2018) -> 7.17 (June 2018)
- [**CRITICAL**] **Hooghly** | `unknown_2__amt_rs_in_lac` @ December 2016: Value jumped 18.3x: 2,210.63 (June 2016) -> 40,468.11 (December 2016)
- [**CRITICAL**] **Howrah** | `svskp__disbursement_no` @ December 2018: Value dropped to 8.18%: 10,324.00 (March 2016) -> 844.00 (December 2018)
- [**CRITICAL**] **Howrah** | `svskp__no_of_cases` @ December 2018: Value dropped to 8.01%: 32,925.00 (March 2016) -> 2,637.00 (December 2018)
- [**CRITICAL**] **Howrah** | `unknown_2__achievement_no` @ June 2016: Value dropped to 6.03%: 116.00 (March 2016) -> 7.00 (June 2016)
- [**CRITICAL**] **Howrah** | `unknown_2__achievement_no` @ June 2019: Value jumped 386.6x: 7.00 (June 2016) -> 2,706.00 (June 2019)
- [**CRITICAL**] **Howrah** | `unknown_2__amt` @ June 2016: Value dropped to 5.43%: 129.00 (March 2016) -> 7.00 (June 2016)
- [**CRITICAL**] **Howrah** | `unknown_2__amt` @ June 2018: Value dropped to 9.32%: 112.18 (March 2018) -> 10.46 (June 2018)
- [**CRITICAL**] **Jalpaiguri** | `unknown_2__achievement_no` @ June 2019: Value jumped 172.5x: 11.00 (June 2016) -> 1,897.00 (June 2019)
- [**CRITICAL**] **Jalpaiguri** | `unknown_2__amt` @ June 2018: Value dropped to 9.93%: 108.30 (March 2018) -> 10.75 (June 2018)
- [**CRITICAL**] **Jalpaiguri** | `unknown_2__amt_rs_in_lac` @ December 2016: Value jumped 10.6x: 857.05 (June 2016) -> 9,054.27 (December 2016)
- [**CRITICAL**] **Kolkata** | `svskp__disbursement_no` @ December 2018: Value dropped to 3.49%: 7,686.00 (March 2016) -> 268.00 (December 2018)
- [**CRITICAL**] **Kolkata** | `svskp__no_of_cases` @ December 2018: Value dropped to 4.09%: 21,640.00 (March 2016) -> 886.00 (December 2018)
- [**CRITICAL**] **Kolkata** | `svskp__subsidy_released_no` @ December 2018: Value dropped to 4.18%: 9,252.00 (March 2016) -> 387.00 (December 2018)

*...and 1137 more issues of this type (run with --verbose for full output)*


#### Column Shift (1 issues)

- [**CRITICAL**] **Alipurduar** | `shg_nulm` @ June 2023: 2 field pair(s) in category 'shg_nulm' appear to have swapped values

#### Duplicate Field (74 issues)

- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio vs credit_deposit_ratio__as_on_30_09_2019` @ ALL: Fields are 100% identical across 17 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio vs credit_deposit_ratio__cd_ratio_as_on_june_2023` @ ALL: Fields are 94% identical across 17 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio vs credit_deposit_ratio__cd_ratio_as_on_march_2025` @ ALL: Fields are 100% identical across 17 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio vs credit_deposit_ratio__cd_ratio_as_on_september_2025` @ ALL: Fields are 100% identical across 17 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `credit_deposit_ratio__cd_ratio vs credit_deposit_ratio__cd_ratio_as_on_december_2025` @ ALL: Fields are 100% identical across 17 data points in category 'credit_deposit_ratio'
- [WARNING] **ALL** | `unknown_2__sum_of_cummula_tive_no_of_applicati_ons_accepted vs unknown_2__sum_of_cummula_tive_no_of_applicati_ons_received` @ ALL: Fields are 100% identical across 9 data points in category 'unknown_2'
- [WARNING] **ALL** | `svskp__disbursement_no vs svskp__s_u_b_s_idy_released_no` @ ALL: Fields are 100% identical across 17 data points in category 'svskp'
- [WARNING] **ALL** | `svskp__disbursement_no vs svskp__pending_disbursement_no` @ ALL: Fields are 100% identical across 17 data points in category 'svskp'
- [WARNING] **ALL** | `svskp__disbursement_no vs svskp__subsidy_released_nedo` @ ALL: Fields are 100% identical across 17 data points in category 'svskp'
- [WARNING] **ALL** | `svskp__pending_with_bank_for_disbursement_no vs svskp__s_u_b_s_idy_released_no` @ ALL: Fields are 100% identical across 17 data points in category 'svskp'
- [WARNING] **ALL** | `svskp__subsidy_released_no vs svskp__pending_disbursement_no` @ ALL: Fields are 100% identical across 17 data points in category 'svskp'
- [WARNING] **ALL** | `svskp__amount vs svskp__s_u_b_s_idy_released_no` @ ALL: Fields are 100% identical across 17 data points in category 'svskp'
- [WARNING] **ALL** | `svskp__amount vs svskp__pending_disbursement_no` @ ALL: Fields are 100% identical across 17 data points in category 'svskp'
- [WARNING] **ALL** | `svskp__amount vs svskp__subsidy_released_nedo` @ ALL: Fields are 100% identical across 17 data points in category 'svskp'
- [WARNING] **ALL** | `shg_nulm__sep_g vs shg_nulm__sep_g_sponsord_ot_bank_branches` @ ALL: Fields are 93% identical across 14 data points in category 'shg_nulm'
- [WARNING] **ALL** | `shg_nulm__sep_g_sponsord_ot_bank_branches vs shg_nulm__amount_of_loan_disbursed` @ ALL: Fields are 93% identical across 14 data points in category 'shg_nulm'
- [WARNING] **ALL** | `shg_nulm__sep_g_sponsord_ot_bank_branches vs shg_nulm__sep_g_disburs_ed_by_branch` @ ALL: Fields are 93% identical across 14 data points in category 'shg_nulm'
- [WARNING] **ALL** | `shg_nulm__amount_of_loan_disbursed vs shg_nulm__sep_g_disburs_ed_by_branch` @ ALL: Fields are 100% identical across 14 data points in category 'shg_nulm'
- [WARNING] **ALL** | `shg_nulm__amount vs shg_nulm__loan_disbursed_no` @ ALL: Fields are 94% identical across 17 data points in category 'shg_nulm'
- [WARNING] **ALL** | `shg_nulm__amount vs shg_nulm__loan_sanctioned_no` @ ALL: Fields are 94% identical across 17 data points in category 'shg_nulm'
- [WARNING] **ALL** | `shg_nulm__amount vs shg_nulm__pending_no` @ ALL: Fields are 94% identical across 17 data points in category 'shg_nulm'
- [WARNING] **ALL** | `shg_nulm__loan_disbursed_no vs shg_nulm__loan_sanctioned_no` @ ALL: Fields are 100% identical across 34 data points in category 'shg_nulm'
- [WARNING] **ALL** | `shg_nulm__loan_disbursed_no vs shg_nulm__no_of_cases_pending` @ ALL: Fields are 94% identical across 17 data points in category 'shg_nulm'
- [WARNING] **ALL** | `shg_nulm__loan_disbursed_no vs shg_nulm__no_of_sponsored_application` @ ALL: Fields are 94% identical across 17 data points in category 'shg_nulm'
- [WARNING] **ALL** | `shg_nulm__loan_sanctioned_no vs shg_nulm__no_of_cases_pending` @ ALL: Fields are 94% identical across 17 data points in category 'shg_nulm'
- [WARNING] **ALL** | `shg_nulm__loan_sanctioned_no vs shg_nulm__no_of_sponsored_application` @ ALL: Fields are 94% identical across 17 data points in category 'shg_nulm'
- [WARNING] **ALL** | `shg_nulm__disbursed_no vs shg_nulm__pending_no` @ ALL: Fields are 94% identical across 17 data points in category 'shg_nulm'
- [WARNING] **ALL** | `shg_nulm__pending_no vs shg_nulm__sanctioned_no` @ ALL: Fields are 94% identical across 17 data points in category 'shg_nulm'
- [WARNING] **ALL** | `msme__amount_in_lac vs msme__no_of_application_approved_by_banks_no` @ ALL: Fields are 93% identical across 15 data points in category 'msme'
- [WARNING] **ALL** | `msme__amount_in_lac vs msme__no_of_application_rejected_by_banks` @ ALL: Fields are 93% identical across 15 data points in category 'msme'
- [WARNING] **ALL** | `msme__no_of_application_approved_by_banks_no vs msme__no_of_application_rejected_by_banks` @ ALL: Fields are 93% identical across 15 data points in category 'msme'
- [WARNING] **ALL** | `msme__no_of_application_pending_at_bankers_end vs msme__no_of_application_sent_to_banks` @ ALL: Fields are 93% identical across 15 data points in category 'msme'
- [WARNING] **ALL** | `msme__no_such_cluster vs msme__pending` @ ALL: Fields are 94% identical across 17 data points in category 'msme'
- [WARNING] **ALL** | `rseti_3__total vs rseti_3__total_settlement` @ ALL: Fields are 94% identical across 52 data points in category 'rseti_3'
- [WARNING] **ALL** | `msme_2__no_such_cluster vs msme_2__pending` @ ALL: Fields are 94% identical across 17 data points in category 'msme_2'
- [WARNING] **ALL** | `pmegp_2__dic_no_of_unit vs pmegp_2__kvib_no_of_unit` @ ALL: Fields are 100% identical across 17 data points in category 'pmegp_2'
- [WARNING] **ALL** | `kcc_fishery__sum_of_cummulat_ive_farmers_do_not_have_vessel vs kcc_fishery__sum_of_pendency_more_than_15_days` @ ALL: Fields are 100% identical across 9 data points in category 'kcc_fishery'
- [WARNING] **ALL** | `kcc_fishery__sum_of_cummulat_ive_farmers_do_not_have_vessel vs kcc_fishery__sum_of_cummulat_ive_already_availed_loan_for_same_purpose` @ ALL: Fields are 100% identical across 8 data points in category 'kcc_fishery'
- [WARNING] **ALL** | `kcc_fishery__sum_of_cummulat_ive_farmers_do_not_have_vessel vs kcc_fishery__sum_of_cummulat_ive_second_applicatio_n_submitted_for` @ ALL: Fields are 100% identical across 8 data points in category 'kcc_fishery'
- [WARNING] **ALL** | `kcc_fishery__sum_of_pendency_more_than_15_days vs kcc_fishery__sum_of_cummulat_ive_already_availed_loan_for_same_purpose` @ ALL: Fields are 100% identical across 8 data points in category 'kcc_fishery'
- [WARNING] **ALL** | `kcc_fishery__sum_of_pendency_more_than_15_days vs kcc_fishery__sum_of_cummulat_ive_second_applicatio_n_submitted_for` @ ALL: Fields are 100% identical across 8 data points in category 'kcc_fishery'
- [WARNING] **ALL** | `kcc_fishery__sum_of_pendency_more_than_15_days vs kcc_fishery__sum_of_cummula_tive_already_availed_loan_for_same_purpose_from_other_banks` @ ALL: Fields are 100% identical across 18 data points in category 'kcc_fishery'
- [WARNING] **ALL** | `kcc_fishery__sum_of_pendency_more_than_15_days vs kcc_fishery__sum_of_cummula_tive_farmers_do_not_have_vessel` @ ALL: Fields are 98% identical across 45 data points in category 'kcc_fishery'
- [WARNING] **ALL** | `kcc_fishery__sum_of_pendency_more_than_15_days vs kcc_fishery__sum_of_cummulati_ve_second_application_submitted_for_same_othe_r_reasons` @ ALL: Fields are 100% identical across 9 data points in category 'kcc_fishery'
- [WARNING] **ALL** | `kcc_fishery__sum_of_pendency_more_than_15_days vs kcc_fishery__sum_of_cummul_ative_second_applicati_on_submitt_ed_for_same_ot_her_reasons` @ ALL: Fields are 100% identical across 9 data points in category 'kcc_fishery'
- [WARNING] **ALL** | `kcc_fishery__sum_of_pendency_more_than_15_days vs kcc_fishery__sum_of_cummulativ_e_farmers_do_not_have_vessel` @ ALL: Fields are 100% identical across 9 data points in category 'kcc_fishery'
- [WARNING] **ALL** | `kcc_fishery__sum_of_pendency_more_than_15_days vs kcc_fishery__sum_of_cummulativ_e_second_application_submitted_for_same_other_reasons` @ ALL: Fields are 100% identical across 18 data points in category 'kcc_fishery'
- [WARNING] **ALL** | `kcc_fishery__sum_of_pendency_more_than_15_days vs kcc_fishery__sum_of_cummul_ative_farmers_do_not_have_vessel` @ ALL: Fields are 100% identical across 36 data points in category 'kcc_fishery'
- [WARNING] **ALL** | `kcc_fishery__sum_of_pendency_more_than_15_days vs kcc_fishery__sum_of_cummulati_ve_second_application_submitted_for_same_other_reasons` @ ALL: Fields are 100% identical across 27 data points in category 'kcc_fishery'
- [WARNING] **ALL** | `kcc_fishery__sum_of_pendency_more_than_15_days vs kcc_fishery__sum_of_cummul_ative_second_applicati_on_submitte_d_for_same_ot_her` @ ALL: Fields are 100% identical across 9 data points in category 'kcc_fishery'

*...and 24 more issues of this type (run with --verbose for full output)*


#### Outlier (96 issues)

- [info] **Coochbehar** | `mudra__tarun_no_of_a_cs` @ March 2018: Value 700,440.00 is 4.1 std devs from mean 40,050.44 (stddev=160,171.78)
- [info] **Coochbehar** | `mudra__total_no_of_a_cs` @ March 2018: Value 931,765.00 is 3.8 std devs from mean 126,680.29 (stddev=209,327.31)
- [info] **Kolkata** | `mudra__shishu_no_of_a_cs` @ March 2017: Value 712,126.00 is 3.7 std devs from mean 142,837.28 (stddev=153,902.12)
- [info] **Kolkata** | `mudra__total_no_of_a_cs` @ March 2017: Value 730,626.00 is 3.2 std devs from mean 191,253.47 (stddev=166,190.64)
- [info] **Darjeeling** | `rseti_2__own` @ December 2017: Value 27.00 is 3.5 std devs from mean 702.11 (stddev=192.32)
- [info] **Jalpaiguri** | `rseti_2__self_employed_bank` @ March 2018: Value 68.00 is 3.9 std devs from mean 3,064.35 (stddev=768.85)
- [info] **24 Paraganas South** | `mudra__disb_amt` @ September 2018: Value 5,816.33 is 3.3 std devs from mean 1,079.55 (stddev=1,435.95)
- [info] **Bankura** | `mudra__disb_amt` @ September 2018: Value 3,918.54 is 3.6 std devs from mean 477.16 (stddev=963.77)
- [info] **Birbhum** | `mudra__disb_amt` @ September 2018: Value 3,756.98 is 3.3 std devs from mean 745.15 (stddev=910.61)
- [info] **Coochbehar** | `mudra__disb_amt` @ September 2018: Value 2,392.91 is 3.3 std devs from mean 420.23 (stddev=591.48)
- [info] **Howrah** | `mudra__disb_amt` @ September 2018: Value 5,202.83 is 3.3 std devs from mean 999.62 (stddev=1,293.19)
- [info] **Jalpaiguri** | `mudra__disb_amt` @ September 2018: Value 4,097.06 is 3.4 std devs from mean 684.81 (stddev=992.66)
- [info] **Nadia** | `mudra__disb_amt` @ September 2018: Value 6,187.56 is 3.4 std devs from mean 1,068.87 (stddev=1,513.71)
- [info] **Purba Bardhaman** | `mudra__disb_amt` @ September 2018: Value 5,440.14 is 3.4 std devs from mean 977.73 (stddev=1,331.49)
- [info] **24 Paraganas South** | `mudra__sanc_amt` @ September 2018: Value 5,816.33 is 3.1 std devs from mean 1,293.80 (stddev=1,438.75)
- [info] **24 Paraganas South** | `rseti_2__total_trained` @ December 2022: Value 78.72 is 3.7 std devs from mean 7,606.51 (stddev=2,012.75)
- [info] **Bankura** | `mudra__sanc_amt` @ September 2018: Value 3,918.54 is 3.4 std devs from mean 549.65 (stddev=981.35)
- [info] **Bankura** | `rseti_2__credit_linkage` @ December 2021: Value 62.55 is 3.7 std devs from mean 54.30 (stddev=2.24)
- [info] **Bankura** | `rseti_2__total_trained` @ December 2022: Value 81.28 is 3.6 std devs from mean 6,762.90 (stddev=1,844.49)
- [info] **Birbhum** | `mudra__sanc_amt` @ September 2018: Value 4,034.63 is 3.2 std devs from mean 906.80 (stddev=969.63)
- [info] **Birbhum** | `rseti_2__total_trained` @ December 2022: Value 72.22 is 3.7 std devs from mean 6,332.95 (stddev=1,672.23)
- [info] **Birbhum** | `sarfaesi__pending_below_60_days` @ December 2025: Value 16.00 is 3.1 std devs from mean 4.60 (stddev=3.67)
- [info] **Coochbehar** | `mudra__sanc_amt` @ September 2018: Value 2,556.09 is 3.2 std devs from mean 531.94 (stddev=637.49)
- [info] **Coochbehar** | `rseti_2__total_trained` @ December 2022: Value 75.25 is 3.4 std devs from mean 3,060.78 (stddev=868.57)
- [info] **Coochbehar** | `rseti_3__wage_employed` @ March 2019: Value 13.00 is 3.2 std devs from mean 1.18 (stddev=3.74)
- [info] **Darjeeling** | `rseti_2__total_trained` @ December 2022: Value 72.29 is 3.2 std devs from mean 2,634.43 (stddev=790.84)
- [info] **Darjeeling** | `rseti_3__wage_employed` @ March 2019: Value 2.00 is 3.2 std devs from mean 0.18 (stddev=0.57)
- [info] **Hooghly** | `rseti_2__total_trained` @ December 2022: Value 72.22 is 3.7 std devs from mean 6,363.01 (stddev=1,702.67)
- [info] **Howrah** | `mudra__sanc_amt` @ September 2018: Value 6,214.00 is 3.2 std devs from mean 1,262.29 (stddev=1,538.51)
- [info] **Howrah** | `rseti_2__total_trained` @ December 2022: Value 83.09 is 3.8 std devs from mean 14,768.30 (stddev=3,833.58)
- [info] **Jalpaiguri** | `mudra__sanc_amt` @ September 2018: Value 4,098.22 is 3.3 std devs from mean 817.37 (stddev=996.22)
- [info] **Jalpaiguri** | `rseti_2__total_trained` @ December 2022: Value 94.00 is 3.7 std devs from mean 5,053.82 (stddev=1,327.52)
- [info] **Jalpaiguri** | `rseti_3__own` @ March 2019: Value 207.00 is 3.1 std devs from mean 23.45 (stddev=58.62)
- [info] **Jalpaiguri** | `rseti_3__settlement` @ March 2019: Value 124.22 is 3.1 std devs from mean 18.82 (stddev=34.16)
- [info] **Jhargram** | `mudra__disb_amt` @ September 2018: Value 2,352.45 is 3.2 std devs from mean 276.99 (stddev=657.40)
- [info] **Jhargram** | `mudra__sanc_amt` @ September 2018: Value 2,592.49 is 3.2 std devs from mean 305.90 (stddev=724.06)
- [info] **Kalimpong** | `mudra__disb_amt` @ September 2018: Value 7,566.32 is 3.5 std devs from mean 589.35 (stddev=2,014.09)
- [info] **Kalimpong** | `mudra__sanc_amt` @ September 2018: Value 7,566.32 is 3.5 std devs from mean 590.01 (stddev=2,013.90)
- [info] **Nadia** | `mudra__sanc_amt` @ September 2018: Value 6,315.26 is 3.3 std devs from mean 1,274.71 (stddev=1,548.93)
- [info] **Nadia** | `rseti_2__total_trained` @ December 2022: Value 79.80 is 3.6 std devs from mean 5,078.69 (stddev=1,398.56)
- [info] **Nadia** | `rseti_3__settlement` @ March 2019: Value 100.00 is 3.0 std devs from mean 17.74 (stddev=27.01)
- [info] **Purba Bardhaman** | `mudra__sanc_amt` @ September 2018: Value 5,483.32 is 3.1 std devs from mean 1,178.27 (stddev=1,375.17)
- [info] **Purba Bardhaman** | `rseti_2__total_trained` @ December 2022: Value 76.60 is 3.5 std devs from mean 5,903.09 (stddev=1,650.99)
- [info] **Purulia** | `rseti_2__total_trained` @ December 2022: Value 65.74 is 3.5 std devs from mean 4,398.93 (stddev=1,221.94)
- [info] **Purulia** | `sarfaesi__6_months_to_1_year` @ December 2025: Value 31.00 is 4.0 std devs from mean 5.13 (stddev=6.44)
- [info] **Purulia** | `sarfaesi__pending_below_60_days` @ March 2025: Value 13.00 is 4.3 std devs from mean 1.72 (stddev=2.62)
- [info] **Alipurduar** | `sarfaesi__1_year_and_above` @ September 2019: Value 24.00 is 3.9 std devs from mean 2.41 (stddev=5.55)
- [info] **Alipurduar** | `sarfaesi__6_months_to_1_year` @ December 2025: Value 12.00 is 3.3 std devs from mean 1.86 (stddev=3.03)
- [info] **Kalimpong** | `sarfaesi__1_year_and_above` @ December 2025: Value 10.00 is 4.0 std devs from mean 0.82 (stddev=2.27)
- [info] **Kalimpong** | `sarfaesi__6_months_to_1_year` @ June 2024: Value 4.00 is 4.6 std devs from mean 0.18 (stddev=0.83)

*...and 46 more issues of this type (run with --verbose for full output)*


#### Period Gap (1 issues)

- [WARNING] **ALL** | `-` @ ALL: Missing 2 quarter(s): June 2020, September 2023
