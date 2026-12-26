// No vehicle gets into a holy place, on foot one does, and the roads beside it stay open. Run after every change to a holy place or its surroundings.
//   python3 -m http.server 8000            (in the repo, in another terminal)
//   cd tools/phone-test && npm install && node holy.js http://localhost:8000/ [from to]      (places from..to of the list, about 10 s each)
//   node holy.js URL lists                  races, ramps, stops, delivery and Darshan against all places
// Exit code 1 = something failed. CHROME=/path/to/chrome if Chrome isn't in the usual place.
const puppeteer = require('puppeteer-core'), fs = require('fs');
const URL_ = process.argv[2] || 'http://localhost:8000/', A = process.argv[3], B = process.argv[4];
const CHROME = process.env.CHROME || ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/google-chrome', 'C:/Program Files/Google/Chrome/Application/chrome.exe'].find(f => fs.existsSync(f));
const wait = ms => new Promise(r => setTimeout(r, ms));

/* everything below runs in the page */
function tools() {
  const P = LR.P, K = LR.keys, Z = i => LR.HOLY[i];
  const edge = (v, x, z) => { const q = LR.polyPush(v, x, z, 1e5); return LR.inPoly(v, x, z) ? -(q[2] - 1e5) : 1e5 - q[2] };    // metres outside the outline, inside is negative
  const put = (x, z, h, v) => { Object.assign(P, { x, z, h, yaw: h, v, vx: Math.sin(h) * v, vz: Math.cos(h) * v, vy: 0, y: Math.max(0, LR.ground(x, z, 0)), lean: 0, lv: 0, steer: 0, thr: 0, brk: 0, af: 0, pitch: 0, pv: 0, ap: 0 }); Object.assign(LR.J_, { air: 0, mega: 0, on: null }); LR.FL_.on = 0; Object.assign(LR.G, { life: 4, hitCd: 0, safe: 0 }); LR.NI_.on = false; LR.cars.length = 0; for (const k in K) K[k] = false };
  const wrap = a => Math.atan2(Math.sin(a), Math.cos(a));
  // one ride at the place. aim: keep steering at it. nitro, jump, fall: what else happens on the way
  const ride = (z, x, y, h, v, o) => {
    put(x, y, h, v); let min = 1e9, still = 0; LR.JH.L = o.jump ? [{ ...LR.JR.find(j => !j.k), x: x + Math.sin(h) * 1.5, z: y + Math.cos(h) * 1.5, h, s: Math.sin(h), c: Math.cos(h) }] : []; if (o.fall) LR.crash(v, 0, '');
    for (let i = 0; i < o.sec * 60; i++) { K.ArrowUp = true; if (o.nitro) { LR.NI_.f = 1; LR.NI_.on = true } if (o.aim) { const t = o.aim, d = wrap(Math.atan2(t[0] - P.x, t[1] - P.z) - P.h); K.ArrowLeft = d > .08; K.ArrowRight = d < -.08 }
      LR.step(1 / 60); if (LR.J_.air) HT.air = 1; if (LR.G.mode !== 'play') { LR.G.mode = 'play'; LR.G.life = 4 } const e = edge(z.v, P.x, P.z); if (e < min) min = e; if (Math.hypot(P.vx, P.vz) < .15) { if (++still > 90 && !LR.FL_.on) break } else still = 0 }
    for (const k in K) K[k] = false; return min };
  window.HT = { air: 0, edge, put, ride, wrap,
    /* from the gate and across every wall, straight and at a slant, fast, with nitro, in a jump, in a fall, and pushing along the wall for a way in */
    rides(i) { const z = Z(i), v = z.v, W = Math.atan2(-z.o[0], -z.o[1]), R = [], mid = [(z.bb[0] + z.bb[2]) / 2, (z.bb[1] + z.bb[3]) / 2]; let n = 0, reach = 0;
      const go = (nm, x, y, h, sp, o) => { if (edge(v, x, y) < 1.05 || LR.ground(x, y) < -1) return; n++; const m = ride(z, x, y, h, sp, o); if (m < 3) reach++; if (m < .4) R.push(nm + ' ' + m.toFixed(2)) };
      const G = d => [z.g[0] + z.o[0] * d, z.g[1] + z.o[1] * d];
      for (const d of [4, 9, 16]) for (const s of [6, 16, 30]) go(`gate ${d} m ${s} m/s`, ...G(d), W, s, { sec: 3 });
      go('gate nitro', ...G(16), W, 38, { sec: 3, nitro: 1 }); go('gate jump', ...G(14), W, 26, { sec: 3, jump: 1 }); go('gate fall', ...G(7), W, 22, { sec: 4, fall: 1 }); go('gate, looking for a way in', ...G(8), W, 8, { sec: 12, aim: mid });
      for (let k = 0, j = v.length - 2; k < v.length; j = k, k += 2) { const dx = v[k] - v[j], dz = v[k + 1] - v[j + 1], l = Math.hypot(dx, dz); if (l < 2) continue; let nx = dz / l, nz = -dx / l; const mx = v[j] + dx / 2, mz = v[j + 1] + dz / 2; if (LR.inPoly(v, mx + nx * .2, mz + nz * .2)) { nx = -nx; nz = -nz }
        const hh = Math.atan2(-nx, -nz); for (const q of l > 40 ? [.15, .5, .85] : [.5]) { const x = v[j] + dx * q + nx * 6, y = v[j + 1] + dz * q + nz * 6; go(`side ${k / 2} at ${q}`, x, y, hh, 28, { sec: 2.5 }) }
        for (const a of [.8, -.8]) go(`side ${k / 2} slant`, mx + nx * 5, mz + nz * 5, hh + a, 24, { sec: 2.5 }); go(`side ${k / 2} nitro`, mx + nx * 3, mz + nz * 3, hh, 38, { sec: 1.5, nitro: 1 }); go(`side ${k / 2} jump`, mx + nx * 4, mz + nz * 4, hh, 24, { sec: 2, jump: 1 }); go(`side ${k / 2} fall`, mx + nx * 3, mz + nz * 3, hh, 20, { sec: 3.5, fall: 1 }); go(`side ${k / 2}, looking for a way in`, mx + nx * 4, mz + nz * 4, hh, 6, { sec: 8, aim: mid }) }
      LR.JH.L = []; const air = HT.air; HT.air = 0; return { n, reach, R, air } },
    /* roads and lanes near the place: how much of their width a bike can still use */
    roads(i) { const z = Z(i), S = new Map(), F = []; for (let x = z.bb[0] - 16; x < z.bb[2] + 16; x += 2.5) for (let y = z.bb[1] - 16; y < z.bb[3] + 16; y += 2.5) { const q = LR.near(x, y, 4, 2); if (q && q.d < 3) S.set((q.e.id ?? q.e.n) + '|' + Math.round(q.s / 2) + '|' + Math.round(q.e.L), [q.e, q.s]) }
      let least = 9, n = 0, at = null; for (const [e, s] of S.values()) { const c = LR.at(e, s), w = e.w / 2; let run = 0, best = 0, all = 0; for (let o = -w; o <= w; o += .25) { all += .25; if (edge(z.v, c[0] + Math.cos(c[2]) * o, c[1] - Math.sin(c[2]) * o) > 1.05) { run += .25; best = Math.max(best, run) } else run = 0 } n++; const k = best / all; if (k < least) { least = k; at = [Math.round(c[0]), Math.round(c[1]), 'w ' + e.w.toFixed(1), 'free ' + best.toFixed(1)] } }
      return { n, least: +least.toFixed(2), at } },
    /* walk to a spot, round what stands in the way */
    walk(x, y, sec, stop) { const F = LR.FT; let best = 1e9, bad = 0, side = 1, turn = 0; for (let i = 0; i < sec * 60; i++) { const d = Math.hypot(P.x - x, P.z - y); if (d < .8 || stop && stop()) break; if (d < best - .02) { best = d; bad = 0 } else if (++bad > 40) { turn = 45; bad = 0; side = -side; best = d + .5 } F.cy = Math.atan2(x - P.x, y - P.z) + (turn-- > 0 ? side * 1.2 : 0); K.KeyW = true; K.ShiftLeft = false; LR.step(1 / 60) } K.KeyW = false; return Math.hypot(P.x - x, P.z - y) } }
}

