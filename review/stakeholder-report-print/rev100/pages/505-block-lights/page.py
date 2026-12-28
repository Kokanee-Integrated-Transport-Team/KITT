import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'designed': BL, 'proposed': GR, 'unknown': RD, 'bought': AMD, 'built': GN}
SL = {'designed': 'DESIGNED', 'proposed': 'PROPOSED', 'unknown': 'NOT KNOWN', 'bought': 'BOUGHT', 'built': 'BUILT, TESTED'}
PW, LO, TR = INK, BL, GN
COL = {'P': ('#eef3ff', '#7f9bd0'), '1': ('#e0202e', '#a0131d'), '2': ('#e0202e', '#a0131d'), '3': ('#ffffff', '#6c6d6f'), '4': ('#f0b400', '#9a6206'), '5': ('#f0b400', '#9a6206')}
def dev(s, x, y, w, h, lines, stv, note=''):
    c = SC[stv]; s.r(x, y, w, h, '#fff', c, 1.5)
    for i, l in enumerate(lines): s.t(x+7, y+16+14*i, l, 12.5 if i == 0 else 12, INK if i == 0 else GR, 600 if i == 0 else 400, 'start', 0)
    s.t(x+7, y+16+14*len(lines), SL[stv] + (': ' + note if note else ''), 12, c, 600, 'start', 0)
def pw(s, d): s.p(d, PW, 2.4)
def lo(s, d): s.p(d, LO, 1.5)
def led(s, x, y, k, r=7): f, c = COL[k]; s.c(x, y, r, f, c, 1.6)
def res(s, x, y, w=24): s.r(x, y-5, w, 10, '#fff', INK, 1.2)
def gnd(s, x, y): s.l(x, y, x, y+6, INK, 1.4); s.l(x-7, y+6, x+7, y+6, INK, 1.6); s.l(x-4, y+10, x+4, y+10, INK, 1.4)
def con(s, x, y, closed):
    s.c(x, y, 2.4, PW, PW); s.c(x+34, y, 2.4, PW, PW); s.l(x, y, x+34, y-(0 if closed else 11), PW, 2.2)

s = S(960, 604)
# ---------------- fixture, front view, and what each light means
LBL = [('P', 'P: power', 'lunar white', ['lamp rail live and', 'program running'], 'K-KA pole 1'),
       ('1', '1: current', 'red', ['BD20 senses current', 'in the block'], 'BD20 relay output'),
       ('2', '2: sensor', 'red', ['same BD20 signal,', 'read by the hut'], 'Mega D49'),
       ('3', '3: logic', 'white', ['train plan: a train', 'may be present'], 'Mega A0'),
       ('4', '4: computer lost', 'yellow, flashing', ['computer silent', 'or track off'], 'Mega A1'),
       ('5', '5: controller lost', 'yellow, self-flashing', ['hut program', 'stopped'], 'K-KA pole 2 rest')]
XL = [25.5, 13.5, 4.5, -4.5, -16.5, -25.5]          # light centres, mm from the fixture centre (fourth draft)
s.r(360, 112, 240, 48, '#2b2c30', '#2b2c30', 1, 3)
for i, (k, a, b, c, d) in enumerate(LBL):
    cx = 80 + 160*i; lx = 480 - XL[i]*4
    s.t(cx, 14, a, 12.5, INK, 600, 'middle'); s.t(cx, 29, b, 12, GR, 400, 'middle')
    s.t(cx, 44, c[0], 12, INK, 400, 'middle'); s.t(cx, 58, c[1], 12, INK, 400, 'middle'); s.t(cx, 73, d, 12, BL, 600, 'middle')
    s.l(cx, 80, lx, 124, GR, .9); led(s, lx, 136, k, 10)
    s.t(lx, 154, k, 12, '#fff', 600, 'middle', 0)
