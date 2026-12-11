# GLO Lake Change Detection: Research Protocol 001

**Programme:** ZERO Research Lab × ZERO Nepal Encyclopedia  
**Dataset:** Glacial Lake Observatory (GLO), 2017–2024, version 2  
**Status:** Analysis protocol; bulk download and Nepal-only processing not yet completed

## Why this dataset matters

The 2026 Earth System Science Data paper describes a deep-learning workflow that maps glacial lakes from Sentinel-1 and Sentinel-2 imagery. The study region is 59,602 km² across glaciated Nepal and transboundary catchments in India and China, including Karnali, Gandaki and Koshi basins. It is not a full national inventory of every lake in Nepal.

Reported results:
- Sentinel-1: 18,129 annual lake outlines and 2,967 uniquely identified lakes.
- Sentinel-2: 22,294 annual lake outlines and 4,150 uniquely identified lakes.
- Minimum mapped lake area: 0.001 km² (0.1 ha).
- Reported F1 scores: 0.80–0.92.
- The Koshi basin contains about 61% of the mapped lakes in the study region; nine of the ten fastest-expanding lakes are in Koshi.
- Average annual lake area across the study region is reported at approximately 169 km².

These are study-region results, not Nepal-only counts. Do not present them as the number of lakes in Nepal.

## Sensor and season caveats

The study used different seasonal windows:
- Sentinel-1 annual composites: 1 July–30 August.
- Sentinel-2 observations: May–November.

Water extent varies seasonally, and the sensor methods have different strengths. Sentinel-1 radar is less affected by cloud cover; Sentinel-2 optical data more reliably captures smaller lakes in the reported validation. Directly subtracting a Sentinel-1 area from a Sentinel-2 area can therefore create a false change signal.

For our time-series analysis:
1. Keep Sentinel-1 and Sentinel-2 series separate initially.
2. Compare year-to-year within the same sensor and season definition.
3. Use combined products only where the authors' combined methodology is available and documented.
4. Record observation windows, sensor, processing version, minimum area threshold and uncertainty.
5. Do not interpret a one-year appearance/disappearance as a new or vanished lake without checking cloud, ice, snow, seasonal and classification effects.

## Research questions

1. What are the unique lake counts and mapped lake areas after clipping to Nepal's authoritative national boundary?
2. How do the lake counts and area trajectories differ among the Koshi, Gandaki and Karnali basins?
3. Which individual lake polygons show persistent multi-year expansion beyond expected mapping uncertainty?
4. Which candidate lakes are absent from the NLCDC 2021 inventory because they are above 3,000 m, below its size/definition thresholds, or outside its survey coverage?
5. Which apparent changes are caused by seasonal windows, sensor disagreement, cloud, snow/ice or polygon matching errors?
6. Which candidate changes have downstream exposure or conservation significance and deserve expert review?

## Reproducible processing stages

### Stage A — Acquire and preserve
- Resolve the Zenodo record through its API.
- Save the full record JSON and README.
- Download the Sentinel-2 unique-lakes GeoPackage and Sentinel-1 counterpart.
- Verify the published MD5 checksums.
- Preserve original files unchanged; record file size, checksum, version, download date and rights.

### Stage B — Inspect before clipping
- List GeoPackage layers.
- Record feature counts, CRS, geometry types, field names and extents.
- Read the README and data dictionary.
- Determine whether each record is a unique lake, annual outline, centroid or joined product.
- Inspect date, sensor, lake ID, glacier-fed classification and area fields.

### Stage C — Nepal-only spatial subset
- Use an authoritative, licensed Nepal boundary from the Survey Department / National Geoportal or another official source.
- Preserve the transboundary source dataset.
- Clip a derived working copy to Nepal.
- Keep features crossing the national border and document the clipping rule.
- Never use a rough bounding box as the final national boundary.

### Stage D — Reconciliation
Compare the clipped GLO polygons with:
- NLCDC 2021 inventory (scope limited to lakes below 3,000 m).
- DHM lake survey/bathymetry records.
- HydroLAKES v1 (shoreline polygons for lakes at least 10 ha).
- ICIMOD and relevant national/protected-area inventories.

Use spatial intersection, centroid distance, area similarity and name/identifier evidence. Candidate matches should be reviewed; no automatic match should overwrite source names or IDs.

### Stage E — Change detection
For each stable GLO lake ID and sensor:
- calculate annual area in a suitable equal-area CRS;
- calculate absolute and percentage change;
- calculate linear trend only when enough valid annual observations exist;
- flag gaps and outliers;
- compare sensor-specific trends;
- propagate the dataset's area uncertainty where available;
- rank candidates for manual inspection.

A practical first flag is a multi-year increase larger than the estimated mapping uncertainty, not a single arbitrary percentage threshold. Thresholds must be pre-registered after inspecting the dataset's uncertainty model.

### Stage F — Review and publication
Each candidate gets:
- stable internal ID;
- original GLO ID(s);
- sensor and observation years;
- geometry and area history;
- source and licence;
- uncertainty and caveats;
- review status;
- link to imagery and reviewer notes.

Public labels: candidate, documented, field_verified, expert_reviewed, disputed, rejected. A remote-sensing candidate is not a field-verified discovery.

## First regional priority

Begin with the Koshi basin because the published study reports a high concentration of mapped lakes and nine of the ten fastest-expanding lakes in that basin. This is a prioritization choice for efficient validation, not a decision to exclude the other basins. The national programme still covers all seven provinces and all major basins.

## Relevant data and methods sources

- Rawlins et al. (2026), Earth System Science Data, DOI: 10.5194/essd-18-5143-2026.
- Zenodo GLO v2 record: https://zenodo.org/records/19370146
- NLCDC (2021), Inventory of Lakes in Nepal (Main Report).
- HydroLAKES v1: https://www.hydrosheds.org/products/hydrolakes
- HydroRIVERS v1: https://www.hydrosheds.org/products/hydrorivers
- HydroSHEDS FAQ and product-specific licence guidance: https://www.hydrosheds.org/faq

## Known limits

- GLO covers a glacier-focused Nepal/transboundary region, not every part of Nepal.
- HydroLAKES has a 10 ha minimum lake threshold and is not a complete small-waterbody inventory.
- HydroRIVERS omits streams below its catchment/discharge thresholds.
- Official lake inventory counts and province subtotals need reconciliation.
- A candidate feature may be locally known despite absence from formal datasets.
