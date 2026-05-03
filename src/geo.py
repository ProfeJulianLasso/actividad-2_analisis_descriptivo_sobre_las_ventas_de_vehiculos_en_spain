"""Carga del GeoJSON de provincias de España y normalización de nombres
para que el merge con el dataset analítico sea total.

Fuente del GeoJSON: codeforgermany/click_that_hood (CC0).
Origen geográfico: Instituto Geográfico Nacional (IGN) de España vía
Carto / OpenStreetMap.
"""

import json
from copy import deepcopy
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
GEOJSON_PATH = DATA_DIR / "spain_provinces.geojson"


def _normalize_province_name(name: str) -> str:
    return name.replace(" De ", " de ").replace(" La ", " la ")


def load_provinces_geojson() -> dict[str, Any]:
    """Carga el GeoJSON y normaliza el campo `properties.name` para que
    coincida con la columna `Province` del dataset analítico ya limpio."""
    with GEOJSON_PATH.open(encoding="utf-8") as fh:
        geo = json.load(fh)
    geo = deepcopy(geo)
    for feature in geo["features"]:
        original = feature["properties"].get("name", "")
        feature["properties"]["name"] = _normalize_province_name(original)
    return geo
