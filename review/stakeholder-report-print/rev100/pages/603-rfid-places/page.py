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
s.t(X0, 14, 'Section at a reader, not to scale', 13.5, INK, 600)
s.r(D + 20, 58, 130, 24, '#e3e4e8', INK, 1.2, 3); s.t(D + 42, 75, 'vehicle', 12, INK, 600, 'middle', 0)
for x in (D + 36, D + 134): s.c(x, 90, 8, '#fff', INK, 1.3)
s.r(D + 70, 84, 30, 4, BL, BL, 1); s.t(D + 85, 40, 'tag: 25 mm sticker under each vehicle', 12, BL, 400, 'middle'); s.lead(D + 85, 44, D + 85, 84, BL)
for x in (D + 30, D + 140): s.r(x - 3, 98, 6, 10, INK, INK, 1)
s.r(D + 10, 108, 150, 8, '#b9a38a', INK, 1); s.t(D + 176, 116, 'tie', 12, INK)
s.r(D + 4, 116, 162, 10, '#d6c3a5', INK, 1); s.t(D + 180, 130, 'cork', 12, INK)
s.r(D - 6, 126, 182, 26, 'url(#ha)', INK, 1.2); s.t(D + 182, 144, 'table top', 12, INK)
s.r(D + 62, 152, 46, 8, '#fff', BL, 1.4, 0, '4 3'); s.t(D + 85, 178, 'PN532 reader below; pocket depth and', 12, BL, 400, 'middle'); s.t(D + 85, 192, 'cover not known', 12, BL, 400, 'middle')
s.dim(D - 14, 88, D - 14, 156, '', c=INK); s.t(D - 20, 106, 'must read', 12, INK, 400, 'end'); s.t(D - 20, 120, 'at 21.5 mm', 12, INK, 600, 'end'); s.t(D - 20, 134, '(bench pass)', 12, GR, 400, 'end')
s.tt(X0, 222, ['Placement rules on the oval (proposed)', 'no two readers closer than 150 mm', 'main readers 25 and 475 mm from the west gap', 'bypass readers 175 and 325 mm from it', 'curve readers 150 mm or more past the turnout toe', 'all assume a 500 mm isolated straight, not measured:', 'shorter, and the 150 mm rule cannot be kept', 'detector of a block: in the box nearest its feeder'], 12, GR, dy=15.5, hc=INK)

heads = ['Full-size layout', 'Count', 'Where', 'Status']
rows = [('Tag readers, phase 1 draft', '24', '22 at 11 stands, 2 spot readers at the lifts', st('proposed')),
        ('Tag readers, reduced proposal', '16', 'one per block near a turnout; 5, 10, 16 by phase; 15 ordered, 1 more needed', st('proposed') + ' waits for the host'),
        ('Spot reader, A and B', '2', 'under the can car, zone node pins D18, D19; read zone along the track must be under about 30 mm (bench test)', st('proposed')),
        ('Entry reader, A', '1', 'zone node A pins D16, D17 (barrier arms design)', st('proposed')),
        ('Train detectors (BD20)', '19', 'one per block on the red feeder; rule decided, count from the phase 1 draft', st('designed') + ' rule, count ' + st('proposed')),
        ('BD20 at the lift spots', '2', 'A and B, zone node D32, self-test on D11', st('proposed')),
        ('Reader host at the lifts', '', 'lift\'s own small controller (reduced proposal) or the zone node (decided per beer siding); the lift board has no free serial port', st('designed') + ' zone node')]
body = s.html() + '<div style="margin-top:8px">' + table(heads, rows, (190, 44, 520, None), num=(1,)) + '</div>'
foot = ('Oval plan schematic, not to scale; bypass side from the merged sensor layout drawing. Reader names have no direction meaning; which reader of a pair reads first gives the direction. '
        'Sources: test oval draft of 24 December (sections 2.2 and 2.4, bench step 13); merged sensor proposal and oval occupancy file; host decisions of 21, 24 and 25 December; phase 1 draft; lift and hatch design, barrier arms design (proposed).')
finish(__file__, land('Tag Readers and Detectors: Where They Sit', body, foot=foot))