s.r(424, 164, 112, 20, '#f3f3ef', GR, 1); s.t(480, 178, 'sign: block, line, mile', 12, INK, 400, 'middle', 0)
s.r(477, 184, 6, 16, '#808183', '#808183', 1)
s.tt(616, 162, ['60 mm (2 3/8 in) wide, 5 mm lights, hooded', 'mast 50 or 75 mm (2 or 3 in), nominal', 'one fixture per block, fourth draft'], 12, GR, dy=14, head=0)
s.t(616, 204, 'DESIGNED: not printed', 12, BL, 600)
s.tt(0, 170, ['Front view as drawn; the order', 'P to 5 seen from the aisle', 'is not checked'], 12, GR, dy=14, head=0)

# ---------------- hut
s.r(0, 210, 548, 390, '#fbfbfc', GR, 1.5, 4)
s.t(540, 592, 'Turnout hut, same as for the signals', 12, GR, 600, 'end')
dev(s, 10, 218, 112, 48, ['OKI no. 1', 'logic 5 V, always on'], 'designed')
pw(s, 'M122 242H140V300H258'); pw(s, 'M140 262H160')
con(s, 160, 262, 0); pw(s, 'M194 262H240'); res(s, 240, 262, 30); pw(s, 'M270 262H760')
s.t(177, 250, 'K-KA pole 2', 12, INK, 600, 'middle'); s.t(150, 282, 'pin 6 to 7, rest', 12, GR)
s.t(255, 250, '220 ohm', 12, INK, 600, 'middle')
dev(s, 258, 284, 150, 34, ['BD20 feed fuse 0.5 A'], 'designed', 'shared')
pw(s, 'M408 300H586'); s.t(580, 294, '4', 12, INK, 600, 'end')
# Mega and drivers
dev(s, 10, 330, 120, 182, ['Controller', 'Mega 2560', '(KS0002)'], 'designed')
for y, t in ((344, 'D11'), (374, 'D32'), (446, 'D49'), (472, 'A0'), (498, 'A1')): s.t(124, y+4, t, 12, BL, 600, 'end', 0)
lo(s, 'M130 344H210'); res(s, 210, 344, 30); lo(s, 'M240 344H586'); s.t(225, 334, '330 ohm', 12, BL, 600, 'middle')
s.t(260, 338, 'self-test: 20 ms each second while clear', 12, GR)
lo(s, 'M130 374H586'); s.t(150, 368, 'LOW = occupied; 10 kohm pull-up, 0.47 uF', 12, GR)
dev(s, 200, 430, 128, 82, ['TBD62083APG no. 2', '3 outputs used', 'pin 9 GND: 0 V'], 'designed')
for y in (446, 472, 498): lo(s, f'M130 {y}H200'); pw(s, f'M328 {y}H760')
s.t(338, 440, 'on = sinks to 0 V', 12, GR)
# lamp supply
dev(s, 10, 532, 112, 48, ['OKI no. 2', 'accessory 5 V'], 'designed')
pw(s, 'M122 556H150'); con(s, 150, 556, 1); pw(s, 'M184 556H206')
s.t(167, 544, 'K-KA pole 1', 12, INK, 600, 'middle')
dev(s, 206, 532, 150, 48, ['Lamp fuse 0.5 A', '0.25 A advised'], 'unknown', 'part')
pw(s, 'M356 556H760'); s.t(366, 550, 'lamp +5 V, shared with the signals', 12, INK, 600)

# ---------------- BD20
s.r(586, 280, 150, 136, '#fff', AMD, 1.5)
s.t(593, 296, 'NCE BD20 detector', 12.5, INK, 600, 'start', 0); s.t(593, 310, 'one per block', 12, GR, 400, 'start', 0)
s.t(593, 324, 'BOUGHT: 4 + 3', 12, AMD, 600, 'start', 0)
s.t(593, 340, 'D11 loop', 12, GR, 400, 'start', 0); s.t(593, 370, 'term. 2 LOGIC', 12, INK, 400, 'start', 0); s.t(593, 404, 'term. 1 GND: 0 V', 12, INK, 400, 'start', 0)
s.c(706, 344, 11, '#fff', INK, 1.4)
s.p('M706 282V333', TR, 3.2); s.p('M706 355V430', TR, 3.2)
s.t(700, 428, 'block feeder', 12, GN, 600, 'end')
lo(s, 'M586 344H636'); s.p('M690 340c5 -9 27 -9 32 0', BL, 1.4); s.p('M690 348c5 9 27 9 32 0', BL, 1.4)
# light 1 pair: terminal 4 out, terminal 3 back
pw(s, 'M736 300H760'); pw(s, 'M736 326H760')
s.t(742, 294, '4', 12, INK, 600, 'middle'); s.t(742, 320, '3', 12, INK, 600, 'middle')

