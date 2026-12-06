"""Command-line GeoJSON validator."""

import argparse
import json
import sys

from .validator import validate_geojson, load_geojson, feature_count


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Validate GeoJSON structure and geographic coordinates."
    )
    parser.add_argument("file", help="Path to a GeoJSON file")
    args = parser.parse_args(argv)

    try:
        data = load_geojson(args.file)
    except (OSError, json.JSONDecodeError) as exc:
        print("Error: {}".format(exc), file=sys.stderr)
        return 2

    errors = validate_geojson(data)

    report = {
        "valid": not errors,
        "features": feature_count(data),
        "errors": errors,
    }

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
