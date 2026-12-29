import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# status colours, as the st() marks
SC = {'built': GN, 'bought': AMD, 'designed': BL, 'proposed': GR, 'unknown': RD, 'decided': INK, 'intent': INK}
SW = {'built': 'built, tested', 'bought': 'bought', 'designed': 'designed', 'proposed': 'proposed', 'unknown': 'not designed', 'decided': 'host decision', 'intent': 'hatch feed: host intent'}
PW, LGC, TK = BL, INK, GN   # power, logic, track line colours
s = S(960, 606)
def dev(x, y, w, h, title, lines, k, note=''):
    c = SC[k]; s.r(x, y, w, h, '#fff', c, 1.5, 2, '5 3' if k == 'unknown' else '')
    s.t(x + 6, y + 14, title, 12.5, INK, 600, halo=0)
    for i, l in enumerate(lines): s.t(x + 6, y + 27 + i*13, l, 12, GR, halo=0)
    s.t(x + 6, y + 27 + len(lines)*13, SW[k] + (f', {note}' if note else ''), 12, c, 600, halo=0)
def path(pts): return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
def pw(*pts, dash=''): s.p(path(pts), PW, 2.4, dash=dash)
def lg(*pts, dash=''): s.p(path(pts), LGC, 1.2, dash=dash)
def tk(*pts): s.p(path(pts), TK, 2.6)
def lab(x, y, lines, c=GR, a='start'):
    for i, l in enumerate(lines): s.t(x, y + i*13, l, 12, c, 400, a)
def fuse(x, y): s.r(x - 6, y, 12, 16, '#fff', PW, 1.4)
def contact(x, y, c=TK):  # normally open contact symbol on a horizontal line
    s.l(x, y, x + 8, y, c, 2.4); s.c(x + 9, y, 2.2, c, c); s.l(x + 9, y, x + 27, y - 7, c, 2); s.c(x + 28, y, 2.2, c, c); s.l(x + 28, y, x + 36, y, c, 2.4)

# ---------- power chain, left column ----------
s.t(2, 12, '120 V circuit N17, GFCI-protected', 12, INK, 600)
dev(0, 18, 168, 62, '24 V main supply', ['one for the layout; rating', 'and model not known yet'], 'intent')
pw((75, 80), (75, 124)); fuse(75, 90); lab(86, 92, ['1 A branch fuse', 'W84 16 AWG', '1.3 mm², 0.5 m'])
dev(0, 124, 168, 48, 'K-S1, K-S2 contacts', ['G7SA-3A1B; coils from SR-M'], 'proposed')
pw((75, 172), (75, 212)); lab(86, 181, ['W30: 2 x 2-core', '18 AWG, 0.82 mm²', '12 m, sleeve L'])
dev(0, 212, 168, 86, 'ES3 or ES4 stop button', ['latching, 2 NC: one pole in', 'plus, one in minus; cand.', 'XB5AS8442 (1 NC) + ZBE102', '(2nd NC), box XALK01H7'], 'proposed')
pw((75, 298), (75, 554)); s.t(66, 440, 'hatch 24 V behind the stop button', 12, PW, 600, 'middle', 1, -90)

