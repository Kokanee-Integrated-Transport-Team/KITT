import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN'), 'site': (INK, 'EXISTING BUILDING')}
s = S(960, 604)
PW, LW = 2.4, 1.3          # power, logic line widths

def box(x, y, w, h, stt, title, lines=(), dash=''):
    c, word = SC[stt]
    s.r(x, y, w, h, '#fff', c, 1.6, 0, dash)
    s.t(x + 6, y + 15, word, 12, c, 600, 'start', 0)
    s.t(x + 6, y + 30, title, 12.5, INK, 600, 'start', 0)
    for i, l in enumerate(lines): s.t(x + 6, y + 44 + 14 * i, l, 12, GR, 400, 'start', 0)

def pw(pts, dash=''):
    s.p('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in pts), INK, PW, dash=dash)

def lg(pts, dash=''):
    s.p('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in pts), BL, LW, dash=dash)

def rails(pts, c=GN):
    d = 'M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in pts)
    s.p(d, c, 5.2); s.p(d, '#fff', 2.2)

# ---- mains --------------------------------------------------------------
box(0, 0, 250, 46, 'site', 'Wall receptacle 120 V, circuit N17', ())
s.t(150, 15, 'breaker not read', 12, GR, 400, 'start', 0)
pw([(125, 46), (125, 54), (955, 54)])
s.t(262, 46, 'mains, 120 V: GFCI groups G1 electronics, G2 track, G3 machines (proposed); fridge on its own circuit and GFCI', 12, GR, 400, 'start')

# ---- supplies (y 66 to 146) ---------------------------------------------
Y0, YH = 66, 80
def sup(x, w, stt, title, lines):
    pw([(x + w / 2, 54), (x + w / 2, Y0)]); box(x, Y0, w, YH, stt, title, lines)
sup(0, 112, 'unknown', 'Hut 0 supply', ['9 V 1 A proposed', 'input not decided'])
sup(123, 112, 'designed', 'Pi supply', ['27 W, 5.1 V 5.0 A', 'USB-C'])
sup(250, 160, 'designed', '12 V node supplies', ['GST40A12, 12 V 3.34 A', '2 A fuse per node', '0.82 mm2 (18 AWG)'])
sup(425, 280, 'proposed', '24 V supplies, one per load (6)', ['machines: 4 A fuse, 1.31 mm2 (16 AWG)', 'hatches: 1 A fuse, 0.82 mm2 (18 AWG)', 'all through K-S1, K-S2 (master stop)'])
sup(720, 110, 'proposed', 'Stop loop supply', ['24 V 1 A, Class 2', '1 A fuse'])
sup(840, 120, 'bought', '15 V supplies (2)', ['5 A each, in the kits', 'through K-T1, K-T2'])

# ---- central control, column 1 -----------------------------------------
pw([(179, 146), (179, 166)])
box(14, 166, 221, 82, 'designed', 'Main computer, Raspberry Pi 5', ['R.O.N.A.L.D. software on main', 'dispatcher, planner: dry run', 'replacement approved, not ordered'])
def iso(x, y=280):
    s.r(x - 5, y - 5, 10, 10, '#fff', AMD, 1.8)
s.r(14, 258, 84, 44, '#fff', AMD, 1.6); s.t(20, 273, 'BOUGHT', 12, AMD, 600, 'start', 0)
s.r(21, 283, 10, 10, '#fff', AMD, 1.8); s.t(36, 293, 'isolator', 12, INK, 400, 'start', 0)
box(14, 312, 98, 70, 'built', 'Hut 0', ['Mega 2560', 'USB 115200'])
box(150, 312, 85, 70, 'designed', 'CAN adapter', ['listen only', '125 kbit/s'])
pw([(6, 146), (6, 352), (14, 352)])
lg([(106, 248), (106, 312)]); lg([(160, 248), (160, 312)])
for x, y in ((106, 280), (120, 270), (131, 291), (160, 280)): iso(x, y)
lg([(235, 362), (246, 362), (246, 198), (255, 198)]); lg([(246, 270), (255, 270)]); lg([(246, 342), (255, 342)])

# ---- nodes, column 2 -----------------------------------------------------
pw([(330, 146), (330, 152), (402, 152), (402, 352), (395, 352)])
pw([(402, 208), (395, 208)]); pw([(402, 280), (395, 280)])
box(255, 166, 140, 64, 'designed', 'Turnout huts', ['one Mega per turnout', 'DCC tap, servo, lamps'])
box(255, 238, 140, 64, 'proposed', 'Zone nodes A, B', ['Mega, ids 19, 20', 'rail relays K-R1, K-R2'])
box(255, 310, 140, 64, 'proposed', 'Hatch nodes 17, 18', ['Mega; hatch beams,', 'OPEN switches, magnet'])

# ---- machines, column 3 --------------------------------------------------
pw([(565, 146), (565, 342)])
for y in (198, 270): pw([(558, y), (572, y)])
pw([(565, 342), (558, 342)])
box(425, 166, 133, 64, 'built', 'Loading lift A', ['designer&rsquo;s statement', 'Rev H; brake not chosen'])
box(572, 166, 133, 64, 'designed', 'Fridge at A', ['concept, parked', '120 V: not cut by stops'])
box(425, 238, 133, 64, 'designed', 'Unloader at B', ['two-plate lifter', 'Rev H board A'])
box(572, 238, 133, 64, 'designed', 'Wall lift at B', ['C-beam, lead screw', 'Rev H board B'])
box(425, 310, 133, 64, 'designed', 'Hatches 1, 2', ['motor board, magnet', 'SR1, SR2; ES3, ES4'])
box(572, 310, 133, 64, 'built', 'Order station', ['bench only; own', '5 V USB-C supply'])

# ---- stop circuit and track boards, column 4 ----------------------------
pw([(775, 146), (775, 166)])
box(720, 166, 240, 84, 'proposed', 'Stop circuit, wired', ['SR-M: master buttons; opens K-S1, K-S2', 'SR-T: EST, hatches, 15 V; opens K-T1, K-T2', 'none through the main computer'])
pw([(900, 146), (900, 166)])
pw([(780, 250), (780, 280)]); pw([(905, 250), (905, 280)])
box(720, 280, 112, 94, 'bought', 'Command station', ['EX-CSB1, ordered', 'arrival estimated', '4 to 12 January'])
box(848, 280, 112, 94, 'bought', 'Booster', ['EX-CSB1, ordered', 'RailSync input:', 'source not decided'])
lg([(832, 345), (848, 345)])

# ---- logic band ----------------------------------------------------------
lg([(142, 300), (142, 412), (500, 412), (500, 388)], dash='6 4')
s.p('M425 384L425 388L655 388L655 384', BL, LW)
s.t(152, 408, 'machine boards: Rev H J5 by USB-serial adapter, or a station bus;', 12, BL)
s.t(508, 408, 'not settled', 12, RD, 600)
lg([(131, 300), (131, 434), (685, 434), (685, 374)])
s.t(152, 430, 'order station: serial 9600 baud, 3 wires, heartbeat 1 s, offline after 3.5 s', 12, BL)
lg([(120, 300), (120, 456), (745, 456), (745, 374)])
s.t(152, 452, 'command station: USB, DCC-EX text at 115200 baud; lead without 5 V conductor (proposed)', 12, BL)

# ---- track band ----------------------------------------------------------
rails([(790, 374), (790, 492), (20, 492)])
s.t(24, 484, 'Command station A, B: oval main B1, B2 and turnouts, 3.0 A trip; programming track, 0.25 A; full size: stations', 12, INK)
rails([(905, 374), (905, 540), (20, 540)])
s.t(24, 518, 'Booster A, B: oval A1, A2, 2.0 A trip each; full size: loop and wellness room (proposed); trip 2.0 or 3.0 A not decided', 12, INK)
def contact(x, y, label, stt='proposed'):
    c = SC[stt][0]; s.r(x - 30, y - 9, 60, 18, '#fff', c, 1.4); s.t(x, y + 4.5, label, 12, c, 600, 'middle', 0)
contact(740, 540, 'K4a, K4b'); contact(520, 540, 'K-R1, K-R2'); contact(300, 540, 'K-R1, K-R2')
s.t(740, 566, 'hatch relays', 12, GR, 400, 'middle'); s.t(520, 566, 'rails at A', 12, GR, 400, 'middle'); s.t(300, 566, 'rails at B', 12, GR, 400, 'middle')
s.t(24, 566, 'BD20 on each block; taps to nodes', 12, GR, 400, 'start')

# ---- legend --------------------------------------------------------------
yl = 592
s.l(0, yl - 4, 28, yl - 4, INK, PW); s.t(34, yl, 'power', 12, INK)
s.l(82, yl - 4, 110, yl - 4, BL, LW); s.t(116, yl, 'logic', 12, INK)
s.p(f'M160 {yl-4}L188 {yl-4}', GN, 5.2); s.p(f'M160 {yl-4}L188 {yl-4}', '#fff', 2.2); s.t(194, yl, 'track', 12, INK)
s.l(236, yl - 4, 264, yl - 4, BL, LW, '6 4'); s.t(270, yl, 'not designed or not settled', 12, INK)
x = 452
for k in ('built', 'bought', 'designed', 'proposed', 'unknown'):
    c, w = SC[k]; s.r(x, yl - 13, 12, 12, '#fff', c, 1.8); s.t(x + 17, yl, w, 12, c, 600); x += 17 + len(w) * 7.4 + 14

foot = ('Full-size Phase 1 as proposed in the stop design and the lift and hatch design (coordinator drafts), with the test oval values where they differ. '
        'Oval: no GFCI before the first power-on; the track stop is on the mains side of the 15 V supplies. One 24 V supply for loading lift and unloader is the lift designer&rsquo;s price-list figure, not checked against the load. '
        'USB isolators: Adafruit 2107, 4 bought; machine links have none assigned. Sources: fact sheets A, D, E, F, G, H of 27 December and their corrections.')
finish(__file__, land('System: Hardware, Power and Logic', s.html(), foot=foot))
