# GLO 2017–2024: Deeper Reading Notes

**Source:** Rawlins et al. (2026), Earth System Science Data 18, 5143–5165.  
**DOI:** https://doi.org/10.5194/essd-18-5143-2026  
**Supporting dataset:** https://doi.org/10.5281/zenodo.17802333  
**Status:** Literature synthesis; not an independent re-analysis.

## What the paper actually reports

The study covers 59,602 km² of glaciated Nepal and transboundary catchments in India and China. It maps lake outlines from Sentinel-1 and Sentinel-2 between 2017 and 2024.

| Product | Annual lake outlines | Unique lakes |
|---|---:|---:|
| Sentinel-1 | 18,129 | 2,967 |
| Sentinel-2 | 22,294 | 4,150 |
| Spatially merged combined product | 24,925 annual delineations | 4,453 |

All counts are for the paper's study region and the mapped-lake threshold (at least 0.001 km²), not all of Nepal.

Reported F1 scores range from 0.80 to 0.92. Sentinel-2 performed more reliably for smaller lakes in the reported validation. Sentinel-1 contributes useful radar observations where optical imagery is affected by cloud or other limitations.

## Basin findings that matter

- Koshi contains 59% of the Sentinel-1 unique lakes and 61% of Sentinel-2 unique lakes in the study region.
- In Sentinel-2, Koshi's cumulative lake area rose by about 8% from 2017 to 2024; the paper reports a significant trend in lake count and area for Koshi.
- Nine of the ten fastest-expanding lakes in the transboundary study region are in Koshi.
- Lower Barun (Nepal) is reported at 0.0820 ± 0.0132 km²/year; Imja Lake (Nepal) at 0.0551 ± 0.0112 km²/year.
- The combined sensor analysis reports significant lake-area increases in Koshi and Gandaki, but not Karnali.
- At the Nepal national scale, the authors did not detect a statistically significant temporal trend in glacial lake number or cumulative area over 2017–2024.
- Much of the growth signal in the broader study region occurs in the Nepal–China transboundary headwaters of Koshi.

## Critical interpretation

A basin-scale growth signal does not imply that every lake is expanding or that a GLOF is imminent. Area expansion alone is not a complete hazard assessment. Hazard depends on dam type and condition, lake volume and depth, slope and avalanche/landslide exposure, drainage pathways, downstream exposure, and event probability.

The paper identifies several potentially dangerous lakes based on earlier research and context, including Lower Barun, Imja and Lumding. ZERO should not independently label a lake dangerous using area trend alone.

The finding that Nepal as a whole had no statistically significant trend while Koshi basin trends were significant is not contradictory: basin-level signals can be diluted or offset in national aggregation, and the transboundary study region includes parts of China and India.

## ZERO's independent reproduction questions

1. Can we reproduce the paper's Nepal-only counts after clipping the source layers to an official boundary?
2. Can we reproduce the Koshi lake count and area trends using the paper's exact IDs, seasons and area calculations?
3. Do independent datasets (NLCDC, DHM, HydroLAKES and ICIMOD) agree on large and named lakes?
4. Which small lakes below HydroLAKES' 10 ha threshold are present in GLO?
5. Which GLO lakes are absent from NLCDC because the latter inventory is below 3,000 m?
6. Can we identify persistent candidate features outside the GLO study boundary using other sources and satellite imagery?

## Reproduction rules

- Save the exact Zenodo record and file metadata before downloading.
- Keep Sentinel-1, Sentinel-2 and merged products distinct.
- Use the same study years and seasonal definitions as the source.
- Preserve original stable IDs and geometry.
- Use a suitable equal-area projection for area calculations.
- Record missing years and uncertainty; do not interpolate without labeling it.
- Compare results with the paper's supplementary tables before declaring reproduction.
- Keep raw inputs, scripts, processed outputs and logs versioned separately.

## Sources

- Article: https://essd.copernicus.org/articles/18/5143/2026/
- Supporting data DOI: https://doi.org/10.5281/zenodo.17802333
- HydroLAKES product and CC BY 4.0 licence: https://www.hydrosheds.org/products/hydrolakes
- HydroRIVERS product: https://www.hydrosheds.org/products/hydrorivers
