#!/usr/bin/env python3
"""List and download a file from the GLO Zenodo record by DOI.

Install: pip install requests
First list deposited files:
  python scripts/fetch_glo_v2.py
Then download using an exact listed filename:
  python scripts/fetch_glo_v2.py --file EXACT_FILENAME

The script resolves DOI 10.5281/zenodo.17802333 through Zenodo's API.
It never guesses file names, checksums or storage URLs.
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

def checksum(path, algorithm):
    h = hashlib.new(algorithm)
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", help="Exact filename from Zenodo record")
    args = parser.parse_args()
    response = requests.get(API, timeout=60)
    response.raise_for_status()
    record = response.json()
    RAW.mkdir(parents=True, exist_ok=True)
    (RAW / "zenodo_record.json").write_text(
        json.dumps(record, indent=2), encoding="utf-8"
    )
    files = record.get("files", [])
    print("DOI:", DOI)
    print("Title:", record.get("metadata", {}).get("title", "unknown"))
    for item in files:
        print("-", item.get("key"), "|", item.get("size"), "bytes |",
              item.get("checksum", "checksum not supplied"))
    if not args.file:
        print("\nNo file downloaded. Inspect the list, then rerun with --file.")
        return
    item = next((f for f in files if f.get("key") == args.file), None)
    if item is None:
        raise SystemExit("Exact filename not found in this DOI record.")
    url = item.get("links", {}).get("self") or item.get("links", {}).get("download")
    if not url:
        raise SystemExit("Zenodo API did not return a download URL.")
    destination = RAW / item["key"]
    with requests.get(url, stream=True, timeout=(30, 300)) as r:
        r.raise_for_status()
        with destination.open("wb") as output:
            for chunk in r.iter_content(1024 * 1024):
                if chunk:
                    output.write(chunk)
    expected = item.get("checksum", "")
    if ":" in expected:
        algorithm, expected_value = expected.split(":", 1)
        actual = checksum(destination, algorithm)
        if actual.lower() != expected_value.lower():
            destination.unlink(missing_ok=True)
            raise SystemExit("Checksum mismatch; downloaded file removed.")
        print("Checksum verified:", algorithm, actual)
    else:
        print("WARNING: no checksum supplied by Zenodo; verify file size manually.")
    print("Saved:", destination)

if __name__ == "__main__":
    main()
