import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Point contacts, frog relay coils and frog feed: the hardware interlock of the test-oval draft (section 6.4). Facts: sources.md.
s = S(960, 292)
L, O = GN, GR                          # live, dead
TRL = '#1a7f37'
def sw(x, y0, y1, yc, xc, closed_top, c):   # change-over: common at (xc, yc), contacts at (x, y0) and (x, y1)
    s.c(xc, yc, 3, c, c, 0); s.c(x, y0, 3, INK, INK, 0); s.c(x, y1, 3, INK, INK, 0)
    s.l(xc, yc, x, (y0 if closed_top else y1), c, 2.4)
s.t(0, 13, 'Point contacts and frog relay coils', 13, INK, 600); s.t(266, 13, 'drawn at normal, frog live; green has voltage', 12, GN)
# +5 V feed
y5 = 98
s.t(2, 70, '+5 V accessory', 12.5, INK, 600); s.t(2, 84, 'behind K-KA', 12, GR)
s.l(0, y5, 150, y5, L, 2.2); s.r(80, y5 - 6, 30, 12, '#fff', INK, 1.3); s.t(95, y5 + 22, '0.5 A fuse', 12, INK, 400, 'middle')
yA, yB = 56, 140
sw(196, yA, yB, y5, 150, 1, L)
s.l(196, yA, 420, yA, L, 2.2); s.l(196, yB, 420, yB, O, 2.2)
sw(420, yA, yB, y5, 462, 1, L)
s.t(202, yA + 16, 'NO', 12, GR); s.t(202, yB - 6, 'NC', 12, GR); s.t(414, yA + 16, 'NC', 12, GR, 400, 'end'); s.t(414, yB - 6, 'NO', 12, GR, 400, 'end')
s.t(150, 176, 'SW-N pressed', 12, INK, 600, 'middle'); s.t(150, 190, 'at the normal end', 12, GR, 400, 'middle')
s.t(462, 176, 'SW-R free', 12, INK, 600, 'middle'); s.t(462, 190, 'pressed at reverse', 12, GR, 400, 'middle')
s.t(308, yA - 8, 'A = 1: to D30; 10 kohm to 0 V', 12, INK, 400, 'middle')
s.t(292, yB + 18, 'B = 0: D31, K-RT gate; 10 kohm to 0 V', 12, INK, 400, 'middle')
s.l(462, y5, 520, y5, L, 2.2); s.c(520, y5, 3.2, L, L, 0); s.t(492, y5 - 8, 'X = 1', 12.5, INK, 600, 'middle')
s.l(520, y5, 600, y5, L, 1.6); s.t(604, y5 - 4, 'D28; 100 ohm', 12, INK); s.t(604, y5 + 10, '1 W to 0 V', 12, INK)
s.l(520, y5, 520, 250, L, 2.2)
for y, coil, gate, on in ((196, 'K-FE coil', 'gate D8: high', 1), (250, 'K-RT coil', 'gate wire B: 0', 0)):
    c = L if on else O
    s.c(520, y, 3.2, L, L, 0); s.l(520, y, 548, y, L, 2.2)
    s.r(548, y - 13, 74, 26, GNF if on else GYF, c, 1.5, 3); s.t(585, y + 4, coil, 12.5, c, 600, 'middle', 0)
    s.l(622, y, 652, y, c, 2.2); s.c(652, y, 2.6, c, c, 0); s.l(652, y, 686, y - (0 if on else 11), c, 2.2); s.c(686, y, 2.6, O, O, 0)
    s.l(686, y, 706, y, O, 2.2); s.t(712, y + 4, '0 V', 12, GR)
    s.t(669, y - 16, gate, 12, INK, 600, 'middle')
