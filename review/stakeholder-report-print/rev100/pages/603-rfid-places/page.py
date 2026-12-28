import os, sys, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

s = S(960, 392)
# ---- oval plan, schematic
YN, YS, YNB, YSB, R = 84, 316, 128, 272, 116
CW, CE = 160, 460
TK = '#3a3b40'
s.p(f'M{CW} {YN}H{CE}A{R} {R} 0 0 1 {CE} {YS}H{CW}A{R} {R} 0 0 1 {CW} {YN}Z', TK, 3)
s.p(f'M184 {YN}C200 {YN} 205 {YNB} 222 {YNB}H398C415 {YNB} 420 {YN} 436 {YN}', TK, 3)
s.p(f'M184 {YS}C200 {YS} 205 {YSB} 222 {YSB}H398C415 {YSB} 420 {YS} 436 {YS}', TK, 3)
G1, G2 = 232, 388
for x in (G1, G2):
    for y in (YN, YNB, YSB, YS): s.l(x - 2, y - 7, x - 2, y + 7, RD, 1.6); s.l(x + 2, y - 7, x + 2, y + 7, RD, 1.6)
for x, y, n in ((184, YN, 'T1'), (436, YN, 'T2'), (436, YS, 'T3'), (184, YS, 'T4')):
    s.c(x, y, 4, '#fff', INK, 1.6); s.t(x + (-8 if x < 300 else 8), y + (18 if y == YN else -10), n, 12.5, INK, 600, 'end' if x < 300 else 'start')
s.t(CW - R + 22, 204, 'B1', 14, INK, 600); s.t(CE + R - 22, 204, 'B2', 14, INK, 600, 'end')
s.t(310, YN - 8, 'B3 north main', 12.5, INK, 600, 'middle'); s.t(310, YNB + 16, 'B4 north bypass', 12.5, INK, 600, 'middle')
s.t(310, YSB - 8, 'B6 south bypass', 12.5, INK, 600, 'middle'); s.t(310, YS + 18, 'B5 south main', 12.5, INK, 600, 'middle')
s.t(310, 210, 'loading and delivery: both on B4', 12, GR, 400, 'middle'); s.t(310, 225, 'B6: plain passing siding', 12, GR, 400, 'middle'); s.t(310, 172, 'readers: 15 bought, places proposed', 12, INK, 400, 'middle'); s.t(310, 187, 'BD20: 4 bought for six blocks', 12, INK, 400, 'middle')
# readers (blue squares), straights at 0.31 px per mm of the 500 mm isolated section
k = (G2 - G1) / 500
def rd(x, y, lab, dy, a='middle'):
    s.r(x - 4, y - 4, 8, 8, BL, BL, 1); s.t(x, y + dy, lab, 12, BL, 600, a)
for mm, lab in ((25, 'B3-01'), (475, 'B3-02')): rd(G1 + mm * k, YN, lab, 20)
for mm, lab in ((25, 'B5-01'), (475, 'B5-02')): rd(G1 + mm * k, YS, lab, -10)
for mm, lab in ((175, 'B4-01'), (325, 'B4-02')): rd(G1 + mm * k, YNB, lab, -9)
for mm, lab in ((175, 'B6-01'), (325, 'B6-02')): rd(G1 + mm * k, YSB, lab, 19)
for ang, cx, lab, a in ((128, CW, 'B1-01', 'start'), (232, CW, 'B1-02', 'start'), (52, CE, 'B2-01', 'end'), (308, CE, 'B2-02', 'end')):
    x = cx + R * math.cos(math.radians(ang)) * (1 if cx == CE else 1); y = 200 - R * math.sin(math.radians(ang))
    s.r(x - 4, y - 4, 8, 8, BL, BL, 1); s.t(x + (12 if a == 'start' else -12), y + 4, lab, 12, BL, 600, a)
# siding-end beams
for x, y, lab, dy in ((G1 + 8, YNB, 'IR-NB-W', 20), (G2 - 8, YNB, 'IR-NB-E', 20), (G1 + 8, YSB, 'IR-SB-W', -12), (G2 - 8, YSB, 'IR-SB-E', -12)):
    s.l(x, y - 10, x, y + 10, AMD, 2.2); s.t(x + (-4 if x < 300 else 4), y + dy + (14 if dy > 0 else -14) * 0, lab, 12, AMD, 600, 'end' if x < 300 else 'start')
