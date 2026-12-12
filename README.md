<div align="center">

  <img src="https://raw.githubusercontent.com/ZEROAILAB/ZEROAILAB/main/zero-ai-lab.svg" alt="ZERO AI Lab" width="360"/>

  <h1>Nepal Geodata</h1>
  <p><strong>Open geospatial validation tools and reproducible GIS workflows for Nepal</strong></p>
  <p>
    <a href="https://github.com/ZEROAILAB"><img src="https://img.shields.io/badge/ZERO%20AI%20LAB-RESEARCH-0E7490?style=for-the-badge" alt="ZERO AI Lab"/></a>
    <img src="https://img.shields.io/badge/category-Geospatial%20Data-334155?style=for-the-badge" alt="Geospatial Data"/>
    <img src="https://img.shields.io/badge/status-early%20development-64748B?style=for-the-badge" alt="early development"/>
  </p>
  <p><a href="https://github.com/ZEROAILAB">Organization</a> · <a href="https://github.com/ZEROAILAB/nepal-geodata">Repository</a></p>

</div>

---

Open geospatial validation tools and reproducible GIS workflows for Nepal.

**Version:** 0.1.0  
**Status:** Early development  
**Maintained by:** ZERO AI Lab

## First release

- GeoJSON structure validation
- Longitude and latitude range checks
- Point, line, polygon and collection support
- Feature and FeatureCollection validation
- Bounding-box format checks
- Python API and command-line interface

## Installation

    git clone https://github.com/ZEROAILAB/nepal-geodata.git
    cd nepal-geodata
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -e .

## Command-line usage

    nepal-geodata examples/kathmandu-point.geojson

Exit codes: 0 means valid, 1 means validation errors, and 2 means file or input errors.

## Python API

    from nepal_geodata import validate_geojson, load_geojson

    data = load_geojson("examples/kathmandu-point.geojson")
    errors = validate_geojson(data)

    if not errors:
        print("GeoJSON structure is valid")
    else:
        for error in errors:
            print(error)

## Coordinate convention

This project validates GeoJSON geographic coordinates in longitude, latitude order, with longitude in [-180, 180] and latitude in [-90, 90].

## Validation scope

This release checks common GeoJSON structure, coordinate types and geographic coordinate ranges. It does not perform full topology validation, polygon self-intersection checks, coordinate reprojection, or authoritative national-boundary checks.

A coordinate falling within a rough Nepal bounding rectangle does not prove that it lies inside Nepal. National and administrative boundary checks will be added only with traceable, appropriately licensed boundary datasets.

See [validation architecture](docs/validation-architecture.md) for the exact checks and a reproducibility record for GIS workflows.

## Dataset provenance

Every future dataset should record:

- Publisher and source URL
- License and redistribution conditions
- Download or publication date
- Coordinate reference system
- Administrative level and feature definitions
- Processing history and known limitations

Do not present conceptual routes or unverified map alignments as official geographic data.

## Tests

    python -m unittest discover -s tests -v

## Roadmap

- [x] Initial GeoJSON validator
- [x] Coordinate range checks
- [x] Python API and CLI
- [ ] Versioned Nepal administrative boundary catalogue
- [ ] Data provenance manifest format
- [ ] Coordinate transformation extensions
- [ ] Reproducible GIS processing examples
- [ ] Quality checks for roads, rivers and settlements

## Contributing

Contributions are welcome. Please include sample data, tests, source attribution and license information.

## License

MIT License. See LICENSE.
