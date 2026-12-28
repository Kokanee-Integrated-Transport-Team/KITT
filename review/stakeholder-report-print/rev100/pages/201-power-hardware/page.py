import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

# status colours for device boxes (same as the st() marks)
SC = {'built': GN, 'bought': AMD, 'designed': BL, 'proposed': GR, 'unknown': RD}
PW, TK, LG_ = INK, GN, BL           # power, track, logic line colours

s = S(960, 600)

def dev(x, y, w, h, head, lines, k, note=''):
    s.r(x, y, w, h, '#fff', SC[k], 1.6)
    s.t(x + 8, y + 16, head, 12.5, INK, 600, 'start', 0)
    for i, l in enumerate(lines):
        s.t(x + 8, y + 31 + 14 * i, l, 12, GR, 400, 'start', 0)
    s.t(x + 8, y + 31 + 14 * len(lines), ST[k][1] + (' ' + note if note else ''), 12, SC[k], 600, 'start', 0)

def strip(x, y, w, h, name):
    s.r(x, y, w, h, '#fff', BL, 1.6)
    s.t(x + w / 2, y + h / 2 + 4.5, name, 12.5, INK, 600, 'middle', 0)

def fuse(x, y):     # small fuse on a vertical line
    s.r(x - 5, y - 9, 10, 18, '#fff', INK, 1.3)

# ---------- legend ----------
lx = 0
for c, sw, dash, lab in ((PW, 2.4, '', 'power, 120 V or DC'), (TK, 2.8, '', 'track, 15 V DCC'), (LG_, 1.4, '', 'logic'), (GR, 1.6, '5 4', 'left out or not designed')):
    s.l(lx, 10, lx + 28, 10, c, sw, dash); s.t(lx + 34, 14.5, lab, 12, INK, 400, 'start', 0); lx += 34 + {0: 112, 1: 100, 2: 40, 3: 150}[[PW, TK, LG_, GR].index(c) if dash == '' else 3]
lx += 10
for k in ('built', 'bought', 'designed', 'proposed', 'unknown'):
    tw = {'built': 88, 'bought': 56, 'designed': 72, 'proposed': 74, 'unknown': 80}[k]
    s.r(lx, 2, tw, 17, '#fff', SC[k], 1.4); s.t(lx + tw / 2, 14.5, ST[k][1], 12, SC[k], 600, 'middle', 0); lx += tw + 8

# ---------- column 1: from the wall to the 15 V supplies ----------
s.r(0, 32, 170, 46, '#fff', INK, 1.6)
s.t(8, 48, 'Wall duplex outlet, 15 A', 12.5, INK, 600, 'start', 0); s.t(8, 63, 'existing; breaker size not read', 12, GR, 400, 'start', 0)
s.l(100, 78, 100, 104, PW, 2.4); s.t(106, 95, 'half 1', 12, GR, 400, 'start', 0)
dev(24, 104, 156, 80, 'Always-on bar', ['8 outlets, 15 A, own breaker', 'Pi, hut 0, PSU-A, PSU-B:', 'not cut by the stop'], 'proposed')
s.l(10, 78, 10, 242, PW, 2.4); s.l(10, 242, 24, 242, PW, 2.4); s.t(16, 197, 'half 2', 12, GR, 400, 'start', 0)
dev(24, 200, 156, 84, 'TRACK POWER STOP', ['POWERTEC 71755 paddle', 'switch, 120 V 9 A, latching', 'part not confirmed'], 'proposed')
s.l(102, 284, 102, 300, PW, 2.4)
dev(24, 300, 156, 46, 'Two-outlet tap, 15 A', [], 'proposed')
s.l(102, 346, 102, 370, PW, 2.4); s.t(108, 362, '120 V', 12, GR, 400, 'start', 0)
s.l(24, 323, 12, 323, PW, 2.4); s.l(12, 323, 12, 484, PW, 2.4); s.l(12, 484, 24, 484, PW, 2.4)
dev(24, 370, 156, 60, 'Supply 1: 15 V 5 A', ['kit, maker not recorded'], 'bought')
dev(24, 454, 156, 60, 'Supply 2: 15 V 5 A', ['kit, maker not recorded'], 'bought')
s.l(180, 400, 215, 400, PW, 2.4); s.l(180, 484, 215, 484, PW, 2.4)
s.t(184, 394, 'J201', 12, INK, 600, 'start', 0); s.t(184, 478, 'J201', 12, INK, 600, 'start', 0)
for i, l in enumerate(['Barrel plug into J201, lead uncut;', 'no fuse in the 15 V line.', '0 V of the two boards float, never', 'joined by wire; wheels at gaps only']): s.t(2, 530 + 15 * i, l, 12, GR, 400, 'start', 0)

