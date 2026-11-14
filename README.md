# Oil Mirror — U.S. Crude Oil Trade

A monthly analytical reference showing where foreign crude entering the United States comes from, where U.S. crude exports go, and how those flows change over time. Built in Power BI from public U.S. Energy Information Administration data.

**Status: v1.0 release candidate 1, awaiting final Desktop acceptance.** Four analytical pages: Overview, Imports, Exports and Trade Explorer. Fixed observation window: Jan 2016–Jun 2026. Sources & Notes explains definitions and limitations; internal QA pages are hidden in reading view.

Open `Oil Mirror v0.4.pbip` with its `.Report` and `.SemanticModel` folders beside it. The existing filename is retained for compatibility. Local data caches, personal settings and credentials are excluded. Configure your own EIA Web API key when required.

- [Finish the candidate: one consolidated acceptance session](docs/Release_Candidate.md)
- [Sources, methodology, dictionary, model diagram and refresh](docs/Source_And_Model.md)
- [Design and measure contracts](docs/Four_Page_Design.md)
- [Validation evidence and remaining gates](docs/Validation_Log.md)
- [Understanding Overview](docs/Overview_Walkthrough.md)
- [Mirror visual standard](docs/Mirror_Visual_Standard.md)

`python tools/validate_project.py` checks project structure. `tools/Release_Audit.dax` runs 47 checks against the loaded model in Desktop DAX Query View. Static checks do not execute M/DAX or render Power BI visuals. No merge, publication or final release is implied by candidate preparation.
