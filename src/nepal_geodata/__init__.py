"""Open geospatial utilities for Nepal."""

from .validator import validate_geojson, load_geojson, feature_count

__version__ = "0.1.0"

__all__ = ["validate_geojson", "load_geojson", "feature_count"]
