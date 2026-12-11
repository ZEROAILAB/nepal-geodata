#!/usr/bin/env python3
"""Clip a hydrography layer to an authoritative Nepal boundary.
Install: pip install geopandas pyogrio shapely pyproj
Example:
python scripts/clip_to_nepal.py --input data/raw/glo/file.gpkg --layer LAYER \
  --boundary data/raw/nepal_official_boundary.gpkg --output data/processed/nepal.gpkg

The boundary must be authoritative and licensed. Missing CRS is a hard error.
"""
import argparse
from pathlib import Path
import geopandas as gpd

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True, type=Path)
    p.add_argument("--layer", required=True)
    p.add_argument("--boundary", required=True, type=Path)
    p.add_argument("--boundary-layer", default=None)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--output-layer", default="nepal_subset")
    args = p.parse_args()
    if not args.input.exists() or not args.boundary.exists():
        raise SystemExit("Input GeoPackage and official boundary file must both exist.")
    src = gpd.read_file(args.input, layer=args.layer)
    boundary = gpd.read_file(args.boundary, layer=args.boundary_layer) if args.boundary_layer else gpd.read_file(args.boundary)
    if src.crs is None or boundary.crs is None:
        raise SystemExit("Both source and boundary must declare a CRS; do not guess.")
    if boundary.empty:
        raise SystemExit("Boundary layer is empty.")
    boundary = boundary.to_crs(src.crs)
    boundary.geometry = boundary.geometry.make_valid()
    nepal = boundary.geometry.union_all()
    src = src[src.geometry.notna() & ~src.geometry.is_empty].copy()
    src.geometry = src.geometry.make_valid()
    clipped = gpd.clip(src, gpd.GeoDataFrame(geometry=[nepal], crs=src.crs))
    clipped = clipped[~clipped.geometry.is_empty].copy()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    clipped.to_file(args.output, layer=args.output_layer, driver="GPKG")
    print(f"Input features: {len(src)}")
    print(f"Features intersecting Nepal: {len(clipped)}")
    print(f"Output CRS: {clipped.crs}")
    print(f"Output: {args.output}")

if __name__ == "__main__":
    main()