s.p('M404 140V284H669V256', BL, 1.2, dash='4 3'); s.t(412, 278, 'wire B to K-RT gate, no program', 12, BL)
# frog feed, right
x0 = 772
s.t(x0, 13, 'Frog feed, 15 V DCC', 13, INK, 600)
yr, yb, yc = 52, 132, 92
s.l(x0, yr, 850, yr, L, 3); s.l(x0, yb, 850, yb, O, 3)
s.t(x0, yr - 8, 'red (inner) rail', 12, INK); s.t(x0, yb + 18, 'black (outer) rail', 12, INK)
sw(850, yr, yb, yc, 884, 1, L); s.t(884, yc + 28, 'K-RT off', 12.5, INK, 600, 'middle'); s.t(884, yc + 42, 'COM on NC', 12, GR, 400, 'middle')
s.l(884, yc, 904, yc, L, 3); s.c(904, yc, 2.6, L, L, 0); s.l(904, yc, 934, yc, L, 2.4); s.c(934, yc, 2.6, L, L, 0)
s.t(919, yc - 12, 'K-FE', 12.5, INK, 600, 'middle'); s.t(919, yc + 66, 'K-FE NO', 12, GR, 400, 'middle') if 0 else None
s.l(934, yc, 950, yc, L, 3); s.l(950, yc, 950, 190, L, 3); s.p('M926 190L950 214L960 190', L, 3)
s.t(948, 236, 'frog: red', 12.5, INK, 600, 'end'); s.t(948, 250, 'live, matches route', 12, GR, 'end') if 0 else s.t(948, 250, 'live', 12, GR, 400, 'end')
s.tt(x0, 196, ['K-RT picks the rail;', 'K-FE makes and', 'breaks the feed'], 12, GR, dy=14, head=0)
rows = [('At normal only', '1', '0', '1', 'off: frog to red', 'yes, if D8 high'),
        ('At reverse only', '0', '1', '1', 'on: frog to black', 'yes, if D8 high'),
        ('In travel', '0', '1', '0', 'off', 'no'),
        ('Both pressed (fault)', '1', '0', '0', 'off', 'no'),
        ('K-KA open or rail lost', '0', '0', '0', 'off', 'no')]
tt = table(['Blades', 'A', 'B', 'X', 'K-RT', 'Frog can be live'], rows, (140, 22, 22, 22, 118, None))
fx = lambda h, t: f'<h2 class="rd" style="margin:6px 0 1px">{h}</h2>' + ul(t)
F = (fx('Wires A and B shorted together', ['X high at both ends; K-RT may take the wrong rail.', 'Only the program protects: D8 low when A and B are both high. Bench test.'])
   + fx('K-RT does not pull in at reverse', ['Frog fed from the red rail; the next wheel shorts the track output: trip, not derailment.', 'Nothing proves that K-RT pulled in (hardware check finding).'])
   + fx('K-FE stuck closed, D8 stuck high, K-KA welded', ['K-RT can change over under current. A welded K-KA leaves frog feed as it was; D29 shows it at start-up.'])
   + '<h2 style="margin:8px 0 1px">Order of switching</h2>' + ul(['K-FE opens (move step 3) before the blades leave; K-RT then changes over with the frog dead.', 'K-FE closes only after X proves the far end (step 11).']))
op = ul(['<b>Frog relay rating:</b> must take a 5 A short on the track output until the command station trips; acceptance open.',
         '<b>G2R-1-E:</b> 16 A at 30 VDC resistive, NO contact, older catalogue copy; NC rating not verified.',
         '<b>Coil:</b> 5 V, 106 mA; 4.28 V at the coil worst case, must-operate 3.5 V; bench requires 4.0 V or more.'])
body = s.html() + f'<div class="row" style="margin-top:6px;gap:26px"><div style="flex:1">{tt}<h2 style="margin:8px 0 1px">Not settled</h2>{op}</div><div style="flex:1">{F}</div></div>'
finish(__file__, land('Frog Relays and Points Proving', body,
    foot='K-RT, K-FE: Omron G2R-1-E DC5; coil MOSFETs not selected; a flyback diode on each coil. Two end-of-travel contacts are a host decision; this circuit, from the test-oval system draft (marked do not build), is not decided. Frog polarity to be metered on each turnout before connection. Nothing built.<br>Sources: test-oval system draft of 24 December (section 6.4, 11); host decisions of 21 and 22 December; Omron part sheet; hardware check of 25 December.'))