# ---------- branch column: switches, reset, safety relay ----------
BX = 206
dev(BX, 0, 160, 44, 'OPEN-A switch', ['2 contacts; D2F-01L'], 'designed')
dev(BX, 52, 160, 44, 'OPEN-B switch', ['2 contacts; D2F-01L'], 'designed')
dev(BX, 104, 160, 44, 'CLOSED switch', ['1 contact, at the hard stop'], 'designed')
dev(BX, 156, 160, 44, 'RESET 1 or RESET 2', ['1 NO; XB5AA31'], 'proposed')
lg((BX, 22), (188, 22), (188, 228)); lg((BX, 74), (196, 74), (196, 228))
s.t(184, 104, 'W31', 12, GR, 400, 'middle', 1, -90)
dev(184, 228, 182, 62, 'SR1 or SR2, safety relay', ['ch 1, 2 from OPEN-A, OPEN-B', 'contact 1; cand. G9SA-501'], 'proposed', 'not chosen')
lg((300, 200), (300, 228)); lab(306, 216, ['W36: start'])
pw((75, 305), (176, 305), (176, 270), (184, 270))
# stop optos, fed from both stop poles behind the button
pw((75, 322), (184, 322))
dev(184, 302, 182, 48, 'Stop optos 1, 2, 3', ['FOD817D300, 15 V zeners'], 'proposed', 'cand.')
# magnet row
pw((75, 384), (92, 384))
dev(92, 362, 88, 44, 'OPEN button', ['NC; XB5AA42'], 'proposed')
pw((180, 384), (194, 384))
dev(194, 362, 78, 44, 'K-MAG', ['G2R-2 DC5'], 'proposed')
pw((272, 384), (306, 384)); s.t(289, 400, 'W34', 12, GR, 400, 'middle', 0)
dev(306, 362, 130, 44, 'Holding magnet, diode', ['24 V, 0.25 A max'], 'designed', 'no model')
# rail relay coils, fed from hatch 1's 24 V only
pw((75, 440), (92, 440)); contact(96, 440, PW); contact(136, 440, PW); s.t(96, 426, 'SR1-1, SR2-1 (and -2)', 12, GR, 400, 'start', 0)
pw((172, 440), (200, 440)); s.t(183, 456, 'W33', 12, GR, 400, 'middle')
dev(200, 418, 236, 44, 'K4a, K4b coils (from hatch 1 only)', ['G7SA-3A3B DC24, 20.8 mA each'], 'proposed')
# motor row
pw((75, 496), (92, 496), dash='6 4')
dev(92, 474, 100, 58, 'Motor feed', ['fuse, wire, card'], 'unknown')
pw((192, 496), (208, 496), dash='6 4'); s.t(200, 490, 'J2', 12, GR, 400, 'middle')
dev(208, 474, 112, 58, 'Rev H board', ['one per stepper'], 'bought', '10 ordered')
pw((320, 496), (336, 496)); s.t(328, 490, 'J3', 12, GR, 400, 'middle')
dev(336, 474, 100, 58, 'NEMA 17', ['no model; 1.2 A', 'or less, assumed'], 'designed')
lab(444, 482, ['design: closes through a 20 N slip', 'clutch, a 10 N spring opens.', 'Lift designer: belt both ways,', 'slips at 20 N, no spring (open)'], INK)
# safety devices that open the motor feed
pw((75, 554), (75, 554))
lg((142, 532), (142, 552)); lg((142, 552), (520, 552))
for x in (182, 330, 466): lg((x, 552), (x, 560))
dev(92, 560, 180, 44, '2 light curtains, Type 4', ['YBB-14K4-0250-G012, Dold relay'], 'designed', 'cand.')
dev(280, 560, 128, 44, 'Contact edge unit', ['jamb, 150 to 200 mm'], 'unknown', 'part')
dev(416, 560, 108, 44, 'Close timer', ['6.6 s or 10.4 s'], 'unknown')
lab(530, 548, ['safety outputs open', 'the motor feed, latched', 'until a reset (W1, W4);', 'enable 1.5 s after K4a,', 'K4b, SR-T rest (W3)'], INK)

# ---------- hatch node ----------
NX, NY, NW, NH = 470, 120, 150, 290
s.r(NX, NY, NW, NH, '#fff', GR, 1.5, 2)
s.t(NX + 8, 188, 'Hatch node 17 or 18', 12.5, INK, 600, halo=0); s.t(NX + 8, 201, 'Arduino Mega 2560', 12, GR, halo=0)
s.t(NX + 8, 214, 'Rev3 A000067', 12, GR, halo=0); s.t(NX + 8, 227, 'K-MAG, K-KA on it', 12, GR, halo=0); s.t(NX + 8, 240, 'proposed', 12, GR, 600, halo=0)
def pin(y, n, side='l'):
    if side == 'l': s.t(NX + 5, y + 4, n, 12, INK, 400, halo=0)
    else: s.t(NX + NW - 5, y + 4, n, 12, INK, 400, 'end', halo=0)
lg((366, 22), (440, 22), (440, 130), (NX, 130)); pin(130, 'D30')
lg((366, 74), (448, 74), (448, 144), (NX, 144)); pin(144, 'D31')
lg((366, 126), (456, 126), (456, 158), (NX, 158)); pin(158, 'D28')
s.t(372, 38, 'W35 24 AWG', 12, GR)
lg((366, 260), (NX, 260)); pin(260, 'D4'); s.t(372, 254, 'W32: SR contact 3', 12, GR)
lg((366, 326), (NX, 326)); pin(326, 'D22, D23, D24'); s.t(372, 320, 'W32', 12, GR)
lg((233, 362), (233, 354), (NX, 354)); pin(354, 'D6'); s.t(372, 348, 'coil, via K-KA', 12, GR)
lg((436, 384), (NX, 384)); pin(384, 'D5'); s.t(442, 400, 'opto', 12, GR)
# 12 V supply above the node
dev(470, 0, 150, 58, '12 V buck converter', ['from the 24 V main, both', 'nodes; rating not known'], 'decided')
pw((545, 58), (545, NY)); fuse(545, 66); lab(556, 76, ['2 A fuse; W7', '18 AWG (0.82 mm²)'])

