"""Vibhuti Khand below the flyover: sandstone office tower with a glass block of shops, a hotel, the round white apartment
towers behind, and the wide pink median with planters and tricolour lamp posts. Modelled from photos taken on the road; every
name on a board is made up. x = right, y = up, z = front, metres."""
import json, math, os, random

from kit import CONCRETE, GLASS, PAVING, PLAIN, PLASTER, STONE, Model, limb, shade

HERE = os.path.dirname(os.path.abspath(__file__))
ROW = (7737.5, -1440.2, math.atan2(-.370, .929))        # looks south over the service lane; the lane into the block runs through its gate
FLATS = (7890.0, -1470.0, 0.0)
MEDIAN = (7765.0, -1395.6, math.atan2(-.360, .933))     # between the two carriageways
SAND, TEAL = 0xd9c9ae, 0x5f8f93


def windows(m, x0, x1, z, y0, floors, n, h=3.4, w=1.9, lit=(), tint=TEAL):
    """Square windows with a pale frame, set in a tiled stone wall facing +z."""
    for f in range(floors):
        for i in range(n):
            x = x0 + (x1 - x0) * (i + .5) / n; y = y0 + f * h + 1; on = (i * 7 + f * 5) % 9 in lit
            m.box(x, z + .03, w + .3, .1, y - .15, y + 1.95, PLAIN, 0xefe6d4, roof=False); m.face([(x - w / 2, y, z + .1), (x + w / 2, y, z + .1), (x + w / 2, y + 1.8, z + .1), (x - w / 2, y + 1.8, z + .1)], PLAIN, 0xcfe0c8 if on else tint, .93 if on else .7)


def tiled(m, x, z, w, d, y0, y1, tint=SAND):
    """Block with joints of big stone tiles."""
    m.box(x, z, w, d, y0, y1, PLASTER, tint, top=(CONCRETE, 0xb8ae9c))
    for y in range(int(y0) + 3, int(y1), 3): m.around(w + .02, d + .02, lambda a, b: [m.face([(x + p[0], p[1], z + p[2]) for p in ((-a / 2, y, b + .01), (a / 2, y, b + .01), (a / 2, y + .05, b + .01), (-a / 2, y + .05, b + .01))], PLAIN, shade(tint, .8))] if a == w + .02 else None)


def curtain(m, x0, x1, z, y0, y1, floors, n, tint=0x7fb0b0):
    """Glass front: panes with thin frames and dark floor bands."""
    m.face([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], GLASS, tint, .7)
    for i in range(n + 1): m.box(x0 + (x1 - x0) * i / n, z + .06, .1, .14, y0, y1, PLAIN, 0x3d5256, roof=False)
    for f in range(floors + 1): y = y0 + (y1 - y0) * f / floors; m.box((x0 + x1) / 2, z + .05, x1 - x0, .16, y - .12, y + .12, PLAIN, 0x4a6165)


def shops(m, x0, x1, z, names, h=4.2):
    """Lit shop fronts under glowing boards."""
    n = len(names); w = (x1 - x0) / n; C = (0xe8842a, 0x1c1c22, 0x7a2430, 0x23543c, 0x20304e)
    for i, s in enumerate(names):
        c = x0 + w * (i + .5); m.face([(c - w / 2 + .3, .1, z + .05), (c + w / 2 - .3, .1, z + .05), (c + w / 2 - .3, h - 1.3, z + .05), (c - w / 2 + .3, h - 1.3, z + .05)], PLAIN, 0xf2dcae, .94)
        for q in (.33, .66): m.box(c - w / 2 + w * q, z + .08, .08, .1, .1, h - 1.3, PLAIN, 0x2a2a2c, roof=False)
        m.box(c, z + .3, w - .2, .5, h - 1.25, h - .1, PLAIN, C[i % 5], .3); m.text(s, c, z + .56, h - .95, min(.6, (w - 1) / (len(s) * .82)), 0xffe9b0 if i % 2 else 0xffffff, .05, gloss=.95)


