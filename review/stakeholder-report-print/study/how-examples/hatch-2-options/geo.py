"""Tracks and cars for the drawings, from the width study itself (sweep2.py, check_sweep.py, make_sims.py). mm: s = from the wall centre, + outside; x = from the kitchen track, + west."""
import sys, math; sys.dont_write_bytecode = True; sys.path.insert(0, 'C:/Users/Matthew/Ron/out-2026-12-24/hatch-review/hatch-2-smaller/')
import sweep2 as W, check_sweep as K
from make_sims import sbend
def opt(n):
    a, b = opt0(n); return (a, b) if n[0] == '5' else (far(a), b)
def opt0(n):
    if n == '1': return W.variant('2tracks', -538, 1007)
    if n in ('2a', '2b', '2c'): return W.variant('2tracks', 100, {'2a': 900, '2b': 700, '2c': 559}[n])
    if n == '3': return W.variant('B', -600, 900, g=61, c=0)
    if n[0] == '4':
        a, b = W.variant('C', 100, 900, th={'4a': 12, '4b': 24}[n]); off = b.off; s0 = next(q[0] for q in b.p if q[0] > 100 and abs(q[1] - off) < .5); b.p = [q for q in b.p if q[0] <= s0] + [(s0 + u, off - v) for u, v in sbend(off, 900)]; b.p.append((3000, 0)); return a, b
    if n[0] == '5': return W.variant('D', th={'5a': 10, '5b': 20}[n])
    if n == '6': return W.variant('2tracks', -368, 793)
def far(a):
    s, x = a.p[-1]; a.p += [(s, x + i*20) for i in range(1, 230)]; return a
def cut(p, lo, hi, wmax, step=8):
    q = [(s, x) for s, x in p if lo <= s <= hi and x <= wmax]; return q[::step] + q[-1:]
def bodies(track, car, u0, u1, step):
    """outline polygons of a car moved along a check_sweep track"""
    B, tc, boxes = K.CARS[car][0]; out = []; u = u0
    while u < u1:
        s, x, _ = track.at(u); a, b = u + tc - 1e-6, u + tc*1.2
        for _ in range(30):
            c = (a + b)/2; S, X, _h = track.at(c)
            if math.hypot(S - s, X - x) < tc: a = c
            else: b = c
        d = math.hypot(S - s, X - x); us, ux = (S - s)/d, (X - x)/d; ms, mx = (s + S)/2, (x + X)/2
        out.append(([[(ms + l*us - v*ux, mx + l*ux + v*us) for l, v in ((l0, -w), (l1, -w), (l1, w), (l0, w))] for l0, l1, w in boxes], (ms, mx), ((s, x), (S, X)))); u += step
    return out
