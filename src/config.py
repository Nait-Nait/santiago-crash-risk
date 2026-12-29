"""Paths and parameters shared by the notebooks."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_DATA = ROOT / "data" / "raw"
PROCESSED_DATA = ROOT / "data" / "processed"
MODELS = ROOT / "models"
REPORTS = ROOT / "reports"
FIGURES = REPORTS / "figures"

SEED = 42

# Study area. The same limits apply to crashes and control points.
LAT_MIN, LAT_MAX = -33.65, -33.30
LON_MIN, LON_MAX = -70.80, -70.45

CONASET_URL = (
    "https://services3.arcgis.com/vaJl1B5HEzZj7154/arcgis/rest/services/"
    "siniestros_2/FeatureServer/0"
)
OVERTURE_CATALOG_URL = "https://stac.overturemaps.org/catalog.json"
ROAD_CLASSES = ("motorway", "primary", "secondary", "tertiary")

POINTS_PER_SEGMENT = 7
EXCLUSION_DISTANCE_M = 100
EARTH_RADIUS_M = 6_371_000

# H3 resolution: 9 for the exploratory analysis, 7 to separate zones in validation.
HEXAGON_RESOLUTION = 9
ZONE_RESOLUTION = 7
