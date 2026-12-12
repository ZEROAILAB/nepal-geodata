# GeoJSON validation scope

The current library checks common GeoJSON object structure and basic geographic coordinate ranges. It is a syntactic and range validator, not a GIS topology engine or authoritative Nepal boundary dataset.

```mermaid
flowchart LR
  F[UTF-8 GeoJSON file] --> P[JSON parse]
  P --> T[Type dispatch]
  T --> G[Geometry structure]
  G --> C[Finite lon / lat ranges]
  G --> R[Ring closure and minimum positions]
  T --> B[Bounding-box shape and coordinate ranges]
  C --> O[Errors or empty error list]
  R --> O
  B --> O
```

`validate_geojson` accepts Features, FeatureCollections, supported geometry objects, and GeometryCollections. Positions require at least longitude and latitude; extra dimensions are allowed. Polygon rings are checked for at least four positions and equal first/last positions. Bounding boxes are checked for four or six finite values and range-checked endpoint coordinates.

The validator does **not** establish ring orientation, absence of self-intersection, topology validity, coordinate reference system correctness, reprojection, national-boundary membership, positional accuracy, or dataset licensing. Range-valid coordinates can be geographically wrong. Do not infer that a point is in Nepal from a rough rectangle.

## GIS workflow provenance

The research scripts under `scripts/` fetch or inspect upstream geospatial data and summarize/clip derived files. For a reproducible analysis, record the exact upstream release and URL, retrieval date, file checksum, source CRS, target CRS, clipping boundary source and license, software versions, parameters, and processing logs. A derived map is only as authoritative as those inputs and transformations. The plans in `docs/` are not results.
