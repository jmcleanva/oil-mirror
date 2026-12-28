# Oil Mirror v1.0 — release notes

**Release designation: December 28, 2026.** This is the first portfolio release of the working Power BI Project (PBIP). The project owner confirmed the report worked in Desktop and elected to close out v1.0 in PBIP format rather than reopen development or the separate PBIX export investigation.

## Package

- [Oil Mirror v1.0.pbip](../Oil%20Mirror%20v1.0.pbip), with its matching Report and SemanticModel directories. The earlier v0.4 project remains as historical material.
- Six report pages: Cover, Overview, Imports, Exports, Trade Explorer, Sources & Notes.
- [Report screenshots](../screenshots/) and [sources, model and refresh instructions](Source_And_Model.md).
- [Read-only DAX audit](../tools/Release_Audit.dax), [validation log](Validation_Log.md), and [source reconciliation](Source_Reconciliation.md).

The v1.0 project and screenshots were committed December 10, 2026 and merged into main. At closeout, the v1.0 entry point and report-to-model reference were verified in the repository; all six fact/dimension table definitions, explicit measure definitions, Power Query expressions and relationships match the corrected v0.4 definitions after line-ending normalization. No analytical or report changes have been made for this release designation.

## Acceptance evidence

- Successful corrected-scope Power BI Desktop refresh and all 47 audit results were recorded in the validation log. **43 PASS; four REVIEW**. The previously identified territory-scope defect was corrected and the April 2020 import control matched exactly.
- The four REVIEW comparisons are documented differences between detailed EIA records and separately published national aggregates; three are consistent with independent rounding. The precise cause of the June 2026 import aggregate difference is not established. These are not exact-equality passes.
- Loaded-model coverage (126 months), dimension keys, fact grain, relationship keys, missing/negative-volume, share, multi-selection and grade-suppression checks passed.
- The owner reported saving and reopening v1.0 in Desktop successfully. The owner subsequently confirmed the report worked. Six published screenshots document the report appearance. Separate item-by-item final UI interaction evidence and an exact refresh timestamp were not retained; no new Desktop execution is claimed for this closeout.

## Known limitations and deferred packaging

- Fixed observation window: January 2016 through June 2026; refresh does not advance the end date.
- Neither the loaded-model audit nor selected reconciliations prove full-window API completeness or all pre/post-mapping row and volume preservation. These remain documented source-QA limitations.
- A standalone PBIX distribution is deferred because Desktop export was unsuccessful; this does not prevent opening the PBIP project. See the historical [PBIX export investigation](PBIX_Export_Investigation.md). To explore interactively, download/clone the complete repository, open the v1.0 PBIP in Power BI Desktop, and configure your own EIA Web API credential and refresh as needed.
- The prior [release candidate checklist](Release_Candidate.md) is retained as historical evidence; this document supersedes its release designation and packaging requirements for the PBIP portfolio release.

This release is an independent analytical reference using public data, not an official EIA product.
