# Four-page working build — design and measure notes

## Product question

Where does foreign crude oil entering the United States come from, and where does U.S. crude oil exported abroad go?

This proposal advances the existing four pages using their existing public-data sources. The common Jan 2016–Jun 2026 extraction window, two fact-table grains, country mapping, relationships, monthly date dimension and source queries are preserved. Six report measures are added and four existing share measures are corrected. The working filename stays `Oil Mirror v0.4.pbip` to preserve the established Desktop workflow; a final version number can be assigned after validation.

## Page purposes

| Page | Analytical purpose | Contents |
|---|---|---|
| Overview | Orient the reader to scale and change | Period/geography/district filters; selected import, export and net-import totals; monthly comparison; ranked origins and destinations |
| Imports | Explain the import side of the system | Period, origin, port district and grade filters; import total, Canada share and Top 5 share; monthly trend; origin, port-district and grade rankings |
| Exports | Explain the export side | Period, destination and district filters; export total, Gulf Coast share and Top 5 share; monthly trend; destination and export-district rankings |
| Trade Explorer | Expose the detail behind comparisons | Filters; selected totals; geography, district, chronological monthly and import-grade tables |

All four analytical pages and Sources & notes use a 1280 × 900 canvas. A compact Risk Mirror family header provides Home, the page title and a right-aligned Dataset label. Cover and report tabs provide page navigation. Neutral summary tiles, readable explicit units and local page filters preserve the analytical layout; blue imports/teal exports remain on chart marks. Sources & notes is rebuilt around the oil-trade model. Cover keeps its existing identity and destination buttons; their page references are repaired. The Header asset is retained but hidden from the reading view. Existing QA pages remain available for development.

## Important design choices

- **Volumes, not rates:** source MBBL is thousand barrels. Dividing by 1,000 gives million barrels for both flows. There is no division by days and no claim that these are daily flows. Volume measures use explicit units and no intentional automatic display scaling.
- **Full monthly history:** a direct month-start date column and continuous line axis replace the narrow scrolling category trend. Between-date slicers select month-start observations; the displayed period label shows selected calendar bounds.
- **Period totals are explicit:** a card adds selected months. Selecting a long period produces a cumulative volume, not an average month or a latest-month headline. No full-year growth comparisons are introduced because 2026 is partial and source coverage needs validation.
- **Geography roles remain visible:** the shared foreign-geography dimension means import origin and export destination. A common district filter means import port district versus export reporting district. Neither represents traced domestic routing, final refinery processing, or the location where exported crude was produced.
- **No invented domestic context:** production, prices, routes and refinery dependence are not inferred or added. Net imports are a trade balance, not the domestic crude supply balance.
- **Ranked bars retain the complete selected set:** bars sort by volume and can scroll. They are not called Top 10 because no silent Top N visual filter is applied. The Top 5 concentration cards are separate, explicitly defined measures.
- **Missing is not zero:** report volumes preserve blanks. Net imports remain blank if either flow is unavailable. Named-member shares show zero for an excluded member only when a positive/nonzero selected denominator exists; an empty or zero denominator remains blank.
- **Grade comparison protection:** import grades exist only on the import fact. Export report measures and net comparisons return blank under a grade filter, rather than juxtaposing grade-specific imports with all-grade exports. Original raw export totals remain available for QA; they are not the protected report measure.
- **Interaction defaults are deliberately simple:** slicers and chart/table selections use normal Power BI interactions. Each page states its geography roles and selection limits. Filters are not synchronized across pages. A new reset bookmark system is deferred; use slicer erasers and clear chart selections in this build.
- **Honest status:** Sources & notes identifies this as a working build and does not claim that control totals, mapping or full API completeness have passed. Latest-loaded-month measures ignore report filters, and are explicitly different from a refresh timestamp. No fabricated refresh date is displayed.

## Measure contracts