(async () => {
  const b = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: ['--use-angle=metal', '--mute-audio'] }), p = await b.newPage(), E = []; let bad = 0; p.on('pageerror', e => E.push(e.message));
  try {
    await p.setViewport({ width: 844, height: 390, isMobile: true, hasTouch: true, deviceScaleFactor: 1 });
    await p.evaluateOnNewDocument(() => { try { localStorage.setItem('lr-kh', '1'); localStorage.setItem('lr-wx', '"saaf"') } catch (e) {} });
    await p.goto(URL_); await p.waitForFunction('window.LR&&LR.ready===true&&(!window.LDC||LDC.ms)', { timeout: 60000, polling: 300 }); await p.evaluate(tools);
    if (A === 'lists') {
      const r = await p.evaluate(async () => { const D = (await (await fetch('data/darshan.json')).json()).parts.flatMap(q => q.s), F = [], M = LR.HOLY, chk = (w, x, z, m = 1.05) => { for (const q of M) if (HT.edge(q.v, x, z) < m) F.push(`${w} in ${q.n} (${Math.round(x)}, ${Math.round(z)})`) }; let n = 0;
        for (let i = 0; i < LR.RACES.length; i++) { const W = LR.raceWay(i); if (!W) { F.push('no way for race ' + i); continue } const X = W.x, Y = W.z; for (let k = 0; k < X.length; k++) { n++; chk('race ' + LR.RACES[i].n, X[k], Y[k]) } }
        for (const j of LR.JR) { n++; chk('ramp', j.x, j.z, 3) } for (let k = 0; k < LR.STARTS.length; k++) { n++; document.getElementById('place').value = k; LR.begin('free'); chk('start ' + LR.STARTS[k][0], LR.P.x, LR.P.z) }
        for (const o of LR.PLC) if (o.p) { n++; chk('place ' + o.n, ...o.p) } for (const o of LR.W_().poi || []) if (o.road) { n++; chk('stop ' + o.n, ...o.road) } for (const j of LR.JR) if (j.k === 1) for (let d = 100; d < 118; d += 3) { /* it always carries 109 m */ n++; chk('landing from the big ramp', j.x + Math.sin(j.h) * d, j.z + Math.cos(j.h) * d) } for (const s of D) { n++; chk('Darshan ' + s.n, ...LR.darRoad(s)) }
        return { n, F: [...new Set(F)], d: D.length } }); console.log(r.n + ' points of races, ramps, starts, stops; Darshan stops ' + r.d); for (const f of r.F.slice(0, 40)) console.log('  ' + f); bad += r.F.length;
    } else {
      await p.evaluate(() => { LR.setTod('din'); LR.begin('free') }); await wait(2500);
      const L = await p.evaluate(() => LR.HOLY.map(z => z.n)), from = +(A || 0), to = Math.min(L.length, +(B || L.length));
      for (let i = from; i < to; i++) {
        await p.evaluate(i => { const z = LR.HOLY[i]; HT.put(z.p[0], z.p[1], z.p[2], 0) }, i); await p.waitForFunction(i => { const z = LR.HOLY[i]; LR.P.x = z.p[0]; LR.P.z = z.p[1]; return LR.rdy() && (!z.k || LR.LMK[z.k] && LR.LMK[z.k].m) && LR.G.mode === 'play' }, { timeout: 25000, polling: 200 }, i).catch(() => E.push('not loaded: ' + L[i])); await wait(900);
        const rd = await p.evaluate(i => HT.roads(i), i), r = await p.evaluate(i => HT.rides(i), i);
        /* on foot: P at the gate, in, and back to the bike */
        await p.evaluate(i => { const z = LR.HOLY[i]; HT.put(z.p[0] + z.o[0] * .5, z.p[1] + z.o[1] * .5, z.p[2], 0) }, i); await wait(900); const f = await p.evaluate(i => ({ near: !!LR.FT.near, ok: LR.ftKey() }), i); await p.waitForFunction('LR.FT.on===1&&!LR.FT.go', { timeout: 15000 }).catch(() => {}); await wait(400);
        const w = await p.evaluate(i => { const z = LR.HOLY[i], P = LR.P, F = LR.FT; if (!F.on) return null; let deep = 0; const st = () => { deep = Math.max(deep, -HT.edge(z.v, P.x, P.z)); return deep > 12 }; HT.walk(z.g[0] + z.o[0] * 1.2, z.g[1] + z.o[1] * 1.2, 15); HT.walk(z.g[0] - z.o[0] * 6, z.g[1] - z.o[1] * 6, 12, st); HT.walk((z.bb[0] + z.bb[2]) / 2, (z.bb[1] + z.bb[3]) / 2, 14, st); const inn = +deep.toFixed(1); HT.walk(z.g[0] - z.o[0] * 1, z.g[1] - z.o[1] * 1, 30); HT.walk(z.g[0] + z.o[0] * 2, z.g[1] + z.o[1] * 2, 12); const back = HT.walk(F.bk.x, F.bk.z, 25, () => Math.hypot(P.x - F.bk.x, P.z - F.bk.z) < 3); return { inn, back: +back.toFixed(1) } }, i);
        await wait(500); await p.evaluate(() => LR.ftKey()); await p.waitForFunction('!LR.FT.on&&!LR.FT.go', { timeout: 6000 }).catch(() => {}); const e = await p.evaluate(i => ({ on: LR.FT.on, d: +HT.edge(LR.HOLY[i].v, LR.P.x, LR.P.z).toFixed(1) }), i);
        const fail = []; if (r.R.length) fail.push('vehicle in: ' + r.R.slice(0, 6).join(', ')); if (!r.air) fail.push('no jump'); if (!r.reach) fail.push('no ride came near'); if (rd.n && rd.least < .5) fail.push('road blocked'); if (!f.near || !w) fail.push('no P at the gate'); else if (w.inn < .8) fail.push('cannot walk in'); else if (w.back > 5 || e.on || e.d < 1) fail.push('not back on the bike');
        console.log(`${fail.length ? 'FAIL' : 'ok  '} ${String(i).padStart(2)} ${L[i].padEnd(30)} rides ${r.n}, at the wall ${r.reach}, in ${r.R.length} | road points ${rd.n}, free ${rd.n ? Math.round(rd.least * 100) + '%' : '-'} ${rd.n && rd.least < 1 ? rd.at.join(' ') : ''} | on foot ${w ? w.inn + ' m in, bike at ' + w.back + ' m' : '-'}${fail.length ? '\n       ' + fail.join('; ') : ''}`); if (fail.length) bad++ }
    }
    if (E.length) { console.log('errors: ' + [...new Set(E)].slice(0, 5).join(' | ')); bad++ }
  } finally { await b.close() }
  process.exit(bad ? 1 : 0)
})().catch(e => { console.error('FAILED', e.message, (e.stack || '').split('\n').slice(1, 5).join(' < ')); process.exit(1) });
