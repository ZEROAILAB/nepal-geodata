import json
import os
import tempfile
import unittest

from nepal_geodata import validate_geojson, feature_count, load_geojson


class TestGeoJSONValidation(unittest.TestCase):

    def test_valid_point(self):
        data = {
            "type": "Point",
            "coordinates": [85.324, 27.7172],
        }
        self.assertEqual(validate_geojson(data), [])

    def test_valid_feature_collection(self):
        data = {
            "type": "FeatureCollection",
            "features": [
                {
                    "type": "Feature",
                    "geometry": {
                        "type": "Point",
                        "coordinates": [85.324, 27.7172],
                    },
                    "properties": {"name": "Kathmandu"},
                }
            ],
        }
        self.assertEqual(validate_geojson(data), [])
        self.assertEqual(feature_count(data), 1)

    def test_rejects_invalid_longitude(self):
        data = {"type": "Point", "coordinates": [220, 27]}
        self.assertTrue(validate_geojson(data))

    def test_rejects_invalid_latitude(self):
        data = {"type": "Point", "coordinates": [85, 100]}
        self.assertTrue(validate_geojson(data))

    def test_rejects_short_position(self):
        data = {"type": "Point", "coordinates": [85]}
        self.assertTrue(validate_geojson(data))

    def test_rejects_boolean_coordinate(self):
        data = {"type": "Point", "coordinates": [True, 27]}
        self.assertTrue(validate_geojson(data))

    def test_rejects_non_finite_coordinate(self):
        data = {"type": "Point", "coordinates": [float("nan"), 27]}
        self.assertTrue(validate_geojson(data))

    def test_rejects_short_linestring(self):
        data = {"type": "LineString", "coordinates": [[85, 27]]}
        self.assertTrue(validate_geojson(data))

    def test_rejects_unclosed_polygon(self):
        data = {
            "type": "Polygon",
            "coordinates": [[
                [85, 27], [86, 27], [86, 28], [85, 28]
            ]],
        }
        self.assertTrue(validate_geojson(data))

    def test_accepts_closed_polygon(self):
        data = {
            "type": "Polygon",
            "coordinates": [[
                [85, 27], [86, 27], [86, 28],
                [85, 28], [85, 27]
            ]],
        }
        self.assertEqual(validate_geojson(data), [])

    def test_accepts_null_feature_geometry(self):
        data = {
            "type": "Feature",
            "geometry": None,
            "properties": {"name": "Unlocated record"},
        }
        self.assertEqual(validate_geojson(data), [])

    def test_rejects_invalid_properties(self):
        data = {
            "type": "Feature",
            "geometry": None,
            "properties": ["not", "an", "object"],
        }
        self.assertTrue(validate_geojson(data))

    def test_rejects_unknown_geometry(self):
        data = {"type": "Circle", "coordinates": [85, 27]}
        self.assertTrue(validate_geojson(data))

    def test_rejects_invalid_bbox(self):
        data = {"type": "Point", "coordinates": [85, 27], "bbox": [1, 2]}
        self.assertTrue(validate_geojson(data))

    def test_geometry_collection(self):
        data = {
            "type": "GeometryCollection",
            "geometries": [
                {"type": "Point", "coordinates": [85, 27]}
            ],
        }
        self.assertEqual(validate_geojson(data), [])

    def test_non_object_document(self):
        self.assertTrue(validate_geojson(["not", "geojson"]))


class TestGeoJSONFileLoading(unittest.TestCase):

    def test_load_file(self):
        data = {"type": "Point", "coordinates": [85, 27]}

        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".geojson", delete=False
        ) as stream:
            json.dump(data, stream)
            path = stream.name

        try:
            loaded = load_geojson(path)
            self.assertEqual(loaded, data)
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
