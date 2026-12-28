import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

s = S(960, 312)
CM, A1, A2, PG = GN, BL, AMD, GR

# ---------------- left: test oval plan ----------------
s.t(1, 15, 'Test oval: track outputs and rail cuts (north up; not to scale)', 13.5, INK, 600)
oy = 40      # top straight y
R = 80
def seg(d, c, dash=''): s.p(d, c, 4.2, dash=dash)
by, sy = oy + 2 * R, oy + 2 * R - 30          # bottom straight, south bypass
ny = oy + 30                          # north bypass
# CS-MAIN: both curves and the turnout zones
seg(f'M175 {oy}L120 {oy}A{R} {R} 0 0 0 120 {by}L175 {by}', CM)
seg(f'M270 {oy}L320 {oy}A{R} {R} 0 0 1 320 {by}L270 {by}', CM)
seg(f'M140 {oy}L178 {ny}L195 {ny}', CM); seg(f'M300 {oy}L262 {ny}L245 {ny}', CM)
seg(f'M140 {by}L178 {sy}L195 {sy}', CM); seg(f'M300 {by}L262 {sy}L245 {sy}', CM)
# A1 north, A2 south (plug out)
seg(f'M175 {oy}L270 {oy}', A1); seg(f'M195 {ny}L245 {ny}', A1)
seg(f'M175 {by}L270 {by}', A2, '7 4'); seg(f'M195 {sy}L245 {sy}', A2, '7 4')
# programming track
seg(f'M175 {oy+R}L265 {oy+R}', PG)
# gaps: both rails cut
for x, y in ((175, oy), (270, oy), (195, ny), (245, ny), (175, by), (270, by), (195, sy), (245, sy)):
    s.l(x - 2.5, y - 8, x - 2.5, y + 8, INK, 1.6); s.l(x + 2.5, y - 8, x + 2.5, y + 8, INK, 1.6)
# feeders
for x, y in ((120 - R, oy + R), (320 + R, oy + R), (222, oy), (220, ny), (222, by), (220, sy)):
    s.c(x, y, 4.5, '#fff', INK, 1.6)
