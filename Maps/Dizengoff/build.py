"""Build the metre-scale, Y-up GLB from the adjacent OSM extract with Shapely 2.1."""
import json
import math
import struct
import xml.etree.ElementTree as ET
from pathlib import Path

from shapely import constrained_delaunay_triangles, orient_polygons, union_all
from shapely.geometry import LineString, Point, Polygon, box

ROOT = Path(__file__).resolve().parent
LAT, LON = 32.0782376, 34.7743699
LIMIT = box(-115, -121, 60, 82)
NAMES = {"Dizengoff", "Zamenhof", "Reines", "Pinsker", "Dizengoff Square (tsina)"}


def polygons(shape):
    if shape.is_empty:
        return
    if shape.geom_type == "Polygon":
        yield orient_polygons(shape)
    elif hasattr(shape, "geoms"):
        for part in shape.geoms:
            yield from polygons(part)


def solid(shape, bottom, top):
    vertices = []
    def vertex(xy, height):
        return xy[0], height, -xy[1]
    for poly in polygons(shape):
        for tri in constrained_delaunay_triangles(poly).geoms:
            vertices.extend(vertex(p, top) for p in list(orient_polygons(tri).exterior.coords)[:3])
        if bottom == top:
            continue
        for ring in [poly.exterior, *poly.interiors]:
            for a, b in zip(ring.coords, list(ring.coords)[1:]):
                vertices.extend([vertex(a, bottom), vertex(b, bottom), vertex(b, top),
                                 vertex(a, bottom), vertex(b, top), vertex(a, top)])
    return vertices


def write_glb(layers):
    data = bytearray()
    doc = {"asset": {"version": "2.0", "copyright": "Map data © OpenStreetMap contributors, ODbL 1.0"},
           "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"name": "Dizengoff", "mesh": 0}],
           "meshes": [{"name": "Dizengoff", "primitives": []}], "materials": [], "bufferViews": [], "accessors": []}
    for name, color, vertices in layers:
        if not vertices:
            continue
        index = len(doc["materials"])
        offset = len(data)
        for v in vertices:
            data.extend(struct.pack("<3f", *v))
        doc["materials"].append({"name": name, "pbrMetallicRoughness": {
            "baseColorFactor": [*color, 1], "roughnessFactor": 1, "metallicFactor": 0}})
        doc["bufferViews"].append({"buffer": 0, "byteOffset": offset, "byteLength": len(data)-offset, "target": 34962})
        axes = list(zip(*vertices))
        doc["accessors"].append({"bufferView": index, "componentType": 5126, "count": len(vertices),
                                 "type": "VEC3", "min": list(map(min, axes)), "max": list(map(max, axes))})
        doc["meshes"][0]["primitives"].append({"attributes": {"POSITION": index}, "material": index})
    doc["buffers"] = [{"byteLength": len(data)}]
    header = json.dumps(doc, separators=(",", ":")).encode()
    header += b" " * (-len(header) % 4)
    (ROOT / "Dizengoff.glb").write_bytes(struct.pack("<4sII", b"glTF", 2, 28+len(header)+len(data))
        + struct.pack("<I4s", len(header), b"JSON") + header + struct.pack("<I4s", len(data), b"BIN\0") + data)


def main():
    osm = ET.parse(ROOT / "dizengoff.osm")
    nodes = {n.get("id"): ((float(n.get("lon"))-LON)*111320*math.cos(math.radians(LAT)),
                            (float(n.get("lat"))-LAT)*110900) for n in osm.findall("node")}
    roads, plazas, footprints, walls = [], [], [], []
    streets = set()
    for way in osm.findall("way"):
        tags = {t.get("k"): t.get("v") for t in way.findall("tag")}
        points = [nodes[n.get("ref")] for n in way.findall("nd")]
        if len(points) < 2:
            continue
        closed = len(points) > 3 and points[0] == points[-1]
        if closed and "building" in tags and tags["building"] != "no":
            shape = Polygon(points).buffer(0).intersection(LIMIT)
            if shape.area < 1:
                continue
            height = tags.get("height", "").removesuffix(" m")
            levels = tags.get("building:levels", "4")
            h = float(height) if height.replace(".", "", 1).isdigit() else 3.1*(float(levels) if levels.isdigit() else 4)
            footprints.append(shape)
            walls.extend(solid(shape, 0, max(3, h)))
        elif tags.get("name:en") in NAMES and "highway" in tags:
            if tags["highway"] in {"pedestrian", "footway"}:
                plazas.append(Polygon(points).buffer(0) if closed else LineString(points).buffer(1.3))
            else:
                road = LineString(points).buffer(3.4 if tags.get("oneway") == "yes" else 4.2)
                if road.intersects(LIMIT):
                    roads.append(road)
                    streets.add(tags["name:en"])
    road = union_all(roads)
    paving = road.buffer(2).union(union_all(plazas)).difference(road).difference(union_all(footprints))
    assert len(streets) == len(NAMES) and walls and paving.area > 0
    assert not union_all(footprints).covers(Point(0, 0))
    write_glb([("Ground", (.37,.42,.34), solid(LIMIT, 0, 0)),
               ("Road", (.09,.10,.11), solid(road.intersection(LIMIT), .015, .015)),
               ("Pavement", (.55,.52,.47), solid(paving.intersection(LIMIT), 0, .13)),
               ("Buildings", (.76,.72,.62), walls)])
    print(f"{len(footprints)} building footprints; streets: {sorted(streets)}")


if __name__ == "__main__":
    main()
