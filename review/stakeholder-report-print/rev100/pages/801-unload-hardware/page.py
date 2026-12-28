import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN')}
def tag(s, x, y, k, a='end'):
    c, t = SC[k]; w = len(t) * 7.3 + 10; x0 = x - w if a == 'end' else x
    s.r(x0, y - 11.5, w, 16, '#fff', c, 1, 2); s.t(x0 + w / 2, y + 0.5, t, 12, c, 600, 'middle', 0); return w

PW, LG_ = INK, BL                      # power line, logic line
s = S(960, 614)
BX0, BX1, DX0, DX1 = 214, 472, 712, 960

def dev(y, name, k, dash=''):
    s.r(DX0, y - 12, DX1 - DX0, 24, '#fff', GR, 1.3, 0, dash); s.t(DX0 + 7, y + 4.5, name, 12.5, INK, 600, 'start', 0); tag(s, DX1 - 5, y + 4.5, k)
def wire(y, above, below, col=LG_, sw=1.5, dash=''):
    s.l(BX1, y, DX0, y, col, sw, dash); s.c(BX1, y, 2.4, col, col)
    s.t(BX1 + 7, y - 5, above, 12, INK); s.t(BX1 + 7, y + 15, below, 12, GR)

# ---- column 1: supply chain --------------------------------------------------------------
def box(x, y, w, h, lines, k, dash=''):
    s.r(x, y, w, h, '#fff', GR, 1.4, 0, dash)
    for i, l in enumerate(lines): s.t(x + 7, y + 17 + i * 15, l, 12.5 if i == 0 else 12, INK if i == 0 else GR, 600 if i == 0 else 400, 'start', 0)
    tag(s, x + w - 6, y + h - 8, k)
C0, CW = 22, 148
box(C0, 0, CW, 62, ['Mains outlet', 'circuit, breaker'], 'unknown')
s.l(40, 62, 40, 86, PW, 2.6); s.t(48, 79, 'fuse: not known', 12, RD)
box(C0, 86, CW, 80, ['24 V supply', 'one 24 V main with', 'buck converters (host)'], 'unknown')
s.l(40, 166, 40, 196, PW, 2.6); s.t(48, 178, 'P1: 2 x 0.52 mm²', 12, INK); s.t(48, 193, '(20 AWG), 600 mm', 12, INK)
box(C0, 196, CW, 58, ['Terminal strip, 24 V', 'branch fuse: not known'], 'designed')
# A1 to board A J1; B1 to board B J1, round the left of the stop box
s.p(f'M{C0+CW} 220H198V64H{BX0}', PW, 2.6); s.c(BX0, 64, 2.6, PW, PW)
s.p(f'M{C0} 240H8V400H{BX0}', PW, 2.6); s.c(BX0, 400, 2.6, PW, PW)
s.t(20, 416, 'B1: 2 x 0.52 mm² (20 AWG),', 12, INK); s.t(20, 431, '140 mm, twisted', 12, INK)
# stop buttons at B: type and contacts set by the stop design (ES2a, ES2b, 4 NC each, in series, to a stop relay per board)
box(C0, 284, CW, 106, ['Stop buttons at B', 'type, contacts: stop design', 'proposed: 2 buttons, 4 NC', 'each, in series, to a', 'stop relay per board'], 'proposed')
s.p(f'M150 286V266H{BX0}', LG_, 1.5); s.c(BX0, 266, 2.4, LG_, LG_)
s.l(C0 + CW, 356, BX0, 356, LG_, 1.5); s.c(BX0, 356, 2.4, LG_, LG_)
s.t(20, 452, 'S1 to the stop: 4 x 0.20 mm²', 12, GR); s.t(20, 467, '(24 AWG), 1730 mm', 12, GR)
# main computer link
box(C0, 478, CW, 78, ['R.O.N.A.L.D. (on the Pi)', 'messages, heartbeat,', 'link: not defined'], 'unknown')
s.l(C0 + CW, 512, BX0, 512, LG_, 1.5, '5 4'); s.c(BX0, 512, 2.4, LG_, LG_)
s.t(20, 574, 'USB-to-serial adapter:', 12, GR); s.t(20, 589, 'model not named', 12, GR)

