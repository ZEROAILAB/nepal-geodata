#!/usr/bin/env python3
"""List and download files from the canonical GLO Zenodo record by DOI.

Install: pip install requests

First run without --file to inspect the exact deposited filenames and checksums:
  python scripts/fetch_glo_dataset.py
Then select a file exactly as listed:
  python scripts/fetch_glo_dataset.py --file EXACT_FILENAME

The script resolves DOI 10.5281/zenodo.17802333 through Zenodo's API.
It does not guess file names or storage URLs. It verifies the checksum
reported by Zenodo before accepting the downloaded file.
"""
import argparse
import hashlib
import json
from pathlib import Path
import requests

DOI = "10.5281/zenodo.17802333"
API = "https://zenodo.org/api/records/17802333"
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/glo"

def digest(path: Path, algorithm: str) -> str:
    h = hashlib.new(algorithm)
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", help="Exact filename from the listed Zenodo record")
    args = parser.parse_args()
    response = requests.get(API, timeout=60)
    response.raise_for_status()
    record = response.json()
    RAW.mkdir(parents=True, exist_ok=True)
    (RAW / "zenodo_record.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
    files = record.get("files", [])
    print(f"DOI: {DOI}")
    print(f"Record title: {record.get('metadata', {}).get('title', 'unknown')}")
    print("Files deposited:")
    for item in files:
        meta = item.get("checksum", "not supplied")
        print(f"- {item.get('key')} | {item.get('size')} bytes | {meta}")
    if not args.file:
        print("\nNo file downloaded. Re-run with --file and an exact filename above.")
        return
    item = next((x for x in files if x.get("key") == args.file), None)
    if item is None:
        raise SystemExit("Exact filename not found in the DOI record.")
    url = item.get("links", {}).get("self") or item.get("links", {}).get("download")
    if not url:
        raise SystemExit("Zenodo did not return a file download URL.")
    dest = RAW / item["key"]
    with requests.get(url, stream=True, timeout=(30, 300)) as r:
        r.raise_for_status()
        with dest.open("wb") as out:
            for chunk in r.iter_content(1024 * 1024):
                if chunk:
                    out.write(chunk)
    expected = item.get("checksum", "")
    if ":" in expected:
        algorithm, expected_value = expected.split(":", 1)
        actual = digest(dest, algorithm)
        if actual.lower() != expected_value.lower():
            dest.unlink(missing_ok=True)
            raise SystemExit(f"Checksum mismatch ({algorithm}); downloaded file removed.")
        print(f"Checksum verified: {algorithm}:{actual}")
    else:
        print("Warning: Zenodo did not provide a checksum; record size and file manually.")
    print(f"Saved: {dest}")

if __name__ == "__main__":
    main()