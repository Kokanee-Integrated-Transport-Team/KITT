window.kittRun4 = () => {
  const K = window.kittTest; if (!K) return 'script failed'; K.setRun(false);
  const $ = i => document.getElementById(i), o = {}; let seed = window.SEED||5; const R = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return (seed >> 8) % n };
  const near = () => { const p = K.trains.filter(t => t.on).map(t => { const H = K.headAt(t), a = []; for (let d = 1; d < t.L; d += 4) a.push(K.spot(t, H - d)); return a }); for (let a = 0; a < p.length; a++) for (let b = 0; b < a; b++) for (const u of p[a]) for (const v of p[b]) if (Math.hypot(u[0] - v[0], u[1] - v[1]) < 6) return 1; return 0 };
  const S = () => K.trains.filter(t => t.on).map(t => t.id + (t.dir === false ? '<' : '>') + (t.st || t.path.map(e => e[0]).join('/')) + (t.turn ? '!' : '') + (t.q && t.q.length ? '*' : '') + (t.job ? 'j' + t.job.st + t.job.to : '')).join(' ');
  const setSpd = v => { $('speed').value = v; $('speed').dispatchEvent(new Event('input')) };
  const run = (n, opt = {}) => {
    const r = { red: 0, pass: 0, touch: 0, wait: 0, who: '', idle: 0, tot: 0, made0: K.state().made, ask: 0, y: 0, g: 0, all: 0 }, st = {}, tt = {}; r.turns = [];
    for (let i = 0; i < n; i++) {
      if (opt.order && opt.order.includes(i)) { for (let q = 0; q < 2; q++) { const B = [...document.querySelectorAll('.ord button')].filter(b => !b.hidden); B[R(B.length)].click(); r.ask++ } K.setRun(false) }
      if (opt.cx && i % opt.cx === opt.cx - 1) { const b = [...document.querySelectorAll('#clocks [data-x]')]; if (b.length) { b[R(b.length)].click(); r.cx = (r.cx || 0) + 1; K.setRun(false) } }
      if (opt.mixr && i % opt.mixr === 0) K.trains.forEach(t => { if (!t.on) return; const ph = +document.body.dataset.phase; const b=t.id[0]==='b'; t.free = b && !R(3); t.loop = ph === 1 ? 'w' : ph === 3 && R(3) ? 'whole' : b && R(2) ? 'w' : 'kitchen'; t.opt = new Set((ph === 1 ? [] : ph === 2 ? [] : [...[], 'north', 'south']).filter(() => R(2))) });
      if (opt.turn && opt.turn.includes(i)) { const c = K.trains.filter(t => t.on && t.dir !== false && !t.turn); if (c.length) { const t = c[R(c.length)], b = $('p-' + t.id); if (b.getAttribute('aria-pressed') !== 'true') b.click(); $('turn').click(); K.setRun(false); tt[t.id] = i } }
      K.draw(); if (i % 20 === 0) for (const s of K.sig) { r.all++; if (s.v === 1) r.y++; if (s.v === 2) r.g++ }
      for (const t of K.trains) if (t.on) {
        const e = t.path[t.path.length - 1], g = K.sig.find(s => s.s === e[0] && s.f === e[1]), h0 = t.h, m = K.step(t, 33); r.tot++; if (!m) r.idle++;
        st[t.id] = m > 0 || t.wait > 0 ? 0 : (st[t.id] || 0) + 1; if (st[t.id] > r.wait) { r.wait = st[t.id]; r.who = S() }
        if (g && h0 <= g.o && (t.path[t.path.length - 1][0] !== e[0] || t.h > g.o)) { r.pass++; if (!g.v) { r.red++; if ((r.log = r.log || []).length < 6) r.log.push(i + ' ' + t.id + ' ' + g.s + (g.f ? '>' : '<') + ' ' + t.path.map(x => x[0]).join('/') + ' ' + t.loop + [...t.opt] + (t.free ? 'F' : '') + (t.job ? 'j' + t.job.st : '')) } }
        if (tt[t.id] !== undefined && !t.turn && t.dir === false) { r.turns.push(t.id + ' ' + Math.round((i - tt[t.id]) * .033)); delete tt[t.id] }
      }
      if (i % 50 === 0) { const n = near(); if (n) (r.log = r.log || []).push('TOUCH ' + i + ' ' + K.trains.filter(t => t.on).map(t => t.id + (t.rev ? 'r' : '') + (t.dir === false ? '<' : '>') + t.path.map(e => e[0]).join('/') + '@' + Math.round(t.h) + ' L' + Math.round(t.L) + (t.crOn ? ' cr' : '')).join('  ')); r.touch += n }
    }
    return `${r.pass} passes, ${r.cx || 0} cancelled, ${r.red} red, ${r.touch} touches, wait ${Math.round(r.wait * .033)} s${r.wait > 1500 ? ' [' + r.who + ']' : ''}, idle ${Math.round(r.idle / r.tot * 100)} %, beers ${K.state().made - r.made0}/${r.ask}, turns ${r.turns.join(',')}${Object.keys(tt).length ? ' LEFT ' + Object.keys(tt) : ''}, yellow ${Math.round(r.y / r.all * 100)} % green ${Math.round(r.g / r.all * 100)} %` + (r.log ? ' LOG ' + r.log.join(' | ') : '') + (() => { let k = 0; while (k < 9000 && (K.state().wait || K.state().jobs.some(j => j !== null))) { for (const t of K.trains) if (t.on) K.step(t, 33); k++ } return ' drained after ' + Math.round(k * .033 * +$('speed').value / 60) + ' min, left ' + K.state().wait + '/' + K.state().jobs.filter(j => j !== null).length  + (k > 8999 ? ' STUCK ' + S() + ' // ' + (() => { const l = []; for (let q = 0; q < 6; q++) { for (let z = 0; z < 60; z++) for (const t of K.trains) if (t.on) K.step(t, 33); l.push(S()) } return l.join(' // ') })() : '') })();
  };
  o.K = K; o.run = run; o.S = S; o.setSpd = setSpd; o.R = R; o.$ = $; return o;
};
