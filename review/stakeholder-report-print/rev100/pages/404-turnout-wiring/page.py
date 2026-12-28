import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# The four cables from the turnout to its hut, conductor by conductor, and the other cables into the hut. Facts: sources.md.
TAG = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN')}
def tag(s, x, y, k, rest=''):
    c, t = TAG[k]; w = len(t) * 7.1 + 8
    s.r(x, y - 11, w, 14.5, '#fff', c, 1, 2); s.t(x + 4, y, t, 12, c, 600, 'start', 0)
    if rest: s.t(x + w + 4, y, rest, 12, GR, 400, 'start', 0)
OR, BR_, TRK = '#e07b00', '#7a4a1e', '#1a7f37'
X0, X1, PX, PW_, DX = 232, 640, 640, 40, 690       # wire start, plug, plug width, destination text
s = S(960, 434)
s.t(2, 12, 'At the turnout', 12.5, INK, 600); s.t(X0, 12, 'Cable and conductors', 12.5, INK, 600); s.t(PX - 4, 12, 'Hut plug', 12.5, INK, 600); s.t(DX, 12, 'Where each conductor lands in the hut', 12.5, INK, 600)
s.l(0, 20, 960, 20, GR, .8)
def wire(y, c, w, lab, dest, dash=''):
    s.l(X0, y, X1, y, c, w, dash); s.t(X0 + 8, y - 4, lab, 12, INK); s.l(PX + PW_, y, DX - 6, y, c, w, dash); s.t(DX, y + 4, dest, 12, INK)
def plug(y0, y1, lab):
    s.r(PX, y0, PW_, y1 - y0, '#fff', INK, 1.4, 2)
    for i, t in enumerate(lab): s.t(PX + PW_ / 2, y1 + 14 + 13.5 * i, t, 12, GR, 400, 'middle')
# row 1 servo
y = 36
s.r(30, y + 4, 70, 36, '#2f3034', 'none', 0, 3); s.r(22, y + 14, 86, 8, '#2f3034', 'none', 0, 2); s.c(84, y + 4, 7, '#fff', INK, 1.4); s.l(84, y + 4, 84, y - 10, INK, 2)
for i, c in enumerate((RD, OR, BR_)): s.l(100, y + 18 + 6 * i, 130, y + 18 + 6 * i, c, 2.2)
s.tt(0, y + 56, ['Servo Adeept AD002'], 12.5, INK, dy=14); tag(s, 0, y + 74, 'bought', 'not connected')
s.t(X0, y + 4, 'Integral 3-wire lead, 0.26 m, not cut; conductor size not confirmed', 12, GR)
wire(y + 22, RD, 2.2, 'red: +5 V, only during a move', 'K-SV contact, 1.1 A fuse, accessory rail')
wire(y + 40, OR, 2.2, 'orange: position pulse, 50 Hz', 'D9 through 1 kohm; held low while D6 is off')
wire(y + 58, BR_, 2.2, 'brown: 0 V', 'node 0 V, not switched')
plug(y + 12, y + 68, ['own 3-pin, 2.54 mm'])
# row 2 microswitches
y = 122
s.r(14, y + 30, 104, 8, '#9a9ca1', 'none', 0, 2); s.t(66, y + 26, 'tie bar', 12, GR, 400, 'middle')
for x, n in ((0, 'SW-N'), (122, 'SW-R')):
    s.r(x, y + 20, 30, 28, '#fff', BL, 1.4, 2); s.t(x + 15, y + 62, n, 12, INK, 600, 'middle')
