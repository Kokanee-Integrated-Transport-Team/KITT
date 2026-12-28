import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': GN, 'bought': AMD, 'designed': BL, 'proposed': GR, 'unknown': RD}
SW = {'built': 'BUILT, TESTED', 'bought': 'BOUGHT', 'designed': 'DESIGNED', 'proposed': 'PROPOSED', 'unknown': 'NOT KNOWN'}
def dev(s, x, y, w, h, head, lines, stat, word=None):
    c = SC[stat]; s.r(x, y, w, h, '#fff', c, 1.6)
    s.t(x+7, y+16, head, 12.5, INK, 600, 'start', 0)
    for i, l in enumerate(lines): s.t(x+7, y+16+14*(i+1), l, 12, GR, 400, 'start', 0)
    s.t(x+7, y+16+14*(len(lines)+1), word or SW[stat], 12, c, 600, 'start', 0)
def pts(p): return 'M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in p)
def pw(s, p, dash=''): s.p(pts(p), INK, 2.2, dash=dash)
def lg(s, p, dash='', both=1): s.p(pts(p), BL, 1.3, dash=dash, ex=f'marker-end="url(#m{BL[1:]})"' + (f' marker-start="url(#m{BL[1:]})"' if both else ''))
def tk(s, x1, y, x2): s.l(x1, y-2.5, x2, y-2.5, GN, 1.6); s.l(x1, y+2.5, x2, y+2.5, GN, 1.6)

s = S(960, 492)
A, P, C, D = 0, 214, 446, 712
# power column
dev(s, A, 0, 150, 52, 'Wall outlet 120 V', ['GFCI: full layout only'], 'unknown', 'NOT FITTED')
dev(s, A, 64, 150, 52, 'Always-on power bar', ['own 15 A breaker'], 'proposed')
dev(s, A, 128, 108, 80, 'Screen', ['EDID "AVC', 'VTF-6510"; cord', 'not recorded'], 'bought', 'IN HAND')
dev(s, A, 218, 150, 66, 'Pi supply 27 W', ['Raspberry Pi, 5.1 V 5.0 A', 'USB-C lead 1.2 m'], 'unknown', 'ORDER NOT RECORDED')
pw(s, [(75, 52), (75, 64)]); pw(s, [(50, 116), (50, 128)]); pw(s, [(128, 116), (128, 218)])
pw(s, [(150, 251), (P, 251)]); s.t(167, 245, '5.1 V', 12, INK, 400, 'middle')
dev(s, A, 294, 150, 92, 'Hut 0 supply', ['own, floating; 9 V 1 A', 'barrel 5.5 x 2.1 mm,', 'centre positive; lead', 'to the hut 0 barrel jack'], 'unknown', 'PROPOSED; NOT DECIDED')
dev(s, A, 396, 150, 92, 'EX-CSB1 supplies', ['15 V 5 A, one per board', 'fed through the track', 'stop: place not settled', 'out: K-T, each board J201'], 'bought')
s.p('M150 90L184 90L184 245A6 6 0 0 1 184 257L184 340L150 340', INK, 2.2)
s.p('M150 26L200 26L200 245A6 6 0 0 1 200 257L200 442L150 442', INK, 2.2, dash='5 3')
# Pi
dev(s, P, 0, 168, 488, 'Raspberry Pi 5, 16 GB', ['PI-01, R.O.N.A.L.D.', 'replacement for the board', 'lost on 15 December', '', 'M.2 HAT+ on the 40-pin', 'header; NVMe 512 GB', '(in hand, reused after', 'its post-fault check)', '', 'Nothing of the layout', 'on the 40-pin header', '', 'USB budget, test oval:', '3 isolators x 0.30 A', '+ keyboard 0.10 A', '= 1.00 A of 1.6 A', '', 'Full size, 5 isolators:', '1.60 A of 1.6 A by the', 'same derivation; not', 'resolved; 5th isolator', 'not bought', '', 'Wi-Fi client to the office', 'network, outbound only;', 'no SSH; firewall blocks', 'every incoming link', '', 'HDMI to the screen'], 'bought', 'ORDERED (HOST)')
# links
R = [30, 96, 162, 216, 270, 334, 398]
dev(s, C, 6, 200, 50, 'USB isolator 1, Adafruit 2107', ['ADuM4160; 5 V 100 mA out'], 'bought')
dev(s, C, 72, 200, 50, 'Isolator 2 + SH-C30G', ['USB to CAN, listen only'], 'designed', 'DESIGNED; NOT ORDERED')
dev(s, C, 138, 200, 50, 'USB isolator 3, Adafruit 2107', ['4 bought in all'], 'bought')
dev(s, C, 200, 200, 34, 'Keyboard, wired, touchpad', [], 'proposed')
dev(s, C, 248, 200, 50, 'Isolator + USB to RS-485', ['adapter not chosen'], 'proposed')
dev(s, C, 312, 200, 50, 'Isolator + 3.3 V serial adapter', ['udev rule on serial number'], 'designed')
dev(s, C, 376, 200, 50, 'USB-to-serial adapter', ['FTDI or CP2102N class'], 'designed', 'REQUIRED; MODEL NOT CHOSEN')
for i, y in enumerate(R):
    lg(s, [(P+168, y), (C-1, y)], '5 3' if i in (4,) else '')
