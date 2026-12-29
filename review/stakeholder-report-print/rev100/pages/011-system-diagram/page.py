import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': (GN, 'BUILT, TESTED'), 'stated': (GN, 'BUILT (STATED)'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN'), 'site': (INK, 'EXISTING BUILDING')}
s = S(960, 546)
PW, LW = 2.4, 1.3          # power, logic line widths

def box(x, y, w, h, stt, title, lines=(), dash=''):
    c, word = SC[stt]
    s.r(x, y, w, h, '#fff', c, 1.6, 0, dash)
    s.t(x + 6, y + 15, word, 12, c, 600, 'start', 0)
    s.t(x + 6, y + 30, title, 12.5, INK, 600, 'start', 0)
    for i, l in enumerate(lines): s.t(x + 6, y + 44 + 14 * i, l, 12, GR, 400, 'start', 0)

def pw(pts, dash=''):
    s.p('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in pts), INK, PW, dash=dash)

CD = '5 3'                 # communications: thin blue dashed; power: thick solid
def lg(pts, dash=CD):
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
sup(250, 455, 'unknown', '24 V main supply and buck converters (host decision)', ['replaces the 12 V node supplies; bucks 24 V to 12 V; ratings, models not known', 'machines too: intended by the host, not designed; stop, fusing and', '0 V separation for one supply being explored (coordinator)'])
sup(720, 110, 'proposed', 'Stop loop supply', ['24 V 1 A, Class 2', '1 A fuse'])
sup(840, 120, 'bought', '15 V supplies (2)', ['5 A each, in the kits', 'through K-T1, K-T2'])

# ---- central control, column 1 -----------------------------------------
pw([(179, 146), (179, 166)])
box(14, 166, 221, 82, 'designed', 'R.O.N.A.L.D., Raspberry Pi 5', ['main computer; software on main', 'planner, dispatcher: dry run', 'replacement ordered (host)'])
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
box(425, 166, 133, 64, 'stated', 'Loading lift A', ['no test record; no brake', 'Rev H board on order'], dash='4 2')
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

# ---- communications band ------------------------------------------------
lg([(142, 300), (142, 400), (500, 400), (500, 379)])
s.p('M425 374L425 379L655 379L655 374', BL, LW, dash=CD)
s.t(152, 396, 'machine boards: Rev H J5 by USB-serial adapter, or a station bus;', 12, BL)
s.t(508, 396, 'not settled', 12, RD, 600)
lg([(131, 300), (131, 418), (685, 418), (685, 374)])
s.t(152, 414, 'order station: serial 9600 baud, 3 wires, heartbeat 1 s, offline after 3.5 s', 12, BL)
lg([(120, 300), (120, 436), (745, 436), (745, 374)])
s.t(152, 432, 'command station: USB, DCC-EX text at 115200 baud; lead without 5 V conductor (proposed)', 12, BL)

# ---- track band ----------------------------------------------------------
rails([(790, 374), (790, 458), (20, 458)])
s.t(24, 451, 'Command station A, B: oval main B1, B2 and turnouts, 3.0 A trip; programming track, 0.25 A', 12, INK)
rails([(905, 374), (905, 480), (20, 480)])
s.t(24, 473, 'Booster A, B: oval A1, A2, 2.0 A trip each; BD20 on each block; taps to nodes; full-size trip 2.0 or 3.0 A, not decided', 12, INK)
def contact(x, y, label, stt='proposed'):
    c = SC[stt][0]; s.r(x - 30, y - 9, 60, 18, '#fff', c, 1.4); s.t(x, y + 4.5, label, 12, c, 600, 'middle', 0)
s.t(24, 504, 'Full-size Phase 1, proposed:', 12, INK, 600)
rails([(310, 500), (735, 500)])
s.r(180, 491, 130, 18, '#fff', RD, 1.4); s.t(245, 504, 'output not decided', 12, RD, 600, 'middle', 0)
contact(370, 500, 'K4a, K4b'); contact(580, 500, 'K-R1, K-R2'); contact(700, 500, 'K-R1, K-R2')
s.t(742, 504, 'each: tap, BD20, dead section', 12, GR, 400, 'start')
s.t(245, 523, 'stations and loop', 12, GR, 400, 'middle'); s.t(370, 523, 'hatch relays', 12, GR, 400, 'middle'); s.t(475, 523, 'loop bus', 12, GR, 400, 'middle')
s.t(580, 523, 'rails at A', 12, GR, 400, 'middle'); s.t(700, 523, 'rails at B', 12, GR, 400, 'middle')

# ---- legend --------------------------------------------------------------
yl = 543
s.l(0, yl - 4, 28, yl - 4, INK, PW); s.t(34, yl, 'power', 12, INK)
s.l(82, yl - 4, 110, yl - 4, BL, LW, CD); s.t(116, yl, 'communications', 12, INK)
s.p(f'M214 {yl-4}L242 {yl-4}', GN, 5.2); s.p(f'M214 {yl-4}L242 {yl-4}', '#fff', 2.2); s.t(248, yl, 'track', 12, INK)
s.t(290, yl, 'not settled', 12, RD, 600)
x = 452
for k in ('built', 'bought', 'designed', 'proposed', 'unknown'):
    c, w = SC[k]; s.r(x, yl - 13, 12, 12, '#fff', c, 1.8); s.t(x + 17, yl, w, 12, c, 600); x += 17 + len(w) * 7.4 + 14

# ---- how R.O.N.A.L.D. plans, how the turnouts report ---------------------
def flow(w, items, note):
    q = S(w, 64); n = len(items); g = 14; bw = (w - g * (n - 1)) / n
    for i, (head, a, b) in enumerate(items):
        x = i * (bw + g); q.r(x, 0, bw, 46, '#fff', BL if i < n - 1 else INK, 1.4)
        q.t(x + 6, 14, head, 12, INK, 600, 'start', 0); q.t(x + 6, 28, a, 12, GR, 400, 'start', 0); q.t(x + 6, 41, b, 12, GR, 400, 'start', 0)
        if i: q.l(x - g + 1, 23, x - 6, 23, BL, 1.4, CD); q.ar(x - 7, 23, x - 1, 23, BL, 1.4)
    q.t(0, 60, note, 12, GR, 400, 'start', 0)
    return q.html()
plan = flow(468, [('Traffic planner', 'order, times, speed,', 'turnouts; beer first'), ('Right of way', 'may this train enter', 'this block now'),
                  ('Dispatcher', 'checks, releases', 'each command'), ('Command station', 'track power and', 'motion (EX-RAIL)')],
            'Dry run: planner not linked to the dispatcher; the link needs its own design.')
rep = flow(468, [('Hut: 2 contacts', 'end of travel, plus', 'IR beam reads clear'), ('CAN to R.O.N.A.L.D.', 'listen-only adapter,', '125 kbit/s'),
                 ('LINED latch', 'set on command', 'station, every 0.3 s'), ('Train may pass', 'latch not renewed', 'in 1.0 s: cleared')],
           'Position as sensed, never as commanded; no LINED in 5 s: train waits. Not built.')
how = (f'<div class="row" style="gap:24px;margin-top:2px"><div><h2>How R.O.N.A.L.D. plans</h2>{plan}</div>'
       f'<div><h2>How the turnouts report</h2>{rep}</div></div>')

foot = ('Full-size Phase 1 as proposed (stop design, lift and hatch design), test oval values where they differ. '
        'K-S1, K-S2: drawn for one supply per machine; to be revised for the 24 V main. USB isolators: Adafruit 2107, 4 bought. Sources: fact sheets A, B, D, E, F, G, H of 27 December and corrections; host, 27 December (24 V main; replacements ordered) and 28 December (machines from the main).')
finish(__file__, land('System: Hardware, Power and Logic', s.html() + how, foot=foot))
