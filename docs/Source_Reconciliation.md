# First runtime audit — source reconciliation

## Observed loaded-model result

The user supplied all 47 Desktop audit rows: 42 PASS, five national comparisons REVIEW. Tests cover loaded data and DAX, not every report interaction or full API completeness. The query is retained unchanged: no reference values or tolerances were edited to erase discrepancies.

## Independent source checks

All amounts below are **thousand barrels (MBBL)**. The API was called directly using the same monthly data, facets and filters as the production staging queries, separately from Power BI.

| Month / flow | User model | Independently retrieved detail | National control | Finding |
|---|---:|---:|---:|---|
| 2020-04 imports, before correction | 166309 | 166309 | 165586 | One API record: Colombia, PP_6, Heavy Sour, 723. PP_6 is labelled PADD6 (Territories). Excluding that record gives exactly 165586. |
| 2026-06 imports | 181163 | 181163 | 181311 | API and EIA company workbook agree exactly; national series exceeds them by 148. |
| 2020-04 exports | 86478 | 86478 | 86479 | Detail sum is 1 below independently published national total. |
| 2026-05 exports | 177580 | 177580 | 177579 | Detail sum is 1 above national total. |
| 2026-06 exports | 142052 | 142052 | 142049 | Detail sum is 3 above national total. |

### Confirmed scope correction

EIA defines PADDs 1–5 as the 50 states and District of Columbia. PADDs 6–7 cover territories and are excluded from EIA U.S. totals. Production import staging now retains only PP_1, PP_2, PP_3, PP_4 and PP_5 after typing. This restriction applies to the U.S. entry district, not the foreign counterpart label.

The independent 2020 company workbook, filtered to April, product code 25 (Crude Oil), and PORT_PADD 1–5, sums to 165586 from 1043 company rows. Its country-by-port-district sums match the API after exclusion of PP_6. Before that exclusion, the sole country/district difference is Colombia/PP_6 = 723. This establishes the scope error rather than attributing it vaguely to rounding.

The source correction changes no Web.Contents, pagination, cross-query references, joins, credentials, measures or visual definitions. It does not reintroduce the failed embedded guards. Its effect across the full history requires Desktop refresh and review; a corrected April value is predicted, not yet observed.

### June import difference

The independently downloaded June 2026 company workbook, filtered to crude product code 25 and PORT_PADD 1–5, sums to 181163 across 872 company rows. The API returns 62 detail rows and the same sum. The 148 difference therefore exists between EIA's detailed records and national aggregate, not just in the model.

EIA's company-level explanatory notes state that some estimates included in aggregate totals are excluded from company-level files. This establishes that these sources are not guaranteed equal. It does **not** identify the exact individual estimate or revision behind all 148 thousand barrels. Treat this as a documented cross-source difference, not an exact national reconciliation.

### Export differences

Retaining units MBBL and removing duoarea ending -Z00 reproduces the user's totals in all three months. Kept rows number 37, 38 and 36 respectively; all retained records have process EEX and district prefixes R10/R20/R30/R50 as present. No rate rows (MBBL/D) are included.

EIA explicitly notes that totals and components may differ because of independent rounding. The observed -1, +1 and +3 thousand-barrel differences are consistent with that documented behavior. Individual pre-rounding observations are unavailable, so rounding is a supported explanation, not a directly measured decomposition. Preserve detail sums rather than adding unallocated barrels or forcing shares to an unrelated total.

### API count metadata caveat

April 2020 import API metadata reports total 63 but returns 59 rows in a length-5000 response. Explicit sorting by period/origin/destination/grade yields the same 59 rows and volume. Requesting offset 59 yields no further rows. The company-file comparison reconciles the in-scope volume; it does not explain this metadata-count discrepancy.

June import response reports and returns 62 rows. Export responses report/return 82, 84 and 78 rows before filtering. No universal metadata-count tolerance or completeness pass is declared. Full-window API completeness remains an explicit validation limitation.

## Sources and reproducibility

- [EIA district glossary](https://www.eia.gov/tools/glossary/index.php?id=p): PADD definitions and territory exclusion.
- [Company import explanatory notes](https://www.eia.gov/petroleum/imports/companylevel/cli_note.php): aggregate estimates versus company records.
- [Export definitions and notes](https://www.eia.gov/dnav/pet/TblDefs/pet_move_expcp_tbldef2.asp): independent rounding.
- [Company import landing page](https://www.eia.gov/petroleum/imports/companylevel/).
- [2020 company workbook](https://www.eia.gov/petroleum/imports/companylevel/archive/2020/data/impa20d.xlsx).
- [June 2026 company workbook](https://www.eia.gov/petroleum/imports/companylevel/archive/2026/2026_06/data/import.xlsx).
- [National imports](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=MCRIMUS1&f=M) and [national exports](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=MCREXUS1&f=M), reference release 2026-10-30.

Import API route: v2/crude-oil-imports/data/; frequency monthly; data quantity; originType CTY; destinationType PP; start=end for the month; length 5000. Sum quantity for PP_1–PP_5 after geographic correction. Unit metadata observed: thousand barrels.

Export API route: v2/petroleum/move/expcp/data/; frequency monthly; data value; product EPC0; start=end for the month; length 5000. Filter units MBBL and exclude duoarea ending -Z00 before summing. Public DEMO_KEY was used for independent research; no user credential was obtained or saved.

## Acceptance status

After refresh, April 2020 imports should move from REVIEW to PASS. The four other nonidentical national comparisons remain visible REVIEW rows with the above interpretation. Do not report 47 exact passes. All new discrepancies, runtime errors or unexpected key/coverage results need investigation. Final Desktop interaction check and release packaging remain open.