s.t(P+175, R[0]-6, 'USB', 12, BL); s.t(P+175, R[3]-6, 'USB', 12, BL)
dev(s, D, 0, 248, 62, 'EX-CSB1 command station', ['USB-C J114, CH340C, 115200 baud', 'lead with no 5 V wire: not chosen'], 'bought')
dev(s, D, 70, 248, 50, 'Turnout and zone nodes', ['CAN on Cat5e, 125 kbit/s'], 'designed')
dev(s, D, 136, 248, 50, 'Hut 0: Arduino Mega 2560', ['USB-B, 115200 baud'], 'built')
dev(s, D, 246, 248, 50, 'Station bus, Cat5e, 19,200 baud', ['RS-485; addresses 1 to 7'], 'proposed')
dev(s, D, 310, 248, 50, 'BOS-1 order station link', ['9600 8N1; HB from the Pi every 1 s'], 'designed')
dev(s, D, 374, 248, 50, 'Rev H lift control boards', ['J5: isolated UART, ISO7742DWR'], 'bought', 'ORDERED; PI SERVICE NOT WRITTEN')
lg(s, [(C+200, R[0]), (D-1, R[0])], '5 3'); s.t(679, R[0]-6, 'W88', 12, BL, 600, 'middle')
lg(s, [(C+200, R[1]), (D-1, R[1])]); lg(s, [(C+200, R[2]), (D-1, R[2])])
lg(s, [(C+200, R[4]), (D-1, R[4])], '5 3'); lg(s, [(C+200, R[5]), (D-1, R[5])]); lg(s, [(C+200, R[6]), (D-1, R[6])])
dev(s, D, 192, 248, 48, 'EX-CSB1 booster', ['RailSync link; no USB to any computer'], 'bought')
for y in (432, 450): pass
foot_y = 440
tk(s, D, 444, 960); s.t(D, 436, 'track: from both EX-CSB1 boards', 12, INK)
s.t(D, 462, 'see Track Power and Stop Chain', 12, GR)
h = s.html()
leg = S(250, 112)
leg.t(2, 12, 'Legend', 12.5, INK, 600)
pw(leg, [(2, 28), (40, 28)]); leg.t(48, 32, 'power', 12)
lg(leg, [(4, 46), (38, 46)], both=0); leg.t(48, 50, 'logic (data link)', 12)
lg(leg, [(4, 64), (38, 64)], '5 3', 0); leg.t(48, 68, 'not designed or not chosen', 12)
for i, k in enumerate(['built', 'bought', 'designed', 'proposed', 'unknown']):
    yy = 86 + (i % 2)*18 if i < 4 else 86; xx = [0, 0, 84, 84, 168][i]; yy = [86, 104, 86, 104, 86][i]
    leg.r(xx+2, yy-10, 16, 12, '#fff', SC[k], 1.6); leg.t(xx+22, yy, SW[k].split(',')[0].lower(), 12)
notes = ul(['<b>No common ground point:</b> no wire joins the 0 V of the EX-CSB1 boards, the Pi or hut 0. The only links are the isolated USB links.',
            '<b>Every Arduino has its own supply;</b> USB is data only.',
            '<b>Radios off</b> on every layout board, checked at commissioning. The KITT configuration on main sets Wi-Fi and Ethernet off on the EX-CSB1; it is flashed later, not before first power-on.',
            '<b class="rd">Power ban:</b> no power returns until the isolators are fitted, the post-fault checks are passed, the code audit is passed and all three are recorded. None is met.'])
body = h + f'<div class="row" style="margin-top:6px;gap:24px"><div style="width:250px">{leg.html()}</div><div style="flex:1">{notes}</div></div>'
foot = ('USB isolator: a module that passes USB data with no conducting path between its two sides. CAN: one shared data cable for many nodes. RS-485: a two-wire serial bus. '
        'Sources: host decisions on the Pi, USB, power and network; communications and test-oval drafts (proposed); hardware reference and safety rules on main; fact sheet H.')
finish(__file__, land('Control: Hardware, Power and Logic', body, foot=foot))