# ---------- top band: Pi, isolator 1, hut 0 ----------
dev(215, 32, 160, 52, 'USB isolator 1', ['Adafruit 2107'], 'bought')
s.t(339, 63, '', 12)
dev(470, 32, 150, 52, 'Pi 5, R.O.N.A.L.D.', ['replacement ordered'], 'bought')
dev(690, 32, 270, 66, 'Hut 0: Arduino Mega, track lamp', ['D33 green: track power proven on', 'D32 red flashing: anything else'], 'built', 'before the fault')
s.l(470, 55, 375, 55, LG_, 1.4); s.t(422, 50, 'USB 1', 12, LG_, 400, 'middle', 0); s.t(422, 70, 'DCC-EX text', 12, GR, 400, 'middle', 0)
s.l(620, 55, 690, 55, LG_, 1.4); s.t(655, 50, 'USB 3', 12, LG_, 400, 'middle', 0); s.t(655, 70, 'isolator 3', 12, GR, 400, 'middle', 0)
s.l(295, 84, 295, 110, LG_, 1.4); s.t(302, 102, 'J114 USB-C: lead with no 5 V conductor, 500 mm', 12, LG_, 400, 'start', 0)

# ---------- column 2: the two boards ----------
s.r(215, 110, 160, 315, '#fff', SC['bought'], 1.8)
cs = ['DCC-EX EX-CSB1', 'ESP32-WROOM-32E', '2 x TI DRV8874 drivers,', '5 A per output', 'trip, draft build:', 'track A 3000 mA', 'track B 250 mA idle', 'J201 15 V barrel jack,', 'reverse-polarity FET']
s.t(223, 128, 'Command station', 13, INK, 600, 'start', 0)
for i, l in enumerate(cs): s.t(223, 146 + 15 * i, l, 12, GR, 400, 'start', 0)
s.t(223, 292, 'BOUGHT', 12, AMD, 600, 'start', 0); s.t(223, 307, 'arrival estimated', 12, GR, 400, 'start', 0); s.t(223, 322, '4 to 12 January 2027', 12, GR, 400, 'start', 0)
for i, l in enumerate(['USB 5 V would power the', 'logic: hence the lead', 'with no 5 V conductor']): s.t(223, 352 + 15 * i, l, 12, GR, 400, 'start', 0)
s.r(215, 445, 160, 140, '#fff', SC['bought'], 1.8)
bo = ['DCC-EX EX-CSB1,', 'booster set by firmware', 'trip, draft build:', 'A and B 2000 mA', 'J114: nothing in service']
s.t(223, 463, 'Booster', 13, INK, 600, 'start', 0)
for i, l in enumerate(bo): s.t(223, 481 + 15 * i, l, 12, GR, 400, 'start', 0)
s.t(223, 571, 'BOUGHT', 12, AMD, 600, 'start', 0)
# J201 marks

