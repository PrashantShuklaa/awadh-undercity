# Backbone: what every change has to respect

The short list of what was agreed. Read it before starting an issue; details are in the issues and in `CLAUDE.md`.

## What the game is
- Lucknow as people know it: real streets, real distances, fun, today's city. A link opens it, on any phone, for free.
- We stay on Three.js. Good models, light and movement make the look, not another engine.
- v2.0 is speed, quality and graphics. v2.1 is one story game: a day and a night in Lucknow. Lucknow Darshan stays separate.

## In this order when two things pull apart
1. It runs smoothly on a cheap phone (budgets in `CLAUDE.md`, checked with `tools/phone-test`).
2. It is pleasant to play: riding, walking and people feel natural.
3. It looks beautiful.
4. It has more things in it.

## People
- Bodies have real depth; a walk follows measured human movement; feet do not slide.
- Nobody walks through anybody. People may pass close by.
- Few models, many people: colours of clothes, size and pace differ, by the graphics card and not by new pictures.
- No face of a well-known real person.

## City
- Homes look like homes of Lucknow, different in the old city, the colonies and the new areas; built from a few parts by rule and by map data.
- Holy places of every faith are treated alike: no vehicle goes in, one parks at the gate and walks. In every mode.
- Shops, hoardings and vehicles have made-up names. Heritage and public buildings keep their real ones.

## Story
- Neutral: the villain is greed, never a community or a religion. No side taken.
- Told by animation and voice in Awadhi, not by cards. Nothing comes before the Doom Raja film.

## Children play this
- No paid luck, no pay to win, no open chat, no pressure tricks, at most one message a day.

## Things from the internet
- First look whether a good, light and free one exists.
- Free with credit: use it and put the credit on the Credits page. Write source and licence into the table below.
- Not for commercial use, unclear or paid: do not use it, build our own or ask first.

| What | From | Licence | Used for |
|---|---|---|---|

## How work goes
- One issue, one branch, one PR into `develop` of the fork. Pictures and numbers before and after.
- First Hazratganj, then the whole city.
- Look at it on the Deployment link, then on a real phone, then a PR to Rishabh.
- Big ideas are talked through before anybody builds them.
- Look at what is new in Rishabh's repo before starting and before every PR.
| Measured walking (11 recordings) | CMU Graphics Lab motion capture library, mocap.cs.cmu.edu | free for research and commercial projects, thanks asked for | the walk of all people (`src/people/gait.py`) |