s.t(222, oy - 10, 'B3 north main', 12.5, INK, 600, 'middle'); s.t(220, ny + 20, 'B4 north bypass', 12, INK, 400, 'middle')
s.t(220, sy - 11, 'B6 south bypass', 12, INK, 400, 'middle'); s.t(222, by + 21, 'B5 south main', 12.5, INK, 600, 'middle')
s.t(220, oy + R - 6, 'programming track', 12, GR, 400, 'middle'); s.t(220, oy + R + 17, '300 mm (12 in)', 12, GR, 400, 'middle')
s.t(120 - R + 10, oy + R + 4.5, 'B1', 12.5, INK, 600); s.t(320 + R - 10, oy + R + 4.5, 'B2', 12.5, INK, 600, 'end')
s.t(54, oy + R + 24, 'west curve', 12, GR); s.t(386, oy + R + 24, 'east curve', 12, GR, 400, 'end')
for x, y, n, a in ((128, oy - 8, 'T1', 'end'), (312, oy - 8, 'T2', 'start'), (312, by + 18, 'T3', 'start'), (128, by + 18, 'T4', 'end')): s.t(x, y, n, 12, INK, 600, a)
# legend for the plan
L = [(CM, '', 'CS-MAIN: command station A; B1, B2'), (A1, '', 'A1: booster A; B3, B4'), (A2, '7 4', 'A2: booster B; B5, B6; plug out'), (PG, '', 'CS-PROG: command station B')]
for i, (c, d, t) in enumerate(L):
    y = 238 + 15 * (i // 2); x = 0 if i % 2 == 0 else 236
    s.l(x, y - 4, x + 22, y - 4, c, 4.2, d); s.t(x + 28, y, t, 12, INK)
s.l(2, 270, 2, 282, INK, 1.6); s.l(7, 270, 7, 282, INK, 1.6); s.t(14, 280, 'cut, both rails (8 places)', 12, INK)
s.c(186, 276, 4.5, '#fff', INK, 1.6); s.t(195, 280, 'feeder, red leg through a BD20', 12, INK)
s.t(0, 302, 'Every cut between CS-MAIN and A1 or A2; B1 never touches B2', 12, GR)

# ---------------- right: TS-MAIN and one feeder and tap ----------------
X = 470
s.l(X - 14, 0, X - 14, 312, LG, 1)
s.t(X, 15, 'TS-MAIN: six positions, two joined screws each, one wire per screw', 13.5, INK, 600)
P = [('J101', 'red', 'west arm', 'red'), ('east arm', 'red', '1.8 kohm', ''), ('free', '', 'free', ''), ('J101', 'black', 'west arm', 'black'), ('east arm', 'black', 'RailSync', 'black'), ('1.8 kohm', '', 'RailSync', 'red')]
px, pw_, py = X + 6, 78, 56
for i, (a1, a2, b1, b2) in enumerate(P):
    x = px + i * pw_
    s.r(x, py, pw_ - 8, 46, '#fff', INK, 1.4); s.c(x + (pw_ - 8) / 2, py + 12, 5, '#fff', GR, 1.2); s.c(x + (pw_ - 8) / 2, py + 34, 5, '#fff', GR, 1.2)
    s.t(x + (pw_ - 8) / 2, py - 20, a1, 12, INK, 400, 'middle'); s.t(x + (pw_ - 8) / 2, py - 6, a2, 12, GR, 400, 'middle')
    s.t(x + (pw_ - 8) / 2, py + 62, b1, 12, INK, 400, 'middle'); s.t(x + (pw_ - 8) / 2, py + 76, b2, 12, GR, 400, 'middle')
    s.t(x + 5, py + 15, str(i + 1), 12, GR, 600, 'start', 0)
s.r(px + 4, py + 21, 3 * pw_ - 16, 4, RD, 'none'); s.t(px + 1.5 * pw_ - 4, py + 96, 'red comb, 1 to 3', 12, RD, 600, 'middle')
s.r(px + 3 * pw_ + 4, py + 21, 2 * pw_ - 16, 4, INK, 'none'); s.t(px + 4 * pw_ - 4, py + 96, 'black comb, 4 and 5', 12, INK, 600, 'middle')
s.t(px + 5.5 * pw_ - 4, py + 96, 'isolated', 12, GR, 600, 'middle')

def ch(y, items, gap=18):
    x = X; bs = []
    for w, ls in items: bs.append((x, w, ls)); x += w + gap
    chain(s, y, 46, bs)
s.t(X, 174, 'Feeder: arm to rail', 12.5, INK, 600)
ch(182, [(80, ['Bus arm', '1.31 mm2', '(16 AWG)']), (88, ['Tee', 'splice for', 'three 16 AWG']), (116, ['Feeder', '0.52 mm2', '(20 AWG), 300 mm']), (72, ['BD20', 'red leg', 'once']), (50, ['Rail'])])
s.t(X, 250, 'Tap: bus end to node, 13.3 to 14.0 mA in service', 12.5, INK, 600)
ch(258, [(80, ['Bus end', 'tap strip,', '6-way']), (112, ['32 mA fast fuse', '5 x 20 mm', '250 V AC, red leg']), (84, ['510 ohm', 'each leg,', 'flameproof']), (124, ['Twisted pair', '0.33 mm2 (22 AWG)', 'under 500 mm'])])

rows = [
    ('CS-MAIN tail', 'J101 to TS-MAIN', '0.82 (18)', '150 mm (6 in)', 'if 16 AWG will not enter the plug', st('designed')),
    ('CS-MAIN arms', 'TS-MAIN to curve feeders and node boxes', '1.31 (16) pair', '2 x 2.45 m (8.0 ft) (E)', 'trip 3000 mA (draft)', st('designed')),
    ('A1, A2 buses', 'to mid-straight, then west and east', '1.31 (16) pair', '1.7 m (5.6 ft) each (E)', 'trip 2000 mA (draft)', st('designed')),
    ('Feeders', 'tee to rail', '0.52 (20)', '300 mm (12 in) (E)', 'rating to be read', st('bought')),
    ('Programming', 'J103, TS-PROG, track', '0.52 (20) pair', '1 m (3.3 ft) (E)', '250 mA idle trip', st('designed')),
    ('Taps, RailSync', 'to node; TS-MAIN to J110', '0.33 (22) twisted', 'under 500 mm (20 in)', 'tap fuse not selected', st('designed')),
    ('Frog', 'curve-block feeder, track side of the BD20, to node relays', '0.82 (18)', 'not given', 'track output trip', st('designed')),
]
tbl = table(['Circuit', 'From, to', 'mm2 (AWG)', 'Length', 'Protection, note', 'Status'], rows, (88, 178, 78, 112, 124, None))
right = ul(['<b>Phase rule:</b> red = inner rail, black = outer rail, every block. A swapped pair shorts at each cut.',
            '<b>Short-circuit loop, CS-MAIN:</b> 2.50 ohm or less (15 V / 6 A, the driver minimum hardware trip); rail resistance not known (coin test).',
            '<b>Full size (draft):</b> bus 2.08 mm2 (14 AWG), 1.31 mm2 (16 AWG) tail under 300 mm into the plug; feeders 0.52 mm2 (20 AWG) every 1.5 m (4.9 ft); drop limit 1 V at the trip current.',
            '<b>Relay contacts to the lift spots:</b> eight, at 0.1 ohm each (Omron limit) lose 2.4 V at 3 A, 1.6 V at 2 A.',
            '<b>Reversing sections (proposed):</b> Windermere, 11.4 m (37 ft), cuts W-G1 to W-G4; Port, 30.2 m (99 ft), P-G1 to P-G4, Phase 3. Fed by an output set to swap polarity on an overload.'])
body = s.html() + f'<div class="row" style="margin-top:8px;gap:18px"><div style="width:650px">{tbl}</div><div style="flex:1">{right}</div></div>'
foot = ('Test oval: system definition revision 4 (draft); nothing wired. (E): estimate from the draft. Insulated joiners for the eight cuts (16 and spares): in hand or not, not known. '
        'Tap current from 15 V across 1,020 ohm, without the fuse. BD20 count: 4 in hand, 3 more bought. Full size: Phase 1 draft (older than the current phase order) and lift and hatch design; turning design, proposed. '
        'Sources: test oval system definition (24 December); EX-CSB1 part file; installation manual on main; host decisions to 27 December.')
finish(__file__, land('Track Outputs, Feeders and Rail Cuts', body, foot=foot))