# ---------- gap: pins, RailSync ----------
s.l(375, 150, 480, 150, TK, 2.8); s.t(380, 144, 'J103 B', 12, INK, 600, 'start', 0); s.t(380, 166, '0.52 mm2', 12, GR, 400, 'start', 0); s.t(380, 180, '(20 AWG)', 12, GR, 400, 'start', 0)
s.l(375, 240, 480, 240, TK, 2.8); s.t(380, 234, 'J101 A', 12, INK, 600, 'start', 0); s.t(380, 256, '1.31 mm2', 12, GR, 400, 'start', 0); s.t(380, 270, '(16 AWG)', 12, GR, 400, 'start', 0)
s.l(375, 340, 420, 340, GR, 1.6, '5 4'); s.t(380, 334, 'J110 empty', 12, INK, 600, 'start', 0)
# RailSync from TS-MAIN straight down to booster J110
s.l(512, 268, 512, 460, TK, 1.8); s.l(512, 460, 375, 460, TK, 1.8)
s.r(506, 290, 12, 30, '#fff', INK, 1.3); s.t(500, 309, '1.8 kohm', 12, INK, 600, 'end', 0)
for i, l in enumerate(['RailSync pair:', '0.33 mm2 (22 AWG),', 'twisted, under 500 mm']): s.t(500, 384 + 14 * i, l, 12, INK if i == 0 else GR, 600 if i == 0 else 400, 'end', 0)
s.t(500, 428, 'no packet for 100 ms:', 12, GR, 400, 'end', 0); s.t(500, 442, 'booster outputs off', 12, GR, 400, 'end', 0)
s.t(380, 454, 'J110 RailSync', 12, INK, 600, 'start', 0)
s.l(375, 505, 480, 505, TK, 2.8); s.t(380, 499, 'J101 A', 12, INK, 600, 'start', 0); s.t(380, 521, '1.31 mm2 (16)', 12, GR, 400, 'start', 0)
s.l(375, 550, 480, 550, GR, 2, '5 4'); s.t(380, 544, 'J103 B', 12, INK, 600, 'start', 0); s.t(380, 566, 'plug out', 12, RD, 600, 'start', 0)

# ---------- strips ----------
strip(480, 134, 65, 32, 'TS-PROG'); strip(480, 212, 65, 56, 'TS-MAIN'); strip(480, 490, 65, 30, 'TS-A1'); strip(480, 535, 65, 30, 'TS-A2')

# ---------- track area ----------
def block(x, y, w, h, head, lines, k='built'):
    dev(x, y, w, h, head, lines, k)
# programming track
s.l(545, 150, 600, 150, TK, 2.8)
s.r(600, 134, 230, 32, '#fff', SC['unknown'], 1.6); s.t(608, 154, 'Programming track, 300 mm (12 in)', 12.5, INK, 600, 'start', 0)
s.t(838, 154, 'NOT KNOWN', 12, RD, 600, 'start', 0)
s.t(608, 182, 'laid or not: not known; 250 mA trip', 12, GR, 400, 'start', 0)
# CS-MAIN arms
s.t(560, 207, 'CS-MAIN arms 1.31 mm2 (16 AWG), 2.45 m (8.0 ft) each (E)', 12, GR, 400, 'start', 0)
for y, b in ((222, 'B1 west curve, T1, T4'), (258, 'B2 east curve, T2, T3')):
    s.l(545, y, 790, y, TK, 2.8)
    s.r(790, y - 10, 44, 20, '#fff', AMD, 1.4); s.t(812, y + 4.5, 'BD20', 12, INK, 600, 'middle', 0)
    s.l(834, y, 852, y, TK, 2.8)
