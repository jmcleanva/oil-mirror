# Oil Mirror

A Power BI project exploring U.S. crude oil imports and exports using public data from the U.S. Energy Information Administration (EIA).

## Working version

The initial project baseline is v0.4. Open `Oil Mirror v0.4.pbip` in Power BI Desktop. Keep the `.Report` and `.SemanticModel` folders beside it.

Project definitions use PBIR for the report and TMDL for the semantic model. Refresh data and validate report behavior in Power BI Desktop after applying changes.

Power BI local cache and personal editor settings are excluded from source control. Data-source credentials must be configured locally when required.


## Four-page proposal

The `build/four-page-working-report` branch develops Overview, Imports, Exports and Trade Explorer, with repaired navigation and oil-specific Sources & notes. It retains the Jan 2016–Jun 2026 scope and existing source datasets. It is a working build awaiting Desktop validation and joint review before merge.

- [Design choices and measure filter contracts](docs/Four_Page_Design.md)
- [Desktop validation checklist and branch instructions](docs/Desktop_Validation.md)
- [Plain-language Overview walkthrough](docs/Overview_Walkthrough.md)
- [Presentation review and remaining Desktop checks](docs/Presentation_Review.md)
- [Mirror family header, typography and color standard](docs/Mirror_Visual_Standard.md)

Run `python tools/validate_project.py` for structural checks. To verify that source and structural model definitions remain unchanged, add `--baseline <baseline-commit-or-ref>`. This does not run DAX, refresh data or render visuals.