# ---- board A -------------------------------------------------------------------------------
s.r(BX0, 2, BX1 - BX0, 274, BG, INK, 1.6)
s.t(BX0 + 8, 20, 'Rev H board A, unloader', 13, INK, 600, 'start', 0); tag(s, BX1 - 6, 20, 'bought')
s.t(BX0 + 8, 37, '10 on order for the project, none in hand', 12, GR, 400, 'start', 0)
L = [(68, 'J1  24 V in, A1: 2 x 0.52 mm², 150 mm', INK), (86, 'F1 3 A slow-blow, D1 reverse diode: VIN', GR),
     (103, 'VIN: U1 buck to 5 V: Zero, fan, sensors', GR), (120, 'VIN: J2 (stop relay contact): VM, driver', GR),
     (146, 'ESP32-S3-Zero, microcontroller', INK), (163, 'STEP GP6, DIR GP5, EN GP4 (low = on)', GR),
     (180, 'UART GP43 to driver: write only', GR), (206, 'TMC2209 stepper driver', INK),
     (223, 'Vref trimmer sets the highest current', GR), (240, 'J5 link: as board B', GR), (270, 'J6  STOP, GP44: closed = run', INK)]
for y, t, c in L: s.t(BX0 + 8, y, t, 12, c, 600 if c == INK else 400, 'start', 0)
tag(s, BX1 - 6, 146, 'bought'); tag(s, BX1 - 6, 206, 'designed')
P = 34; ya = [22 + P * i for i in range(8)]
wire(ya[0], 'J3 MOTOR', 'A2: 4 x 0.33 mm² (22 AWG), 80 mm', PW, 2.6); dev(ya[0], 'NEMA 17 motor, lifter', 'bought')
wire(ya[1], 'J21 IN1, GP13', 'A5: 2 x 0.13 mm² (26 AWG), 200 mm'); dev(ya[1], 'HOME switch, room plate', 'bought')
wire(ya[2], 'J22 IN2, GP12', 'A6: 6-core 0.08 mm² (28 AWG), 580 mm'); dev(ya[2], 'HOME switch, wall plate', 'bought')
wire(ya[3], 'J23 IN3, GP11', 'A7: 2 x 0.13 mm² (26 AWG), 240 mm'); dev(ya[3], 'IN switch, room (option)', 'designed')
wire(ya[4], 'J25 IN5, GP9, after JP3 is cut', 'A8: in the A6 cable, 590 mm'); dev(ya[4], 'IN switch, wall (option)', 'designed')
wire(ya[5], 'J24 IN4, GP10; emitter J8 pin 1', 'A9 in A6 cable; A10 2 x 0.13 mm²'); dev(ya[5], 'Beam 1, can on car', 'bought')
wire(ya[6], 'J9 LED2, GP3: on = HOME and idle', 'A11: 3 x 0.08 mm² (28 AWG), 560 mm'); dev(ya[6], 'TRAIN OK to train side', 'unknown', '5 4')
s.l(BX1, ya[7], DX0, ya[7], GN, 2.4, '6 4'); s.t(BX1 + 7, ya[7] - 5, 'unloader-clear switch', 12, INK); s.t(BX1 + 7, ya[7] + 15, 'not designed', 12, RD)
dev(ya[7], 'Rail cut at B', 'unknown', '5 4')

# ---- link between the boards, not designed -------------------------------------------------
s.l(450, 276, 450, 318, BL, 1.5, '5 4'); s.t(442, 293, 'not designed: wall lift', 12, RD, 400, 'end'); s.t(442, 309, '"at top and empty", 2 switches', 12, RD, 400, 'end')

