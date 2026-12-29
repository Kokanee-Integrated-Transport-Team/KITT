import os, sys, re, io; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
MAPF = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', '..', 'layout-map', 'index.html'))
src = io.open(MAPF, encoding='utf-8').read(); i0 = src.index('const P={N1:'); P = dict(re.findall(r"(\w+):'(M[^']+)'", src[i0:src.index('};', i0)]))
KIT = set('N1 L1 L3 E1 E2 CM CR NW NL S1 WLOW WC WB WJ WTOP'.split()); OFF = set('ARRS SM SS UT NM NS NB NA WYE'.split())
ph = lambda k: 3 if k in OFF else 2 if k in KIT else 1
C = {1: '#1a9fd8', 2: '#0000dd', 3: '#f08519'}
def tr(d, ox, oy, sc, x0=70, y0=114):
    out, nums = [], re.findall(r'[MHVQLCA]|-?[\d.]+', d); cmd = ''; j = 0
    for t in nums:
        if t in 'MHVQLCA': cmd = t; out.append(t); j = 0; continue
        v = float(t)
        if cmd == 'H': out.append(f'{ox + (v - x0)*sc:.1f}')
        elif cmd == 'V': out.append(f'{oy + (v - y0)*sc:.1f}')
        elif cmd == 'A': out.append(f'{v*sc:.1f}' if j in (0, 1) else t if j in (2, 3, 4) else f'{(ox + (v - x0)*sc) if j == 5 else (oy + (v - y0)*sc):.1f}'); j += 1
        else: out.append(f'{(ox + (v - x0)*sc) if j % 2 == 0 else (oy + (v - y0)*sc):.1f}'); j += 1
    r = ''
    for t in out: r += t if t in 'MHVQLCA' else (',' if r and r[-1] not in 'MHVQLCA' else '') + t
    return r
def thumb(n, sc=.25):
    t = S(214, 124); t.p(tr('M478 554.5H74.5V120H907.2V495.1H601V484M601 455V348.8', 2, 8, sc), '#ececef', 1.2)
    for k, v in P.items():
        if k in ('CR', 'NL'): continue
        if ph(k) < n: t.p(tr(v, 2, 8, sc), '#9a9ba0', 2)
        elif ph(k) == n: t.p(tr(v, 2, 8, sc), C[n], 3)
        else: t.p(tr(v, 2, 8, sc), '#d9dade', 1.2, dash='3 3')
    return t.html()
def sec(n, name, items): return f'<h2 style="color:{C[n]};margin-top:10px">Phase {n}: {name}</h2><div class="row" style="gap:12px;align-items:flex-start">{thumb(n)}<div style="flex:1">' + ul(items) + '</div></div>'
body = ('<div style="font-size:12px;color:#6c6d6f;margin-bottom:2px">Plans: grey, track of the phases before; bold colour, track the phase adds; dashed, later phases. Map scale.</div>'
    + sec(1, 'Windermere Line, the wellness room', [
        '<b>Loop through the wellness room</b> by both wall hatches; fridge, loading at A, unloading at B.',
        '<b>Blocks</b> WW, WT (A), WQ (bypass), the block at B, N2: 5, each with one tag reader.',
        '<b>Turnouts</b> FW, FE in use: a bypass at A lets other trains pass a beer train that waits or loads there. TW, TL, TN (lounge triangle) and TE (after B) laid, roughed in.',
        '<b>Trains</b> BEER-01 and FREIGHT-01 with 6 box cars, the number that exists today. A beer train without an order waits at A.',
        f'<b>Supports</b> {st("designed")}: H1 to H3, R1 to R8; 13 shelf pieces, 16.1 m; 52 anchors, type not chosen.',
        f'<b>Turning</b> {st("proposed")}: a plain loop turns no train; with the triangle and 3.2 m of N1 laid early it can, both ways.'])
    + sec(2, 'Nelson Line, the kitchen', [
        '<b>Loop around the kitchen.</b> From now on every train passes the wellness room, and with it A and B.',
        '<b>Blocks</b> N1, NW, S1, WC (C), WB: 10 in all. <b>Turnouts</b> TS, CS, CN and the wye WY.E, WY.W, WY.S: 12 laid, 8 in use, 4 roughed in.',
        '<b>Siding at C:</b> two trains can stand side by side. Unloading at C, loading at Creston, unloading at Nelson: options only; Creston and Nelson need a siding with 2 more turnouts each.',
        '<b>Trains:</b> BEER-02 joins; FREIGHT-01 runs with 20 box cars.',
        f'<b>Kitchen west wall:</b> framed passage 650 mm wide, touches nothing {st("designed")}. Supports add H4 to H9, R9 to R12.',
        f'<b>Turn-back leg TB</b> {st("proposed")}: 1.71 m, 2 turnouts; long trains go round the wellness room on it while a beer is on order. Simulated first; in the plan only if it shows its worth.'])
    + sec(3, 'BC Rail Port Line, the offices', [
        '<b>Loop past the offices</b> with two passing sidings; unloading at E; the Fort Langley wye joins it to the Nelson Line.',
        '<b>Blocks</b> ARRS, SM (E), SS, UT, NM, NS: 16 in all. <b>Turnouts</b> P1 to P4: all 16 in use.',
        '<b>Trains:</b> PASS-01 joins, a future acquisition.',
        f'<b>Wye</b> {st("designed")} on the map; it joins rails of opposite polarity, so one part must be a reversing section; polarity change not designed.',
        f'<b>Turn-back leg TS</b> {st("proposed")}: 1.5 m at the arrival. Supports: type H at every beam.'])
    + '<h2 style="margin-top:12px">Open decisions that change the phases</h2>' + ul([
        '<b>Hatch 2 arrangement</b> (host): sets the lounge track, the opening width and the Phase 1 loop length: 14.4 m with arrangement 1, 15.4 m with 2a.',
        '<b>Triangle in use from Phase 1</b> (proposed): needs rail gaps W-G1 to W-G3 and one reversing output from the start.',
        '<b>TB, the long cut-off or neither</b> (simulation first): TB and the long cut-off cross each other; a layout has one or the other.',
        '<b>Unloading at C, loading at Creston, unloading at Nelson</b>: options; Creston and Nelson each add a siding with 2 turnouts.']))
foot = ('Each phase includes the phases before it. All track is a planning drawing; nothing is laid. Sources: layout phase map of 26 December; planned layout files on the main branch; '
        'host decisions of 24 and 25 December (phases, triangle, bypass, siding at C, wye, TB study); track supports design of 26 December; turning design (proposed).')
finish(__file__, port('Phases: What Each Phase Adds', body, foot=foot))
