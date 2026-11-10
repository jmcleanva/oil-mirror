# Oil Mirror working-build validation log

## May 2026 national headline check

Recorded 2026-11-09. Evidence: user-supplied Desktop screenshot with both month-start date inputs set to 2026-05-01, selected-month label May 2026–May 2026, foreign geography All and U.S. reporting district All. No point/bar selection is visibly highlighted. The working branch at recording is `d3510a3c81f054a649b68cb585d2101dd01fd982`; the screenshot itself does not expose a commit identifier.

| Quantity | EIA reference, thousand barrels | Reference converted to million barrels | Expected display, one decimal | Observed card | Result |
|---|---:|---:|---:|---:|---|
| Imports | 184,550 | 184.550 | 184.6 | 184.6 | Matches displayed precision |
| Exports | 177,579 | 177.579 | 177.6 | 177.6 | Matches displayed precision |
| Net imports | 6,971 (calculated difference) | 6.971 | 7.0 | 7.0 | Matches displayed precision |

References checked directly on EIA's monthly national history tables, release dated 2026-10-30:

- [U.S. Imports of Crude Oil — MCRIMUS1, monthly thousand barrels](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=MCRIMUS1&f=M)
- [U.S. Exports of Crude Oil — MCREXUS1, monthly thousand barrels](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=MCREXUS1&f=M)

The reference net figure is calculated as 184,550 minus 177,579, then divided by 1,000; it is not a separately retrieved EIA observation. These references describe monthly crude volumes, not daily rates or crude plus petroleum products.

**Status: pass at displayed precision only.** The screenshot provides rounded values, not the exact underlying model sums. Matching one decimal does not establish exact equality, complete ingestion, unique mapping joins or correctness of every month/category. Reconcile unrounded source-unit measures before recording an exact-total pass.

## May 2026 Canada geography check

Recorded 2026-11-09. User screenshot: both date inputs 2026-05-01; foreign geography Canada; district All. Both ranked charts contain Canada alone, and the trend has one import and one export point for May 2026. The working branch at recording is `92215c02bdb6f0d889db26202919f84d47aac200`; the screenshot does not expose a commit identifier.

| Quantity | EIA reference, thousand barrels | Reference, million barrels | Expected one-decimal display | Observed card | Result |
|---|---:|---:|---:|---:|---|
| Imports from Canada | 120,414 | 120.414 | 120.4 | 120.4 | Matches displayed precision |
| Exports to Canada | 9,527 | 9.527 | 9.5 | 9.5 | Matches displayed precision |
| Net imports, Canada selection | 110,887 (calculated difference) | 110.887 | 110.9 | 110.9 | Matches displayed precision |

References are EIA's monthly thousand-barrel series, release dated 2026-10-30:

- [U.S. Imports from Canada of Crude Oil — MCRIMUSCA1](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=MCRIMUSCA1&f=M)
- [U.S. Exports to Canada of Crude Oil — MCREXCA1](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=MCREXCA1&f=M)

**Status: pass at displayed precision only.** This supports the shared geography filter's import-origin/export-destination behavior for one month and one country. It does not trace a shipment or establish exact model sums, mapping integrity for every country, or the behavior of the share measures on other pages. Net imports are calculated from the two reference totals, not retrieved as a separate observation.

## Review status and next checks

The user approved the report's visual appearance after the default-theme update. This approval does not close analytical acceptance.

Still open: exact national totals, additional historical months, geography/district filter cases, share denominators, grade suppression, missing values, received API rows versus reported totals, mapping uniqueness and volume/count preservation through joins. Use the [Desktop checklist](Desktop_Validation.md) to record the remaining cases. PR #1 remains draft and must not be merged before joint review.
