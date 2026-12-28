# Oil Mirror v1.0 release candidate 1 (historical)

> **Superseded December 28, 2026:** The project was designated v1.0 in PBIP format. See [final release notes](Release_v1.0.md) for the corrected Desktop audit, owner acceptance, remaining source limitations and deferred PBIX packaging. The checklist below is retained as the original candidate record, not the current release status.

Prepared 2026-11-14. **Not yet accepted for release.** The existing entry point remains `Oil Mirror v0.4.pbip` for compatibility; the filename is not a claim that release validation has passed.

Oil Mirror answers: where does foreign crude entering the United States come from, and where do U.S. crude exports go? Four analytical pages organize monthly external trade, Jan 2016–Jun 2026, by foreign geography, reporting district and import grade. It does not model production, prices, domestic routing or refinery dependence.

## Changes in this candidate

- Preserve John's Nov 14 chart widths and district-slicer spacing exactly.
- Restore the three pre-candidate refresh definitions after Desktop reported a Formula.Firewall failure. Embedded refresh guards and first-response reuse were removed. Completeness and mapping preservation remain explicit acceptance work; the separate DAX audit is retained.
- Hide five internal QA pages in reading view and open on Cover. All remain available for development; the analytical page count is unchanged.
- Provide one read-only DAX audit with 47 checks against the loaded model, replacing most repetitive filter exercises.
- Consolidate source/methodology, field definitions, refresh instructions, evidence and final acceptance steps.

Report measures, relationships, source routes, date window and project-created mappings are unchanged. Production ingestion again matches the previously working user commit `5add2d7`. Existing screenshots do not establish source completeness or mapping preservation.

## Observed audit and targeted scope correction

The first 47-check Desktop run returned 42 PASS and five national-total comparisons marked REVIEW. Independent source checks identified an out-of-scope territory district in April 2020 imports; staging now retains PP_1–PP_5. A new Desktop refresh is required to observe the corrected total. Four other national comparisons match the API/company details but differ from aggregate reference series. They remain visible and documented in [Source_Reconciliation.md](Source_Reconciliation.md). No broad tolerance change or new analytical feature is introduced.

## Final acceptance — one session

1. **Retrieve and refresh.** With Desktop closed and local changes preserved, fetch/pull `build/four-page-working-report`. Open the same PBIP and choose Refresh. A successful old cache load does not prove refresh. This correction must refresh successfully before running the audit. Record refresh completion time and any error in [Validation_Log.md](Validation_Log.md).
2. **Run the model audit once.** Open `tools/Release_Audit.dax`, copy its contents into a new tab in Desktop's DAX Query View and select Run. Do not select Update model. Save/export the output for review. Assess results against the reconciliation log: four documented national-series comparisons can remain REVIEW; April 2020 imports must now equal 165586. Any new REVIEW or execution error needs investigation. The four documented source differences are not exact-equality passes. Report page slicers do not affect this query. Controls use exact thousand-barrel integers, not rounded cards. Source revisions or rounding differences require explanation; they are not silently accepted.
3. **Check the report once.** Visit Cover's five destinations and Home links. On Exports, try PADD 3 and another district. On Explorer, select Heavy Sour: exports/net should blank; clear the selection and confirm they return. Check each page for visual errors, clipped labels and usable tables. These few interactions test the renderer; the audit checks the model calculations.
4. **Finish the package.** Clear temporary chart/slicer selections, return to Cover, save, and create the final PBIX and representative screenshots in Desktop. Record audit/refresh evidence and accepted limitations. Then assign final v1.0 release status. Merge, tag, GitHub release and publication are a separate handoff and are not authorized by this checklist.

We have no Power BI/DAX/M execution engine in the review environment. Static checks and syntax parsing cannot close the runtime gate. The first candidate failed Desktop refresh with Formula.Firewall; this correction rolls back its refresh-definition changes and requires a retry. A final PBIX, new refreshed data snapshot, audit output and final screenshots must come from Desktop; none have been fabricated.

## Remaining source interpretation checks

The extraction filters country origins / port districts for imports, with a production staging filter retaining only PP_1–PP_5 and crude EPC0 / MBBL for exports. Export staging excludes destination-total suffix `-Z00`. The existing mapping logic derives export districts from duoarea codes. Validate actual source process/district/destination members and import unit/grade members during final refresh. The separate loaded-model audit detects unmapped keys and duplicate grain, but does not compare received API counts or pre/post-join counts/volumes. Those source-completeness checks remain open. The eight historical controls and unique grain checks help expose unintended aggregate rows; they do not prove every historical observation independently.

The audit flags missing quantities for investigation of source suppression/missing-value rules, not replacement with zero. National detail sums may differ from independently rounded/revised control series; record and explain any discrepancy before acceptance.

## Release package index

| Material | Location |
|---|---|
| Editable product | `Oil Mirror v0.4.pbip` plus its Report and SemanticModel folders |
| Purpose and scope | This file; `Four_Page_Design.md` |
| Source register, methodology, dictionary, model diagram, refresh and limits | `Source_And_Model.md` |
| Measure contracts | `Four_Page_Design.md` and `_CALCS.tmdl` descriptions |
| Model audit | `../tools/Release_Audit.dax` |
| Validation evidence | `Validation_Log.md` |
| User orientation | `Overview_Walkthrough.md` and report Sources & Notes |
| Design and reusable patterns | `Mirror_Visual_Standard.md`; `Presentation_Review.md` |
| Final PBIX, refreshed audit output and screenshots | Pending Desktop acceptance |

Deferred: more datasets, production/prices, domestic flows, additional analytical features, broad restyling and further cosmetic polish.
