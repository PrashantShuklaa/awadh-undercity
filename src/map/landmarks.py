"""Build data/landmarks.json: each game landmark (LMN in src/game.js) next to its real position.

    python3 src/map/landmarks.py

Real positions are in landmarks_real.json (from OSM via find.py). The output lists, for every
landmark, the game position, the real position (game x/z) and how far apart they are.
"""
import json, math, os, re

from proj import to_game

HERE = os.path.dirname(os.path.abspath(__file__))
GAME = os.path.join(HERE, '..', 'game.js')
OUT = os.path.join(HERE, '..', '..', 'data', 'landmarks.json')
OK = 120  # metres: closer than this counts as in the right place


def game_landmarks():
    src = open(GAME, encoding='utf-8').read()
    body = re.search(r'const LMN=\[(.*?)\];', src, re.S).group(1)
    out = []
    for m in re.finditer(r"\['(\w+)','([^']*)',(-?[\d.]+),(-?[\d.]+),", body):
        out.append((m.group(1), m.group(2), float(m.group(3)), float(m.group(4))))
    return out


def main():
    real = json.load(open(os.path.join(HERE, 'landmarks_real.json')))['real']
    rows = []
    for key, name, gx, gz in game_landmarks():
        r = real.get(key, {})
        row = dict(id=key, n=name, game=[round(gx), round(gz)], real_n=r.get('n'), osm=r.get('osm'),
                   note=r.get('note', ''))
        if r.get('ll'):
            x, z = to_game(*r['ll'])
            d = math.hypot(x - gx, z - gz)
            row.update(real=[round(x), round(z)], off=round(d), ok=d <= OK)
        else:
            row.update(real=None, off=None, ok=None)
        rows.append(row)
    with open(OUT, 'w') as f:
        json.dump(dict(v=1, ok_within=OK, landmarks=rows), f, ensure_ascii=False, separators=(',', ':'))
    for r in rows:
        state = 'no real match' if r['ok'] is None else ('ok' if r['ok'] else 'WRONG')
        off = '' if r['off'] is None else f"{r['off']:6d} m"
        print(f"  {r['n']:24s} {off:>9s}  {state:13s} {r['note']}")
    print('wrote', os.path.relpath(OUT))


if __name__ == '__main__':
    main()