s.tt(2, y + 78, ['Two microswitches, change-over', '"Micro Switch 5A / 250V"'], 12.5, INK, dy=14); tag(s, 0, y + 106, 'bought', '16 in hand, not fitted')
s.t(X0, y + 4, '4 x 0.20 mm2 (24 AWG), under 0.3 m', 12, GR)
wire(y + 22, INK, 2.2, '+5 V contact feed to SW-N common', '0.5 A fuse, accessory rail behind K-KA')
wire(y + 40, BL, 1.4, 'A: SW-N NO and SW-R NC; 1 = normal', 'D30 through 10 kohm; 10 kohm to 0 V')
wire(y + 58, BL, 1.4, 'B: SW-N NC and SW-R NO; 1 = reverse', 'D31 through 10 kohm; K-RT coil MOSFET gate')
wire(y + 76, BL, 1.4, 'X: SW-R common; 1 = proven', 'D28; 100 ohm 1 W to 0 V; K-FE, K-RT coils')
plug(y + 12, y + 86, ['Molex KK 254 class', '4 pins, locking ramp'])
# row 3 frog and rails
y = 250
s.l(0, y + 20, 140, y + 20, RD, 3); s.l(0, y + 52, 140, y + 52, INK, 3); s.p(f'M40 {y+52}L110 {y+30}', TRK, 3); s.c(110, y + 30, 4, TRK, TRK, 0)
s.t(0, y + 14, 'red (inner) stock rail', 12, RD); s.t(0, y + 68, 'black (outer) stock rail', 12, INK); s.t(116, y + 40, 'frog', 12, TRK, 600)
s.tt(0, y + 88, ['Peco SL-E88 or SL-E89, laid'], 12.5, INK); tag(s, 0, y + 106, 'bought', 'frog isolation not done')
s.t(X0, y + 4, '3 x 0.82 mm2 (18 AWG), under 0.3 m; track power, 15 V DCC', 12, GR)
wire(y + 22, TRK, 3, 'feed from the red (inner) stock rail', 'K-RT NC: frog red when K-RT is off')
wire(y + 40, TRK, 3, 'feed from the black (outer) stock rail', 'K-RT NO: frog black when K-RT is on')
wire(y + 58, TRK, 3, 'feed to the frog', 'K-FE COM; K-RT COM to K-FE NO')
plug(y + 12, y + 68, ['3.81 mm screw plug, 3 pins'])
# row 4 IR beams
y = 364
for i, x in enumerate((6, 52, 98)):
    s.r(x, y + 8, 10, 22, INK, 'none', 0, 1); s.r(x + 26, y + 8, 10, 22, INK, 'none', 0, 1); s.l(x + 10, y + 19, x + 26, y + 19, RD, 1.6, '3 2')
s.tt(144, y + 18, ['3 beams'], 12.5, INK)
s.t(2, y + 48, 'TSAL6200 + TSSP4038', 12.5, INK, 600)
s.t(X0, y + 4, 'IR lead, 24 AWG, under 0.3 m: 6 conductors drawn, 8 needed', 12, GR)
wire(y + 22, BL, 1.4, 'emitters: carrier and three enables', 'D10, 38 kHz; D25 to D27; 2N7000s', dash='5 4')
wire(y + 40, BL, 1.4, 'receivers 1 to 3; LOW = beam seen', 'D34 to D36; 5 V and 0 V, 0.25 A fuse', dash='5 4')
plug(y + 12, y + 50, [])
s.t(PX + PW_ / 2, y + 64, '2 x 3 IDC, 6 pins', 12, GR, 400, 'middle'); tag(s, 0, y + 66, 'designed', 'draft')
others = [('12 V feed', '0.82 mm2 (18 AWG) pair, up to 3 m', '5.08 mm screw plug, 2 pins', '2 A fast fuse at PSU-A or PSU-B'),
          ('DCC tap A, B', '22 AWG twisted pair, under 0.5 m', '3.81 mm, 2 pins, keyed A and B', '2 x 510 ohm and tap fuse at the bus end'),
          ('BD20 (two)', '4-core 24 AWG, up to 1.1 m', 'JST PH class, 4 pins', '0 V, LOGIC, V+, loop-back'),
          ('RFID readers (three)', '4-core shielded, 0.3 to 0.8 m', 'JST XH class, 4 pins', 'screen to node 0 V at the hut end only'),
          ('Lamps (16)', '20-way ribbon', '2 x 10 boxed IDC', 'fused +5 V and 16 returns'),
          ('CAN', 'Cat5e UTP patch lead, 2 or 3 m', 'RJ45 in and out', 'pins 4, 5, 7, 8 not connected')]
tbl = table(['Other cables into the hut', 'Cable', 'Plug at the hut', 'Note'], others, (170, 230, 220, None))
body = s.html() + f'<div style="margin-top:6px">{tbl}</div>'
finish(__file__, land('Turnout to Hut: Wiring', body,
    foot='Plug families differ by function; the two BD20 plugs and the three reader plugs are alike and labelled. Every plug is tried in every other socket on the first finished hut. Plug part numbers not selected. All cables designed in the test-oval system draft (marked do not build); none made.<br>Sources: test-oval system draft of 24 December (sections 4.3, 6.3 to 6.6); host-question sheets of 25 December (wire list); host decisions of 24 and 25 December.'))