# node boxes
for x, y, h1, h2 in ((0, 0, 'TC-01 at T1: BD20 B1 (D32), B3 (D33)', 'readers B1-01, B3-01, B4-01'), (330, 0, 'TC-02 at T2: BD20 B2 (D32), B4 (D33)', 'readers B2-01, B3-02, B4-02'),
                     (0, 348, 'TC-04 at T4: BD20 B6 (D32)', 'readers B1-02, B5-01, B6-01'), (330, 348, 'TC-03 at T3: BD20 B5 (D32)', 'readers B2-02, B5-02, B6-02')):
    s.r(x, y, 262, 40, '#fff', GR, 1.2); s.t(x + 7, y + 16, h1, 12, INK, 600, 'start', 0); s.t(x + 7, y + 31, h2, 12, GR, 400, 'start', 0)
# ---- section through the track at a reader (right)
X0 = 640; D = 716
# reader under the track: crop of the tag reader sheet of 25 December (rfid.png, the sheet behind sample page 148, whose picture failed)
import base64, io as _io
from PIL import Image
SRC = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'drafts', 'host-questions-2026-12-25', 'signal-parts', 'rfid.png'))
# the sheet's own label 'cover: next page' (x 66 to 252, y 642 to 671 of rfid.png) is filled from the clean rows above and below it,
# blended row by row, so the shadow gradient behind it continues without a patch
import numpy as _np
_a = _np.asarray(Image.open(SRC).convert('RGB')).astype(float).copy(); _t, _u = 641, 672
_w = _np.clip((_np.arange(66, 253) - 193) / 60, 0, 1)[:, None]  # last 60 px blend into the clean column 253 on the right
for _y in range(_t + 1, _u):
    _f = (_y - _t) / (_u - _t); _v = (1 - _f) * _a[_t, 66:254] + _f * _a[_u, 66:254]
    _a[_y, 66:253] = _v[:-1] + _w * (_a[_y, 253] - _v[-1])
_im = Image.fromarray(_a.round().astype('uint8')).crop((66, 226, 803, 670))
_h = round(320 * _im.height / _im.width); _b = _io.BytesIO(); _im.resize((640, _h * 2), Image.LANCZOS).save(_b, 'JPEG', quality=86)
s.t(X0, 14, 'Reader under the track: tag, reader, cable to the hut', 13.5, INK, 600)
s.add(f'<image x="{X0}" y="22" width="320" height="{_h}" href="data:image/jpeg;base64,{base64.b64encode(_b.getvalue()).decode()}"/>')
s.t(X0, 34 + _h, 'Bench pass: read at 21.5 mm through cork, tie and rail.', 12, GR); s.t(X0, 48 + _h, 'Cover and print bed: Tag Reader Cover page.', 12, GR)
s.tt(X0, 262, ['Placement rules on the oval (proposed)', 'no two readers closer than 150 mm', 'main readers 25 and 475 mm from the west gap', 'bypass readers 175 and 325 mm from it', 'curve readers 150 mm or more past the turnout toe', 'all assume a 500 mm isolated straight, not measured:', 'shorter, and the 150 mm rule cannot be kept', 'detector of a block: in the box nearest its feeder'], 12, GR, dy=15.5, hc=INK)

heads = ['Full-size layout', 'Count', 'Where', 'Status']
rows = [('Tag readers, phase 1 draft', '24', '22 at 11 stands, 2 spot readers at the lifts', st('proposed')),
        ('Tag readers, reduced proposal', '16', 'one per block near a turnout; 5, 10, 16 by phase; 15 ordered, 1 more needed. Count follows the final layout: the single-track version (host\'s sketch of 27 December) is not counted yet', st('proposed')),
        ('Spot reader, A and B', '2', 'under the can car, zone node pins D18, D19; read zone along the track must be under about 30 mm (bench test)', st('proposed')),
        ('Entry reader, A', '1', 'zone node A pins D16, D17 (barrier arms design)', st('proposed')),
        ('Train detectors (BD20)', '19', 'one per block on the red feeder; rule decided, count from the phase 1 draft', st('designed') + ' rule, count ' + st('proposed')),
        ('BD20 at the lift spots', '2', 'A and B, zone node D32, self-test on D11', st('proposed')),
        ('Reader host at the lifts', '', 'lift\'s own small controller (reduced proposal) or the zone node (decided per beer siding); the lift board has no free serial port', st('designed') + ' zone node')]
body = s.html() + '<div style="margin-top:8px">' + table(heads, rows, (190, 44, 520, None), num=(1,)) + '</div>'
foot = ('Oval plan schematic, not to scale; bypass side from the merged sensor layout drawing. Reader names have no direction meaning; which reader of a pair reads first gives the direction. '
        'Sources: test oval draft of 24 December (sections 2.2 and 2.4, bench step 13); merged sensor proposal and oval occupancy file; host decisions of 21, 24 and 25 December; phase 1 draft; lift and hatch design, barrier arms design (proposed).')
finish(__file__, land('Tag Readers and Detectors: Where They Sit', body, foot=foot))
