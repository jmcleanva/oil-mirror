# Four-page working build — Desktop checklist

**Current acceptance route:** use [Release_Candidate.md](Release_Candidate.md). It consolidates the remaining work into one refresh, one model-audit run and a short visual review. The detailed cases below remain reference material; there is no need to repeat checks already evidenced in the validation log.

This branch is an implementation for review, not a completed release. Do not merge until the checks below have been reviewed together.

## Open the proposed version

1. Save and close Power BI Desktop. If you have made local project changes, commit and push those before switching branches; do not discard them to make switching work.
2. In GitHub Desktop with `oil-mirror` selected, choose **Fetch origin**. Open **Current branch**, then select **build/four-page-working-report**. Pull that branch if prompted. Pulling `main` alone will not retrieve this proposed build.
3. Choose **Show in Explorer** and open `Oil Mirror v0.4.pbip`. The filename is intentionally unchanged. Refresh if prompted, then save.

For the presentation pass, start with the short [layout review](Presentation_Review.md#desktop-review-still-needed). The [Overview walkthrough](Overview_Walkthrough.md) explains the first page in plain language. Analytical pages use a 1280 × 900 canvas and the compact Risk family header; confirm readability at your normal zoom.

## Short acceptance check

| Check | What to look for |
|---|---|
| Open and layout | No model or visual errors. Confirm the Mirror theme is selected under View → Themes, then check that default-font headings, slicers, figures and footer fit on all four pages. Check card values do not receive unwanted K/M abbreviations; the displayed unit is million barrels. |
| Navigation | From Cover, visit all five destinations. Use Home on each analytical page and Sources & notes to return to Cover; use the report tabs for direct page movement where available. There should be no repeated navigation row. In Desktop edit mode use Ctrl+click for buttons. |
| Period | Change the month-start date range. The selected-period label, totals and chronological trend/detail should update. The available calendar remains Jan 2016–Jun 2026; selected bounds do not imply every source has data through the end. |
| Volume | For a familiar single month, the displayed import/export volumes equal the original MBBL totals divided by 1,000. Net imports = imports minus exports when both are available; a missing flow leaves net imports blank. |
| Canada share | On Imports, choose Canada alone: 100% if positive imports exist. Choose one other positive-volume geography: Canada share is 0%. Clear geography: Canada share is Canada divided by the selected total. Keep the same district, period and grade when checking. |
| Top 5 share | One positive-volume country selected: 100%. Two to five positive-volume countries: 100%. More than five: the five largest volumes divided by the same selected set. Ties use stable geography keys; empty/zero denominators are blank. Verify the calculation with a temporary geography table if needed. |
| Gulf Coast share | On Exports, choose only PADD 3: 100% if exports exist. Choose another positive-volume PADD alone: 0%. Clear district: PADD 3 divided by the selected exports. |
| Grade safety | On Trade Explorer, select an import grade: imports and grade detail update; exports and net-import cards/table columns become blank. Clear the grade: exports return. The explanatory notice should be readable. Selecting a row in the grade table should produce the same protection. |
| Rankings and detail | Country bars are sorted descending and scroll if necessary. Explorer geography/district/month/grade tables display and scroll. Check that monthly rows are chronological. Single and multi-selection interactions must not show stale or misleading cards. Clear chart selections by clicking blank plot space; clear slicers with their eraser controls. |
| Documentation | Sources & notes describes oil, units, geography, grade limitations and the fixed historical window. Latest-loaded-month cards reflect the facts and ignore page selections; they are not refresh timestamps. |

If a card, slicer mode or axis setting differs in your Desktop version, record the page and screenshot. JSON schema validation cannot prove how the installed visual renderer will interpret every formatting property.

## Recorded results

The [validation log](Validation_Log.md) records the May 2026 national card comparison with EIA. It passes at displayed precision; exact sums and the other cases remain open.

## Data checks that still gate release

The existing ingestion and mapping logic is preserved in this branch. This build does not claim to have resolved or executed the prior review's source validation:

- Raw API received rows versus reported total, and final-fact grain after mapping joins.
- Mapping uniqueness, unmapped geography keys and preservation of counts/volumes through joins.
- Explicit review of export districts/processes/destination classes and import grade/unit codes.
- Several compatible EIA monthly control totals, including the latest loaded months.

Keep these separate from visual acceptance. A successful refresh or attractive page is not a control-total reconciliation.

## Return to the previous version

Save/close Desktop before changing branches. Preserve any local edits you intend to keep. In GitHub Desktop choose `main` and reopen the same `.pbip` path. The proposal remains on its own branch until approved.
