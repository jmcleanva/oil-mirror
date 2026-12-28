# Oil Mirror v1.0

**Where does America's imported crude oil come from, and where do its exports go?**

Oil Mirror is a Power BI analytical reference for exploring U.S. crude oil trade using public data from the U.S. Energy Information Administration (EIA). Version 1.0 covers monthly imports and exports from January 2016 through June 2026.

> **Version 1.0 — released December 28, 2026 (Power BI Project edition).** The corrected model refreshed successfully in Desktop, and the recorded 47-check audit returned 43 passes and four documented EIA cross-source differences. [Release notes and acceptance evidence](docs/Release_v1.0.md).

## What Oil Mirror helps answer

- Which countries supply U.S. crude oil imports, and which receive exports?
- How have monthly trade volumes changed since 2016?
- Which U.S. petroleum reporting districts account for the largest flows?
- How concentrated are import origins and export destinations?
- What grades of crude oil are imported?

## Report pages

### Cover

![Oil Mirror cover](screenshots/oil-mirror-tab1-cover.png)

*Introduction and navigation.*

### Overview

![Oil Mirror overview](screenshots/oil-mirror-tab2-overview.png)

*Compare imports, exports, net imports, monthly trends and leading trade partners.*

### Imports

![Oil Mirror imports](screenshots/oil-mirror-tab3-imports.png)

*Explore import origins, entry districts, crude grades and source concentration.*

### Exports

![Oil Mirror exports](screenshots/oil-mirror-tab4-exports.png)

*Explore export destinations, reporting districts and destination concentration.*

### Trade Explorer

![Oil Mirror trade explorer](screenshots/oil-mirror-tab5-trade-explorer.png)

*Compare detailed volumes by foreign geography, U.S. district, month and import grade.*

### Sources & Notes

![Oil Mirror sources and notes](screenshots/oil-mirror-tab6-sources-notes.png)

*Definitions, source coverage, calculations and limitations.*

## Data sources and model

- [EIA API v2](https://www.eia.gov/opendata/documentation.php): `crude-oil-imports` and `petroleum/move/expcp` (product `EPC0`).
- [EIA export definitions](https://www.eia.gov/dnav/pet/TblDefs/pet_move_expcp_tbldef2.asp).
- Imports: month × origin × port district × grade.
- Exports: month × export district × destination.
- Separate fact tables share month and geography dimensions.

## Core measures and interpretation

Volumes are displayed in million barrels (source thousand barrels divided by 1,000). Net imports are imports minus exports. Shares and rankings reflect the selected filters. Import grade is unavailable for exports; selecting a grade in Trade Explorer hides exports and net imports to avoid an invalid comparison.

PADDs are five broad U.S. petroleum reporting districts, not final refinery or production locations. Blank values do not automatically mean zero. Partial-year totals are not full-year comparisons; EIA may revise and independently round values.

## Scope of Version 1.0

The common start is January 2016, following the December 2015 change in U.S. crude-export restrictions. The extraction ends in June 2026. Oil Mirror describes external crude trade, not domestic production, consumption, prices, internal routes or refinery dependence. It does not establish causation.

## Version and availability

**Oil Mirror v1.0 — Power BI Project (PBIP).** The complete editable report and semantic model are available in this repository, along with six report screenshots.

- **View the report:** browse the screenshots above or the [screenshot folder](screenshots/).
- **Explore interactively:** download or clone the complete repository, open [Oil Mirror v1.0.pbip](Oil%20Mirror%20v1.0.pbip) in Power BI Desktop, and provide your own EIA Web API credential when refreshing. See [refresh instructions](docs/Source_And_Model.md#refresh-and-update).
- **Technical documentation:** [release notes](docs/Release_v1.0.md), [validation log](docs/Validation_Log.md), and [source reconciliation](docs/Source_Reconciliation.md).

A standalone PBIX is not included; that export is deferred. Full-window API completeness and end-to-end mapping preservation have not been independently established. The source limitations and four nonidentical national control comparisons are documented rather than treated as exact passes.

## Project

Oil Mirror is part of the broader **Mirror Projects** effort, alongside [Risk Mirror](https://github.com/jmcleanva/risk-mirror) and [Freight Mirror](https://github.com/jmcleanva/freight-mirror).

*Reflect the system — not the spreadsheet.*

This is an independent personal project using public data. The views and analysis are my own and do not represent my employer.
