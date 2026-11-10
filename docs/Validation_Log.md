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

## Review status and next checks

The user approved the report's visual appearance after the default-theme update. This approval does not close analytical acceptance.

Still open: exact national totals, additional historical months, geography/district filter cases, share denominators, grade suppression, missing values, received API rows versus reported totals, mapping uniqueness and volume/count preservation through joins. Use the [Desktop checklist](Desktop_Validation.md) to record the remaining cases. PR #1 remains draft and must not be merged before joint review.
