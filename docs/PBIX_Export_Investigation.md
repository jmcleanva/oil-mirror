# PBIX export investigation

## Current outcome

PBIX export remains unresolved. Proceed with the saved PBIP release materials if desired; PBIX packaging is deferred. No report/model changes were made in this investigation. Do not repeat the completed analytical validation to diagnose a file export error.

## Confirmed observations

- The user saved and reopened Oil Mirror v1.0 as a PBIP project successfully. The four analytical pages and audit work remain separate from the export failure.
- Save As with Power BI file (*.pbix) selected repeatedly fails with: "Unable to save document" and "'C:\\Users\\jspmc\\PBIExports\\OilMirror.pbix' isn't a valid file path."
- Failures occurred in the GitHub folder, redirected OneDrive Documents and a separately created local PBIExports folder. A short **destination** has already been tried.
- Restarting Desktop did not fix the error.
- Original diagnostics identify November 2025 Desktop 2.149.1429.0, with PBI_enhancedReportFormat enabled and PBI_enhancedReportFormatPBIX disabled.
- The user enabled the PBIX enhanced-format setting, restarted, and still saw the error.
- The user reports installing the latest Desktop and still seeing the error. The newly installed/running version number has not been independently verified. Do not describe the update as fixing the issue.
- The diagnostics ZIP contains a zero-byte trace file and no ErrorsInfo.yaml. It records settings and model definitions but provides no underlying save exception or stack trace. It cannot establish the root cause.

## What the sources establish

### Conversion is supported

Microsoft's project FAQ explicitly supports PBIP -> PBIX through Desktop File > Save As. The prohibition is on programmatic conversion through an official API, not on Desktop conversion.

Source: https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview

### Exact-error report: sync issue, not universal product limitation

A first-person Fabric Community report describes PBIP -> PBIX failing with the same "isn't a valid file path" message regardless of chosen destination. The original poster later says the cause was a OneDrive sync error.

This demonstrates one possible cause. It does not prove John's project is synced, or that OneDrive caused his failure. The report includes speculative replies; their speculation is not a Microsoft-confirmed bug.

Source: https://community.fabric.microsoft.com/discussions/power-bi-designer/isnt-a-valid-file-path-error-when-saving-pbip-project-as-pbix/5249384

Microsoft separately documents that locally synced OneDrive project folders can cause failed saves. John's original visible source is C:\Users\jspmc\GitHub\oil-mirror, not a visibly OneDrive-prefixed folder; actual sync/redirection has not been measured.

### Same generic path error can refer to a saved DAX query name

A first-person issue report gives the underlying method PowerBIFileSerializer.ValidateDaxQueryFileName and describes a German default query-tab name containing quotation marks. Renaming it allowed PBIX saving again. This is a useful mechanism to investigate, not a diagnosis for an English "Query 1" tab.

Microsoft documents that DAX query tabs are persisted in the saved file and as separate .dax files in PBIP. It is therefore reasonable to inspect their names and metadata during packaging diagnosis.

Sources:
- https://community.fabric.microsoft.com/idea/issues/dax-query-view---default-german-query-name-is-invalid-which-prevents-entire-pbix/3594034
- https://learn.microsoft.com/en-us/power-bi/transform-model/dax-query-view

### Long paths concern the complete source tree

The documented Windows 260-character limit applies to project subfiles, not merely the final destination name. Changing only the PBIX destination does not test every source path.

Source: https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview

## Read-only checks completed against GitHub

The inspected build/four-page-working-report tree contains the v0.4 project, not the user's separately saved v1.0 project. Findings must not be represented as a full inspection of local v1.0.

- Longest tracked path, with C:\Users\jspmc\GitHub\oil-mirror\ prepended: 134 characters. This does not indicate a tracked source-path-length problem. Local/untracked files remain unexamined.
- The PBIP references Oil Mirror v0.4.Report.
- That report's definition.pbir references ../Oil Mirror v0.4.SemanticModel. Both folders exist in the tree.
- Declared base theme, custom theme and logo files all exist at their registered paths.
- Custom theme name and item path consistently include .json.
- DAXQueries/.pbi/daxQueries.json references "Query 1" for both tabOrder and defaultTab. Query 1.dax exists. That name has no evident invalid Windows characters.
- No confirmed cause was found in these scoped checks. Individual visual references, local cache/state, loaded model packaging and the exact v1.0 tree remain untested.

## Bounded troubleshooting order if export is revisited

1. **Inspect the exact v1.0 project.** Obtain a ZIP of its .pbip plus matching .Report and .SemanticModel folders. Check entry-point references, all registered/visual resources, query-tab filenames and tab metadata, invalid/hidden path characters, duplicate ZIP entry paths, and complete path lengths. Compare with the v0.4 baseline. Make repairs only to a separate copy when an actual defect is identified.
2. **One discriminating Desktop test if needed.** In a separate Desktop window, create a trivial new report and save a PBIX in the same PBIExports folder. Success narrows the issue toward this project/conversion; failure directs investigation toward app/environment saving. This is proposed, not yet run.
3. **Controlled copy-only test based on evidence.** If the exact project's structure checks out, a copy of the whole project at a short nonsynced source root can test source-side sync/path interactions. Moving the destination alone has already been tried. A DAX-query-tab rename/removal test should occur only in a disposable copy with the query preserved externally; tracked Query 1 is currently valid.
4. **Obtain the underlying save exception.** Use the recorded FrownSnapShot archive or nonempty Desktop trace files if available, rather than collecting the same empty diagnostic package repeatedly. The current diagnostic package references a snapshot archive in the original installation's local Power BI folder, but that referenced archive has not been supplied.
5. **Escalation only after isolation.** Consider installation repair/support if a fresh report also fails, or if an actual exception points there. No verified evidence currently supports rolling back to September 2025, clearing caches, deleting project definitions, disabling unrelated previews or rebuilding the report.

No user action is needed overnight. These are optional export-investigation steps, not new conditions for continuing the agreed PBIP-based closeout.

## Research limits

The linked reverse-conversion thread (PBIX -> PBIP with silent Untitled behavior) is a different failure and does not establish this case. The official change log contains several historical save fixes but no retrieved entry establishing a fix for this exact current symptom.

- https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-change-log
- https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-diagnostics

Do not claim a confirmed fix, promise that any proposed test will work, or claim the entire release is proven complete merely because the loaded-model audit passed. Preserve the recorded source completeness limitations independently from this export investigation.
