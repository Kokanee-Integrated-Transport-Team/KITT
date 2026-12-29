import os, sys, re, io; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Phase 1 track at the wellness room, from the layout map (layout-map/index.html line 202), 36.1 map units per metre
MAPF = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', '..', 'layout-map', 'index.html'))
src = io.open(MAPF, encoding='utf-8').read(); i0 = src.index('const P={N1:'); P = dict(re.findall(r"(\w+):'(M[^']+)'", src[i0:src.index('};', i0)]))
x0, y0, sc = 708, 108, 1.36
def tr(d):  # map path -> page coordinates
    out, nums = [], re.findall(r'[MHVQLC]|-?[\d.]+', d); i = 0; cmd = ''; xy = 0
    while i < len(nums):
        t = nums[i]
        if t in 'MHVQLC': cmd = t; out.append(t); i += 1; xy = 0; continue
        v = float(t)
        if cmd == 'H': out.append(f'{(v - x0)*sc:.1f}')
        elif cmd == 'V': out.append(f'{(v - y0)*sc:.1f}')
        else: out.append(f'{((v - x0) if xy % 2 == 0 else (v - y0))*sc:.1f}'); xy += 1
        i += 1
    r = ''
    for t in out: r += t if t in 'MHVQLC' else (',' if r and r[-1] not in 'MHVQLC' else '') + t
    return r
X = lambda x: (x - x0)*sc; Y = lambda y: (y - y0)*sc
s = S(280, 272)
s.r(X(800.1), Y(120), X(907.2) - X(800.1), Y(277.3) - Y(120), '#f3f4f7')
s.t(X(853), Y(175), 'wellness room', 12, GR, 600, 'middle'); s.t(X(745), Y(200), 'lounge', 12, GR, 600, 'middle')
for k in ('L1', 'L3'): s.p(tr(P[k]), '#9fd4ee', 2.4, dash='4 3')
for k in 'N2 L2 WE WA WT WQ WX WW'.split(): s.p(tr(P[k]), '#1a9fd8', 3.2)
s.p(tr('M891.4 264 V300'), '#9fd4ee', 2.4, dash='4 3'); s.p(tr('M725 296 H712'), '#9fd4ee', 2.4, dash='4 3')
for (x, y, w, h) in ((796, 134, 8, 27), (878, 273, 27, 8)): s.r(X(x), Y(y), w*sc, h*sc, '#fff', INK, 1.5)
for (x, y, w, t) in ((828, 122.6, 16, 'A'), (868, 205, 16, 'B')):
    s.r(X(x), Y(y), w*sc, 15*sc, '#e4f4fc', '#1a9fd8', 1.6); s.t(X(x + w/2), Y(y) + 17, t, 12.5, INK, 600, 'middle', 0)
s.t(X(793), Y(129), 'hatch 1', 12.5, INK, 600, 'end'); s.t(X(875), Y(277), 'hatch 2', 12.5, INK, 600, 'end')
for (x, y, t, a) in ((760.5, 262, 'TN', 'end'), (725, 296, 'TW', 'middle'), (796, 296, 'TL', 'middle'), (891.4, 264, 'TE', 'start')):
    s.c(X(x), Y(y), 4, '#fff', INK, 1.6)
s.t(X(756), Y(260), 'TN', 12, INK, 400, 'end'); s.t(X(725), Y(296) - 8, 'TW', 12, INK, 400, 'middle'); s.t(X(796), Y(296) - 8, 'TL', 12, INK, 400, 'middle'); s.t(X(897), Y(262), 'TE', 12, INK)
s.l(X(712), Y(160), X(712) + 36.1*sc, Y(160), INK, 1.6); s.t(X(712) + 18*sc, Y(160) - 4, '1 m', 12, INK, 400, 'middle')


# ---------- 3D view of hatch 1, type B panel parked open (revision 9/10 drawing HW-1); mm, rail top z = 0, room face y = 0 ----------
import math
AZ, EL, K = math.radians(24), math.radians(20), 0.5
ca, sa, ce, se = math.cos(AZ), math.sin(AZ), math.cos(EL), math.sin(EL)
OX, OY = 150, 180                                   # screen position of the origin (centre of the opening, rail top, room face)
def P(x, y, z):
    xp, yp = x*ca + y*sa, -x*sa + y*ca
    return OX + xp*K, OY - (z*ce + yp*se)*K
DD = (-sa*ce, ca*ce, -se)                            # view direction (into the page)
def box(g, x0, x1, y0, y1, z0, z1, f, st='#6c6d6f', sw=.7, op=1, dash=''):
    sh = {(0, -1, 0): 1.0, (0, 0, 1): 1.12, (1, 0, 0): .82, (-1, 0, 0): .82, (0, 1, 0): .9, (0, 0, -1): .7}
    faces = {(0, -1, 0): [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], (0, 1, 0): [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],
             (0, 0, 1): [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], (0, 0, -1): [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)],
             (1, 0, 0): [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], (-1, 0, 0): [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)]}
    for n, pts in faces.items():
        if n[0]*DD[0] + n[1]*DD[1] + n[2]*DD[2] >= 0: continue
        r, gg, b = (int(f[i:i+2], 16) for i in (1, 3, 5)); k = sh[n]
        c = '#%02x%02x%02x' % tuple(min(255, int(v*k)) for v in (r, gg, b))
        d = 'M' + 'L'.join('%.1f %.1f' % P(*q) for q in pts) + 'Z'
        g.p(d, st, sw, c, dash, f'fill-opacity="{op}"' if op < 1 else '')
