import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'designed': BL, 'proposed': GR, 'unknown': RD, 'bought': AMD, 'built': GN}
SL = {'designed': 'DESIGNED', 'proposed': 'PROPOSED', 'unknown': 'NOT KNOWN', 'bought': 'BOUGHT', 'built': 'BUILT, TESTED'}
PW, LO, TR = INK, BL, GN
def dev(s, x, y, w, h, lines, stv, note='', dash=''):
    c = SC[stv]; s.r(x, y, w, h, '#fff', c, 1.5, 0, dash)
    for i, l in enumerate(lines): s.t(x+7, y+16+14*i, l, 12.5 if i == 0 else 12, INK if i == 0 else GR, 600 if i == 0 else 400, 'start', 0)
    s.t(x+7, y+16+14*len(lines), SL[stv] + (': ' + note if note else ''), 12, c, 600, 'start', 0)
def pw(s, d): s.p(d, PW, 2.6)
def lo(s, d): s.p(d, LO, 1.5)
def tr(s, d): s.p(d, TR, 3.2)

s = S(960, 600)
# ---------------- supply column
s.t(0, 12, '120 V receptacle', 12, GR); pw(s, 'M60 16V24')
dev(s, 0, 24, 132, 78, ['24 V main supply', 'one for the layout', 'replaces the 12 V', 'supplies; rating, model'], 'unknown')
pw(s, 'M66 102V122')
dev(s, 0, 122, 132, 50, ['Buck converter', 'to the hut input'], 'unknown', 'model')
pw(s, 'M66 172V184H138V262H152')
s.tt(0, 200, ['Fuse and pair were', 'sized for 12 V: 2 A;', '0.82 mm² (18 AWG)', 'to 3 m, test oval;', '1.31 mm² (16 AWG)', 'to 27 m, full size.', 'Re-checked when the', 'converter is chosen'], 12, GR, dy=14, head=0)
# ---------------- hut
s.r(146, 0, 562, 444, '#fbfbfc', GR, 1.5, 4)
s.t(154, 15, 'Turnout hut, one per turnout; enclosure PROPOSED', 12, GR, 600)
s.r(146, 252, 8, 20, GR, GR, 1); pw(s, 'M154 262H200')
s.p('M166 255L178 262L166 269Z', PW, 1.4, PW); s.l(178, 255, 178, 269, PW, 1.8)
s.t(158, 288, 'plug 2-pin 5.08 mm', 12, GR); s.t(158, 302, 'Schottky 3 A 40 V', 12, GR); s.t(158, 316, 'NOT KNOWN: diode', 12, RD, 600)
pw(s, 'M200 262V49H214'); pw(s, 'M200 125H214'); s.t(204, 92, 'input', 12, GR)
dev(s, 214, 24, 116, 50, ['OKI no. 2', 'accessory 5 V, 1.5 A'], 'designed')
dev(s, 214, 100, 116, 50, ['OKI no. 1', 'logic 5 V, always on'], 'designed')
pw(s, 'M330 125H350')
# K-KA pole 1 and lamp fuse
pw(s, 'M330 49H514'); s.c(514, 49, 2.6, PW, PW); s.l(514, 49, 546, 49, PW, 2.4); s.c(548, 49, 2.6, PW, PW); pw(s, 'M548 49H566')
s.t(531, 36, 'K-KA pole 1', 12, INK, 600, 'middle'); s.t(531, 68, 'pin 3 to 4', 12, GR, 400, 'middle')
s.t(422, 40, 'accessory 5 V', 12, GR, 400, 'middle')
dev(s, 566, 22, 134, 50, ['Lamp fuse, resettable', '0.5 A; 0.25 A advised'], 'unknown', 'part')
pw(s, 'M676 72V232'); s.t(694, 152, 'lamp +5 V', 12, INK, 600, 'middle', 1, -90)
# Mega
dev(s, 350, 100, 142, 276, ['Controller', 'Keyestudio KS0002', 'Mega 2560 R3', '+ KS0006 shield'], 'designed')
for x, y, t, a in ((486, 174, 'D7', 'end'), (486, 300, 'D37 to D44', 'end'), (486, 344, 'D45 to D48,', 'end'), (486, 358, 'D49, A0, A1', 'end'),
                   (356, 316, 'D3 (INT5)', 'start'), (356, 366, 'A12', 'start')):
    s.t(x, y, t, 12, BL, 600, a, 0)
