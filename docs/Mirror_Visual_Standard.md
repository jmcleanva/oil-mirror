# Mirror family styling — Oil Mirror working build

Use a consistent family frame and allow the analysis beneath it to develop. The supplied `Risk Mirror v2.1.Report.zip` is the reference for this pass. Its BLS Labor Market View page provides the header objects; the file is a design reference, not a new data source for Oil Mirror.

## Header copied from the reference

| Element | Position and size in report pixels | Treatment |
|---|---|---|
| Home | x 20, y 20; width 80, height 30 | Reference button objects and outline; navigation remapped to Oil Mirror's existing Cover |
| Page title | x 117.5, y 20; width 300, height 30 | Reference textbox; bold page name; inherited font and size |
| Dataset label | x 842, y 29; width 398, height 30 | Reference textbox; right aligned; bold Dataset prefix, followed by EIA U.S. Crude Oil Trade |

The reference does not explicitly set a font family or point size on these header textboxes or the Home label. Their style is inherited. Risk and Oil contain byte-identical `CY25SU11` base-theme files, so the copied header retains the same inheritance rather than substituting an estimated screenshot font size.

This header is applied to Overview, Imports, Exports, Trade Explorer and Sources & notes. The underlying methodology page's tab name remains About the Data. The Cover, QA pages and hidden Header template are outside this change.

The repeated six-button navigation row is replaced by one Home button per page. Cover supplies the page menu; report tabs provide direct movement between pages where available. Desktop edit mode requires Ctrl+click for buttons. Navigation in the eventual distribution environment still needs review.

## Typography and color

Use the existing theme's type hierarchy rather than enlarging the page heading:

| Role | Existing theme setting used |
|---|---|
| Body, notes and context values | Segoe UI, 10 points (label class) |
| Chart and card titles | Inherit title class: DIN, 12 points |
| Numeric summary figures | DIN, 24 points (callout class) |
| Methodology section headings | Segoe UI Semibold, 12 points (header class) |
| Slicer headers and Explorer table formatting | Reference's shared-theme/native defaults, with custom font/color overrides removed |

All numeric cards use the same light neutral fill (`#F5F5F5`) and dark figure color (`#252423`). Filters and charts use white backgrounds. Notes and axes use neutral gray (`#605E5C`). Avoid assigning a different tile color to each statistic.

Blue imports and teal exports remain on analytical marks, including the comparison line and the two sets of ranked bars. Here color identifies the flow; it does not create separate branded tile types. Keep the legend and labels so meaning is not conveyed by color alone.

Explorer tables inherit the same default formatting as the Risk reference, including its normal alternating-row treatment. Confirm banding, header sizing and numeric alignment in Desktop; the generic JSON schema cannot establish those renderer details.

## Preserve useful innovations

Keep the tiled grouping, clear units, selected-period labels, explanatory notes, chronological trends, ranked comparisons and Explorer detail. Layouts may differ according to their question. The family standard governs the frame and visual restraint, not a requirement to give every Mirror the same charts.

Removing the large heading/navigation row allows the four analytical bodies to move up 52 pixels while retaining their existing visual sizes. Analytical canvases return to 1280 × 900. Sources & notes remains 1280 × 900 and its body moves up by the same amount. Compact headers, open margins and aligned content take priority over extra decoration.

The model, queries, field bindings, sorts and filter behavior are unchanged by this styling pass. New family-wide design conventions should be adopted deliberately when they improve several Mirrors, rather than allowing each page to drift independently.