def office():
    m = Model()
    # the tall tower: tiled sandstone, a frame on the roof, the name high up
    T = 42; tiled(m, -8, -21, 27, 24, 0, T); windows(m, -21, 5, -9, 6, 10, 4, lit=(0, 4))
    with m.at(5.5, 0, -21, turn=90): windows(m, -11, 11, 0, 6, 10, 4, lit=(2, 5, 7))
    with m.at(-21.5, 0, -21, turn=-90): windows(m, -11, 11, 0, 6, 10, 3, lit=(1,))
    for x in (-20.9, -11.9, -4.1, 4.9): m.box(x, -9.6, 1, 1, T, T + 3.2, PLASTER, SAND)
    m.box(-8, -9.6, 27, 1.2, T + 3.2, T + 4.2, PLASTER, SAND); m.box(4.9, -21, 1.2, 24, T + 3.2, T + 4.2, PLASTER, SAND)
    m.box(-8, -8.93, 17, .1, T - 5.4, T - .6, PLASTER, shade(SAND, .97)); m.text('AWADH', -8, -8.85, T - 2.6, 1.7, 0x4a4a4c, .25, gloss=.3); m.text('HEIGHTS', -8, -8.85, T - 5.0, 1.7, 0x4a4a4c, .25, gloss=.3)
    # lower stone wing to the right, down to the gate
    tiled(m, 14, -18, 17, 20, 0, 28, 0xe0d2ba); windows(m, 6, 22, -8, 3.6, 7, 4, lit=(3, 6))
    with m.at(22.5, 0, -18, turn=90): windows(m, -9, 9, 0, 3.6, 7, 4, lit=(2, 8))
    # glass block with the shops, terrace cafe on top
    def glassy(x0, x1, z, d, y1, fl, n, names):
        c = (x0 + x1) / 2; m.box(c, z - d / 2 - .05, x1 - x0, d, 0, y1, PLASTER, 0x9fb0ae, top=(CONCRETE, 0xb8b0a2)); curtain(m, x0, x1, z, 4.3, y1, fl, n); shops(m, x0, x1, z, names)
        for s in (1, -1):
            with m.at(x1 if s > 0 else x0, 0, z - d / 2, turn=90 * s): curtain(m, -d / 2, d / 2, .02, 4.3, y1, fl, max(3, n // 2))
        m.box(c, z - .1, x1 - x0 + .3, .3, y1, y1 + .5, PLAIN, 0x3d4a4e)
        for i in range(n + 1): m.box(x0 + (x1 - x0) * i / n, z - .15, .06, .06, y1 + .5, y1 + 1.5, PLAIN, 0x2b3033, roof=False)
        m.box(c, z - .15, x1 - x0, .06, y1 + 1.45, y1 + 1.52, PLAIN, 0x2b3033)
    glassy(-43, -8, 0, 20, 23.5, 5, 14, ['KOHINOOR', 'ZAUQ CAFE', 'SHAMA MART', 'MEHFIL'])
    glassy(-86, -47, -3, 24, 29, 6, 15, ['GOMTI FITNESS', 'NAWABI BITES', 'RANG STUDIO', 'AWADH EYES'])
    for s, x, c, y in (('CHHAT CAFE', -17, 0x1a1a1c, 25.1), ('RAAT KO KHULA', -31, 0x1f7a55, 25.1), ('LEHAR SPA', -66, 0x20304e, 30.6)): m.box(x, .1, len(s) * .95 + 1, .3, y - .3, y + 1.6, PLAIN, c, .3); m.text(s, x, .28, y + .1, .95, 0xffffff, .06, gloss=.95)
    # hotel: pale panel between the glass and the gate, palms and hedge in front
    m.box(-2.4, 1.2, 10.5, 1.0, 0, 9.6, PLAIN, 0xf0ede4); m.text('SHAAN-E-AWADH', -2.4, 1.75, 5.6, .92, 0x2f6f6a, .12, gloss=.93); m.text('HOTEL', -2.4, 1.75, 3.7, .95, 0xc0392b, .12, gloss=.95); limb(m, (-6, 7.4, 1.8), (-2.4, 8.8, 1.8), .14, .14, 0x2f6f6a, 4); limb(m, (-2.4, 8.8, 1.8), (1.2, 7.4, 1.8), .14, .14, 0x2f6f6a, 4)
    m.box(9.5, 3.4, 15, 2.4, 0, .9, 25, 0x6f9a4e)
    # gate with a barrier, guard room, maroon railing with stone posts, parked cars stay outside
    for x in (18.2, 32.2): m.box(x, 4.2, .9, .9, 0, 3.0, STONE, 0x4a4a4c); m.box(x, 4.2, 1.1, 1.1, 3.0, 3.2, STONE, 0x6a6a6c)
    m.box(20.8, 1.6, 3.4, 3.0, 0, 3.1, STONE, 0x55524e); m.box(20.8, 1.9, 5.4, 4.6, 3.1, 3.4, CONCRETE, 0xcfc8ba); m.face([(19.4, 1, 3.12), (22.2, 1, 3.12), (22.2, 2.4, 3.12), (19.4, 2.4, 3.12)], PLAIN, 0xf2d27a, .94)
    m.box(24.2, 4.2, .4, .5, 0, 1.1, PLAIN, 0xd8362c, .4)
    for i in range(7): limb(m, (24.2 + i * .42, 1.0 + i * .95, 4.2), (24.2 + (i + 1) * .42, 1.0 + (i + 1) * .95, 4.2), .06, .06, 0xd8362c if i % 2 else 0xf4f2ec, 4)
    x = 33
    while x < 57:
        if 41.5 < x < 50: x += 3.2; continue          # a lane goes in here
        m.box(x + 1.6, 4.2, 3.2, .3, 0, .7, STONE, 0x4a4a4c); [m.box(x + 1.6, 4.2, 3.2, .08, y, y + .09, PLAIN, 0x7a2430) for y in (1.0, 1.5, 2.0, 2.4)]; [m.box(x + .2 + k * .4, 4.2, .05, .05, .7, 2.5, PLAIN, 0x7a2430, roof=False) for k in range(8)]; m.box(x, 4.2, .5, .6, 0, 2.7, PLAIN, 0x8a2a34); x += 3.2
    m.face([(-90, .05, 6.4), (24, .05, 6.4), (24, .05, 0), (-90, .05, 0)], PAVING, 0xf0e6da); m.box(-33, 6.4, 114, .25, 0, .16, CONCRETE, 0xcfc8ba)
    # hoarding on one post
    with m.at(-26, 0, 4.6): m.lathe([(.5, 0), (.5, 8.4)], 10, PLAIN, 0x9aa0a2, .3); m.box(0, 0, 15, .8, 8.2, 15.2, PLAIN, 0x26282c); m.box(0, .42, 14.4, .06, 8.5, 14.9, PLAIN, 0x5a2f8e, .9); m.text('GOMTI MELA', 0, .5, 12.0, 1.35, 0xffd36b, .05, gloss=.96); m.text('HAR SHAAM, NADI KINARE', 0, .5, 10.0, .62, 0xffffff, .04, gloss=.96)
    for a, b, c, d in ((-86, -47, -27, -3), (-43, -8, -20, 0), (-21.5, 5.5, -33, -9), (5.5, 22.5, -28, -8), (-7.8, 3, .6, 1.8), (19, 22.6, 0, 3.2), (32.8, 41.5, 3.9, 4.5), (51, 59, 3.9, 4.5), (-26.8, -25.2, 4.0, 5.2)): m.solid([(a, c), (b, c), (b, d), (a, d)])
    return m


def flats():
    """Round white towers with balcony rings, joined by cross-shaped blocks, exactly where the map has them."""
    D = json.load(open(os.path.join(HERE, 'vibhuti.json'))); m = Model(); X, Z = FLATS[:2]; F, S = 11, 3.15; W, G = 0xeef0ee, 0xb9c0c2
    for k, P in enumerate(D['cross']):
        ring = [(x - X, z - Z) for x, z in P]; top = F * S + (3 if k % 3 else 6); m.prism(ring, 0, top, PLAIN, W, 0, top=(CONCRETE, 0xb8b4aa)); m.solid(ring)
        cx, cz = (sum(p[i] for p in ring) / len(ring) for i in (0, 1)); q = ring + ring[:1]
        for (a, b), (c, d) in zip(q, q[1:]):
            l = math.dist((a, b), (c, d))
            if l < 4: continue
            nx, nz = (b - d) / l, (c - a) / l; mx, mz = (a + c) / 2, (b + d) / 2
            if (mx - cx) * nx + (mz - cz) * nz < 0: nx, nz = -nx, -nz
            with m.at(mx + nx * .04, 0, mz + nz * .04, turn=math.degrees(math.atan2(nx, nz))):
                for f in range(F):
                    on = (k * 5 + f * 3 + round(l)) % 7 == 0; m.face([(-.9, f * S + 1, 0), (.9, f * S + 1, 0), (.9, f * S + 2.4, 0), (-.9, f * S + 2.4, 0)], PLAIN, 0xf2dcae if on else 0x4f5f68, .94 if on else .5)
    for k, (x, z, r) in enumerate(D['round']):
        with m.at(x - X, 0, z - Z):
            top = F * S; prof = []; n = 10
            for f in range(F):
                y = f * S; m.lathe([(r, y - .1), (r, y + 1.05)], n, PLAIN, W if f % 2 else 0xe2e6e6); m.lathe([(r - .5, y + 1.05), (r - .5, y + S - .1)], n, PLAIN, 0x56666f if (k + f) % 4 else 0x8a7c5c, .5 if (k + f) % 4 else .93)
            m.lathe([(r, top - .1), (r + .7, top + .1), (r + .7, top + .8), (0, top + .8)], n, PLAIN, W)
            if k % 2 == 0: m.lathe([(r * .62, top + .8), (r * .62, top + 3.6), (r * .8, top + 3.7), (r * .8, top + 4.2), (0, top + 4.2)], n, PLAIN, G)
            m.solid([(math.cos(a * math.tau / 8) * r, math.sin(a * math.tau / 8) * r) for a in range(8)])
    return m


def median():
    """Pink-topped median with a tall black and white kerb, big red and green tubs with shrubs, lamp posts wound in tricolour lights."""
    m = Model(); W = 6.6; rnd = random.Random(7)
    for a, b in ((-68, -4), (8, 70)):
        m.box((a + b) / 2, 0, b - a, W, .62, .66, PLASTER, 0xd98f86); n = round((b - a) / 1.2); w = (b - a) / n
        for s in (1, -1):
            with m.at(turn=0 if s > 0 else 180):
                for i in range(n): x = (a if s > 0 else -b) + (i + .5) * w; m.face([(x - w / 2, 0, W / 2), (x + w / 2, 0, W / 2), (x + w / 2, .64, W / 2), (x - w / 2, .64, W / 2)], CONCRETE, 0x26262a if i % 2 else 0xf2f0ea)
        for x, t in ((a, -90), (b, 90)):
            with m.at(x, 0, 0, turn=t):
                for i in range(5): m.face([((i - 2.5) * W / 5, 0, .01), ((i - 1.5) * W / 5, 0, .01), ((i - 1.5) * W / 5, .64, .01), ((i - 2.5) * W / 5, .64, .01)], CONCRETE, 0x26262a if i % 2 else 0xf2f0ea)
        x = a + 4; k = 0
        while x < b - 2:
            with m.at(x, .66, 0):
                if k % 3 == 2:           # lamp post
                    m.box(0, 0, .5, .5, 0, .5, CONCRETE, 0xcfc8ba); m.lathe([(.11, .5), (.07, 9.2)], 6, PLAIN, 0x6a7072, .3)
                    for i in range(30): m.lathe([(.14, 1.2 + i * .22), (.14, 1.32 + i * .22)], 6, PLAIN, 0x2f9a4a if i < 10 else 0xf6f4ee if i < 20 else 0xf08a24, .97)
                    for s in (-1, 1): limb(m, (0, 9.1, 0), (0, 9.5, s * 1.9), .05, .04, 0x6a7072, 5); m.box(0, s * 2.1, .28, .75, 9.42, 9.54, PLAIN, 0xfff4d8, .97)
                else:                     # tub with a shrub
                    c = 0xb8322a if (k // 3) % 2 == 0 else 0x2f7a3c; m.lathe([(.6, 0), (.82, 1.45), (.9, 1.45), (.9, 1.62), (.76, 1.62), (.72, 1.42), (0, 1.42)], 14, PLAIN, c, .3)
                    for i in range(6):           # a loose shrub: several small crowns on thin stems
                        t = i * 1.05 + k; q = .5 + rnd.random() * .45; px, py, pz = math.cos(t) * q, 2.7 + rnd.random() * 1.1, math.sin(t) * q; limb(m, (0, 1.4, 0), (px, py, pz), .045, .025, 0x5a4632, 4)
                        with m.at(px, py - .35, pz): u = .42 + rnd.random() * .2; m.lathe([(0, 0), (u, .35), (u * .9, .75), (0, 1.0)], 6, 25, (0x5f7f3e, 0x6f8f46, 0x4f6f38)[i % 3])
            x += 5.6; k += 1
        for i in range(int((b - a) / 7)):
            for s in (1, -1): m.box(a + 2 + i * 7, s * (W / 2 - .25), .26, .06, .72, 1.02, PLAIN, 0xf2a81c, .95)
        m.solid([(a, -W / 2), (b, -W / 2), (b, W / 2), (a, W / 2)])
    return m
