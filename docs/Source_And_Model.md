# Oil Mirror — sources, model and refresh

## Source register

| Source | Access and selection | Role and limitation |
|---|---|---|
| U.S. Energy Information Administration, crude-oil imports | `https://api.eia.gov/v2/crude-oil-imports/data/`; monthly; quantity; originType CTY; destinationType PP; retain port keys PP_1–PP_5; Jan 2016–Jun 2026 | Import origin × port district × grade. The port district is where crude enters, not its final refinery. |
| EIA, crude exports by destination | `https://api.eia.gov/v2/petroleum/move/expcp/data/`; monthly; product EPC0; Jan 2016–Jun 2026; retain MBBL; remove duoarea ending -Z00 | Export district × destination. Export-grade detail is unavailable. Destination classes can include territories. |
| EIA metadata facets | `crude-oil-imports/facet/originId/`; `petroleum/move/expcp/facet/duoarea/` | Diagnostic metadata helpers; semantic mappings are derived from the staged data and embedded maps. |
| Project-created geography maps | Embedded `MAP - Country ISO3` and `MAP - Export Country Exceptions` | Curated bridges to a shared key. Names and exceptions need maintenance when EIA categories change. ISO3 is a project harmonization, not an EIA source field. |
| EIA national monthly controls | MCRIMUS1 imports; MCREXUS1 exports; 2026-10-30 release, retrieved 2026-11-14 | Exact source-unit audit controls for Jan 2016, Apr 2020, May/Jun 2026. Independently revised/rounded series require discrepancy review. |

Primary references:

- [EIA API technical documentation](https://www.eia.gov/opendata/documentation.php)
- [EIA import browser](https://www.eia.gov/petroleum/imports/browser/)
- [Export definitions and notes](https://www.eia.gov/dnav/pet/TblDefs/pet_move_expcp_tbldef2.asp)
- [Monthly national import controls](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=MCRIMUS1&f=M)
- [Monthly national export controls](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=MCREXUS1&f=M)
- [EIA copyright and reuse policy](https://www.eia.gov/about/copyrights_reuse.php)

Attribution for the audit references: Source: U.S. Energy Information Administration (EIA), monthly crude-oil trade data, release October 30, 2026. Record the actual data release used for the final refresh separately. Transformations, harmonized labels, measures and presentation are project-created; EIA does not endorse this project. Check reuse terms for any separately supplied non-EIA imagery before distribution. API keys and local caches are not release materials.

## Geographic scope and cross-source comparisons

U.S. reporting geography means the 50 states and District of Columbia (PADDs 1–5). Territory port districts PP_6/PP_7 are excluded from import staging. Territories may remain foreign counterpart destinations under EIA export definitions. EIA company-level import records exclude some estimates included in national aggregates; independently rounded export components can differ from national totals. See [Source_Reconciliation.md](Source_Reconciliation.md) for observed differences and evidence. Do not force the detailed facts to equal national controls by adding unallocated barrels or changing expected reference values.

## Layers and grain

Production `stg_` expressions extract source rows with offset pagination (5,000 rows per page) and types. Helpers prepare maps. Fact partitions retain source codes and merge harmonized geography keys; dimension partitions create the report categories. `_CALCS` provides explicit semantic measures. Source responses are requested reproducibly but are not archived in this Git repository; a later refresh can reflect EIA revisions.

| Table | One row per / important fields |
|---|---|
| Fact Crude Imports | Month × Import Country Key × PADD Key × Crude Grade Key. `Import Volume MBBL`: integer thousand barrels. Foreign Geography Key is added through the import mapping. |
| Fact Crude Exports | Month × Export PADD Code × Export Country Code (equivalently month × duoarea after staging selection). `Export Volume MBBL`: integer thousand barrels. PADD Key and Foreign Geography Key are derived/mapped. |
| Dim Date | One month, Jan 2016–Jun 2026 (126 rows). Month is `yyyy-MM`; Month Start is its first day. Year Month sorts by Month Start; Month Name by Month Number. It is a monthly reporting dimension, not a complete daily calendar. |
| Dim Foreign Geography | Intended one shared Foreign Geography Key per country/territory. Display labels harmonize Korea to South Korea and Turkiye to Türkiye. Import role = origin; export role = destination. |
| Dim PADD | One broad U.S. Petroleum Administration for Defense District (PADD) key. Built from import destination codes; export facts derive the matching key. Five reporting districts do not trace transportation or crude production. |
| Dim Crude Grade | One source grade key and label; filters imports only. Grade describes crude characteristics such as density and sulfur content. |
| _CALCS | Measure container with no analytical fact grain. |

Seven active fact-to-dimension relationships use single-direction dimension filtering with default many-to-one cardinality. There is no direct fact-to-fact relationship and no export-to-grade relationship.

```mermaid
flowchart TD
    D["Month"] --> I["Imports"]
    D --> E["Exports"]
    G["Foreign geography"] --> I
    G --> E
    P["Reporting district"] --> I
    P --> E
    C["Import grade"] --> I
```

Report million-barrel measures divide source thousand barrels by 1,000. Period totals sum selected months; they are not daily rates or average months. Named-member shares intersect the current selection. Top 5 shares rank positive volumes in the selected geography set, resolving ties by stable key. Export report measures and net imports are blank under import-grade filters. Net imports are also blank when either source flow is missing. The original raw export measures remain available for diagnostics and do not implement grade suppression.

## Refresh and update

1. Keep the PBIP entry point and its two folders together. Open in Power BI Desktop with PBIP/PBIR support.
2. Configure `https://api.eia.gov` with Web API credentials when prompted; use your own EIA key. Queries use `ApiKeyName = "api_key"`; do not hard-code keys or commit credentials.
3. Refresh using the restored pre-candidate definitions. Embedded guards were rolled back after a Desktop Formula.Firewall failure. Received API counts versus reported totals and mapping row/volume preservation remain separate source-QA checks; successful refresh alone does not prove these.
4. Run `tools/Release_Audit.dax` against the refreshed model. Record the actual refresh time and results in the validation log. Latest Loaded Month cards show observation coverage, not refresh time.
5. Save and reopen to check the project. Only after acceptance export the final PBIX and capture report screenshots.

Refreshing **does not advance** the fixed June 2026 end date. Historical expansion is a later change: update both production staging bounds and the monthly date dimension together, then update documentation, audit coverage expectations and compatible control totals. Do not use the exploratory TEST latest-month queries as the production window.

## Limitations and maintenance

The first release represents external crude trade. It excludes domestic production, refinery processing, internal movements, prices and causal explanations. Import port districts and export districts describe different reporting roles. Net trade is not domestic crude supply. Selected date bounds do not prove source completeness. Detail sums and separately published totals may differ through rounding/revisions. Source name changes can invalidate mapping assumptions; the separate audit checks loaded-model keys and grain. API completeness and pre/post-mapping preservation still need source-QA evidence. The initial candidate's refresh guards were rolled back after a Formula.Firewall failure.

The same monthly dimension, separate-fact/shared-dimension model, explicit unit conversions, selection-aware share measures, import-only grade safeguard and explicit mapping-preservation validation are reusable Mirror patterns.
