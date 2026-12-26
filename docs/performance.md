# Performance: how to measure

## Readout
- Press `` ` `` or **F8** in the game, or open it with `?perf=1`.
- Shows FPS, 1% low, worst frame, draw calls, triangles, geometries, textures, tiles loaded (outer tiles), JS heap, position and area.

## Fixed test ride
- Open `index.html?perf=ride` (optional `&speed=<m/s>`, default 25 = 90 km/h).
- Rides the GPS route Hazratganj → Gomti Nagar (4.85 km, crosses the Gomti) and prints a summary on screen and in the console (`PERF_RESULT {...}`, also `window.PERF_RESULT`).

## Long ride (memory)
- `index.html?perf=long` rides Rumi Darwaza → Fun Mall → Awadh Mega Mall → Airport (34 km) and also samples memory every 5 s: `[km, heap MB, region files held, landmark models loaded, geometries]`.

## Targets (#15)
- Laptop: 60 fps
- Mid-range Android: steady 30+ fps
- Phones: under about 150 draw calls

## Baseline (22 Dec 2026, after the world extension and landmark moves)
| Device | FPS | 1% low | Worst frame | Draws avg / max | Triangles max | Tiles max |
|---|---|---|---|---|---|---|
| MacBook (Chrome, Metal) | 60 | 59.5 | 16.8 ms | 118 / 181 | 801k | 49 |
| Simulated mid-range phone (Pixel 5 screen, CPU 4× slower) | 59.9 | 59.5 | 33 ms | 95 / 156 | 634k | 28 |
| Simulated low-end phone (CPU 6× slower) | 60 | 59.5 | 33 ms (0 frames over 40 ms) | – | – | – |
| Real mid-range Android | to measure on a real phone | | | | | |

Long ride, simulated phone (4×): 34 km, 0 frames over 40 ms; heap 113–211 MB (highest in the old city with its landmarks, then flat 113–140 MB for 30 km); at most 4 region files and 8 landmark models held; geometries steady at 226–269.

With 101,792 outer buildings (#7): long ride at 4× still 0 frames over 40 ms (heap 116–155 MB after the old city, draws max 126); low-end 6×: about 2 frames of ~50 ms per 4.85 km ride, when big landmark models load (to shrink with #16).

## What keeps it smooth
- Landmark models load in a Web Worker (fetch, JSON parse, base64 decode off the main thread; arrays are transferred, not copied). Before: 50–67 ms stalls when Fun Mall and Hathi Park loaded on a slow phone; after: none.
- Every city material is compiled at start-up, so a landmark coming into view doesn't stall on shader compilation (before: occasional ~300 ms frames).
- Region files are fetched, parsed and base64-decoded in the same worker; the tile builder receives ready arrays.
- Tiles build at most one per frame (Ricky's design; worst 8 ms on a 6× slower CPU), so tile building can stay on the main thread.
- Unloading: tiles beyond the ring are freed; region files with nothing loaded nearby are dropped; landmark models over 3 km away are freed from GPU memory and load again within 1 km.

The laptop loads a ring of 3 tiles (phones 2), so phone draw calls are lower.

## Weak phones (#15, 22 Dec)
Readout from a real Android phone at Narhi: 37 fps with only 54 draws and 155k triangles, so the limit was work per pixel and tiny triangles, not the number of objects.
- **Light surfaces** (`U.uLt`): the city shader skips its fine extra layers and mirror reflections. One number, no recompiling. On Low from the start; otherwise it comes on by itself.
- **Order when slow:** picture to 86% → film look off → light surfaces → smaller picture → fewer people. What the phone needed is remembered for a week (`lr-auto`).
- **Landmarks far away** use a lighter triangle list over the same points (`tools/lm-pack`, two steps). Distances now depend on the graphics level (`TIER` in `game.js`); on Low a phone shows the light version from close by, so `pack.mjs` keeps board letters whole. The danav fight always uses the full model.
- **Rider:** 32k → 8k triangles on phones.
- Software renderer at the same spot: 1.96 → 1.0 µs per pixel (city shading), triangles at the Rumi start −107k before the lighter rider.

## Old city models (22 Dec, night)
Per frame on a phone view, before → after: Rumi chowk 1,612k → 711k triangles, Burlington 1,511k → 646k, Imambara gate 1,856k → 685k. Same picture.
- Parked rickshaws, autos and tangas: near model, light copy, nothing beyond 170 m (`parked()`).
- Models over 20k triangles are drawn in 55 m blocks, each with its own detail by distance (`lmBlocks()`). When no block needs full detail, the whole building is one light mesh and one draw.
- Empty instanced pools hide themselves: three.js sorts and binds them every frame even with nothing in them.
- Ridable ground and walls of a landmark are worked out in a worker (`lgCalc`), kept in cm, and freed with the landmark.
- Crowd and parked vehicles are set up in the menu (`hSetup()`), not on first approach.
- `tools/phone-test` checks all this in about a minute.

## Public rooms of 20 (23 Dec)
- One player's phone runs the danavs, the server only passes messages on. Danavs 5 times a second, near players 7 times, far players once in 2 s, board once a second.
- Only the 5 nearest players are drawn as full fighters on a phone (8 on a computer, within 150 m), borrowed from the riders already in memory. Everyone else is a name: one mesh, one draw, 0.007 ms a frame.
- Simulated phone (4× slower), alone → 20 in the room: median 16.7 → 16.7 ms, longest frame 33 → 33 ms.
- Data in a full room: about 3 KB/s down for each player, under 2 MB for a 10-minute night (measured with short names and 4 danavs).
- Cloudflare free plan, per day: 100,000 requests and 13,000 GB-s. 20 incoming socket messages count as 1 request, outgoing ones are free. A player near others sends about 7 messages a second, so a full night costs about 210 requests: roughly 450 player-nights a day. The room's time is about 28 hours a day over all rooms.
- `tools/rooms-test.mjs` checks the server with 20 simulated players (run `npx wrangler dev` in `rooms/` first).

## Fight without hitches (23 Dec)
First 14 s of a night at Husainabad, simulated phone (4× slower), longest frame: about 230 ms → 50–67 ms.
- Height map of big buildings (`topSoon`): made in 4 ms slices when a fight is near, not at the moment a danav arrives.
- Buildings a danav will hit (`rdSoon`): cut into pieces while it walks up and winds up; the blow only sets them flying.
- Doom Raja's model: faster decoding.
- Race with 2 ghosts: same frame times as without (one mesh and one draw each).
- Festival nights: same median as normal nights.

## Data for profiles and boards
- One message of about 200 letters after each round, one when the khaata is opened. A race run is about 3 KB up, three ghosts about 8 KB down, only when a race is chosen.
- Nothing is asked before the first round is over or the khaata is opened, except the small festival list.

## After Ricky's phone work (24 Dec)
Simulated phone (CPU 6× slower), all 13 spots of `tools/phone-test`:
- Low (default on Android): 81k-347k triangles, 32-95 draws, longest frame 71 ms.
- Ultra (default on iPhone and iPad): 179k-666k triangles, 70-200 draws, longest frame 125 ms.
- After changing one of our models run `node pack.mjs <name>`, or the phone shows the old light version.

## Smaller streets (#10, 24 Dec)
5,900 km of lanes and 430,000 more houses outside the old city.
- The streets of a region come with its tile file and leave with it (`stAdd`, `stDrop`): about 600-2,300 pieces in memory instead of 92,000. Nothing more to load at start.
- Main roads stay whole; a chain of short pieces for route finding exists only while the lanes are loaded. Route search: 0.2 ms nearby, 3 ms across the city.
- Race routes look away from the lanes (`NOD`), so they are the same for everyone.
- Simulated phone (4x slower), 90 km/h through Gomti Nagar, Indira Nagar and Alambagh: median 16.7 ms, 99% 23 ms, worst 40 ms, no frame over 50 ms. 100-110k triangles, 37-45 draws.

## Flyovers (24 Dec)
75 km of raised roads, 9,336 deck pieces of 8 m.
- Drawn inside the city tiles (`flyTile`), so they load and leave with them: no extra draw calls.
- Riding, parapets and pillars ask a 32 m grid (`flyNear`), at most a handful of pieces.
- Heights and pillars are worked out before (`src/map/flyovers.py`), 63 kB.
- Ride over the Lohia Path flyovers on a simulated phone (4x slower), same as before them: median 16.6 ms, 99% 22 ms, worst 30 ms.

## Level by itself (#280, 26 Dec)
Every Android phone starts on Low. `LU` in `game.js` moves it up, one level at a time, never above High.
- **Proof while riding:** 20 s with calm frames, the picture at the full size of the level, and little of our own time in the frame (under 8.5 ms for Medium, 7.5 ms for High). At 60 pictures a second the frame time alone says nothing, so the graphics chip is asked: its own timer (`EXT_disjoint_timer_query_webgl2`), or a few pictures drawn and waited for in the pause where there is no timer.
- **The change** happens after one quiet second in the menu, a pause of a free ride or delivery, or on a result card. Never in a race, a fight or a room with friends. Shaders are made there, then the new level is measured; over 12.5 ms a picture it goes straight back.
- **Trial:** one minute of play. Four slow seconds and it goes back (in a race or fight: when that is over) and rests for 7 days (`lr-up`). Every step down, also after a crash (`lr-live`), starts the same 7 days.
- **Not at all:** level chosen by hand, Thanda, `deviceMemory` 3 or less; without that number only with 8 cores or more.
- Making the shaders of High stands still for up to 0.9 s once, while the pause card is open.

## Start of the game (#285, 26 Dec)
New player, phone, 10 Mbit/s and 60 ms, text files packed as Cloudflare does. Start is tapped 1.5 s after the menu, or 8 s after it.

| | Before | After |
|---|---|---|
| Menu, new player | 17.4-18.6 s, 21.8-22.2 MB | 12.8-13.8 s, 15.8-16.1 MB |
| Menu, player who last chose Delivery by day | 14.7 s, 18.2 MB | 11.6 s, 14.0 MB |
| Menu, CPU 6 times slower | 24.4-26.6 s | 18.8-21.5 s |

| Mode | Page to play, quick tap: before | after | Tap to play after 8 s in the menu: before | after | MB 20 s into play: before | after |
|---|---|---|---|---|---|---|
| Danav night | 21.2 s | 18.0 s | 1.9 s | 0.5 s | 32.6 | 30.8 |
| Delivery | 19.6 s | 18.0 s | 0.5 s | 0.6 s | 30.0 | 29.0 |
| Race | 19.8 s | 18.3 s | | | 31.7 | 30.7 |
| Darshan | 19.5 s | 18.0 s | | | 29.9 | 29.0 |
| Christmas | 37.0 s | 31.6 s | | | 49.9 | 46.0 |

A very quick tap waits 3-4 s on the button ("Taiyaar ho rahe hain") for people, cars and rider, so nobody rides through an empty city. Before, that wait was in the loading card.

What changed:
- People, cars, animals and the rider on the bike come right after the menu (`lateGo`), then the sounds. The danav stage of the menu has its own fighters.
- The road, the night, the bike and the first landmark are asked for when 12 of the 18 first files are here (`lateList`), so they fill the time in which those are unpacked.
- The wardrobe pictures (1 MB) only come for somebody who wears something from it.
- Far landmarks wait until people and cars are here.
- The film of the loading card: 1.93 -> 1.09 MB (x264, crf 32, same size and length). No difference seen side by side.
- Setting up people and cars is cut into short steps (`breath`): with the CPU 6 times slower at most one piece of 216-223 ms, mostly none over 150 ms. Uncut it was 430 ms.

What a new player gets and when:

| Asked for | Sum | Files, with kB sent |
|---|---|---|
| Before the menu | 16.6 MB | index.html 526, ld_poster.webp 100, manifest.webmanifest <1, ld_bike.webp 17, ld_film.mp4 1090, world.json 1, roads.jz 161, land.json 11, relocate.json 2, areas.jz 49, meshopt_decoder.js 7, road_names.json 4, poi.json 3, places3d.json 12, metro.json 8, flyovers.jz 7, road_state.json 1, bus_routes.json 5, city.jz 84, police.jz 95, photo5.webp 199, log.jz 218, photo4.webp 676, raat.jz 67, photo3.webp 465, photo2.webp 847, carts.jz 103, riders.jz 143, photo.webp 641, imp.jz 496, props.webp 299, raja.json 7, models.jz 554, color.webp 1409, normal.webp 465, events.json <1, sky.jpg 103, photo7.webp 538, road.webp 482, road_n.webp 61, favicon.png 5, icon192.png 70, photo6.webp 518, utsav.jz 88, sky_raat.jpg 82, rumi_raat.jpg 48, raja.webp 435, raja2.jz 183, rider_hero.webp 531, fly_hero.jz 463, dev.jz 262, lm_rumi.mbin 560, fly_jacket.jz 47, rider_jacket.webp 73, fly_didi.jz 55, rider_didi.webp 166, fly_uncle.jz 47, rider_uncle.webp 119, fly_aunty.jz 57, rider_aunty.webp 165, r_0_0.jz 166, o_0_0.json <1, lm_nadi.mbin 703, tops.jz 24, lm_husn.mbin 399, qroar1.mp3 73, qroar2.mp3 59, qtrailer.mp3 402, doomraja.mp3 127, yodha.mp3 145, rider_hero.jz 602, lm_gate.mbin 17 |
| In the menu, right after it | 10.5 MB | lm_pulb.mbin 190, lm_asfi.mbin 527, rider_hero_raja.jz 344, sfx.jz 273, people.jz 442, photo8.webp 611, cars.jz 144, photo9.webp 677, park.jz 694, lm_imam.mbin 1167, yuddh.jz 636, lm_azad.mbin 983, awaaz.jz 1925, lm_clock.mbin 377, lm_bara.mbin 450, lm_chbag.mbin 200, lm_chhota.mbin 682, lm_kgmu.mbin 91, lm_jama.mbin 43 |
| First 20 s of Delivery, Race, Danav night, Darshan, Christmas | 0.2 MB | eng_raja.jz 207, fight.json 2 |
| First 20 s of Christmas | 20.0 MB | r_2_2.jz 155, r_2_1.jz 142, lm_metrocar.mbin 2, christmas/Game/xmas.js 27, lm_hzc.mbin 932, christmas/Characters/Shared/fighter.js 4, christmas/Characters/Shared/glb.js 2, christmas/Characters/Shared/materials.js 2, christmas/Characters/Shared/rig.js 5, christmas/Animations/Krampus/clips.js 5, christmas/Animations/DarkSanta/clips.js 4, christmas/Characters/DarkSanta/santa.js 3, christmas/Effects/Snowfall/snow.js 3, christmas/Testing/BattleArena/sound.js 2, christmas/Game/clips.js 2, christmas/Church/church.js 8, christmas/Game/film.js 6, christmas/Game/colossus.js 28, christmas/Game/net.js 3, christmas/Animations/Shared/gait.js <1, christmas/Church/places.js 3, christmas/Church/stand.js 3, christmas/Characters/Krampus/krampus_lod.glb 1833, christmas/Characters/DarkSanta/santa_lod.glb 3637, lm_cathedral.mbin 341, lm_sibtain.mbin 15, lm_hzw.mbin 210, lm_hzb.mbin 1030, lm_hzd.mbin 1119, lm_ganjwall.mbin 13, lm_hza.mbin 1366, lm_xyard.mbin 499, xhall.jz 698, lm_xbay.mbin 5, lm_xsign.mbin 16, lm_xtick.mbin 3, christmas/Audio/santa_happy.mp3 62, christmas/Audio/santa_chhodo.mp3 33, christmas/Audio/santa_baari.mp3 45, christmas/Audio/carol.mp3 228, christmas/Audio/bell.mp3 56, lm_vmd.mbin 373, lm_bapu.mbin 5, lm_lokb.mbin 376, lm_vmc.mbin 608, lm_gpo.mbin 233, lm_ganjmall.mbin 16, lm_metro_kdsinghbabusta.mbin 44, lm_vidhan.mbin 747, christmas/Audio/colossus_aaya.mp3 45, christmas/Audio/colossus_dahad.mp3 50, christmas/Audio/colossus_hasi.mp3 42, christmas/Audio/colossus_ant.mp3 40, christmas/Characters/Colossus/colossus_lod.glb 3457, lm_stadium.mbin 14, lm_vmb.mbin 562, lm_saadat.mbin 88, lm_vma.mbin 652, lm_baradari.mbin 52 |
| First 20 s of Darshan | 0.0 MB | darshan.json 4 |
| First 20 s of Race | 1.7 MB | bijli.jz 254, nawab.jz 280, toofan.webp 368, rider_didi.jz 230, rider_uncle.jz 192, toofan2.jz 203, rider_jacket.jz 193 |
| First 20 s of Danav night, Christmas | 2.7 MB | qayamat.mp3 2698, switch.mp3 15 |
| First 20 s of Danav night | 0.8 MB | doom.json 361, doom.webp 442 |
| First 20 s of Delivery, Race, Darshan | 1.7 MB | gaana_n1.jz 1267, rj_n.jz 416 |

Later, only when needed: the other landmarks and region files on the way, other songs and stations, other bikes and riders, the fair, Paul's shop.

Still big: `color.webp` (1.4 MB) and the first five `photo*.webp` (2.8 MB), all in the city shader from the first picture on, and the dinosaurs in `park.jz` (0.3 MB, only for one park).
