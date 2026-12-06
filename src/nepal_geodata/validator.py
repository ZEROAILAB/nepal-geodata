"""GeoJSON validation for RFC 7946 geographic data."""

import json
import math


def _is_number(value):
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )


def _validate_position(position, path, errors):
    if not isinstance(position, list) or len(position) < 2:
        errors.append("{}: position needs at least longitude and latitude".format(path))
        return

    if not all(_is_number(value) for value in position):
        errors.append("{}: coordinates must be finite numbers".format(path))
        return

    longitude, latitude = position[0], position[1]

    if not -180 <= longitude <= 180:
        errors.append("{}: longitude must be between -180 and 180".format(path))

    if not -90 <= latitude <= 90:
        errors.append("{}: latitude must be between -90 and 90".format(path))


def _validate_line(coordinates, path, errors):
    if not isinstance(coordinates, list):
        errors.append("{}: LineString coordinates must be an array".format(path))
        return

    if coordinates and len(coordinates) < 2:
        errors.append("{}: LineString needs at least two positions".format(path))

    for index, position in enumerate(coordinates):
        _validate_position(position, "{}[{}]".format(path, index), errors)


def _validate_polygon(coordinates, path, errors):
    if not isinstance(coordinates, list):
        errors.append("{}: Polygon coordinates must be an array".format(path))
        return

    for ring_index, ring in enumerate(coordinates):
        ring_path = "{}[{}]".format(path, ring_index)

        if not isinstance(ring, list):
            errors.append("{}: linear ring must be an array".format(ring_path))
            continue

        if len(ring) < 4:
            errors.append("{}: linear ring needs at least four positions".format(ring_path))

        for index, position in enumerate(ring):
            _validate_position(
                position, "{}[{}]".format(ring_path, index), errors
            )

        if len(ring) >= 4 and ring[0] != ring[-1]:
            errors.append("{}: linear ring must be closed".format(ring_path))


def _validate_geometry(geometry, path, errors):
    if not isinstance(geometry, dict):
        errors.append("{}: geometry must be an object".format(path))
        return

    geometry_type = geometry.get("type")
    coordinates = geometry.get("coordinates")

    if geometry_type == "GeometryCollection":
        geometries = geometry.get("geometries")

        if not isinstance(geometries, list):
            errors.append("{}: geometries must be an array".format(path))
            return

        for index, item in enumerate(geometries):
            _validate_geometry(
                item, "{}.geometries[{}]".format(path, index), errors
            )
        return

    if geometry_type == "Point":
        if coordinates == []:
            return
        _validate_position(coordinates, path + ".coordinates", errors)

    elif geometry_type == "MultiPoint":
        if not isinstance(coordinates, list):
            errors.append("{}: MultiPoint coordinates must be an array".format(path))
            return
        for index, position in enumerate(coordinates):
            _validate_position(
                position, "{}.coordinates[{}]".format(path, index), errors
            )

    elif geometry_type == "LineString":
        _validate_line(coordinates, path + ".coordinates", errors)

    elif geometry_type == "MultiLineString":
        if not isinstance(coordinates, list):
            errors.append("{}: MultiLineString coordinates must be an array".format(path))
            return
        for index, line in enumerate(coordinates):
            _validate_line(
                line, "{}.coordinates[{}]".format(path, index), errors
            )

    elif geometry_type == "Polygon":
        _validate_polygon(coordinates, path + ".coordinates", errors)

    elif geometry_type == "MultiPolygon":
        if not isinstance(coordinates, list):
            errors.append("{}: MultiPolygon coordinates must be an array".format(path))
            return
        for index, polygon in enumerate(coordinates):
            _validate_polygon(
                polygon, "{}.coordinates[{}]".format(path, index), errors
            )

    else:
        errors.append("{}: unsupported geometry type {!r}".format(path, geometry_type))


def _validate_bbox(bbox, path, errors):
    if not isinstance(bbox, list) or len(bbox) not in (4, 6):
        errors.append("{}: bbox must contain four or six numbers".format(path))
        return

    if not all(_is_number(value) for value in bbox):
        errors.append("{}: bbox values must be finite numbers".format(path))
        return

    dimensions = len(bbox) // 2

    if not -180 <= bbox[0] <= 180:
        errors.append("{}: bbox longitude is outside valid range".format(path))

    if not -90 <= bbox[1] <= 90:
        errors.append("{}: bbox latitude is outside valid range".format(path))

    if not -180 <= bbox[dimensions] <= 180:
        errors.append("{}: bbox longitude is outside valid range".format(path))

    if not -90 <= bbox[dimensions + 1] <= 90:
        errors.append("{}: bbox latitude is outside valid range".format(path))


def _validate_feature(feature, path, errors):
    if not isinstance(feature, dict) or feature.get("type") != "Feature":
        errors.append("{}: expected a Feature object".format(path))
        return

    geometry = feature.get("geometry")
    if geometry is not None:
        _validate_geometry(geometry, path + ".geometry", errors)

    properties = feature.get("properties")
    if properties is not None and not isinstance(properties, dict):
        errors.append("{}: properties must be an object or null".format(path))

    if "id" in feature:
        identifier = feature["id"]
        if not isinstance(identifier, str) and not _is_number(identifier):
            errors.append("{}: id must be a string or finite number".format(path))

    if "bbox" in feature:
        _validate_bbox(feature["bbox"], path + ".bbox", errors)


def validate_geojson(data):
    """Return validation errors for a GeoJSON object.

    An empty list means the supported structure passed validation.
    This validates structure and coordinate ranges, not full topology.
    """
    errors = []

    if not isinstance(data, dict):
        return ["GeoJSON document must be an object"]

    document_type = data.get("type")

    if document_type == "Feature":
        _validate_feature(data, "$", errors)

    elif document_type == "FeatureCollection":
        features = data.get("features")

        if not isinstance(features, list):
            errors.append("$.features: must be an array")
        else:
            for index, feature in enumerate(features):
                _validate_feature(
                    feature, "$.features[{}]".format(index), errors
                )

    elif document_type in (
        "Point", "MultiPoint", "LineString", "MultiLineString",
        "Polygon", "MultiPolygon", "GeometryCollection",
    ):
        _validate_geometry(data, "$", errors)

    else:
        errors.append("Unsupported top-level GeoJSON type: {!r}".format(document_type))

    if "bbox" in data:
        _validate_bbox(data["bbox"], "$.bbox", errors)

    return errors


def load_geojson(path):
    """Load a GeoJSON document from a UTF-8 file."""
    with open(path, "r", encoding="utf-8") as stream:
        return json.load(stream)


def feature_count(data):
    """Return the number of features in a Feature or FeatureCollection."""
    if not isinstance(data, dict):
        return 0

    if data.get("type") == "Feature":
        return 1

    if data.get("type") == "FeatureCollection":
        features = data.get("features")
        return len(features) if isinstance(features, list) else 0

    return 0
