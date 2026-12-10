# Oil Mirror working-build validation log

## Corrected-scope Desktop audit — confirmed

The user reported successful Refresh, then ran the saved Query 1 in DAX Query View and supplied all 47 result rows. **43 PASS, four REVIEW.** This supersedes the earlier unconfirmed prediction for April 2020.

- April 2020 imports: actual **165586**, expected **165586**, PASS. The territory-entry scope correction is confirmed in the loaded model.
- All dimension key, fact grain, 126-month coverage, missing/negative-volume, relationship-key, empty-selection, share, multi-country and grade-suppression checks passed.
- No new REVIEW rows or audit execution errors were reported.

The unchanged nonidentical national comparisons remain:

| Check | Actual MBBL | National reference MBBL | Difference |
|---|---:|---:|---:|
| 2020-04 exports | 86478 | 86479 | -1 |
| 2026-05 exports | 177580 | 177579 | +1 |
| 2026-06 exports | 142052 | 142049 | +3 |
| 2026-06 imports | 181163 | 181311 | -148 |

These are the four documented cross-source comparisons in [Source_Reconciliation.md](Source_Reconciliation.md), not exact-equality passes. No reference or tolerance was altered. User-visible rendering/navigation/grade interactions, full-window source-completeness limitations and final release packaging remain separate from this successful loaded-model audit.

This entry records the user's pasted results; it does not infer an exact local commit identifier or refresh timestamp that the user did not provide. PR remains unmerged.


## First full Desktop audit — observed results and source reconciliation

User supplied all 47 result rows after the refresh rollback: **42 PASS, 5 REVIEW**. This is actual Desktop DAX execution evidence, not a static prediction. All 126-month coverage checks, dimension keys, fact grains, missing/negative values, relationship keys, named shares, Top 5 calculations, multi-country selection and grade-suppression cases passed. Page interaction/navigation acceptance remains distinct.

| Check | Loaded model, MBBL | National reference, MBBL | Difference |
|---|---:|---:|---:|
| 2020-04 exports | 86478 | 86479 | -1 |
| 2020-04 imports | 166309 | 165586 | +723 |
| 2026-05 exports | 177580 | 177579 | +1 |
| 2026-06 exports | 142052 | 142049 | +3 |
| 2026-06 imports | 181163 | 181311 | -148 |

See [Source_Reconciliation.md](Source_Reconciliation.md) for independent API and company-file checks. The April import gap is a confirmed scope defect: a Colombia -> PP_6 (territories) record of 723 MBBL was included, while U.S. totals exclude territory districts. The correction retains only PP_1–PP_5 in production import staging. It changes neither extraction pagination/Web.Contents nor fact joins, measures, layouts, dates or source credentials.

The correction has **not yet been refreshed in Desktop**. Expected April imports after correction: 165586 MBBL. Do not record 43 passes until observed. The other four national comparisons remain nonidentical and are retained visibly, with source reconciliation notes rather than enlarged pass tolerances or altered expected values. Final release acceptance remains pending.


## Current status — refresh regression correction

The user attempted to refresh candidate `32a5d13` and reported Formula.Firewall errors in both production staging queries, cascading to Imports, Exports, Grade, PADD and Geography. Syntax parsing did not detect this runtime dependency failure.

Correction: restore `expressions.tmdl` and both fact-table definitions byte-for-byte from the previously working commit `5add2d796626db6b98e8308b6bfb05a0bb3f8a8e`. This removes the embedded guards and first-response reuse. Layout, measures, audit query and other candidate materials are preserved. No privacy settings were changed.

The initial candidate's guard claims below are historical, superseded by this correction. Received API completeness and pre/post-mapping row/volume checks are still open; the DAX audit cannot prove them. A successful Desktop refresh of the correction has not yet been observed. Keep the PR draft and unmerged.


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


## Nov 14 Imports checks and release-candidate preparation

Evidence: user-supplied Imports screenshots; date bounds both May 1, 2026, district/grade All. Source branch head before candidate preparation: `5add2d796626db6b98e8308b6bfb05a0bb3f8a8e`.

| Origin selection | Imports, million barrels | Canada share | Top 5 share | Conclusion |
|---|---:|---:|---:|---|
| Canada | 120.4 | 100.0% | 100.0% | Single-member behavior matches contract |
| All | 184.6 | 65.2% | 84.9% | Canada ratio matches at displayed precision; Top 5 exact calculation not independently verified |
| Mexico | 8.6 | 0.0% | 100.0% | Excluded-Canada and one-member Top 5 behavior match contract |

Canada + Mexico was not tested in the screenshots. It is covered by the new runtime audit; no pass is claimed yet. Earlier May 2016 and multi-year screenshots were setup states, not May 2026 validation evidence.

John widened district/grade charts, narrowed origins, and widened the district slicer. The resulting screenshot shows full category labels and slicer heading. He committed and pushed these edits; candidate preparation preserves all visual positions/dimensions.

### Candidate status

Prepared v1.0-rc1 documentation, fail-fast refresh checks and `tools/Release_Audit.dax` (47 read-only loaded-model checks). The candidate retains the four pages, sources, historical window, relationships, measure definitions and user layout. QA tabs are hidden in reading view; Cover is the active landing page.

The audit's eight national controls were checked on the EIA monthly tables (2026-10-30 release) on 2026-11-14:

| Month | Imports, thousand barrels | Exports, thousand barrels |
|---|---:|---:|
| 2016-01 | 236065 | 15176 |
| 2020-04 | 165586 | 86479 |
| 2026-05 | 184550 | 177579 |
| 2026-06 | 181311 | 142049 |

References: [MCRIMUS1](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=MCRIMUS1&f=M), [MCREXUS1](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=MCREXUS1&f=M). Retrieved references are audit inputs, not observed loaded-model results.

**Open acceptance:** new refresh guard execution, all 47 DAX checks, source member/unit review, brief navigation/grade interaction review, final PBIX/screenshots and actual refresh timestamp. The candidate is not release-ready until this evidence is recorded. PR remains draft and unmerged. The [consolidated checklist](Release_Candidate.md) supersedes the earlier manual-by-manual workflow.


### Candidate static verification

- 122 report JSON documents passed their declared Microsoft schemas (nine schema documents).
- Project validator passed: 12 pages, 107 visual containers, 11 valid navigation targets, 15 measures; field bindings, role mappings, bounds, non-overlap and source-window checks.
- All 21 extracted Power Query M expressions/partitions parsed with Microsoft's `@microsoft/powerquery-parser`. Parsing is not refresh execution.
- All 107 visual positions and sizes and all measure bytes match the Nov 14 starting commit. Relationships, dimension definitions, datasets and date boundaries are unchanged.
- The new audit contains 47 checks. Delimiter inspection passed; DAX engine execution remains pending in Desktop.

No runtime results are recorded for the new refresh guards or audit. These are prepared checks, not completed checks.
