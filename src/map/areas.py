# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2"]
# ///
"""Build data/areas.json: the major areas of Lucknow as shapes, plus smaller places as points.

    uv run src/map/areas.py        (after fetch.py)

Rules (agreed 22 Dec 2026, see docs/lucknow-map-plan.md):
- An area whose OSM place has a real outline uses that outline as it is (src "osm").
- Every other area gets an approximate shape (src "approx"): space is shared out to the
  nearest area centre (Voronoi), the Gomti is a hard edge, real outlines are cut out,
  and no shape reaches more than MAX_R from its centre (the rest stays outskirts).
  All approx lines are corrected later (#8).
- Other OSM places (suburb, neighbourhood, locality...) are kept as level-2 points with
  the level-1 area they fall in, for phase 2 (#9). OSM outlines of small places are kept
  as level-2 shapes (src "osm").

Output (game metres, x east, z south):
{"v": 1, "fetched": ..., "box": [x0, z0, x1, z1],
 "areas":  [{"id", "n", "hi", "lv", "src", "c": [x, z], "parts": [part, ...], "note", "in"}],
 "points": [{"n", "hi", "lv": 2, "kind", "c": [x, z], "in": "<area id>"}]}
A part is a list of rings, each a flat list [x, z, x, z, ...]: the outer ring first, then holes.
Most areas have one part; an area cut by the river or a real outline can have several.
`in` (level 2 only) is the level-1 area it lies in.
"""
import json, math, os

import shapely
from shapely.geometry import LineString, MultiLineString, MultiPoint, Point, Polygon, box
from shapely.ops import linemerge, split, unary_union

from proj import box_xz, to_game

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, 'cache')
OUT = os.path.join(HERE, '..', '..', 'data', 'areas.json')
MAX_R = 4000      # metres: an approximate area never reaches further than this from its centre
SIMPLIFY = 4      # metres


def load(name):
    with open(os.path.join(CACHE, name + '.json')) as f:
        return json.load(f)


def ring_xz(ring):
    return [to_game(lat, lon) for lon, lat in ring]


def poly_of(feature):
    parts = []
    for rings in feature['geom']:
        outer = ring_xz(rings[0])
        holes = [ring_xz(r) for r in rings[1:]]
        p = Polygon(outer, holes)
        parts.append(p if p.is_valid else p.buffer(0))
    return unary_union(parts)


def gomti(water):
    lines = []
    for f in water['features']:
        t = f['tags']
        name = (t.get('name', '') + ' ' + t.get('name:en', '')).lower()
        if f['kind'] == 'line' and t.get('waterway') == 'river' and 'gomti' in name:
            lines.append(LineString([to_game(lat, lon) for lon, lat in f['geom']]))
    if not lines:
        raise SystemExit('Gomti not found in water.json')
    return linemerge(MultiLineString(lines))


def flat(ring):
    return [v for x, z in ring.coords for v in (round(x), round(z))]


def geom_out(g):
    """Polygon or MultiPolygon -> list of polys, each a list of flat rings."""
    polys = [g] if g.geom_type == 'Polygon' else list(g.geoms)
    out = []
    for p in polys:
        if p.area < 2000:  # drop slivers under 0.2 ha
            continue
        p = p.simplify(SIMPLIFY)
        out.append([flat(p.exterior)] + [flat(r) for r in p.interiors])
    return out