| Measure | Meaning and filter contract |
|---|---|
| Imports (million barrels) | Existing explicit import SUM divided by 1,000; respects current month, geography, district and grade filters |
| Exports (million barrels) | Existing explicit export SUM divided by 1,000; blank when the grade dimension is filtered |
| Net Imports (million barrels) | Report imports minus report exports; blank under grade selection or when either base flow is blank; negatives mean net exports |
| Canada Import Share | Canada identified by stable key CAN; KEEPFILTERS intersects with the current country selection, divided by current import total; excludes neither period nor district nor grade filters |
| PADD 3 Export Share | Gulf Coast identified by key PP_3; intersects selected districts and divides by the same selected export total; blank under grade selection |
| Top 5 Import/Export Geography Share | Evaluate positive-volume geographies within ALLSELECTED of the geography dimension; sort by volume descending and geography key ascending, select up to five, divide by that same selected geography universe. Period/district filters retained; imports retain grade, exports are suppressed for grade. Used on summary cards, not as row shares. |
| Selected Period | MIN/MAX of selected month-start dimension values, formatted as a range. It does not assert that each fact contains all selected months. |
| Latest Loaded Import/Export Month | Maximum YYYY-MM represented in each loaded fact, ignoring report selections. It describes observation coverage, not extraction time or source completeness. |

The three fixed March/May 2026 investigative measures and the two source-unit SUM measures are retained unchanged. They are not bound to the new four-page visuals.

Expected selection cases were reviewed algebraically: Canada-only gives Canada share 100%; non-Canada gives zero with a positive denominator; one to five positive-volume selected geographies give Top 5 share 100%; a six-way tie gives exactly five selected members when keys are unique; a grade filter suppresses report export comparisons. These are measure specifications, not a claim that DAX ran in this environment. The [Desktop checklist](Desktop_Validation.md) verifies the real engine and data.

## Validation and limits

Run `python tools/validate_project.py` for JSON parsing, current field bindings, role mappings, navigation targets, unique identifiers, page containment/non-overlap, relationship endpoints and unchanged scope. `--baseline <existing-git-ref>` also compares all ingestion/structural model files and the measure-table M partition to a known baseline.

The original four-page preparation checks passed for 147 report JSON files (nine schema documents), 12 pages, 132 visual containers, 36 navigation targets and 15 measures. The later family-header pass removes 25 duplicated navigation buttons; the current structural counts are 122 report JSON files, 12 pages, 107 visual containers, 11 navigation targets and the same 15 measures. All ingestion/structural TMDL definitions and the measure-table M partition were byte-identical to the baseline. A separate geometric layout inspection checks the planned canvas. Neither validates every visual-specific formatting property. There is no Power BI Desktop/DAX engine in this environment: M execution, DAX execution, loaded totals, real visual rendering and interactions remain Desktop acceptance checks. No data values or screenshots of fabricated analytical results are included.

The earlier mapping/completeness concerns remain recorded validation work. They are not hidden by the page build and are not claimed fixed. If actual DAX or renderer behavior differs from the contracts above, revise this branch before merging.

## Presentation follow-up

The [presentation review](Presentation_Review.md) records current spacing, labels, table formatting and Desktop checks. The [family visual standard](Mirror_Visual_Standard.md) documents the supplied Risk reference and the balance between a consistent header and evolving analytical layouts. The [Overview walkthrough](Overview_Walkthrough.md) explains the existing analytical choices in plain language. The subsequent default-theme pass registers the supplied Mirror theme and clears explicit visual font families and unnecessary local point sizes. Numeric/context-card sizes remain constrained for fit. These presentation passes change no measures or source/model definitions.

## Primary references

- [EIA API documentation](https://www.eia.gov/opendata/documentation.php)
- [EIA crude imports browser](https://www.eia.gov/petroleum/imports/browser/)
- [EIA export definitions and notes](https://www.eia.gov/dnav/pet/TblDefs/pet_move_expcp_tbldef2.asp)
- [ALLSELECTED](https://learn.microsoft.com/en-us/dax/allselected-function-dax), [KEEPFILTERS](https://learn.microsoft.com/en-us/dax/keepfilters-function-dax), [TOPN](https://learn.microsoft.com/en-us/dax/topn-function-dax), [ISCROSSFILTERED](https://learn.microsoft.com/en-us/dax/iscrossfiltered-function-dax)
- [PBIR visual-container schema 2.4.0](https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json)

Source interpretation and scope also follow the supplied Oil Mirror working scope, historical-boundary notes and Mirror project development instructions.
