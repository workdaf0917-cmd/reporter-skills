#!/usr/bin/env python3
"""
Spatial query engine for water source development assessment.
Checks TWD97 coordinates against environmental constraint layers and active fault proximity.
Returns JSON for the agent to interpret.

Usage: python query_gis.py <TWD97_X> <TWD97_Y>
Example: python query_gis.py 217500 2658000
"""

import sys
import json
import os

try:
    import geopandas as gpd
    from shapely.geometry import Point
    from pyproj import Transformer
    HAS_GIS_LIB = True
except ImportError:
    HAS_GIS_LIB = False

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
GIS_DIR = os.path.join(os.path.dirname(SCRIPT_DIR), "gis_data")
CONSTRAINTS_PATH = os.path.join(GIS_DIR, "constraints.gpkg")
FAULTS_PATH = os.path.join(GIS_DIR, "faults.gpkg")


def check_constraints(x_in, y_in):
    """
    Perform spatial analysis on given TWD97 coordinates.

    Returns a JSON-serializable dict with:
      - status: "success" or "error"
      - mode: "gis_analysis" or "inference_fallback"
      - constraints: list of overlapping constraint layer names
      - fault_risk: "High (Forbidden)" / "Medium (Investigation Required)" / "Low" / "Unknown"
      - nearest_fault_distance_m: float or None
      - converted_coords: {lon, lat} in WGS84
      - note: error description if applicable
    """
    result = {
        "status": "success",
        "mode": "gis_analysis",
        "constraints": [],
        "fault_risk": "Unknown",
        "nearest_fault_distance_m": None,
        "converted_coords": None,
        "note": ""
    }

    if not HAS_GIS_LIB:
        result["status"] = "error"
        result["mode"] = "inference_fallback"
        result["note"] = "Python GIS libraries not installed. Run: pip install geopandas shapely pyproj rtree"
        return result

    if not os.path.exists(CONSTRAINTS_PATH):
        result["status"] = "error"
        result["mode"] = "inference_fallback"
        result["note"] = f"GIS data file not found: {CONSTRAINTS_PATH}. Export from QGIS and place in gis_data/."
        return result

    try:
        x, y = float(x_in), float(y_in)

        # Validate TWD97 coordinate range (Taiwan bounding box)
        if not (140000 < x < 360000 and 2400000 < y < 2850000):
            result["status"] = "error"
            result["mode"] = "inference_fallback"
            result["note"] = f"Coordinates ({x}, {y}) outside Taiwan TWD97 range."
            return result

        # Transform TWD97 (EPSG:3826) -> WGS84 (EPSG:4326)
        transformer = Transformer.from_crs("EPSG:3826", "EPSG:4326", always_xy=True)
        lon, lat = transformer.transform(x, y)
        result["converted_coords"] = {"lon": round(lon, 6), "lat": round(lat, 6)}

        point = Point(x, y)

        # Spatial query: Point in Polygon (constraints)
        gdf_con = gpd.read_file(CONSTRAINTS_PATH)
        hits = gdf_con[gdf_con.contains(point)]
        if not hits.empty:
            col_name = 'LAYER_NAME' if 'LAYER_NAME' in hits.columns else hits.columns[0]
            result["constraints"] = hits[col_name].tolist()

        # Fault proximity analysis
        if os.path.exists(FAULTS_PATH):
            gdf_fault = gpd.read_file(FAULTS_PATH)
            dist = gdf_fault.distance(point).min()
            result["nearest_fault_distance_m"] = round(dist, 2)

            if dist <= 100:
                result["fault_risk"] = "High (Forbidden)"
            elif dist <= 500:
                result["fault_risk"] = "Medium (Investigation Required)"
            else:
                result["fault_risk"] = "Low"
        else:
            result["fault_risk"] = "Unknown (faults.gpkg not found)"
            result["note"] = "Fault data missing. Place faults.gpkg in gis_data/ for fault proximity analysis."

    except Exception as e:
        result["status"] = "error"
        result["mode"] = "inference_fallback"
        result["note"] = str(e)

    return result


if __name__ == "__main__":
    if len(sys.argv) < 3:
        output = {
            "status": "error",
            "mode": "inference_fallback",
            "note": "Usage: python query_gis.py <TWD97_X> <TWD97_Y>"
        }
    else:
        output = check_constraints(sys.argv[1], sys.argv[2])

    print(json.dumps(output, ensure_ascii=False, indent=2))