s.t(356, 214, 'lamp rail read', 12, GR, 400, 'start', 0); s.t(356, 228, 'back on D29', 12, GR, 400, 'start', 0)
s.t(356, 250, 'K-KA released:', 12, GR, 400, 'start', 0); s.t(356, 264, 'all lamps dark', 12, GR, 400, 'start', 0)
# keep-alive
dev(s, 512, 74, 140, 48, ['TL7705ACP', 'cut-off 4.46 to 4.64 V'], 'designed')
s.ar(560, 122, 560, 138, LO, 1.5); s.t(568, 134, 'reset', 12, BL, 400, 'start', 0)
dev(s, 512, 138, 140, 48, ['CD74HC123E timer', 'holds K-KA while pulsed'], 'designed')
lo(s, 'M492 170H512')
dev(s, 512, 194, 66, 48, ['2N7000', 'switch'], 'designed')
lo(s, 'M545 186V194')
dev(s, 584, 194, 68, 48, ['K-KA coil', 'G2R-2 DC5'], 'designed')
lo(s, 'M578 218H584')
s.t(512, 256, 'Omron G2R-2, 2 poles, 5 A', 12, INK, 600); s.t(512, 270, 'pole 2: block light 5', 12, GR)
# drivers and plug
dev(s, 520, 278, 124, 46, ['TBD62083APG no. 1', '8-channel sink'], 'designed')
dev(s, 520, 330, 124, 46, ['TBD62083APG no. 2', '7 of 8 used'], 'designed')
lo(s, 'M492 296H520'); lo(s, 'M492 348H520')
s.r(656, 232, 40, 150, '#fff', GR, 1.5)
s.t(670, 307, 'lamp plug 2 x 10 IDC', 12, INK, 600, 'middle', 0, -90); s.t(686, 307, 'PROPOSED', 12, GR, 600, 'middle', 0, -90)
lo(s, 'M644 300H656'); lo(s, 'M644 352H656'); s.t(650, 294, '8', 12, BL, 600, 'middle'); s.t(650, 346, '7', 12, BL, 600, 'middle')
s.t(520, 398, 'pin 9 GND: hut 0 V', 12, GR); s.t(520, 412, 'pin 10 COMMON: lamp +5 V', 12, GR)
# DCC taps and CAN interface
dev(s, 170, 384, 118, 46, ['6N137 no. 1', 'A: aspects, throws'], 'designed')
dev(s, 296, 384, 112, 46, ['6N137 no. 2', 'B: live proof only'], 'designed')
dev(s, 416, 384, 96, 46, ['MCP2515 +', 'ISO1042 CAN'], 'designed')
lo(s, 'M280 384V312H350'); lo(s, 'M352 384V376'); lo(s, 'M464 384V376')
# ---------------- out of the hut: ribbon, terminal board, masts
pw(s, 'M696 330H722')
s.r(722, 290, 104, 106, '#fff', RD, 1.5, 0, '5 4')
s.tt(729, 306, ['Lamp terminal', 'board', '20-way ribbon in,', 'about 0.5 m'], 12, GR, dy=14, hc=INK)
s.t(729, 362, 'NOT KNOWN:', 12, RD, 600); s.t(729, 376, 'not designed', 12, RD, 600)
for i, (nm, cab, r, m) in enumerate((('Entry mast', '10', '6', '7'), ('Main mast', '5', '3', '4'), ('Siding mast', '5', '3', '4'))):
    y = 16 + i*92
    dev(s, 846, y, 114, 78, [nm, f'cable: {cab} conductors', f'foot: {r} x 470 ohm', f'in mast: {m}'], 'designed')
    pw(s, f'M826 {300+i*12}H{828+i*4}V{y+39}H846')
s.tt(846, 300, ['Cable 0.08 mm²', '(28 AWG) flat;', 'mast 0.05 mm²', '(30 AWG);', '+5 V: 4 of 10,', '2 of 5 conductors'], 12, GR, dy=14, head=0)
# legend
L0 = 410
s.t(722, L0+20, 'Legend', 12.5, INK, 600)
for i, (t, f) in enumerate((('power', lambda y: pw(s, f'M722 {y}H752')), ('logic', lambda y: lo(s, f'M722 {y}H752')), ('track (DCC)', lambda y: tr(s, f'M722 {y}H752')), ('not designed', lambda y: s.l(722, y, 752, y, GR, 1.4, '5 4')))):
    y = L0 + 38 + i*16; f(y); s.t(758, y+4, t, 12)
for i, k in enumerate(('bought', 'designed', 'proposed', 'unknown')):
    y = L0 + 38 + i*16; s.r(852, y-6, 14, 12, '#fff', SC[k], 1.5); s.t(872, y+4, SL[k].lower(), 12, SC[k], 600)
# ---------------- track and network band
dev(s, 0, 470, 150, 64, ['Command station', 'DCC-EX EX-CSB1', 'EX-RAIL sends aspects'], 'bought', 'ordered')
tr(s, 'M150 492H280V430'); tr(s, 'M150 520H352V430')
s.t(156, 486, 'own track output', 12, GN, 600); s.t(156, 514, 'next track output', 12, GN, 600)
s.t(272, 459, 'ASPECT(address, code)', 12, GN, 600, 'end'); s.t(272, 472, 'DCC accessory packet', 12, GR, 400, 'end')
lo(s, 'M500 430V561H530'); s.t(494, 548, 'CAN, Cat5e', 12, BL, 600, 'end')
dev(s, 530, 538, 132, 48, ['SH-C30G USB-CAN', 'listen-only'], 'designed')
lo(s, 'M662 562H680')
dev(s, 680, 538, 118, 48, ['Main computer', 'runs R.O.N.A.L.D.'], 'bought', 'ordered')
lo(s, 'M798 562H818V596H75V534')
s.t(828, 566, 'USB: LATCH 244 to 255', 12, BL, 600); s.t(828, 580, '= head shows proceed', 12, BL, 400)

body = s.html()
foot = ('Supply: one 24 V main supply with buck converters replaces the separate 12 V supplies (host, 27 December); ratings and models not known. Stop: the program stops pulsing D7, K-KA opens in about 0.1 s, the lamp rail is dead, every lamp dark = 439 (CROR 27(a)). Loads: lamps about 0.1 A calculated (0.24 A budget); accessory rail 1.37 to 1.40 A of 1.5 A with an assumed servo stall of 1.00 A. '
        'DCC taps: fuse in one leg, 2 x 510 ohm 0.5 W, 0.33 mm² (22 AWG) twisted pair under 0.5 m. Colour on each pin and driver channel not recorded. Paper design values; nothing built, wired or powered. '
        'Sources: test oval system draft (proposed); pin-by-pin hut check of 25 December; signal wiring sheet; host decisions of 21 to 25 December; CROR signal design document (open).')
finish(__file__, land('Signals: Hardware, Power and Logic', body, foot=foot))
