# Homes of Lucknow: how they look and how the game builds them

Issue #287. Sizes are the middle values of the houses in our own map data (`data/r_*.json`, `data/o_*.json`, 700 m round the centre of an area). These boxes come partly from OpenStreetMap outlines and partly from the rules in `src/map/buildings.py`, so they are a working size, not a survey.

| | Old city | Colonies, 60s to 90s | New areas | Villages and edge |
|---|---|---|---|---|
| Where | Chowk, Husainabad, Aminabad, Daliganj, Aishbagh | Indira Nagar, Aliganj, Rajajipuram, Alambagh, Nirala Nagar, Mahanagar | Gomti Nagar and its Khands, Gomti Nagar Extension, Golf City, Vrindavan | Dubagga, Matiyari, Chinhat, Telibagh, Amausi |
| Width x depth | 9 x 10 m (6 to 12 wide) | plot 11 x 13.5 m; Alambagh galis 8 x 9 m | plot 11.5 x 13.5 m, towers 18 to 24 m | 8 x 9 m |
| Floors | 2 to 3, Aminabad up to 4 | 2 to 3 | 2 to 4, flats 8 to 13 | 1 to 2 |
| Setback | none, wall to wall on a lane of 3 to 5 m | about 3 m of yard | about 3 m; open parking below on builder floors | little or none |
| Boundary wall | none, a raised step (chabutra) at the door | plaster, 1.1 to 1.5 m, posts, iron gate | stone, brick or paint, slatted gate, clipped hedge | rare |
| Roof | flat, little arches on the edge or deep eaves, tank | flat, solid parapet, stairs room (mumty), round tank, washing, pots | flat, stairs room, two tanks | flat, posts and iron rods left for the next floor |
| Balconies | jharokha, small iron balcony, long wooden one | half the front: railing, jali or solid | side to side, glass or rail | none |
| Windows | arched, louvred shutters | iron grille under a chhajja | large, dark glass | small, grille |
| Colours | ochre, cream, faded green and turquoise, pink, worn plaster, some thin old brick | cream, yellow, pista, sky blue, peach, pink, coloured band at each floor | white, greys, beige with one strip of brick, wood or stone | bare brick, or bright blue, green, pink |
| Ground floor | shops with shutters under the home, arched doors | home; shops on the main roads | cars, or home behind the wall; showrooms on main roads | home, tin sheet over the door |

What each colony leans to (made up for the game, to tell them apart): Indira Nagar cream and yellow, Aliganj peach and pink, Rajajipuram green and blue, Alambagh blue and yellow, Nirala Nagar and Mahanagar white and grey. Hazratganj, Lalbagh, Qaisarbagh and the Cantonment keep the look they had.

## Where this comes from
- Lanes of 3 to 5 m with houses of several floors: [Architecture of Lucknow](https://en.wikipedia.org/wiki/Architecture_of_Lucknow).
- Lakhauri brick, jharokha windows, jali, large eaves, pale outside walls in Chowk: [student survey of Chowk](https://www.slideshare.net/slideshow/vernacular-architecture-lucknow-chowk/142164288).
- Workshops and shops below, the owner's home above: [The many lives of Lucknow's houses](https://www.sahapedia.org/many-lives-lucknows-houses).
- Setback 3 m in front for plots of 150 to 500 m2, up to 3 or 4 floors over open parking: [summary of the UP building rules 2025](https://infralens.in/dcr/setbacks/lucknow) (marked as a draft there; not checked against the official text).
- Indira Nagar planned from about 1970, houses turned into shops: [talk by a former chief architect of the housing board](https://www.slideshare.net/slideshow/revisiting-indira-nagar-a-contemporary-urban-agglomeration-in-lucknow/250412015).
- Tank and stairs room on the roof, terraces for drying clothes: [terrace guide](https://www.studiomatrx.org/guides/terrace-planning-india).
- No source gave measured colours, balconies or gates per area. Those rows are general knowledge of north Indian towns: please correct them if you know better.

No picture or model was taken from the internet. Windows, doors and cooling units are cut out of the wall pictures the game already has.

## How it is built (`src/game.js`, "homes of Lucknow")
- `ghrArea` gives the kind of area (0 old, 1 colony, 2 new, 3 edge, 4 keep) for each quarter of a tile. A new area goes into `GHKN`; its leading colours into `GHLEAD`.
- `ghrLook` picks wall picture, ground floor and paint from the number each house has in the map data. The same house looks the same every time. Position, size and what one bumps into never change.
- Plain body, made with the tile: `house` (rows), `kothi` (colony), `villa` and `ghrStilt` (new areas), `mart` (showrooms).
- Parts for near by, `ghrBits`: grilles, chhajja, jharokha, tank stands, washing, plants, pipes, dishes. `ghrStep` makes them for tiles near the rider, stopping after about 1.4 ms in a frame, and `ghrJoin` puts them at the end of the same tile mesh. Beyond that distance the end is not drawn (`setDrawRange`). No extra draw, material or picture.
- Distance to the edge of the tile: Low 45 m, Medium 75 m, High 105 m, Ultra 150 m, computer 170 m. On Low there are fewer bars and no plants or washing.
- When a danav breaks a house, its parts break with it (`ghrRg` in `rdCutG`).
