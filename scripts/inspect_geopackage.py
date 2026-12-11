#!/usr/bin/env python3
"""Inspect GeoPackage layers before spatial processing.
Install: pip install geopandas pyogrio
Usage: python scripts/inspect_geopackage.py path/to/data.gpkg
"""
import argparse, json
from pathlib import Path
import geopandas as gpd
import pyogrio

def main():
    p = argparse.ArgumentParser()
    p.add_argument("path", type=Path)
    p.add_argument("--sample", type=int, default=3)
    args = p.parse_args()
    if not args.path.exists():
        raise SystemExit(f"Input not found: {args.path}")
    report = {"file": str(args.path), "layers": []}
    for row in pyogrio.list_layers(args.path):
        layer = str(row[0])
        gdf = gpd.read_file(args.path, layer=layer)
        entry = {"layer": layer, "feature_count": int(len(gdf)),
                 "crs": str(gdf.crs) if gdf.crs else None,
                 "geometry_types": sorted(str(x) for x in gdf.geometry.geom_type.dropna().unique()),
                 "bounds": [float(x) for x in gdf.total_bounds] if len(gdf) else None,
                 "columns": [str(c) for c in gdf.columns],
                 "sample": gdf.drop(columns="geometry").head(args.sample).to_dict(orient="records")}
        report["layers"].append(entry)
    print(json.dumps(report, ensure_ascii=False, indent=2, default=str))

if __name__ == "__main__":
    main()