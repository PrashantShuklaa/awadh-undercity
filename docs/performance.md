# Performance: how to measure

## Readout
- Press `` ` `` or **F8** in the game, or open it with `?perf=1`.
- Shows FPS, 1% low, worst frame, draw calls, triangles, geometries, textures, tiles loaded (outer tiles), JS heap, position and area.

## Fixed test ride
- Open `index.html?perf=ride` (optional `&speed=<m/s>`, default 25 = 90 km/h).
- Rides the GPS route Hazratganj → Gomti Nagar (4.85 km, crosses the Gomti) and prints a summary on screen and in the console (`PERF_RESULT {...}`, also `window.PERF_RESULT`).

## Targets (#15)
- Laptop: 60 fps
- Mid-range Android: steady 30+ fps
- Phones: under about 150 draw calls

## Baseline (22 Dec 2026, after the world extension and landmark moves)
| Device | FPS | 1% low | Worst frame | Draws avg / max | Triangles max | Tiles max |
|---|---|---|---|---|---|---|
| MacBook (Chrome, Metal) | 60 | 59.5 | 16.8 ms | 118 / 181 | 801k | 49 |
| Mid-range Android | to measure on a real phone | | | | | |

The laptop loads a ring of 3 tiles (phones 2), so phone draw calls are lower.