# ---------------- fixture, wiring
s.r(760, 206, 200, 394, '#fff', BL, 1.5)
s.t(768, 222, 'Block light fixture', 12.5, INK, 600, 'start', 0); s.t(768, 236, 'mast: 9 x 0.05 mm² (30 AWG)', 12, GR, 400, 'start', 0)
s.t(768, 250, 'DESIGNED: 470 ohm in the foot', 12, BL, 600, 'start', 0)
# light 5
pw(s, 'M760 262H899'); led(s, 906, 262, '5'); pw(s, 'M913 262H930'); gnd(s, 930, 262)
s.t(768, 280, '5 yellow, self-flashing', 12, INK, 600, 'start', 0)
# light 1
pw(s, 'M760 300H899'); led(s, 906, 300, '1'); pw(s, 'M913 300H934V326H880'); res(s, 856, 326); pw(s, 'M856 326H760')
s.t(768, 318, '1 red', 12, INK, 600, 'start', 0)
# lights 2, 3, 4 and P on the lamp +5 V
pw(s, 'M760 556H944V446')
for y, k, t in ((446, '2', '2 red'), (472, '3', '3 white'), (498, '4', '4 yellow'), (524, 'P', 'P lunar white')):
    pw(s, f'M944 {y}H913'); led(s, 906, y, k); pw(s, f'M899 {y}H880'); res(s, 856, y)
    if k == 'P': pw(s, f'M856 {y}H836'); gnd(s, 836, y)
    else: pw(s, f'M856 {y}H760')
    s.t(768, y-6, t, 12, INK, 600, 'start', 0)
s.t(768, 578, '0 V: one ribbon conductor for', 12, GR, 400, 'start', 0); s.t(768, 592, 'P and 5 (own 0 V advised)', 12, GR, 400, 'start', 0)
s.t(556, 518, 'ribbon 6 x 0.08 mm²', 12, GR); s.t(556, 532, '(28 AWG), with light 5, 0 V', 12, GR)

for i, (nm, f, k) in enumerate((('power', lambda y: pw(s, f'M146 {y}H170'), 'bought'), ('logic', lambda y: lo(s, f'M146 {y}H170'), 'designed'), ('track', lambda y: s.p(f'M146 {y}H170', TR, 3.2), 'unknown'))):
    y = 390 + i*15; f(y); s.t(176, y+4, nm, 12); s.r(232, y-6, 12, 11, '#fff', SC[k], 1.5); s.t(250, y+4, SL[k].lower(), 12, SC[k], 600)
s.t(350, 394, 'Block clear: light 1 may flash', 12, GR); s.t(350, 408, 'once per second (self-test)', 12, GR)
body = s.html()
foot = ('Light 1 pair 0.08 mm² (28 AWG) to the BD20; BD20 feed 4-core 0.20 mm² (24 AWG), to 1.1 m. Program stops: K-KA releases in about 0.1 s; P, 2, 3, 4 dark; light 5 flashes. Power on: light 5 flashes until the program pulses K-KA. No power: all dark, light 1 included. '
        'Data for lights 3 and 4 (DCC at every change and every 10 s, status every 2 s, light 4 after 5 s of silence): ' + st('proposed') + ', not approved. '
        'Sources: host decisions of 25 December; block light sheet and fourth fixture draft; pin-by-pin hut check; test oval system draft (proposed); BD20 part file.')
finish(__file__, land('Block Lights: Hardware, Power and Logic', body, foot=foot))
