// Measuring harness for the test copy. Runs after the page script; reads window.CASE and window.SEEDS; writes JSON to the page.
(() => {
  const K = window.kittTest, C = window.CASE, out = []; K.setRun(false);
  const $ = i => document.getElementById(i), DT = 34, SPD = 10; $('speed').value = SPD; $('speed').dispatchEvent(new Event('input'));
  const Q = DT * SPD / 1000; // seconds of real-speed time in one step: 0.34 s, the longest step the page itself takes
  let seed = 1; const R = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return (seed >> 8) % n };
  const on = () => K.trains.filter(t => t.on), T0 = () => K.T0() / 1000;
  const near = () => { const p = on().map(t => { const H = K.headAt(t), a = []; for (let d = 1; d < t.L; d += 4) a.push(K.spot(t, H - d)); return a }); const r = []; for (let a = 0; a < p.length; a++) for (let b = 0; b < a; b++) { let hit = 0; for (const u of p[a]) { for (const v of p[b]) if (Math.hypot(u[0] - v[0], u[1] - v[1]) < 6) { hit = 1; break } if (hit) break } if (hit) r.push(on()[a].id + '+' + on()[b].id) } return r };
  const S = () => on().map(t => t.id + (t.dir === false ? '<' : '>') + (t.st || t.path.map(e => e[0]).join('/')) + (t.turn ? '!' : '') + (t.q.length ? '*' : '') + (t.job ? 'j' + t.job.st + t.job.to : '')).join(' ');
  // place every train at a random jam-free set of standing places, in the wanted directions
  const place = dirs => { const own = K.own(); for (const r in own) delete own[r]; const T = on(), D = T.map(t => dirs[t.id] !== '<'); T.forEach((t, i) => { t.dir = D[i]; t.turn = 0; t.job = null; t.at = -1; t.wait = 0; t.q = []; t.sp = 0; t.stall = 0; t.pkd = 0; t.rev = false; t.crOn = 0; t.go = 0; t.free = false; t.off = null });
    const set = [...K.safeSet(T, D)]; if (!set.length) return 0; for (let k = 0; k < 400; k++) { const P = set[R(set.length)].split(','); for (const r in own) delete own[r]; let ok = true; T.forEach((t, i) => { if (!ok) return; t.st = P[i]; t.path = [[P[i], D[i], 0]]; t.h = K.room(t); const cs = K.ahead(t, 1e9).filter(c => c.body); if (!cs.every(c => K.free(c, t))) ok = false; else cs.forEach(c => c.r.forEach(r => own[r] = t.id)) }); if (ok) { K.mark(); return set.length } } return -1 };
  const keyOf = P => P.join();
  // the track with name r is set aside for train y: is y on it, or how far away is its front still
  const gap = (y, r) => { const H = K.headAt(y); let far = 1e9; for (const c of K.ahead(y, 1e9)) if (c.r.includes(r)) { if (c.body) return 'on it'; far = Math.min(far, c.a - H) } const m = far / 36.1; return m > 1e6 ? 'on it' : m < 2 ? 'under 2 m away' : m < 5 ? '2 to 5 m away' : m < 10 ? '5 to 10 m away' : 'over 10 m away' };
  // why does train t stand still, and because of which train
  const why = t => { const T = K.crew(), own = K.own(), P = T.map(x => x.st), D = T.map(x => x.dir), i = T.indexOf(t); if (i < 0) return ['other', ''];
    const J = T.filter(K.goalOf).sort(K.first1)[0];
    if (t.q.length) { const cs = K.ahead(t, 1e9); for (const c of cs) if (!c.body) for (const r of c.r) if (own[r] && own[r] !== t.id) return ['track held', own[r], gap(K.trains.find(q => q.id === own[r]), r)]; for (const c of cs) if (!c.body) for (const q of T) if (q !== t) for (const k of K.ahead(q, 1e9)) if (k.r.some(r => c.r.includes(r)) && k.n < c.n) return ['its turn at the turnouts', q.id]; return ['starting', ''] }
    if (T.some(x => x.turn === 1)) return ['a turn is being arranged', T.find(x => x.turn === 1).id];
    const all = K.hops(t, t.st, t.dir).filter(m => !m.w), hs = all.filter(m => K.cost(t, m) < 3), use = hs.length ? hs : all;
    if (J && J !== t) { const ok = use.find(m => K.okMove(P, i, m) && K.good(T, i, m)); if (ok) return ['the older order goes first', J.id] }
    if (J === t) { const g = i, z = K.goalOf(t), M = K.toGo(T, g, z), d0 = M.get(keyOf(P)); if (d0 > 0) { const C = []; T.forEach((x, k) => { for (const m of K.hops(x, x.st, x.dir)) if (!m.w && K.okMove(P, k, m)) { const N = [...P]; N[k] = m.to; if (M.get(keyOf(N)) === d0 - 1) C.push([(k === g ? 0 : 10) + K.cost(x, m), x, k, m]) } }); C.sort((a, b) => a[0] - b[0]); if (C.length && C[0][1] !== t) return ['another train must move first', C[0][1].id]; if (C.length) return ['starting', ''] } }
    for (const m of use) { const k = P.findIndex((q, j) => j !== i && (q === m.to || m.via.includes(q))); if (k >= 0) return ['next place taken', T[k].id] }
    for (const m of use) if (!K.good(T, i, m)) { const N = [...P]; N[i] = m.to; for (const k of T.map((_, k) => k).filter(k => k !== i).sort((a, b) => T[b].L - T[a].L)) { const f = a => a.filter((_, j) => j !== k); if (K.safeSet(f(T), f(D)).has(keyOf(f(N)))) return ['a jam would follow', T[k].id] } return ['a jam would follow', 'several'] }
    return ['the older order goes first', J && J !== t ? J.id : ''] };
  // follow the chain of waiting trains to the one at its head: is that one driving, standing at a lift, or standing too
  const root = t => { const seen = [t.id]; let x = t; for (let k = 0; k < 6; k++) { const w = why(x), y = K.trains.find(q => q.id === w[1]); if (!y) return [w[0], x.id]; if (y._m > 0) return ['driving', y.id, w[2] || (w[0] === 'its turn at the turnouts' ? 'not claimed yet' : '')]; if (y.wait > 0) return ['at a lift', y.id]; if (seen.includes(y.id)) return ['waiting in a ring', [...seen].sort().join('+')]; seen.push(y.id); x = y } return ['long chain', x.id] };
  const run = sd => { seed = sd * 7919 + 1; for (let i = 0; i < 5; i++) R(9);
    const r = { seed: sd, red: 0, passes: 0, touch: 0, beers: [], dead: '', stuck: 0, log: [] }, still = {}, w = {}, beers = {}; let quiet = 0, nstep = 0;
    // clear old orders
    for (let g = 0; g < 20; g++) { const b = document.querySelector('#clocks [data-x]'); if (!b) break; b.click(); K.draw() } K.setRun(false);
    r.safe = place(C.dirs); if (r.safe <= 0) { r.dead = r.safe ? 'could not place' : 'no jam-free placing exists'; return r }
    const step = () => { const order = [...on()].sort(K.first1); let any = false; for (const t of order) { const e = t.path[t.path.length - 1], g = K.sig.find(s => s.s === e[0] && s.f === e[1]), h0 = t.h, chk = g && h0 <= g.o && g.o - h0 < 4, v = chk ? K.clear(g)[0] : 1, m = K.go(t, DT); t._m = m; if (m > 0 || t.wait > 0) any = true; still[t.id] = m > 0 || t.wait > 0 ? 0 : (still[t.id] || 0) + Q;
        if (chk && (t.path[t.path.length - 1] !== e || t.h > g.o)) { r.passes++; if (!v) { r.red++; if (r.log.length < 5) r.log.push('RED ' + t.id + ' ' + g.s + (g.f ? '>' : '<') + ' | ' + S()) } } }
      if (++nstep % 10 === 0) { const n = near(); if (n.length) { r.touch++; if (r.log.length < 8) r.log.push('TOUCH ' + n + ' | ' + S()) } } quiet = any ? 0 : quiet + Q };
    const warm = (C.warm ? C.warm[0] : 300) + R(C.warm ? C.warm[1] : 900); for (let x = 0; x < warm; x += Q) step(); r.warm = warm; r.at0 = S(); if (quiet > 280) r.warmDead = Math.round(quiet);
    // the page's own Turn button, for the trains named in C.turn, one after the other
    if (C.turn) { r.turns = []; for (const id of C.turn) { const t = K.trains.find(t => t.id === id), b = $('p-' + id); if (b.getAttribute('aria-pressed') !== 'true') b.click(); const was = t.dir; $('turn').click(); K.setRun(false); const a = T0(); if (!t.turn) { r.turns.push([id, 'refused', $('out').textContent]); continue } if (C.during) break; while (t.turn && T0() - a < 5400 && quiet < 1200) step(); r.turns.push([id, t.turn ? 'not done' : was + '>' + t.dir, Math.round(T0() - a), quiet > 300 ? 'STILL ' + S() : '']) }
      if (!C.during) { const x2 = 60 + R(840); for (let x = 0; x < x2; x += Q) step() } r.at1 = S() }
    if (C.remove) for (const id of C.remove) { const t = K.trains.find(t => t.id === id); K.power(t, false); K.setRun(false) }
    const ask = to => { const n0 = new Set([...document.querySelectorAll('#clocks [data-x]')].map(b => b.dataset.x)); $('or-' + to).click(); K.setRun(false); K.draw() };
    if (!C.orders) return r; const dests = Array.from({ length: C.orders }, () => C.to[R(C.to.length)]), made0 = K.state().made; r.dests = dests; dests.forEach((to, k) => { if (k && C.gap) for (let x = 0; x < C.gap; x += Q) step(); ask(to) });
    const nums = [...document.querySelectorAll('#clocks [data-x]')].map(b => +b.dataset.x).sort((a, b) => a - b), t00 = T0(); nums.forEach((n, i) => beers[n] = { n, to: dests[i], t0: t00, at: S(), drive: 0, load: 0, unload: 0, queue: 0, wait: 0, by: {}, root: {}, d: 0, hist: [] });
    const cap = C.cap || (C.orders > 1 ? 10800 : 5400); quiet = 0; let left = nums.length;
    while (left && T0() - t00 < cap) { const z0 = Date.now(); step(); r.freeze = Math.max(r.freeze || 0, Date.now() - z0); const seen = {};
      for (const t of on()) if (t.job && beers[t.job.n]) { const b = beers[t.job.n]; seen[t.job.n] = 1; if (!b.train) { b.train = t.id; b.from = t.st; b.lp = t.job.lp; b.t0 = t.job.t0 / 1000; b.got = T0() } if (b.st !== t.job.st) { b.st = t.job.st; b.hist.push([t.job.st, Math.round(T0() - b.t0)]) } b.d = t.job.d || 0;
          if (t.wait > 0) b[t.job.st < 2 ? 'load' : 'unload'] += Q; else if (t._m > 0) b.drive += Q; else { b.wait += Q; const c = w[t.id]; if (!c || c.n !== t.job.n || still[t.id] <= Q * 1.5 || T0() - c.at > 5) w[t.id] = { at: T0(), v: why(t).slice(0, 2).join('|'), z: root(t).join('|'), n: t.job.n }; const k = (t.job.st < 2 ? 'to load|' : 'loaded|') + w[t.id].v; b.by[k] = (b.by[k] || 0) + Q; const z = w[t.id].z; b.root[z] = (b.root[z] || 0) + Q; if (still[t.id] > (b.long || 0)) { b.long = still[t.id]; if (b.long > 300) b.longAt = w[t.id].v + ' | ' + S() } } }
      for (const n of nums) { const b = beers[n]; if (!b.done && !seen[n]) { if (b.train) { b.done = 1; b.total = Math.round(T0() - b.t0); left-- } else b.queue += Q } }
      if (quiet > 300) { r.dead = 'all trains still for 5 min: ' + S(); const T = K.crew(), P = T.map(t => t.st); r.deadInfo = T.map((t, i) => t.id + (t.dir === false ? '<' : '>') + t.st + ' h' + Math.round(t.h) + ' goal ' + K.goalOf(t) + ' mark ' + Math.round(K.halt(t, t.path[t.path.length - 1])) + ': ' + (K.hops(t, t.st, t.dir).filter(m => !m.w).map(m => m.to + ' cost ' + K.cost(t, m) + (K.okMove(P, i, m) ? K.good(T, i, m) ? ' FREE' : ' jam' : ' taken')).join(', ') || 'none')); break }
      if (C.wall && Date.now() - window.T00 > C.wall) { r.slow = S(); break } }
    for (const n of nums) { const b = beers[n]; for (const k of ['drive', 'load', 'unload', 'queue', 'wait', 'long', 'got', 't0']) if (b[k]) b[k] = Math.round(b[k]); for (const o of [b.by, b.root]) for (const k in o) o[k] = Math.round(o[k]); b.d = +(b.d / 36.1).toFixed(1); if (!b.done) b.end = S(); r.beers.push(b) }
    return r };
  const say = () => { document.body.innerHTML = '<pre id=R>' + JSON.stringify(out).replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</pre>' };
  try { K.setPhase(3); let k = 0; for (; k < 30000 && !(K.mix() && !K.want()); k++) for (const t of on()) K.go(t, DT); K.trains.forEach(t => { if (!t.on) for (let i = 0; i < 5000 && !t.on; i++) { K.power(t, true); for (const x of on()) K.go(x, DT) } }); K.setRun(false);
    for (const p of ['a2', 'b', 'c', 'd', 'n']) K.setAct(p, C.act.includes(p)); if (C.off) C.off.forEach(id => K.power(K.trains.find(t => t.id === id), false)); K.setRun(false);
    const start = performance.now(); for (const s of window.SEEDS) { const a = Date.now(); const r = run(s); r.ms = Date.now() - a; out.push(r); if (Date.now() - window.T00 > (window.LIMIT || 70000)) break } } catch (e) { out.push({ exc: e.stack }) }
  say();
})();
