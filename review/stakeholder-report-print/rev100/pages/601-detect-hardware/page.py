import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN')}
def chip(s, xr, y, k):
    c, t = SC[k]; w = len(t) * 7.1 + 10
    s.r(xr - w, y, w, 17, '#fff', c, 1.1, 2); s.t(xr - w / 2, y + 13, t, 12, c, 600, 'middle', 0)
def dev(s, x, y, w, h, head, lines, k, dash=''):
    s.r(x, y, w, h, '#fff', INK, 1.4, 0, dash); s.t(x + 8, y + 17, head, 12.5, INK, 600, 'start', 0); chip(s, x + w - 5, y + 5, k)
    for i, l in enumerate(lines): s.t(x + 8, y + 33 + 14 * i, l, 12, GR, 400, 'start', 0)
PW, LW, TW = 2.4, 1.4, 3.6
def pw(s, *pts): s.p('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in pts), INK, PW)
def lg(s, *pts, dash=''): s.p('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in pts), BL, LW, dash=dash)
def fuse(s, x, y, vert=0):
    if vert: s.r(x - 5, y - 11, 10, 22, '#fff', INK, 1.3); s.l(x, y - 11, x, y + 11, INK, 1)
    else: s.r(x - 11, y - 5, 22, 10, '#fff', INK, 1.3); s.l(x - 11, y, x + 11, y, INK, 1)

s = S(960, 604)
# ---- power column
dev(s, 0, 4, 214, 40, '120 V receptacle', ['circuit and breaker not known'], 'unknown')
pw(s, (100, 44), (100, 72)); s.t(108, 62, 'mains cord: not known', 12, GR)
dev(s, 0, 72, 214, 56, '24 V main supply', ['one for the layout (host, 27 Dec.);', 'rating and model not known yet'], 'designed')
pw(s, (100, 128), (100, 140))
dev(s, 0, 140, 214, 56, 'Buck converter', ['24 V to 12 V, replaces the node supply;', 'rating, model, place not known'], 'unknown')
pw(s, (214, 178), (268, 178)); s.t(4, 214, 'fuse and feed wire for 24 V: not set', 12, GR)
# ---- node
NX, NW = 268, 262
BX = 712
dev(s, NX, 4, NW, 420, 'MEGA-NODE-TC-01, one of four', ['Keyestudio KS0002 Mega 2560 R3', 'with KS0006 shield (Mega or Nano reopened)'], 'proposed')
s.tt(NX + 8, 76, ['Program, every pass under 5 ms', 'D32 read through 10 kohm and 0.47 uF (4.7 ms)', 'self-test: D11 drives 20 ms, once a second,', 'only while D32 reads clear', 'BD20 must then read occupied, else "unproven"', 'occupied bit held during the test window'], 12, GR, dy=14)
s.l(NX + 8, 160, NX + NW - 8, 160, LG, 1)
s.t(NX + 8, 174, '12 V in: 5.08 mm plug, Schottky diode', 12, GR)
s.r(NX + 14, 190, 104, 40, '#fff', INK, 1.3); s.t(NX + 66, 206, 'OKI no. 1', 12.5, INK, 600, 'middle', 0); s.t(NX + 66, 221, 'logic 5 V, 1.5 A', 12, GR, 400, 'middle', 0)
pw(s, (NX, 178), (NX + 66, 178), (NX + 66, 190))
FX = NX + 150
pw(s, (NX + 118, 210), (FX, 210), (FX, 282), (BX, 282))
fuse(s, FX, 246, 1); s.t(FX - 10, 252, '0.5 A hold, resettable', 12, INK, 400, 'end'); s.t(FX - 10, 266, 'both BD20 V+ feeds', 12, GR, 400, 'end')
PX = NX + NW
for y, pin, sub in ((282, 'V+', ''), (312, '0 V', ''), (342, 'D32 in', '10 kohm to 5 V, 0.47 uF'), (372, 'D11 out', 'through 330 ohm')):
    s.t(PX - 8, y - 4, pin, 12.5, INK, 600, 'end', 0)
    if sub: s.t(PX - 8, y + 12, sub, 12, GR, 400, 'end', 0)
s.t(NX + 8, 400, 'D33 in, D12 out: second BD20', 12, GR); s.t(NX + 8, 414, '(B3, north main), same lead', 12, GR)
s.r(NX + 14, 296, 100, 58, '#fff', INK, 1.3); s.t(NX + 64, 314, 'CAN interface', 12.5, INK, 600, 'middle', 0); s.t(NX + 64, 329, 'MCP2515, ISO1042', 12, GR, 400, 'middle', 0); s.t(NX + 64, 343, 'isolated, RJ45 x 2', 12, GR, 400, 'middle', 0)
# ---- the BD20 lead (4 cores)
s.l(PX, 312, BX, 312, INK, 1.4); lg(s, (PX, 342), (BX, 342)); lg(s, (PX, 372), (700, 372), (700, 428), dash='5 3')
for y, n in ((282, 'V+'), (312, '0 V'), (342, 'LOGIC'), (372, 'loop-back')): s.t(PX + 85, y - 4, n, 12, BL if n in ('LOGIC', 'loop-back') else INK, 400, 'middle')
s.tt(PX + 6, 396, ['BD20 lead: 4-core 24 AWG', '(0.20 mm²), up to 1.1 m;', 'JST PH 4-pin at the node,', 'part number not chosen'], 12, INK, dy=14)
# ---- BD20
dev(s, BX, 262, 248, 150, 'NCE BD20, block B1', ['model 524-205; 4 in hand', 'senses the feeder in its hole, no contact', 'B1 unit: bench test passed 16 Dec.; DCC', 'test after power returns: still to do', 'terminal 3 lights block light 1 (LED)'], 'built')
for y in (282, 312, 342): s.c(BX, y, 3, INK, INK)
s.t(BX + 8, 404, 'terminals: 4 V+, 1 0 V, 2 LOGIC', 12, GR, 400, 'start', 0)
# ring, feeder and loop-back
RX, RY = 700, 452
s.add(f'<ellipse cx="{RX}" cy="{RY}" rx="9" ry="22" fill="none" stroke="{INK}" stroke-width="5"/>')
s.tt(RX + 62, RY - 20, ['hole of the BD20', 'loop-back wire: 4 turns', '30 AWG (0.05 mm²), back to', 'terminal 1; 15 mA pulses'], 12, BL, dy=14, hc=INK)
# ---- CAN and Pi column
dev(s, 0, 232, 238, 46, 'Nodes TC-02 to TC-04', ['Cat5e UTP daisy chain, 120 ohm end'], 'proposed')
dev(s, 0, 296, 238, 46, 'CAN adapter SH-C30G', ['listen-only, DSD TECH'], 'proposed')
dev(s, 0, 360, 238, 60, 'Raspberry Pi 5, main computer', ['runs R.O.N.A.L.D.; first one lost 15 Dec.;', 'replacement ordered (host)'], 'bought')
s.p(f'M{NX} 329H250V255H238', GR, 1.6, dash='6 3'); s.p('M250 319H238', GR, 1.6, dash='6 3')
s.t(128, 291, 'CAN, 125 kbit/s', 12, GR, 600, 'start'); s.p('M119 278V296', GR, 1.6, dash='6 3'); s.p('M119 342V360', GR, 1.6, dash='6 3')
s.t(128, 353, 'USB', 12, GR)
# Pi to CSB1 latch
s.ar(60, 420, 60, 470, GR, 1.4); s.t(68, 444, 'Pi sets an expiring "block clear"', 12, GR); s.t(68, 458, 'latch per block; Pi off: all occupied', 12, GR)
# ---- track
dev(s, 0, 472, 238, 76, 'EX-CSB1 command station', ['output J101 (CS-MAIN), 15 V 5 A supply', 'trip 3.0 or 2.0 A: not settled;', 'replacement ordered (host)'], 'bought')
RB, IR_, OR_, BB = 452, 500, 524, 592
s.l(238, 490, 290, 490, GN, 2.2); s.l(290, 490, 290, RB, GN, 2.2); s.l(290, RB, RX + 44, RB, GN, 2.6); s.l(RX + 44, RB, RX + 44, IR_, GN, 2.6)
s.l(238, 520, 275, 520, GN, 2.2); s.l(275, 520, 275, BB, GN, 2.2); s.l(275, BB, 920, BB, GN, 2.6); s.l(920, BB, 920, OR_, GN, 2.6)
s.c(RX + 44, IR_, 3, GN, GN); s.c(920, OR_, 3, GN, GN)
s.t(300, RB - 6, 'red bus, 16 AWG (1.31 mm²) stranded', 12, GN); s.t(300, BB - 6, 'black bus, 16 AWG (1.31 mm²) stranded', 12, GN)
s.t(RX - 20, RB + 18, 'red feeder 20 AWG (0.52 mm²), about 0.3 m,', 12, GN, 400, 'end'); s.t(RX - 20, RB + 32, 'once through the hole: trips at 8 mA', 12, GN, 400, 'end')
s.t(912, BB - 18, 'black feeder', 12, GN, 400, 'end')
for y in (IR_, OR_): s.l(560, y, 952, y, GN, TW)
for y in (IR_, OR_): s.l(540, y, 552, y, LG, TW); s.l(956, y, 960, y, LG, TW)
for x in (552, 560, 952, 956): s.l(x, IR_ - 9, x, OR_ + 9, INK, 1.6)
s.t(566, OR_ + 20, 'B1, west curve, 2.2 m (estimate): both rails cut at each end', 12, INK)
s.t(566, OR_ + 34, 'sensed: locomotive, or car with four 3.3 kohm axles', 12, GR)
# ---- legend and states, top right
LX = 570
s.t(LX, 16, 'Legend', 13.5, INK, 600)
for i, (st_, n) in enumerate(((('p', INK, PW), 'power'), (('p', BL, LW), 'logic, pin to pin'), (('d', BL, LW), 'test signal'), (('p', GN, TW), 'track and feeders'), (('d', GR, 1.6), 'data bus'))):
    y = 34 + i * 17; s.l(LX, y - 4, LX + 34, y - 4, st_[1], st_[2], '6 3' if st_[0] == 'd' else ''); s.t(LX + 42, y, n, 12)
for i, k in enumerate(('built', 'bought', 'designed', 'proposed', 'unknown')): chip(s, 960, 22 + i * 21, k)
s.t(LX, 136, 'LOGIC on D32, and what the node reports', 13.5, INK, 600)
rows = [('LOW', 'BD20 pulls to 0 V: 8 mA or more in the hole: occupied'), ('HIGH, test passed', 'clear: Pi counts it 1.0 s after "occupied",'), ('', 'only while track power is proven live'), ('HIGH, test failed', 'open lead or dead BD20: unproven, occupied'), ('frame over 250 ms old', 'occupied (node to node and on the Pi)')]
for i, (a, b) in enumerate(rows):
    y = 154 + i * 15; s.t(LX, y, a, 12, INK, 600); s.t(LX + 128, y, b, 12, GR)
s.t(LX, 234, 'CAN state frame M9 (ids 0x041 to 0x044): byte 3 = occupied', 12, INK)
s.t(LX, 248, 'bits, byte 4 = self-test proven bits; sent to the Pi and nodes', 12, INK)

body = s.html()
foot = ('Test oval node as drawn in the test oval draft of 24 December (proposed); the merged hut 0 sketch today reads one BD20 on D24 with the Mega\'s internal pull-up, where a cut lead reads clear. '
        'BD20 draw under 0.05 A, not published; release time not published: the self-test window must stay at 100 ms or less (bench). '
        'Sources: BD20 maker manual; test oval draft of 24 December; host decisions of 19, 20, 22 and 25 December; occupancy engine on main; inventory; spending record.')
finish(__file__, land('Occupancy Detection: Hardware, Power and Logic', body, foot=foot))
