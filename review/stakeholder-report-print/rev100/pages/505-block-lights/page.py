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

import base64, io as _io
from PIL import Image, ImageDraw
# 3D front view: crop of block.png, the block light sheet of 25 December (WebGL drawing of the fourth fixture draft).
# The sheet's own label "power: cool white" is covered: P is lunar white (host decision of 25 December, later than that sheet's label).
SRC = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'drafts', 'host-questions-2026-12-25', 'signal-parts', 'block.png'))
im = Image.open(SRC).convert('RGB'); bg = im.getpixel((200, 360))
ImageDraw.Draw(im).rectangle((118, 285, 335, 318), fill=bg)
box = (62, 236, 858, 772); im = im.crop(box); IW = 284; IH = round(IW * im.height / im.width)
_b = _io.BytesIO(); im.resize((IW * 2, IH * 2), Image.LANCZOS).save(_b, 'JPEG', quality=86); U = 'data:image/jpeg;base64,' + base64.b64encode(_b.getvalue()).decode()
fx = S(IW, IH); fx.r(0, 0, IW, IH, '#f3f3f5', 'none', 0, 6); fx.add(f'<image x="0" y="0" width="{IW}" height="{IH}" href="{U}"/>')
k = IW / (858 - 62); fx.t((128 - 62) * k, (302 - 236) * k, 'P: lunar white', 12, INK, 600)
E = lambda t: f'<span style="color:#6c6d6f">{t}</span>'
LT = [('<b>P</b> lunar white', 'lamp rail live, program running', 'lamp +5 V via <b>K-KA pole 1</b>; 470 ohm to 0 V', 'steady only', 'K-KA released; lamp fuse open'),
      ('<b>1</b> red', 'BD20 senses track current', '<b>BD20 relay</b>: terminal 3 closes to 1, fed from 4; 470 ohm', 'BD20 self-test: D11, 20 ms each second, clear', 'block clear; hut unpowered'),
      ('<b>2</b> red', 'hut reads the BD20 occupied (D32 low)', '<b>D49</b> high: driver chip output sinks to 0 V; 470 ohm', 'program: fast = approaching, pulse = unknown ' + st('proposed'), 'D49 low; K-KA released'),
      ('<b>3</b> white', 'train plan: a train may be present', '<b>A0</b> high: driver chip sinks; 470 ohm', 'as light 2 ' + st('proposed'), 'A0 low; K-KA released'),
      ('<b>4</b> yellow', 'R.O.N.A.L.D. silent 5 s, or track off', '<b>A1</b> high: driver chip sinks; 470 ohm', 'program toggles A1', 'R.O.N.A.L.D. heard; K-KA released'),
      ('<b>5</b> yellow', 'hut program stopped; each start', 'logic 5 V via <b>K-KA pole 2</b> rest contact (pins 6, 7); 220 ohm in hut', 'the LED itself; type ' + st('unknown'), 'K-KA pulled in; no power')]
lt = table(['Light', 'Lit when', 'Made to light by', 'Made to flash by', 'Dark when'], LT, (80, 112, 186, 150, None)).replace('<table>', '<table style="font-size:11.2px;line-height:1.12">', 1)
s = S(960, 398)
# ---------------- hut
s.r(0, 210, 548, 390, '#fbfbfc', GR, 1.5, 4)
s.t(540, 592, 'Turnout hut, same as for the signals; driver chip = TBD62083APG no. 2', 12, GR, 600, 'end')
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
body = (f'<div class="row" style="gap:14px;margin-bottom:2px"><div>{fx.html()}</div><div style="flex:1">{lt}</div></div>' + s.html().replace('viewBox="0 0 960 398"', 'viewBox="0 206 960 398"'))
foot = ('Light 1 pair 0.08 mm² (28 AWG) to the BD20; BD20 feed 4-core 0.20 mm² (24 AWG), to 1.1 m. K-KA releases about 0.1 s after the program stops pulsing it. No power at the hut: every light dark. '
        'Data for lights 3 and 4 (DCC at every change and every 10 s, status every 2 s, light 4 after 5 s of silence): ' + st('proposed') + ', not approved. '
        '<br>Sources: host decisions of 25 December; block light sheet (picture) and fourth fixture draft; pin-by-pin hut check; test oval system draft (proposed); BD20 part file.')
finish(__file__, land('Block Lights: Hardware, Power and Logic', body, foot=foot))