s.r(852, 206, 108, 82, '#fff', AMD, 1.6); s.t(858, 221, 'B1, B2 rails', 12.5, INK, 600, 'start', 0); s.t(858, 235, '4 turnouts', 12, GR, 400, 'start', 0); s.t(858, 250, 'laid; not tested', 12, AMD, 600, 'start', 0)
s.t(858, 265, 'cuts, joiners:', 12, RD, 600, 'start', 0); s.t(858, 280, 'not known (host)', 12, RD, 400, 'start', 0)
s.t(650, 236, 'west arm', 12, GR, 400, 'middle', 0); s.t(650, 272, 'east arm', 12, GR, 400, 'middle', 0)
# tap 1 from the east arm down to the nodes
s.l(600, 258, 600, 340, TK, 1.8); fuse(600, 296); s.t(608, 300, '32 mA fuse + 2 x 510 ohm', 12, INK, 400, 'start', 0)
s.t(608, 315, 'tap 1, 0.33 mm2 (22 AWG) tw.', 12, GR, 400, 'start', 0)
# nodes
s.r(560, 340, 400, 104, '#fff', BL, 1.6)
s.t(568, 356, 'Turnout nodes TC-01 to TC-04 (Arduino Mega, one per turnout)', 12.5, INK, 600, 'start', 0)
for i, l in enumerate(['DCC-A: 6N137 optocoupler to D3: accessory commands, from tap 1 (CS-MAIN)', 'DCC-B: second 6N137 to A12: proof that A1 or A2 is live, no commands', 'BD20 LOGIC to D32 or D33, LOW = occupied; 12 V from PSU-A or PSU-B']):
    s.t(568, 372 + 15 * i, l, 12, GR, 400, 'start', 0)
s.t(568, 432, 'DESIGNED', 12, BL, 600, 'start', 0); s.t(640, 432, 'CAN to the Pi: Turnout chapter', 12, GR, 400, 'start', 0)
s.l(812, 268, 812, 340, LG_, 1.4); s.t(818, 303, 'LOGIC, 4-core', 12, LG_, 600, 'start', 0)
s.t(818, 317, '0.20 mm2 (24 AWG)', 12, GR, 400, 'start', 0); s.t(818, 331, 'up to 1.1 m (3.6 ft)', 12, GR, 400, 'start', 0)
# A1 and A2
for y, lab, b, k, ss in ((505, 'A1 bus 1.7 m (5.6 ft) (E)', 'B3, B4 rails', 'on', ['laid; not tested']), (550, 'A2 bus 1.7 m (5.6 ft) (E)', 'B5, B6 rails', 'off', ['laid; shorts found,', 'not fixed'])):
    c, dash = (TK, '') if k == 'on' else (GR, '5 4')
    s.l(545, y, 780, y, c, 2.8, dash); s.t(560, y - 6, lab, 12, GR, 400, 'start', 0)
    s.r(780, y - 10, 62, 20, '#fff', AMD, 1.4); s.t(811, y + 4.5, '2 x BD20', 12, INK, 600, 'middle', 0)
    s.l(842, y, 852, y, c, 2.8, dash)
    s.r(852, y - 17, 108, 20 + 14 * len(ss), '#fff', AMD, 1.6); s.t(858, y - 2, b, 12.5, INK, 600, 'start', 0)
    for j, q in enumerate(ss): s.t(858, y + 12 + 13 * j, q, 12, AMD, 600, 'start', 0)
# taps 2 up to the nodes
s.l(760, 505, 760, 444, TK, 1.8); fuse(760, 472); s.t(768, 476, 'tap 2', 12, INK, 400, 'start', 0)
s.l(700, 550, 700, 512, GR, 1.6, '5 4'); s.p('M700 512 A6 6 0 0 0 700 498', GR, 1.6, dash='5 4'); s.l(700, 498, 700, 444, GR, 1.6, '5 4'); fuse(700, 472); s.t(708, 476, 'tap 2', 12, INK, 400, 'start', 0)
s.t(480, 590, 'A2 plug left out until the south-straight shorts are fixed and recorded', 12, RD, 400, 'start', 0)

foot = ('Test oval, system definition revision 4 (draft): designed, not built. The stop cuts the 120 V side; the stop design (proposed) cuts the 15 V outputs instead (see Power Distribution From the Wall). '
        'Taps: one per node per output, drawn once. PSU-A, PSU-B (12 V) feed the nodes on the oval; the full size uses one 24 V main supply with buck converters (host decision, 27 December). BD20: occupancy detector, a current transformer on the red feeder. (E): estimate from the draft. Trip settings are not settled: 3.0 or 2.0 A is a host decision. '
        'Sources: test oval system definition (24 December); EX-CSB1 part file; host decisions to 27 December; host expense list.')
finish(__file__, land('Track Power: Hardware, Power and Logic', s.html(), foot=foot))