# ---- board B -------------------------------------------------------------------------------
s.r(BX0, 318, BX1 - BX0, 278, BG, INK, 1.6)
s.t(BX0 + 8, 338, 'Rev H board B, wall lift', 13, INK, 600, 'start', 0); tag(s, BX1 - 6, 338, 'bought')
LB = [(360, 'J6  STOP, GP44: closed = run', INK), (378, 'same power chain and MCU as board A', GR),
      (404, 'J1  24 V in from B1', INK), (424, 'J2: stop relay contact 1 (proposed);', GR), (440, 'designer: cut not advised without brake', GR),
      (464, 'TMC2209: STEP GP6 (PWM), DIR, EN', GR), (480, 'hold 0.15 A while a can is aboard', GR),
      (516, 'J5  via ISO7742 isolator to Pi', INK), (546, 'J7  fan 5 V, Q1 on GP9 (with JP3', GR), (562, 'changed the fan runs all the time)', GR)]
for y, t, c in LB: s.t(BX0 + 8, y, t, 12, c, 600 if c == INK else 400, 'start', 0)
yb = [338 + P * i for i in range(8)]
wire(yb[0], 'J3 MOTOR', 'B2: 4 x 0.20 mm² (24 AWG), about 3 m', PW, 2.6); dev(yb[0], 'NEMA 17 motor, wall lift', 'bought')
wire(yb[1], 'J21 IN1, GP13: home', 'B3: 6-core 0.08 mm² (28 AWG), 500 mm'); dev(yb[1], 'Top limit switch', 'bought')
wire(yb[2], 'J22 IN2, GP12: over-travel', 'in the B3 cable'); dev(yb[2], 'Bottom limit switch', 'bought')
wire(yb[3], 'J24 IN4, GP10; 5 V by JP2', 'B4: in the B3 cable, 540 mm'); dev(yb[3], 'Top beam, can in cart', 'unknown')
wire(yb[4], 'J26 IN6, GP8; 5 V from J9', 'B4: in the B3 cable'); dev(yb[4], 'Pick-up beam', 'unknown')
wire(yb[5], 'J8 LED1, GP7, buffer and 330 ohm', 'B5: 3 x 0.13 mm² (26 AWG), 550 mm'); dev(yb[5], '2 pick-up lamps, WS2812', 'bought')
wire(yb[6], 'J7 FAN, 5 V', 'B7: fan lead, 130 mm', PW, 2.6); dev(yb[6], '40 mm fan: 5 V or 24 V', 'designed')
s.l(BX1, yb[7], DX0, yb[7], BL, 1.5, '5 4'); s.t(BX1 + 7, yb[7] - 5, 'inputs not assigned', 12, RD); s.t(BX1 + 7, yb[7] + 15, 'not designed', 12, RD)
dev(yb[7], 'CART-EMPTY, TRAY beams', 'proposed', '5 4')

# ---- legend ---------------------------------------------------------------------------------
y = 610; x = 0
for lab, col, sw, d in (('power', PW, 2.6, ''), ('logic', BL, 1.5, ''), ('track', GN, 2.4, ''), ('not designed', GR, 1.5, '5 4')):
    s.l(x, y - 4, x + 28, y - 4, col, sw, d); s.t(x + 34, y, lab, 12, INK); x += 46 + len(lab) * 6.6
x += 10
for k in ('built', 'bought', 'designed', 'proposed', 'unknown'): x += tag(s, x, y, k, 'start') + 8

foot = ('Switches normally open to ground, 10 k pull-up to 3.3 V: a wire off reads not made. '
        "Stop: the designer's single 2 NC button (one contact to J6 of each board) is withdrawn; stop design: relay contact 1 in J2 is the stop, J6 only informs the program. "
        'Runs down the C-beam (junctions JS, JM) not sized. '
        "24 V main: rating and model not known yet; the designer's list names a Mean Well LRS-75-24 (75 W, not bought). "
        "Sources: lift designer's electronics, bench and lift kit files (draft, 26 December), statements of 27 December; Rev H files; stop design draft; host decisions of 27 December.")
finish(__file__, land('Unloader and Wall Lift: Hardware, Power and Logic', s.html(), foot=foot))