# ---------- right column ----------
RX = 652
dev(RX, 120, 160, 58, '2 light beams, 38 kHz', ['TSOP38238 + TSAL6200'], 'proposed', 'cand.')
lg((NX + NW, 150), (RX, 150)); pin(150, 'D10, D25,', 'r'); pin(164, 'D26, D34, D35', 'r'); s.t(636, 144, 'W12', 12, GR, 400, 'middle')
dev(RX, 188, 160, 44, 'Lamp “may close”', ['node 5 V, 220 ohm, 15 mA'], 'unknown', 'part')
lg((NX + NW, 210), (RX, 210)); pin(210, 'D8', 'r'); s.t(636, 204, 'W65', 12, GR, 400, 'middle')
dev(RX, 242, 160, 58, 'CAN to the enclosure', ['W9 Cat5e, sleeve D, 25 m', 'status to R.O.N.A.L.D.'], 'designed', 'paper')
lg((NX + NW, 268), (RX, 268), dash='4 3'); pin(268, 'CAN', 'r')
lab(RX, 316, ['DCC address 117 (hatch 1), 118 (2):', 'HOLD or must open / RELEASE', 'or may close'])
# track
dev(RX, 440, 132, 58, 'Command station', ['and booster: 2 EX-CSB1'], 'bought')
tk((RX + 132, 470), (800, 470)); contact(800, 470); contact(850, 470); tk((886, 470), (958, 470))
s.t(818, 458, 'K4a 1, 2', 12, TK, 600, 'middle'); s.t(868, 458, 'K4b 1, 2', 12, TK, 600, 'middle')
lab(RX + 136, 488, ['W1 16 AWG'], TK); lab(958, 488, ['W2 14 AWG (2.08 mm²)', '10 m, sleeve T: wellness', 'loop rails, 15 V DCC'], TK, 'end')
lg((793, 470), (793, 396), (NX + NW, 396)); pin(396, 'D3', 'r'); lg((900, 470), (900, 380), (NX + NW, 380)); pin(380, 'A12', 'r')
lab(640, 376, ['tap 2 (W5), behind K4b'], GR); lab(640, 414, ['tap 1 (W4), ahead of K4a;', '2 x 510 ohm, 32 mA fuse'], GR)
lab(RX, 548, ['K4a, K4b contacts 3 open SR-T: command station and', 'booster off. Trip 2.0 or 3.0 A, not settled.', 'Detail: Wall Hatch: Track Interlock.'], TK)

# legend
LX, LY = 830, 116
s.t(LX, LY + 4, 'Key', 12.5, INK, 600)
s.l(LX, LY + 20, LX + 28, LY + 20, PW, 2.4); s.t(LX + 34, LY + 24, 'power', 12)
s.l(LX, LY + 38, LX + 28, LY + 38, LGC, 1.2); s.t(LX + 34, LY + 42, 'logic', 12)
s.l(LX, LY + 56, LX + 28, LY + 56, TK, 2.6); s.t(LX + 34, LY + 60, 'track', 12)
s.l(LX, LY + 74, LX + 28, LY + 74, INK, 1.2, '4 3'); s.t(LX + 34, LY + 78, 'data', 12)
s.l(LX, LY + 92, LX + 28, LY + 92, PW, 2.4, '6 4'); s.t(LX + 34, LY + 96, 'not designed', 12)
for i, (k, t) in enumerate((('bought', 'bought'), ('designed', 'designed'), ('proposed', 'proposed'), ('unknown', 'not designed'))):
    s.r(LX, LY + 106 + i*18, 28, 12, '#fff', SC[k], 1.5, 2, '5 3' if k == 'unknown' else ''); s.t(LX + 34, LY + 116 + i*18, t, 12, SC[k], 600)
lab(LX, LY + 196, ['Nothing built.', 'cand. = part', 'named, not', 'chosen.'])
s.t(958, 12, 'One hatch shown', 12.5, INK, 600, 'end'); s.t(958, 26, 'Hatch 1 and 2: same parts', 12, GR, 400, 'end')

foot = ('24 V main and buck converter replace the 12 V node supplies (host, 27 December); per-hatch 24 V from the main: host intent, not designed; stop, fusing and 0 V separation (hatch branch floating, as the two-pole stop assumes) being explored (coordinator). K-S1, K-S2, 1 A branch fuse: drawn for one supply per machine; to be revised for the 24 V main. '
        'Wire names W.. from the coordinator&rsquo;s lift and hatch design. Motor values assumed (A). '
        'Sources: hatch design rev. 10 (27 December); lift and hatch, stop designs of 25 December (proposed); hatch materials list; expense record.')
finish(__file__, land('Wall Hatch: Hardware, Power and Logic', s.html(), foot=foot))
