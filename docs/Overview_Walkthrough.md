# Understanding Overview

Start with the question: **How large are U.S. crude oil trade flows, and how have they changed?** Overview combines the size of selected flows, their monthly pattern and the foreign geographies involved. It is an orientation page; Imports, Exports and Trade Explorer provide more detail.

This is a guide to the proposed report, not a record that the figures have passed validation. We can work through one section at a time, make design changes and record the corresponding Desktop checks before moving on.

## 1. Read the selection before the numbers

The compact header uses the same Home button, page-title styling and Dataset label as the Risk reference. Home returns to Cover, and report tabs also allow page movement where available. The three controls below the header define what the page shows. Power BI calls these controls *slicers*: they restrict the records used in a calculation.

| Control | What it selects | What to keep in mind |
|---|---|---|
| Months • start / end | A range of monthly observations | Each date represents the start of a month. Choose month-start endpoints to include the intended months. The saved calendar runs from Jan 2016 through Jun 2026. |
| Foreign geography • origin / destination | The same selected foreign geography labels for both trade flows | For imports, the label means where crude came from. For exports, it means where crude went. Some source destinations can be territories. |
| U.S. reporting district (PADD) | A broad U.S. petroleum reporting region | PADD is the source's term for one of five broad districts. Imports use the entry district; exports use the export reporting district. This does not identify where crude was produced or finally refined. |

The **Selected months** label shows the calendar bounds currently selected. It does not establish that both source datasets contain every month within those bounds. Sources & notes separately shows the latest month represented in each loaded fact.

Filters are local to this page. Moving to Imports or Exports does not carry the Overview selection across. Chart selections can also affect other visuals, so clear them before checking the slicers in isolation.

## 2. Understand the three large figures

The figures are **totals over the selected months**. With the full historical window selected, they add more than ten years of monthly volumes. They are not a typical month, a latest-month snapshot or a daily rate.

| Figure | Calculation in ordinary language |
|---|---|
| Imports | Add the selected import quantities, then convert thousand barrels to million barrels. |
| Exports | Add the selected export quantities, then make the same unit conversion. |
| Net imports | Selected imports minus selected exports. A negative result means exports exceed imports within that selection. If either flow is missing, the result stays blank. |

EIA supplies the quantities. The report's unit conversion and net-import calculation are project calculations. In the model, the source-unit measures are called `Total Import Volume MBBL` and `Total Export Volume MBBL`. Here MBBL means **thousand barrels**, so dividing by 1,000 produces million barrels.

For arithmetic illustration only, suppose a selected month contained 250,000 thousand barrels of imports and 75,000 thousand barrels of exports. The cards would show 250.0 million imported, 75.0 million exported and 175.0 million net imported. These are invented teaching numbers, not reported EIA results.

When a geography or district is selected, net imports describe that selected trade balance. Even with all geographies selected, this measure alone cannot describe domestic supply or consumption: those questions also involve domestic production and other flows outside this Mirror's scope.

## 3. Read the monthly chart

Blue represents imports; teal represents exports. Each point is one month's selected volume in million barrels. A card sums across selected months, while the line shows those months separately. Restricting the foreign geography or district should apply the same selection to both the headline figures and the trend.

The horizontal axis uses actual month-start dates so time runs chronologically. The two series share a vertical scale to make their volumes comparable. A rise or fall describes a change in recorded trade volume; the chart does not establish why it happened.

The model contains separate monthly import and export records. It does not contain a record that follows one shipment through the United States.

## 4. Read the two ranked charts

**Import origins** ranks the selected foreign geographies by their selected import volume. **Export destinations** does the same for exports. The charts sort from larger to smaller volumes and retain the complete selected set; scroll if all labels do not fit.

These rankings answer two different questions. Choosing Canada restricts imports to crude from Canada and exports to crude destined for Canada. It does not trace imported Canadian crude to a subsequent export destination.

The rankings are not a Top 5 calculation. The separate concentration measures on Imports and Exports answer that question. We can explain those when reviewing those pages.

## 5. Try one small example together

1. Clear chart selections and leave geography and district unrestricted.
2. Choose a familiar single month using month-start dates. Read the Selected months label first.
3. Compare the import and export figures with that month's points in the trend. Check that net imports equals their difference when both exist.
4. Choose Canada in the geography slicer. Read the imports figure as “from Canada” and the exports figure as “to Canada.”
5. Clear geography and choose one district. Check that its entry/export reporting roles make sense; then clear the district.

The [Desktop checklist](Desktop_Validation.md) provides the formal checks. For this first walkthrough, we can stop after one selection and discuss anything unclear. A surprising blank or number is something to investigate before interpreting it.

## 6. Decide what earns its space

The reading order is selection → period totals → monthly change → origins and destinations. Units are repeated beside the large figures because a number detached from its unit can be misread. The footer carries scope and interpretation reminders; Sources & notes carries the fuller methodology.

The family styling pass keeps roomy slicers and cards, shorter labels and the existing analytical content. Summary tiles share one neutral fill and dark figure color; blue and teal identify the flows in charts. We still need to judge the actual page in Desktop: whether the controls fit, the numbers are readable, the colors work for you and each visual helps answer the question. Anything that makes the page harder to understand is open to revision.
