# make_geojson.py
import json, os

# fallback center (reverse lon,lat for geojson coords)
MAP_CENTER = [78.146, 11.6643]  # [lon, lat]

def guess_coord_order(pt):
    # pt = [a,b] where either [lat,lon] or [lon,lat]
    a,b = pt[0], pt[1]
    # if a > 90 likely lon,lat else lat,lon
    if abs(a) > 90:
        return 'lonlat'
    if abs(b) > 90:
        return 'latlon'
    # else fallback: if a in [-90,90] treat as lat (latlon)
    return 'latlon'

def normalize_ring(ring):
    # ring: list of [x,y] maybe latlon or lonlat
    if len(ring) == 0:
        return []
    # guess using first coord
    order = guess_coord_order(ring[0])
    if order == 'latlon':
        return [[pt[1], pt[0]] for pt in ring]
    else:
        return [[pt[0], pt[1]] for pt in ring]

def make_point_feature(lon, lat, props):
    return {
        "type":"Feature",
        "properties": props,
        "geometry": {"type":"Point", "coordinates":[lon, lat]}
    }

def make_polygon_feature(ring, typ, name):
    return {
        "type":"Feature",
        "properties":{"type": typ, "name": name},
        "geometry": {"type":"Polygon", "coordinates":[ring]}
    }

# 1) read extractor output
if not os.path.exists("extracted_info.json"):
    print("extracted_info.json not found. Put it in project root.")
    exit(1)

with open("extracted_info.json", encoding="utf-8") as f:
    data = json.load(f)

# data may be dict (single record) or list of records
records = data if isinstance(data, list) else [data]

# 2) build point features for main info
point_features = []
for i, rec in enumerate(records):
    props = {k: v for k,v in rec.items() if k is not None}
    # try common coordinate keys
    if 'geometry' in rec and isinstance(rec['geometry'], dict):
        geom = rec['geometry']
        if geom.get('type','').lower() == 'point':
            coords = geom.get('coordinates', [])
            # ensure lon,lat
            if len(coords) >= 2:
                lon, lat = coords[0], coords[1]
                point_features.append(make_point_feature(lon, lat, props))
                continue
        if geom.get('type','').lower() == 'polygon':
            ring = geom.get('coordinates', [[]])[0]
            nr = normalize_ring(ring)
            point_features.append({
                "type":"Feature",
                "properties": props,
                "geometry": {"type":"Polygon", "coordinates": [nr]}
            })
            continue
    # check lat/lon keys
    if 'lat' in rec and 'lon' in rec:
        lat = float(rec['lat'])
        lon = float(rec['lon'])
        point_features.append(make_point_feature(lon, lat, props))
        continue
    # check coords key
    if 'coords' in rec and isinstance(rec['coords'], (list,tuple)) and len(rec['coords'])>=2:
        pt = rec['coords'][0]
        order = guess_coord_order(pt)
        if order == 'latlon':
            lon, lat = pt[1], pt[0]
        else:
            lon, lat = pt[0], pt[1]
        point_features.append(make_point_feature(lon, lat, props))
        continue
    # no location found -> place fallback marker at MAP_CENTER and mark needs_geocoding
    lon, lat = MAP_CENTER[0], MAP_CENTER[1]
    props['_note'] = 'NO_COORDINATES_FOUND — please geolocate or digitize'
    props['_record_index'] = i+1
    point_features.append(make_point_feature(lon, lat, props))

# save info_points.geojson
with open("info_points.geojson", "w", encoding="utf-8") as f:
    json.dump({"type":"FeatureCollection", "features": point_features}, f, indent=2, ensure_ascii=False)
print("Saved info_points.geojson with", len(point_features), "features")

# 3) create default polygon layers if not exist
if os.path.exists("forest_layers.geojson"):
    print("forest_layers.geojson already exists — not overwriting.")
else:
    print("Creating default forest_layers.geojson (dummy polygons near map center).")
    cx, cy = MAP_CENTER[0], MAP_CENTER[1]  # lon, lat
    def square(cx, cy, dx=0.01, dy=0.005):
        # returns ring in lon,lat order
        return [[cx-dx, cy-dy],[cx+dx, cy-dy],[cx+dx, cy+dy],[cx-dx, cy+dy],[cx-dx, cy-dy]]
    features = []
    # Reserved (green)
    features.append(make_polygon_feature(square(cx-0.02, cy+0.006), "Reserved", "Reserved Forest - demo"))
    # Unreserved (yellow)
    features.append(make_polygon_feature(square(cx+0.00, cy+0.006), "Unreserved", "Unreserved Forest - demo"))
    # Water (blue)
    features.append(make_polygon_feature(square(cx+0.02, cy-0.004), "Water", "Water Body - demo"))
    # Claimed land (red)
    features.append(make_polygon_feature(square(cx-0.03, cy-0.02), "Claimed", "Claimed Land - demo"))
    # Free land (dashed/gray)
    features.append(make_polygon_feature(square(cx+0.03, cy-0.02), "Free", "Free Land - demo"))

    with open("forest_layers.geojson", "w", encoding="utf-8") as f:
        json.dump({"type":"FeatureCollection", "features": features}, f, indent=2, ensure_ascii=False)
    print("Saved forest_layers.geojson (default polygons).")

print("Done. Open your map HTML (see next steps).")
