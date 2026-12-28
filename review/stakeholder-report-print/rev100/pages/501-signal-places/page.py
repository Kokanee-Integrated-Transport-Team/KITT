import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

LAMP = {'g': '#19b24a', 'y': '#f0b400', 'r': '#e0202e'}
def mast(s, x, top, sets, lit, k=1.0, plate=0, pole=46):
    """signal drawn from its top: sets = number of 3-light sets, lit = lit colour per set (top set first); returns the bottom y"""
    w, hs, gap = 18*k, 46*k, 4*k; y = top
    for i in range(sets):
        s.r(x-w/2, y, w, hs, '#2b2c30', '#2b2c30', 1, 4*k)
        for j, c in enumerate('gyr'):
            s.c(x, y+8.5*k+14*k*j, 5.4*k, LAMP[c] if lit[i] == c else '#5a5c61', '#5a5c61' if lit[i] != c else LAMP[c], .8)
        y += hs + gap
    y -= gap
    if plate:
        s.l(x, y, x, y+4*k, '#808183', 4*k); s.r(x-8*k, y+4*k, 16*k, 16*k, '#fff', '#2b2c30', 1.3, 1.5)
        s.add(f'<text x="{x:.1f}" y="{y+16.5*k:.1f}" font-size="{max(12, 13*k):.1f}" font-weight="600" fill="#2b2c30" text-anchor="middle">A</text>'); y += 20*k
    s.l(x, y, x, y+pole*k, '#808183', 4*k); y += pole*k
    s.r(x-11*k, y, 22*k, 6*k, '#6c6d6f', '#6c6d6f', 1, 1.5); return y + 6*k
def stop(s, x, y): s.l(x, y-15, x, y+15, RD, 4.5)

# ---- one turnout
s = S(960, 322)
ym, ys = 140, 240
s.p(f'M10 {ym}H950', INK, 6); s.p(f'M380 {ym}C480 {ym} 500 {ys} 600 {ys}H950', INK, 6)
for x, y in ((260, ym), (720, ym), (720, ys)): stop(s, x, y)
mast(s, 260, ym+18, 2, 'rr')
mast(s, 720, 2, 1, 'r', plate=1, pole=46 - 32 + 14)
mast(s, 720, ys+16, 1, 'r', pole=16)
s.ar(20, ym-22, 150, ym-22, GR, 1.8); s.t(20, ym-32, 'train facing the entry signal', 12.5, GR)
s.ar(940, ym-22, 820, ym-22, GR, 1.8); s.t(940, ym-32, 'train facing the main signal', 12.5, GR, a='end')
s.ar(940, ys-22, 820, ys-22, GR, 1.8); s.t(940, ys-32, 'train facing the siding signal', 12.5, GR, a='end')
s.t(392, ym-14, 'points', 12.5, GR); s.t(950, ym+24, 'straight leg', 12.5, GR, a='end'); s.t(950, ys+24, 'diverging leg', 12.5, GR, a='end')
s.tt(236, 196, ['Entry signal', 'trunk side, before the points', 'high mast, two sets: 6 lights', '113.9 mm (4.5 in) above the shelf'], 12.5, a='end', hc=BL)
s.t(236, 196+4*14.5, 'DESIGNED: draft CAD', 12, BL, 600, 'end')
s.tt(700, 24, ['Main signal', 'straight leg, before the clearance point', 'high mast, one set, A plate: 3 lights', '88.8 mm (3.5 in) above the shelf'], 12.5, a='end', hc=BL)
s.t(700, 24+4*14.5, 'DESIGNED: draft CAD', 12, BL, 600, 'end')
s.tt(700, 262, ['Siding signal', 'diverging leg, before the clearance point', 'short mast, one set: 3 lights', '58.8 mm (2.3 in) above the shelf'], 12.5, a='end', hc=BL)
s.t(700, 262+4*14.5, 'DESIGNED: draft CAD', 12, BL, 600, 'end')
s.t(40, 30, '12 lights per turnout', 13.5, INK, 600); s.t(40, 46, 'only the lights each signal needs', 12, GR)

# ---- two turnouts joined directly
c = S(440, 252)
a, b = 100, 162
c.r(140, a-8, 160, b-a+16, RDF, 'none', 0, 8)
c.p(f'M0 {a}H440', INK, 5); c.p(f'M0 {b}H440', INK, 5); c.p(f'M140 {a}C190 {a} 250 {b} 300 {b}', INK, 5)
for x, y in ((50, a), (390, a), (390, b), (50, b)): c.l(x, y-12, x, y+12, RD, 3.5)
mast(c, 50, a-14-76, 2, 'rr', .62, pole=20)
mast(c, 390, a-14-56, 1, 'r', .62, plate=1, pole=20)
mast(c, 390, b+14, 2, 'rr', .62, pole=20)
mast(c, 50, b+14, 1, 'r', .62, plate=1, pole=20)
c.t(220, 66, 'No signal on the link', 12.5, RD, 600, 'middle'); c.t(220, 82, 'siding signals left out', 12, INK, 400, 'middle')
c.t(64, a-24, 'entry', 12, BL, 600); c.t(376, a-24, 'main', 12, BL, 600, 'end'); c.t(376, b+30, 'entry', 12, BL, 600, 'end'); c.t(64, b+30, 'main', 12, BL, 600)
c.tt(100, 216, ['The route through both turnouts is governed by', 'the signal before the first. No train stops on the link.'], 12.5, head=0)

rows = [('Mast to track centre, straight', '32 mm (1 1/4 in), nearest mast edge; NMRA RP-7.3, HO'),
        ('Same, on 22 in curves', '45 mm (1 3/4 in) inside, 50 mm (2 in) outside; a curved turnout leg counts as a curve; check with the longest car'),
        ('Shelf hole under each foot', '14 mm (9/16 in), for the flat cable to the hut'),
        ('Two turnouts toe to toe', 'entry signals between them left out (four on the full-size draft): up to three masts per turnout'),
        ('Turnout laid for a later phase', 'signal stays red toward the unused track'),
        ('Room side or wall side of the track', st('unknown') + ' exact positions and wire lengths; coordinator, measured on site'),
        ('Addresses, test oval', st('proposed') + ' hut number x 10 + 1 to 3: 11, 12, 13 at TC-01 to 41, 42, 43 at TC-04')]
tb = f'<div style="flex:1;margin-top:2px"><h2>Placement Data <span>(needed to drill the shelf and set each mast clear of passing cars)</span></h2>{table(["Item", "Value"], rows, (196, None))}</div>'
body = s.html() + f'<div class="row" style="margin-top:6px;gap:24px"><div><h2>Two Turnouts Joined Directly (Crossover)</h2>{c.html()}</div>{tb}</div>'
foot = ('Junctions (triangles, wye, beer sidings): see Signals at the Triangles, the Wye and Kitchen Sidings. Drawn at 439 Stop, all lights red. Names: entry, main, siding on drawings; F, M, S in the signal design document. Not to scale; heads drawn about twice their width. Heights computed from the formulas of the mast CAD draft (not printed). '
        'Sources: host decisions of 24 and 25 December; mast CAD draft of 25 December; CROR signal design document (open, not approved); check of the signal paper; test oval system draft (proposed).')
finish(__file__, land('Signals: Where They Stand', body, foot=foot))