WL, RF, PN, FR, DV, SW_ = '#e9eaee', '#ffffff', '#cfe0ff', '#b9bcc4', '#9fa3ad', '#1a7f37'
g = S(420, 300)
# rails: lounge side, through the opening, room side
for xr in (-8.25, 8.25): box(g, xr - 1.2, xr + 1.2, 137.5, 330, -15, 0, '#55585f', '#2f3034', .4)
# wall around the clear opening, 125 wide, 143 high (z -33 to 110); 117.5 thick
box(g, -150, 440, 0, 117.5, -110, -33, WL); box(g, -150, -62.5, 0, 117.5, -33, 110, WL)
for xr in (-8.25, 8.25): box(g, xr - 1.2, xr + 1.2, -40, 137.5, -15, 0, '#55585f', '#2f3034', .4)
box(g, 62.5, 440, 0, 117.5, -33, 110, WL); box(g, -150, 440, 0, 117.5, 110, 175, WL)
# room-side rails
for xr in (-8.25, 8.25): box(g, xr - 1.2, xr + 1.2, -270, -40, -15, 0, '#55585f', '#2f3034', .4)
# frame on the room face (HW-1): closed-side jamb 20, opening 125, overlap 75, panel 165, end jamb 20, drive 60 = about 465 mm
box(g, -82.5, 382.5, -40, 0, 120, 130, FR)
box(g, 62.5, 382.5, -40, 0, -53, -43, FR); box(g, -82.5, -62.5, -40, 0, -53, -43, FR)
box(g, -82.5, -62.5, -40, 0, -43, 120, FR)                        # closed-side jamb, holds the contact edge
box(g, -66, -62.5, -26, -14, -40, 118, '#e0563f', '#c8102e', .6)  # contact edge on the fixed jamb
box(g, 302.5, 322.5, -40, 0, -43, 120, FR)                        # open end jamb, OPEN-A and OPEN-B
box(g, 322.5, 382.5, -40, 0, -43, 120, DV)                        # 60 mm of frame for drive, clutch, spring, beyond the end jamb
box(g, 137.5, 302.5, -22, -18, -43, 120, PN, '#0000dd', 1)         # panel parked: laps 20 each side, 10 above and below
for zs in (95, 15): box(g, 296, 302.5, -32, -22, zs, zs + 12, SW_, '#0f5f28', .6)
box(g, -33, 33, -260, -170, 0, 80, '#f6d89a', '#9a6206', .8)                  # loaded can car on the room side
X0, Y0 = P(-62.5, -60, 132); X1, Y1 = P(62.5, -60, 132)
g.dim(X0, Y0 - 6, X1, Y1 - 6, '125 clear', ty=(Y0 + Y1)/2 - 12, c=BL)
a, b = P(62.5, 0, -33), P(62.5, 0, 110); g.l(a[0] + 4, a[1], b[0] + 4, b[1], BL, .9, ex='marker-end="url(#m0000dd)" marker-start="url(#m0000dd)"')
g.t(b[0] + 8, (a[1] + b[1])/2 + 22, '143 clear', 12, BL, 600, 'start')
a, b = P(440, 0, 175), P(440, 117.5, 175); g.dim(a[0] + 4, a[1], b[0] + 4, b[1], '', c=INK); g.t(b[0] - 2, b[1] - 8, 'wall 117.5', 12, INK, 400, 'end')
a, b = P(137.5, -22, 140), P(302.5, -22, 140); g.dim(a[0], a[1] - 4, b[0], b[1] - 4, 'panel 165', ty=(a[1] + b[1])/2 - 10, c=BL)
a = P(62.5, -22, -70); b = P(137.5, -22, -70); g.dim(a[0], a[1], b[0], b[1], '75', ty=(a[1] + b[1])/2 + 14, c=INK)
a = P(-82.5, -40, -95); b = P(382.5, -40, -95); g.dim(a[0], a[1], b[0], b[1], 'frame about 465', ty=(a[1] + b[1])/2 + 15, c=INK)
c0 = P(372, -40, 60); g.lead(338, 203, c0[0], c0[1]); g.t(340, 207, 'drive, clutch,', 12, INK, 600, 'start'); g.t(340, 220, 'spring: 60 mm', 12, INK, 600, 'start')
c0 = P(-64, -26, 70); g.lead(52, 58, c0[0], c0[1], RD); g.t(4, 54, 'contact edge', 12, RD, 600, 'start')
c0 = P(299, -32, 101); g.lead(c0[0] + 6, c0[1] - 26, c0[0], c0[1], GN); g.t(c0[0] + 2, c0[1] - 30, 'OPEN-A, OPEN-B', 12, GN, 600, 'start')
c0 = P(-33, -260, 10); g.lead(34, 254, c0[0], c0[1], AMD); g.t(4, 266, 'can car 66 wide,', 12, AMD, 600, 'start'); g.t(4, 279, '80 above the rail', 12, AMD, 600, 'start')
c0 = P(30, -20, -45); g.lead(300, 244, c0[0], c0[1], RD); g.t(302, 248, 'panel passing', 12, RD, 600, 'start'); g.t(302, 261, 'the rails: not', 12, RD, 600, 'start'); g.t(302, 274, 'designed', 12, RD, 600, 'start')
g.t(2, 14, 'Hatch 1, room face, panel open', 12.5, INK, 600); g.t(2, 28, 'mm; as drawing HW-1; no part chosen', 12, GR)

