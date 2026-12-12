import json
from functools import lru_cache
from urllib.request import urlopen

SOURCE = 'https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/Administrative_Other_Boundaries_WebMercator/MapServer/17/query?where=1%3D1&outFields=NBH_NAMES,NAME&outSR=4326&f=geojson'


def inside(x, y, ring):
    # Count crossings of a ray east from the report point.
    odd = False
    for (a,b),(c,d) in zip(ring,ring[1:]):
        if (b > y) != (d > y) and x < a + (y-b)*(c-a)/(d-b):
            odd = not odd
    return odd


@lru_cache
def boundaries():
    with urlopen(SOURCE, timeout=45) as response:
        return json.load(response)['features']


@lru_cache
def neighborhood(lat, lon):
    for area in boundaries():
        geometry = area['geometry']
        polygons = geometry['coordinates']
        if geometry['type'] == 'Polygon':
            polygons = [polygons]
        for polygon in polygons:
            if sum(inside(lon, lat, ring) for ring in polygon) % 2:
                props = area['properties']
                return props['NBH_NAMES'] or props['NAME']
    return None
