#!/usr/bin/env python3
"""Fetch a selected Glacial Lake Observatory GeoPackage from Zenodo record 19370146.

Requires: pip install requests
The script resolves the file URL from Zenodo's record API rather than guessing
storage URLs, saves the record metadata, and verifies the published MD5.
"""
import hashlib, json
from pathlib import Path
import requests

RECORD_ID = "19370146"
TARGET = "S2_20172024_NTB_GLOID_UniqueLakes_v1.02.gpkg"
EXPECTED_MD5 = "24e0e2c4285adec641a9b3725255433a"
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"
RAW.mkdir(parents=True, exist_ok=True)

api = f"https://zenodo.org/api/records/{RECORD_ID}"
response = requests.get(api, timeout=60)
response.raise_for_status()
record = response.json()
(RAW / "zenodo_glo_record_19370146.json").write_text(
    json.dumps(record, indent=2), encoding="utf-8"
)
entry = next((f for f in record.get("files", []) if f.get("key") == TARGET), None)
if entry is None:
    raise SystemExit(f"File {TARGET!r} not found in Zenodo record {RECORD_ID}")
url = entry.get("links", {}).get("self") or entry.get("links", {}).get("download")
if not url:
    raise SystemExit("Zenodo API did not provide a file download URL")
dest = RAW / TARGET
with requests.get(url, stream=True, timeout=(30, 300)) as r:
    r.raise_for_status()
    with dest.open("wb") as f:
        for chunk in r.iter_content(chunk_size=1024 * 1024):
            if chunk:
                f.write(chunk)
md5 = hashlib.md5(dest.read_bytes()).hexdigest()
if md5 != EXPECTED_MD5:
    dest.unlink(missing_ok=True)
    raise SystemExit(f"MD5 mismatch: expected {EXPECTED_MD5}, got {md5}; file removed")
print(f"Downloaded and checksum-verified: {dest}")
print(f"MD5: {md5}")
print("Next: inspect README, CRS, fields and geographic coverage before any Nepal clip.")
