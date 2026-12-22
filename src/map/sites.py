# /// script
# requires-python = ">=3.10"
# dependencies = ["osmium>=4"]
# ///
"""Cut the outlines of the real sites the game's attractions move to (cache/sites.json).

    uv run src/map/sites.py

Ways are the OSM objects found with find.py; their outlines are written in game metres.
"""
import json, os

import osmium

from fetch import CACHE, PBF
from proj import to_game

SITES = {  # game id -> OSM way (closed outline)
    'hathi': 211343722,   # Ambedkar Memorial Park
    'dino': 508418521,    # Janeshwar Mishra Park (Lucknow's real dinosaur park is inside it)
    'prerna': 1462556400, # Rashtra Prerna Sthal
    'fun': 390999298,     # Fun Republic Mall
    'mega': 1108297857,   # Phoenix Palassio / Lulu side of Shaheed Path
}


def main():
    want = {v: k for k, v in SITES.items()}
    out = {}
    fp = osmium.FileProcessor(PBF).with_locations().with_filter(osmium.filter.IdFilter(list(want))).with_filter(osmium.filter.EntityFilter(osmium.osm.WAY))
    for o in fp:
        if o.is_way() and o.id in want:
            out[want[o.id]] = dict(osm=o.id, name=o.tags.get('name', ''),
                                   ring=[[round(v, 1) for v in to_game(n.lat, n.lon)] for n in o.nodes])
    with open(os.path.join(CACHE, 'sites.json'), 'w') as f:
        json.dump(out, f)
    for k, v in out.items():
        print(f'{k:7s} {v["name"]:32s} {len(v["ring"])} points')
    missing = set(SITES) - set(out)
    if missing:
        raise SystemExit(f'missing: {missing}')


if __name__ == '__main__':
    main()
