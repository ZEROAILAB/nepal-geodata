# Nepal Hydrography Discovery Programme

**Programme:** ZERO Nepal Encyclopedia × ZERO Research Lab  
**Workstream:** Lakes, rivers, streams, springs, wetlands, waterfalls and glacier-related water bodies  
**Status:** Research design / initial source audit  
**Started:** 2026-12-11

## Objective

Build a traceable, updateable national hydrography catalogue. Reconcile existing inventories, identify coverage and currency gaps, detect candidate features and changes from satellite data, and prioritize field verification.

The goal is not to claim that every unmapped water-shaped feature is a new lake or river. A candidate becomes a verified record only after appropriate evidence and review.

## First source register

| Source | What it can contribute | Initial use | Caution |
|---|---|---|---|
| National Lake Conservation Development Committee (NLCDC) | National lake inventory and district annexes | Baseline lake records and names | Inspect definitions, dates, completeness and reuse terms |
| Department of Hydrology and Meteorology (DHM) | Lake/reservoir records and bathymetry | Depth, area, elevation and survey metadata | Measurements exist only for surveyed lakes; retain survey year |
| Glacial Lake Observatory (GLO), 2017–2024 | Satellite-derived annual lake outlines | Change detection and candidate review | Includes transboundary catchments; clip only with an authoritative boundary |
| HydroSHEDS | HydroRIVERS, HydroLAKES, HydroBASINS | Regional hydrography baseline | Global products have scale and omission limits |
| ICIMOD / HKH data portal | Regional water bodies, river networks and hazard layers | Mountain-region context | Coverage and licences vary by dataset |
| National Geoportal / Survey Department | Authoritative national geospatial layers and metadata | Administrative boundaries and national map reference | Some data require login, payment or permission |

## Initial research questions

1. Where do national, global and satellite-derived lake inventories disagree?
2. Which districts, elevation bands and ecological zones have the weakest survey coverage?
3. Which water bodies show persistent expansion, contraction, seasonal appearance or disappearance?
4. Which river segments and headwater streams are missing or geometrically inconsistent across datasets?
5. Which candidate features can be prioritized for local knowledge checks and field verification?
6. Which datasets are current, legally reusable and sufficiently accurate for public mapping?

## Workflow

1. **Acquire:** Download only datasets whose terms permit the intended use. Preserve original files unchanged.
2. **Register:** Record publisher, title, source URL, version, date, licence, CRS, scale/resolution, geographic coverage and checksum.
3. **Normalize:** Transform working copies to a documented CRS; preserve original coordinates and source identifiers.
4. **Reconcile:** Match names, geometry and identifiers; retain disagreements rather than silently choosing one source.
5. **Detect:** Compare lake outlines and river networks across time and sources. Record algorithm, thresholds and imagery dates.
6. **Triage:** Rank candidates by evidence strength, persistence, source agreement, ecological importance and field accessibility.
7. **Verify:** Seek local names and testimony with consent; arrange field observation or expert review where appropriate.
8. **Publish:** Release records with provenance, uncertainty, rights status and a clear verification label.

## Verification vocabulary

- **candidate:** algorithmic or documentary lead; not confirmed.
- **documented:** appears in a traceable source.
- **field_verified:** directly observed with a recorded method and date.
- **expert_reviewed:** reviewed by a relevant qualified specialist.
- **disputed:** credible sources disagree.
- **rejected:** investigated and not supported.
- **retired:** feature no longer exists or record has been superseded.

Never use “newly discovered” as a default status. A feature may be new to our database but long known to local communities.

## Minimum record fields

See the versioned schema at schemas/hydro_feature.schema.json. Each feature should have a stable ID, type, names and name provenance, geometry, CRS, positional accuracy, administrative location, observation date, source records, rights status, verification status, limitations and revision history.

## First deliverables

- [ ] Download and inventory the NLCDC final lake inventory and annexes.
- [ ] Extract DHM lake/reservoir table and bathymetry metadata.
- [ ] Obtain GLO 2017–2024 data and inspect its Nepal coverage.
- [ ] Identify HydroSHEDS product versions, coverage and licences.
- [ ] Obtain a licensed authoritative Nepal boundary for clipping and validation.
- [ ] Build source-to-source comparison tables.
- [ ] Produce a first coverage-gap map with uncertainty clearly displayed.
- [ ] Select one pilot basin for detailed review and possible field verification.

## Research safeguards

- Do not publish sensitive locations of endangered species, sacred sites or vulnerable water sources without review.
- Do not infer official names from machine translation.
- Do not treat OpenStreetMap, satellite imagery or a global model as authoritative ground truth.
- Preserve community names and alternate spellings with attribution and consent.
- Do not redistribute restricted government or third-party datasets.
- Keep raw data, processed data, scripts and outputs separately versioned.

## Expected first pilot

A reproducible **Nepal Lake Inventory Reconciliation**: a source-by-source comparison of NLCDC, DHM, GLO and HydroSHEDS records, including matches, unmatched records, geometry differences, temporal differences and licensing gaps. The pilot should produce a review queue, not an unsupported count of “undiscovered lakes.”
