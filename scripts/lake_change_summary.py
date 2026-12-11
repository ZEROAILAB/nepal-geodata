#!/usr/bin/env python3
"""Summarize annual lake-area change by stable lake ID within one sensor product.

Install: pip install geopandas pyogrio pandas numpy
Example:
python scripts/lake_change_summary.py --input data/processed/glo_nepal.gpkg \
  --layer lakes --id-field GLO_ID --year-field year \
  --output data/processed/lake_change_summary.csv

If --area-field is omitted, geometry area is calculated after reprojection
to EPSG:6933 (global equal-area). Verify this CRS is suitable for the region
and dataset scale before scientific publication.
This is a descriptive screening tool, not a hazard forecast or discovery test.
"""
import argparse
from pathlib import Path
import geopandas as gpd
import numpy as np
import pandas as pd

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",required=True,type=Path)
    p.add_argument("--layer",required=True)
    p.add_argument("--id-field",required=True)
    p.add_argument("--year-field",required=True)
    p.add_argument("--area-field",default=None,help="Area field in km2; if omitted compute from geometry")
    p.add_argument("--output",required=True,type=Path)
    p.add_argument("--min-years",type=int,default=4)
    a=p.parse_args()
    gdf=gpd.read_file(a.input,layer=a.layer)
    for col in [a.id_field,a.year_field]:
        if col not in gdf.columns: raise SystemExit(f"Missing required field: {col}")
    gdf=gdf[gdf[a.id_field].notna() & gdf[a.year_field].notna()].copy()
    gdf["year_numeric"]=pd.to_numeric(gdf[a.year_field],errors="coerce")
    gdf=gdf[gdf["year_numeric"].notna()].copy()
    if a.area_field:
        if a.area_field not in gdf.columns: raise SystemExit(f"Missing area field: {a.area_field}")
        gdf["area_km2"]=pd.to_numeric(gdf[a.area_field],errors="coerce")
    else:
        if gdf.crs is None: raise SystemExit("Input CRS missing; cannot calculate area.")
        projected=gdf.to_crs("EPSG:6933")
        gdf["area_km2"]=projected.geometry.area.to_numpy()/1_000_000
    gdf=gdf[gdf["area_km2"].notna() & (gdf["area_km2"]>0)]
    annual=(gdf.groupby([a.id_field,"year_numeric"],as_index=False)["area_km2"]
            .sum().sort_values([a.id_field,"year_numeric"]))
    rows=[]
    for lake_id, group in annual.groupby(a.id_field):
        group=group.sort_values("year_numeric")
        years=group["year_numeric"].to_numpy(dtype=float)
        areas=group["area_km2"].to_numpy(dtype=float)
        slope=float(np.polyfit(years,areas,1)[0]) if len(group)>=2 else None
        rows.append({
            "lake_id":str(lake_id),
            "observed_years":int(len(group)),
            "first_year":int(years[0]),
            "last_year":int(years[-1]),
            "first_area_km2":float(areas[0]),
            "last_area_km2":float(areas[-1]),
            "net_change_km2":float(areas[-1]-areas[0]),
            "net_change_pct":float((areas[-1]/areas[0]-1)*100) if areas[0]>0 else None,
            "linear_slope_km2_per_year":slope,
            "eligible_for_review":bool(len(group)>=a.min_years)
        })
    out=pd.DataFrame(rows)
    if not out.empty: out=out.sort_values("linear_slope_km2_per_year",ascending=False)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    out.to_csv(a.output,index=False)
    print(f"Features read: {len(gdf)}")
    print(f"Lake IDs summarized: {len(out)}")
    print(f"Eligible for multi-year review (>= {a.min_years} observations): {int(out['eligible_for_review'].sum()) if not out.empty else 0}")
    print(f"Output: {a.output}")
    print("Caution: use one sensor/season per run; review uncertainty and matching before interpretation.")

if __name__=="__main__": main()