def main():
    spec = json.load(open(os.path.join(HERE, 'areas_list.json')))['areas']
    places = load('places')
    water = load('water')
    x0, z0, x1, z1 = box_xz()
    frame = box(x0, z0, x1, z1)

    by_name = {}
    for f in places['features']:
        n = f['tags'].get('name')
        if n:
            by_name.setdefault(n.lower(), []).append(f)

    # 1. centres and real outlines
    A = []
    for s in spec:
        a = dict(id=s['id'], n=s['n'], hi=s.get('hi', ''), note=s.get('note', ''), real=None)
        fs = by_name.get(s.get('osm', '').lower(), [])
        outline = next((f for f in fs if f['kind'] == 'area'), None)
        point = next((f for f in fs if f['kind'] == 'point'), None)
        if outline:
            a['real'] = poly_of(outline).intersection(frame)
        if 'at' in s:
            a['c'] = tuple(s['at'])
        elif point:
            lon, lat = point['geom']
            a['c'] = to_game(lat, lon)
        elif a['real'] is not None:
            a['c'] = a['real'].representative_point().coords[0]
        else:
            raise SystemExit(f'{s["id"]}: no OSM place "{s.get("osm")}" and no "at"')
        if not a['hi']:
            a['hi'] = (point or outline or {}).get('tags', {}).get('name:hi', '')
        A.append(a)
    ids = {a['id'] for a in A}

    # 2. split the box along the Gomti; areas only grow on their own bank
    river = gomti(water)
    banks = [g for g in split(frame, river).geoms] if river.intersects(frame) else [frame]
    real_all = unary_union([a['real'] for a in A if a['real'] is not None])

    for a in A:
        a['shape'] = None
    for bank in banks:
        members = [a for a in A if bank.buffer(1).contains(Point(a['c']))]
        if not members:
            continue
        if len(members) == 1:
            cells = [bank]
        else:
            vor = shapely.voronoi_polygons(MultiPoint([a['c'] for a in members]), extend_to=bank)
            cells = list(vor.geoms)
        for a in members:
            c = Point(a['c'])
            cell = next(g for g in cells if g.buffer(0.5).contains(c))
            shape = cell.intersection(bank).intersection(c.buffer(MAX_R, 64))
            a['shape'] = shape if a['shape'] is None else a['shape'].union(shape)

    # 3. real outlines win: cut them out of everyone else
    for a in A:
        if a['real'] is not None:
            leftover = a['shape'].difference(a['real'])
            a['shape'] = a['real']
            a['src'] = 'osm'
            a['leftover'] = leftover
        else:
            a['shape'] = a['shape'].difference(real_all)
            a['src'] = 'approx'
    # what a real area gave up goes to the approx neighbour it touches most
    for a in A:
        lo = a.pop('leftover', None)
        if lo is None or lo.is_empty:
            continue
        for piece in (lo.geoms if hasattr(lo, 'geoms') else [lo]):
            best, touch = None, 0
            for b in A:
                if b['src'] != 'approx':
                    continue
                t = piece.buffer(2).intersection(b['shape'].boundary).length
                if t > touch:
                    best, touch = b, t
            if best is not None:
                best['shape'] = best['shape'].union(piece)

    # 4. level-2 points and small real outlines
    level1 = unary_union([a['shape'] for a in A])
    inside_of = lambda p: next((a['id'] for a in A if a['shape'].contains(p)), None)
    taken = {s.get('osm', '').lower() for s in spec}
    points, small = [], []
    for f in places['features']:
        t = f['tags']
        n = t.get('name')
        if not n or n.lower() in taken:
            continue
        if f['kind'] == 'point':
            lon, lat = f['geom']
            x, z = to_game(lat, lon)
            if not frame.contains(Point(x, z)):
                continue
            points.append(dict(n=n, hi=t.get('name:hi', ''), lv=2, kind=t.get('place', ''),
                               c=[round(x), round(z)], **{'in': inside_of(Point(x, z))}))
        elif f['kind'] == 'area':
            g = poly_of(f).intersection(frame)
            if g.is_empty:
                continue
            c = g.representative_point()
            small.append(dict(id='osm-' + f['id'], n=n, hi=t.get('name:hi', ''), lv=2, src='osm',
                              c=[round(c.x), round(c.y)], parts=geom_out(g), note='OSM outline',
                              **{'in': inside_of(c)}))

    out = []
    for a in A:
        parts = geom_out(a['shape'])
        e = dict(id=a['id'], n=a['n'], hi=a['hi'], lv=1, src=a['src'],
                 c=[round(a['c'][0]), round(a['c'][1])], parts=parts)
        if a['note']:
            e['note'] = a['note']
        out.append(e)
    data = dict(v=1, fetched=places['fetched'], box=[x0, z0, x1, z1],
                about='Areas of Lucknow. src osm = real OSM outline; approx = drawn by areas.py, '
                      'to be corrected (#8). Map data (c) OpenStreetMap contributors, ODbL.',
                areas=out + small, points=points)
    with open(OUT, 'w') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))

    km2 = lambda g: g.area / 1e6
    print(f'{len(out)} major areas ({sum(a["src"] == "osm" for a in out)} with real OSM outlines), '
          f'{len(small)} small OSM outlines, {len(points)} level-2 points')
    print(f'box {km2(frame):.0f} km2, covered by major areas {km2(level1):.0f} km2')
    for a in A:
        print(f'  {a["id"]:24s} {a["src"]:6s} {km2(a["shape"]):6.2f} km2')
    print('wrote', os.path.relpath(OUT), f'{os.path.getsize(OUT) / 1e3:.0f} kB')


if __name__ == '__main__':
    main()
