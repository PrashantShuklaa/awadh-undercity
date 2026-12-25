# Christmas Horror: Krampus, Dark Santa, snow (phase 1, tested apart from the game)

Nothing in this folder is loaded by the game, and no file of the game was changed. Open `Testing/BattleArena/index.html` through a web server.

| Folder | What |
| --- | --- |
| `Characters/Krampus`, `Characters/DarkSanta` | model (`.glb`: skin mesh, hair cards, 26/29 bones, 2048 px textures) and mind of each character |
| `Characters/Shared` | glb reader, skin and hair materials, rig (foot and hand IK, blending, look-at, hanging beard and hat), fighter base (movement, health, hit volumes, strikes) |
| `Animations/Krampus`, `Animations/DarkSanta` | all clips; `Animations/Shared/gait.js` ties steps to ground speed |
| `Effects/Snowfall/snow.js` | snow for any scene: flakes, wind, lying snow, footprints |
| `Effects/Puffs/puffs.js` | smoke, embers, dust, ash |
| `Testing/BattleArena` | grey test ground, test player, sounds, panel |

Models are built by `src/assets/christmas/krampus.py` and `santa.py` (python: numpy, numba, scipy, scikit-image, xatlas, fast_simplification, opencv).

## Bringing them into a map
A character asks the map only for: `world.ground(x,z,y)`, `world.push(pos,r,y)`, `world.free(x,z,r)`, `world.perches` (roofs: `{x,y,z,face:[x,z,yaw]}`).

```js
const K = await Krampus.make({ id: 'k' }, tier), X = await DarkSanta.make({ id: 's' }, tier);
scene.add(K.group, X.group);
K.foes = [X, player]; X.foe = K; X.people = [player, ...people];
// each frame
K.update(dt, world); X.update(dt, world); K.strike(dt, K.foes); X.strike(dt, [K]);
```
`tier`: `{ fur: 0..1, furShadow, msaa, plain }`. On Low the whole arena draws about 143k triangles in 16 calls, on High about 330k in 26.
A player needs `pos, y, r, alive, touched(point, r), damage(n, dir, strike, from, at)`.

## Khooni Christmas (stage in the game)
`Game/xmas.js` is loaded by `src/game.js` (`xmLoad()`) only when the mode `xmas` is chosen. The fight is the one of Raat-e-Qayamat: every Krampus is a giant `g` of `TN.L` with `g.kx`, so the hero's strings, blades and camera are untouched. `Game/clips.js` holds the extra moves; `*_lod.glb` are the light models used here.
