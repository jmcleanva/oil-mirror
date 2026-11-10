# Mirror family styling — Oil Mirror working build

Use a consistent family frame and allow the analysis beneath it to develop. The supplied `Risk Mirror v2.1.Report.zip` is the reference for this pass. Its BLS Labor Market View page provides the header objects; the file is a design reference, not a new data source for Oil Mirror.

## Header copied from the reference

| Element | Position and size in report pixels | Treatment |
|---|---|---|
| Home | x 20, y 20; width 80, height 30 | Reference button objects and outline; navigation remapped to Oil Mirror's existing Cover |
| Page title | x 117.5, y 20; width 300, height 30 | Reference textbox; bold page name; inherited font and size |
| Dataset label | x 842, y 29; width 398, height 30 | Reference textbox; right aligned; bold Dataset prefix, followed by EIA U.S. Crude Oil Trade |

The reference does not explicitly set a font family or point size on these header textboxes or the Home label. Their style is inherited. Risk and Oil contain byte-identical `CY25SU11` base-theme files, so the copied header retains the same inheritance rather than substituting an estimated screenshot font size.

This header is applied to Overview, Imports, Exports, Trade Explorer and Sources & notes. The underlying methodology page's tab name remains About the Data. Cover keeps its original layout and content, with its explicit font-family override cleared in the subsequent default-theme pass. QA pages and the hidden Header template remain unchanged.

The repeated six-button navigation row is replaced by one Home button per page. Cover supplies the page menu; report tabs provide direct movement between pages where available. Desktop edit mode requires Ctrl+click for buttons. Navigation in the eventual distribution environment still needs review.

## Typography and color

Apply the supplied `Mirror Theme v1.0.json` and let the defaults control font families. The supplied file contains only `{"name":"Data Mirror Theme"}`; it does not define custom fonts, colors or sizes. It is an overlay on the existing base theme, not a new typography palette.

The reusable original is preserved byte-for-byte in `themes/Mirror Theme v1.0.json`. A registered report copy lives in `StaticResources/RegisteredResources/Mirror Theme v1.0.json`; its name metadata matches its registered resource identifier. Its styling settings are identical to the supplied file. Both the report theme reference and resource-package entry identify that file.

Removed all 55 explicit font-family overrides from visual definitions, including those introduced on the tiles and notes and one retained Cover text override. Also removed 58 unnecessary font-size overrides from the five working pages. This supersedes the earlier explicit DIN/Segoe UI/Semibold assignments. Header geometry, layout, content, neutral fills and analytical colors remain as before.

| Role | Current formatting |
|---|---|
| Page header, body text and methodology headings | Inherit the default font and size; bold emphasis is retained where appropriate |
| Chart/card titles, axes and legends | Inherit the default font and size |
| Numeric summary figures | Inherit font family; retain the existing 24-point size so figures fit the tiles |
| Selected-month and latest-loaded-month values | Inherit font family; retain 10-point sizing for compact containers |
| Selected-month card title | Retain 10-point size so title and range fit together |
| Slicer headers and Explorer tables | Continue using theme/native defaults |

Default typography can vary by visual role. The supplied file does not request one named font for every role, so this pass does not invent a font definition or alter the base-theme file. Actual results must be checked in Desktop. Native bold text and analytical figure sizes provide hierarchy without adding manual font-family choices.

All numeric cards use the same light neutral fill (`#F5F5F5`) and dark figure color (`#252423`). Filters and charts use white backgrounds. Notes and axes use neutral gray (`#605E5C`). Avoid assigning a different tile color to each statistic.

Blue imports and teal exports remain on analytical marks, including the comparison line and the two sets of ranked bars. Here color identifies the flow; it does not create separate branded tile types. Keep the legend and labels so meaning is not conveyed by color alone.

Explorer tables inherit the same default formatting as the Risk reference, including its normal alternating-row treatment. Confirm banding, header sizing and numeric alignment in Desktop; the generic JSON schema cannot establish those renderer details.

## Filter-row heading consistency

Date-range headings must use the same size as the other filter headings on that row. The Month Start / End caption must not inherit a smaller compact-date default. On Overview, Imports, Exports and Trade Explorer, the date slicer header is explicitly set to the shared theme header-class size of 12 points using the slicer `header.textSize` property. The date-input values, other headers, font families, colors and layout are unchanged. This is a deliberate size-consistency exception to the general preference for default formatting. Confirm the rendered caption matches adjacent dropdown headings in Desktop.

## Heading capitalization

Use Every-Word Title Casing for tile titles, chart titles, slicer headings, standalone page/section headings, table display headers, navigation labels and axis titles. Capitalize connector words too: By, And, Of and The. Preserve abbreviations and source codes such as U.S., EIA, API, PADD and MBBL.

Examples: `Months • Start / End`; `Net Imports • Period Total (Million Barrels)`; `Import Origins • Ranked By Selected Volume`. This rule applies to display captions only. Keep explanatory sentences, questions, footer/source notes, source-provided category values, model/measure/column identifiers and page-tab identifiers unchanged. No font, size, spacing, color or calculation change accompanies this casing correction.

## Preserve useful innovations

Keep the tiled grouping, clear units, selected-period labels, explanatory notes, chronological trends, ranked comparisons and Explorer detail. Layouts may differ according to their question. The family standard governs the frame and visual restraint, not a requirement to give every Mirror the same charts.

Removing the large heading/navigation row allows the four analytical bodies to move up 52 pixels while retaining their existing visual sizes. Analytical canvases return to 1280 × 900. Sources & notes remains 1280 × 900 and its body moves up by the same amount. Compact headers, open margins and aligned content take priority over extra decoration.

The model, queries, field bindings, sorts and filter behavior are unchanged by this styling pass. New family-wide design conventions should be adopted deliberately when they improve several Mirrors, rather than allowing each page to drift independently.
