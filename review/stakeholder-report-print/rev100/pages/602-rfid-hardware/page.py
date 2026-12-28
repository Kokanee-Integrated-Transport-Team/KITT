import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN')}
def chip(s, xr, y, k):
    c, t = SC[k]; w = len(t) * 7.1 + 10
    s.r(xr - w, y, w, 17, '#fff', c, 1.1, 2); s.t(xr - w / 2, y + 13, t, 12, c, 600, 'middle', 0)
def dev(s, x, y, w, h, head, lines, k, dash=''):
    s.r(x, y, w, h, '#fff', INK, 1.4, 0, dash); s.t(x + 8, y + 17, head, 12.5, INK, 600, 'start', 0); chip(s, x + w - 5, y + 5, k)
    for i, l in enumerate(lines): s.t(x + 8, y + 33 + 14 * i, l, 12, GR, 400, 'start', 0)
PW, LW = 2.4, 1.4
def pw(s, *pts): s.p('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in pts), INK, PW)
def lg(s, *pts, dash='', c=BL): s.p('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in pts), c, LW, dash=dash)
def fuse(s, x, y): s.r(x - 5, y - 11, 10, 22, '#fff', INK, 1.3); s.l(x, y - 11, x, y + 11, INK, 1)

s = S(960, 604)
# ---- power column
dev(s, 0, 4, 214, 40, '120 V receptacle', ['circuit and breaker not known'], 'unknown')
pw(s, (100, 44), (100, 72)); s.t(108, 62, 'mains cord: not known', 12, GR)
dev(s, 0, 72, 214, 56, '24 V main supply', ['one for the layout (host, 27 Dec.);', 'rating and model not known yet'], 'designed')
pw(s, (100, 128), (100, 140))
dev(s, 0, 140, 214, 56, 'Buck converter', ['24 V to 12 V, replaces the node supply;', 'rating, model, place not known'], 'unknown')
pw(s, (214, 178), (268, 178)); s.t(4, 214, 'fuse and feed wire for 24 V: not set', 12, GR)
# ---- node
NX, NW, BX = 268, 262, 712
dev(s, NX, 4, NW, 396, 'MEGA-NODE-TC-01, one of four', ['Keyestudio KS0002 Mega 2560 R3', 'three hardware serial ports used for readers'], 'proposed')
s.tt(NX + 8, 76, ['Program, every pass under 5 ms', 'turnout, frog and beam work first, then one', 'bounded slice of reader work, then CAN', 'reading never blocks; reader fields', 'switched on one at a time'], 12, GR, dy=14)
s.l(NX + 8, 146, NX + NW - 8, 146, LG, 1)
s.t(NX + 8, 174, '12 V in, then three 5 V regulators', 12, GR)
s.r(NX + 14, 190, 104, 40, '#fff', INK, 1.3); s.t(NX + 66, 206, 'OKI no. 3', 12.5, INK, 600, 'middle', 0); s.t(NX + 66, 221, 'readers 5 V, 1.5 A', 12, GR, 400, 'middle', 0)
pw(s, (NX, 178), (NX + 66, 178), (NX + 66, 190))
FX = NX + 150
pw(s, (NX + 118, 210), (FX, 210), (FX, 282), (BX, 282))
fuse(s, FX, 246); s.t(FX - 10, 252, '0.75 A hold, resettable', 12, INK, 400, 'end'); s.t(FX - 10, 266, 'one for all three readers', 12, GR, 400, 'end')
PX = NX + NW
for y, pin, sub in ((282, 'VCC 5 V', ''), (312, '0 V', ''), (342, 'D18 TX1', ''), (372, 'D19 RX1', '4.7 kohm to 5 V')):
    s.t(PX - 8, y - 4, pin, 12.5, INK, 600, 'end', 0)
    if sub: s.t(PX - 8, y + 12, sub, 12, GR, 400, 'end', 0)
s.r(NX + 14, 296, 100, 58, '#fff', INK, 1.3); s.t(NX + 64, 314, 'CAN interface', 12.5, INK, 600, 'middle', 0); s.t(NX + 64, 329, 'MCP2515, ISO1042', 12, GR, 400, 'middle', 0); s.t(NX + 64, 343, 'isolated, RJ45 x 2', 12, GR, 400, 'middle', 0)
# lead to reader 1
s.l(PX, 312, BX, 312, INK, 1.4); lg(s, (PX, 342), (BX, 342)); lg(s, (BX, 372), (PX, 372))
s.ar(BX - 60, 342, BX - 2, 342, BL, 1.4); s.ar(PX + 60, 372, PX + 4, 372, BL, 1.4)
for y, n in ((282, 'VCC'), (312, '0 V'), (342, 'commands to RXD'), (372, 'replies from TXD')): s.t(PX + 91, y - 4, n, 12, BL if 'D' in n else INK, 400, 'middle')
s.tt(PX + 6, 396, ['Reader lead: 4-core shielded,', '0.3 to 0.8 m (rule 1 m; 2 m', 'only after a bench test); screen', 'to 0 V at the node end only;', 'wire size not known yet;', 'JST XH 4-pin plug at the node'], 12, INK, dy=14)
# ---- reader 1, drawn
dev(s, BX, 250, 248, 172, 'PN532 V3, RFID-B1-01', ['13.56 MHz, NXP PN532', '15 ordered; 10 due 5 Jan.', 'HSU (serial) mode: switch', 'channels 1 and 2 OFF', 'curve block B1, T1 end'], 'bought')
for y in (282, 312, 342, 372): s.c(BX, y, 3, INK, INK)
s.r(BX + 160, 296, 80, 76, '#e9edf7', INK, 1.2, 3)
s.p(f'M{BX+168} 304h64v52h-64z M{BX+175} 311h50v38h-50z', BL, 1.1)
for i in range(4): s.c(BX + 177 + i * 15, 365, 2.2, INK, INK)
s.t(BX + 200, 334, 'antenna', 12, BL, 400, 'middle', 0)
s.t(BX + 8, 400, 'board 42.7 x 40.4 mm; read range 5 to', 12, GR, 400, 'start', 0); s.t(BX + 8, 414, '7 cm in free air (maker, not under track)', 12, GR, 400, 'start', 0)
# ---- readers 2 and 3, bundled
for i, (y, ser, name, where) in enumerate(((448, 'Serial2: D16 TX2, D17 RX2', 'RFID-B3-01', 'north main, west end'), (518, 'Serial3: D14 TX3, D15 RX3', 'RFID-B4-01', 'north bypass, west end'))):
    xv = NX + 150 + i * 40
    s.p(f'M{xv} 400V{y+23}H{BX}', GR, 3.2); s.t(NX + 204, y + 39, ser, 12, GR, 400, 'start')
    dev(s, BX, y, 248, 46, f'PN532 V3, {name}', [where + ', same lead and plug'], 'bought')
# ---- CAN and Pi column
dev(s, 0, 232, 238, 46, 'Nodes TC-02 to TC-04', ['each with three readers: 12 in all'], 'proposed')
dev(s, 0, 296, 238, 46, 'CAN adapter SH-C30G', ['listen-only, behind a USB isolator'], 'proposed')
dev(s, 0, 360, 238, 74, 'Raspberry Pi 5, main computer', ['runs R.O.N.A.L.D.; replacement ordered;', 'tag parser today takes exactly 10 hex', 'digits: must accept 8 and 14 (to write)'], 'bought')
s.p(f'M{NX} 325H250V255H238', GR, 1.6, dash='6 3'); s.p('M250 319H238', GR, 1.6, dash='6 3')
s.t(128, 291, 'CAN frame M10', 12, GR, 600, 'start'); s.p('M119 278V296', GR, 1.6, dash='6 3'); s.p('M119 342V360', GR, 1.6, dash='6 3')
s.t(128, 353, 'USB', 12, GR)
# ---- today and the reference reader
dev(s, 0, 456, 400, 64, 'Present firmware: Grove 125 kHz reader (to be removed)', ['hut 0 Mega D17 (Serial2), 9600 baud, 5 V from the Mega pin;', 'bought 9 December, not connected (owner, 11 Dec.); PN532 replaces it'], 'bought')
dev(s, 0, 532, 400, 64, 'Reference: PN532 at the beer order station', ['same red PN532 V3, on SPI to an ESP32-S3-Zero, 5 V;', 'reads tags on the perfboard; not yet tested with the Pi'], 'built')
# ---- legend and messages, top right
LX = 570
s.t(LX, 16, 'Legend', 13.5, INK, 600)
for i, (st_, n) in enumerate(((('p', INK, PW), 'power'), (('p', BL, LW), 'logic, pin to pin'), (('p', GR, 3.2), 'same four cores'), (('d', GR, 1.6), 'data bus'))):
    y = 34 + i * 17; s.l(LX, y - 4, LX + 34, y - 4, st_[1], st_[2], '6 3' if st_[0] == 'd' else ''); s.t(LX + 42, y, n, 12)
for i, k in enumerate(('built', 'bought', 'designed', 'proposed', 'unknown')): chip(s, 960, 22 + i * 21, k)
s.t(LX, 126, 'From tag to Pi', 13.5, INK, 600)
rows = [('Reader', 'tag in the field: UID of 4 or 7 bytes, by HSU 115200'), ('', 'baud (the Mega runs 2.1 % fast; maker range 113,096 to 117,712)'),
        ('Node, M10', 'CAN ids 0x081 to 0x084, 8 bytes: reader index, 7-byte flag,'), ('', 'read counter, UID; sent 3 times, Pi drops repeats; no age'),
        ('Pi', 'first reader of a pair gives direction (10 s window);'), ('', 'a pass against the expected direction halts everything'),
        ('Reader lost', 'identity unknown for that pass; turnout, frog and lamps'), ('', 'unaffected; FAULT on CAN; back at next node power-up')]
for i, (a, b) in enumerate(rows):
    y = 143 + i * 14.4; s.t(LX, y, a, 12, INK, 600); s.t(LX + 76, y, b, 12, GR)

body = s.html()
foot = ('Node and reader wiring as in the test oval draft of 24 December (proposed); reader type decided 21 December. '
        'Reader current 0.181 A each, 0.543 A for three at once (estimates). Whether the ordered boards are the maker-guide design, and so whether their serial lines are 5 V safe, is read on arrival. '
        'Tags: 50 stickers, 25 mm, S50 1K, due 29 December. Sources: test oval draft of 24 December; PN532 part sheet; host decisions of 21 to 25 December; merged hut 0 sketch; order station files; spending record.')
finish(__file__, land('Tag Readers: Hardware, Power and Logic', body, foot=foot))
