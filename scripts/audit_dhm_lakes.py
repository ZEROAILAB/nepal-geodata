#!/usr/bin/env python3
"""Reproducible first-pass audit of the DHM public lake bathymetry table.
The Nepal bounding rectangle is only a screening heuristic, NOT an official boundary test.
"""
import csv, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/raw/dhm_lake_bathymetry_2026-12-11.csv"
OUT = ROOT / "data/processed/dhm_lake_coordinate_audit.json"
NEPAL_BBOX = {"min_lat": 26.3, "max_lat": 30.5, "min_lon": 80.0, "max_lon": 88.3}
rows = []
with SOURCE.open(newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        lat, lon = float(row["latitude"]), float(row["longitude"])
        inside = NEPAL_BBOX["min_lat"] <= lat <= NEPAL_BBOX["max_lat"] and NEPAL_BBOX["min_lon"] <= lon <= NEPAL_BBOX["max_lon"]
        row["latitude"], row["longitude"] = lat, lon
        row["screening_result"] = "within_broad_nepal_bbox" if inside else "outside_broad_nepal_bbox_review_required"
        rows.append(row)
flagged = [r for r in rows if r["screening_result"] != "within_broad_nepal_bbox"]
result = {"dataset": "DHM public bathymetry table transcribed from source page", "source_url": "https://dhm.gov.np/hydrology/lakes-and-reservoirs", "accessed_date": "2026-12-11", "record_count": len(rows), "screening_method": "Broad rectangular coordinate screen; not a national boundary polygon test", "screening_bbox": NEPAL_BBOX, "flagged_count": len(flagged), "flagged_records": [{"name": r["name"], "latitude": r["latitude"], "longitude": r["longitude"], "result": r["screening_result"]} for r in flagged], "limitations": ["Rows were transcribed from the public HTML table; verify against the source before operational use.", "A rectangular screen is not an authoritative Nepal boundary check.", "Flagged coordinates are data-quality leads, not corrected values.", "This table contains bathymetry observations, not a complete national lake inventory."]}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, ensure_ascii=False, indent=2))
