# Rooms server (Cloudflare Worker)

One worker, free plan. `worker.js` friend rooms (2-4, code) and the front door, `hall.js` public rooms of 20, `yodha.js` profiles, daily board, league, mohallas, race ghosts, reminder.

**Put it online**
```
cd rooms
npx wrangler login
npx wrangler deploy
```
The game uses the address in `MP.URL` (`src/game.js`), or `window.MP_URL` if a page sets it. New sites must be added to `OK` in `worker.js`.

If a worker called `awadh-rooms` already runs without this `wrangler.toml`, try `npx wrangler deploy --name awadh-rooms-test` first: it makes a second one and leaves the live friend rooms alone.

**Without the server** everything still plays: public nights with computer players, streak, missions and the daily danav on the phone itself. Boards, league and mohallas say that there is no net.

**Tests** (in another terminal: `npx wrangler dev --var TEST:1`)
```
node tools/rooms-test.mjs
node tools/yodha-test.mjs
```

**Kept about a player:** a random id from the phone, the name they typed, kills, streak, looks, mohalla, weekly ₹, best race runs, and the push address if they switched the reminder on. No login, no email, no location.