side = ul([
    '<b>Two motorized hatches</b> where the Phase 1 loop enters and leaves the wellness room: privacy and sound. Motors from the start.',
    '<b>Walls not fire-rated:</b> the hatch is not a fire closure.',
    '<b>Trains may run with people in the room.</b> A shut hatch stops the trains: all track dead while a hatch is not proven open (proposed, owners to agree).',
    f'<b>Hatch design at revision 10</b> {st("designed")}; hatches not built or measured; on order: 10 Rev H boards (lift designer), 2 command stations. No motor before the bench emergency stop is tested.'])
how = ul([
    '<b>Close:</b> track dead first; 1.5 s later the panel moves at 50 mm/s or less to a hard stop; a magnet holds it.',
    '<b>Open:</b> OPEN button, hatch stop ES3 or ES4, a master stop or power loss releases the magnet; the track stop EST and the stops at A, B do not.',
    '<b>Track back on:</b> RESET 1 or 2 at the hatch, then RESET T.'])
heads = ['', 'Hatch 1 (drawing HW-1)', 'Hatch 2 (drawing HW-2)']
rows = [
    ('Wall, track', 'W1, under beam 8; one straight track', 'South wall; two tracks after the turnout (frozen until the track plan is chosen)'),
    ('Clear width at the panel', '125 mm (5 in); 130 mm if a curve lies within a car length', '250 mm (10 in): 95 track spacing + 2 x 39 + 38.5 each side'),
    ('Clear height', '143 mm: deck underside 2267 to 2410 above the floor (110 above the rail)', 'same'),
    ('Rough opening', '150 x 153 mm (6 x 6 in), sill 2262, head 2415', '350 x 153 mm (14 x 6 in)'),
    ('Panel; frame along the wall', '165 mm wide, 0.21 kg; frame about 465 mm', '290 mm wide, 0.33 kg; frame about 715 mm'),
    ('Clear above the frame', '191 mm at the beam haunch, 291 elsewhere; not measured', 'not known (site list)')]
basis = ('<b>Why the sizes matter now:</b> the openings are framed with the walls, not cut later, and the walls are not built yet. '
         'Basis: 66 mm can car, 80 mm above the rail (estimate); 25 mm finger gap all round; clear height 110 mm above the rail (proposed, open for the owners); '
         'open panel parks 75 mm past the opening edge (estimate).')
open_ = ul([
    f'<b>Door type</b> {st("proposed")}: A rises into the wall, B (drawn) slides; chosen on the measured headroom at hatch 1 (lift designer).',
    f'<b>Drive:</b> design {st("designed")}: 20 N slip clutch closes, 10 N spring opens. Lift designer, 27 December {st("proposed")}: NEMA 17 belt both ways, slips at 20 N, no spring.',
    '<b>Owner decision in force:</b> a passive safe state for every machine, proven with power removed; the spring meets it. Belt, no spring: door A falls shut, does not meet it; door B &ldquo;stays put, free to push&rdquo;: owners decide, or keep a spring.',
    f'<b>Power:</b> hatch node 12 V from a buck converter on the 24 V main (host); drive on the main: host intent, being explored (coordinator); ratings, models not known.'])
body = (f'<div class="row" style="gap:16px;align-items:flex-start">{s.html()}<div style="flex:1">{side}<h2 style="margin-top:4px">How it works <span>(next pages)</span></h2>{how}</div></div>'
        f'<h2 style="margin-top:4px">Sizes <span>(estimates, nothing measured)</span></h2>{table(heads, rows, (150, 270, None))}<p style="font-size:12.4px;line-height:1.25">{basis}</p>'
        f'<div class="row" style="gap:12px;align-items:flex-start">{g.html()}<div style="flex:1">{open_}</div></div>')
foot = ('Plan: Phase 1 track from the layout map, &plusmn;15 %; light blue dashed: roughed in for Phase 2. 3D view: sizes labelled are from drawing HW-1; guide and drive box thicknesses are drawn schematic; shelves left out. '
        'Sources: hatch design revision 10 of 27 December; lift and hatch design of 25 December (proposed); track supports design of 26 December; host and owner decisions of 22 to 27 December; host answer of 28 December.')
finish(__file__, port('Wall Hatches', body, foot=foot))
