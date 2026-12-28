import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN')}
def tag(s, x, y, k, a='end'):
    c, t = SC[k]; w = len(t) * 7.3 + 10; x0 = x - w if a == 'end' else x
    s.r(x0, y - 11.5, w, 16, '#fff', c, 1, 2); s.t(x0 + w / 2, y + 0.5, t, 12, c, 600, 'middle', 0); return w
def box(s, x, y, w, h, lines, k, dash=''):
    s.r(x, y, w, h, '#fff', GR, 1.4, 0, dash)
    for i, l in enumerate(lines): s.t(x + 7, y + 17 + i * 15, l, 12.5 if i == 0 else 12, INK if i == 0 else GR, 600 if i == 0 else 400, 'start', 0)
    if k: tag(s, x + w - 6, y + h - 8, k)
PW = INK
s = S(960, 608)
# ---------------- top band: power and logic -------------------------------------------------
box(s, 0, 8, 176, 94, ['5 V USB-C supply', 'or USB-C power outlet', 'model not named; 1 A or more', 'or 2 A or more: not settled'], 'unknown')
s.p('M176 52H226', PW, 2.6); s.c(226, 52, 2.6, PW, PW)
s.t(4, 124, '+5 V and GND leads soldered', 12, INK); s.t(4, 139, 'at holes (1,9), (1,10); gauge and', 12, GR); s.t(4, 154, 'fuse not stated; load about 0.5 A', 12, GR)
# perfboard
PX0, PX1 = 226, 488
s.r(PX0, 8, PX1 - PX0, 262, BG, INK, 1.6)
s.t(PX0 + 8, 26, 'Perfboard 40 x 38.9 mm', 13, INK, 600, 'start', 0); tag(s, PX1 - 6, 26, 'built')
s.t(PX0 + 8, 42, 'built and working on the bench; not with the Pi', 12, GR, 400, 'start', 0)
L = [(56, '5 V rail in', INK), (74, 'D2 1N5819 to the Zero 5V pin', GR), (90, 'D1 1N4001 to the LED ring', GR), (106, 'direct to the PN532 VCC', GR),
     (122, 'Zero 3V3 pin: nothing connected', GR), (148, 'ESP32-S3-Zero, in sockets', INK), (164, 'MicroPython main.py; imports machine,', GR),
     (180, 'neopixel, math, time: no network module', GR), (204, 'R1 220 ohm in the ring data line', INK), (220, '(330 ohm in the first design)', GR),
     (250, 'GP7 TX, GP8 RX, GND to the adapter', INK)]
for y, t, c in L: s.t(PX0 + 8, y, t, 12, c, 600 if c == INK else 400, 'start', 0)
tag(s, PX1 - 6, 148, 'built')
# devices
DX0, DX1 = 712, 960
def dev(y, name, k, dash='', h=24):
    s.r(DX0, y - 12, DX1 - DX0, h, '#fff', GR, 1.3, 0, dash); s.t(DX0 + 7, y + 4.5, name, 12.5, INK, 600, 'start', 0); tag(s, DX1 - 5, y + 4.5, k)
def wire(y, above, below, col=BL, sw=1.5, dash=''):
    s.l(PX1, y, DX0, y, col, sw, dash); s.c(PX1, y, 2.4, col, col)
    s.t(PX1 + 7, y - 5, above, 12, INK); s.t(PX1 + 7, y + 15, below, 12, GR)
wire(26, 'GP1 SCK, GP2 MISO, GP4 MOSI, GP5 SS', 'SPI 1 MHz; IRQ and RSTO not connected'); dev(26, 'PN532 V3 reader', 'built')
s.p(f'M{PX1} 64H{DX0+30}V38', PW, 2.6); s.c(PX1, 64, 2.4, PW, PW); s.t(PX1 + 7, 59, '5 V rail to VCC, GND', 12, INK); s.t(PX1 + 7, 79, '13.56 MHz; switches set to SPI', 12, GR)
s.t(DX0 + 40, 54, 'reads the tag ID only (ISO 14443A)', 12, GR)
dev(86, 'Card and key fob from the kit', 'bought')
s.t(DX0 + 7, 112, 'tag type not confirmed', 12, GR)
wire(146, 'GP6 through R1 to DIN', 'WS2812 data: one wire'); dev(146, 'LED ring, 24 LEDs, 72 mm', 'built')
s.p(f'M{PX1} 184H{DX0+30}V158', PW, 2.6); s.c(PX1, 184, 2.4, PW, PW); s.t(PX1 + 7, 179, '5 V through D1 1N4001', 12, INK); s.t(PX1 + 7, 199, 'current capped at 300 mA in firmware', 12, GR)
s.t(DX0 + 40, 188, 'on the diffuser skirt behind the window', 12, GR)
# serial chain to the Pi and the railway
s.l(PX1, 250, 524, 250, BL, 1.5); s.c(PX1, 250, 2.4, BL, BL)
s.l(524, 250, 524, 290, BL, 1.5)
box(s, 440, 290, 168, 64, ['USB-to-serial adapter', '3.3 V logic; model not named'], 'unknown')
s.t(536, 278, '3 wires, 3.3 V, 9600 8N1, 5 m or less', 12, INK)
s.l(608, 322, 640, 322, BL, 1.5); s.t(612, 316, 'USB', 12, GR)
box(s, 640, 290, 150, 64, ['USB isolator', 'Adafruit 2107, ordered'], 'bought')
s.l(790, 322, 812, 322, BL, 1.5)
box(s, 812, 290, 148, 64, ['R.O.N.A.L.D. (on the Pi)', 'tap intake not written'], 'unknown')
s.t(640, 370, 'breaks the ground path', 12, GR); s.t(812, 370, 'fixed name, identity check', 12, GR)
s.l(886, 376, 886, 400, BL, 1.5, '5 4'); s.t(880, 396, 'order queue on main: a place not built accepts and waits', 12, GR, 400, 'end')
s.t(880, 411, 'beer train to the unloading place B: not built', 12, GR, 400, 'end')
s.l(886, 406, 940, 406, GN, 2.4, '6 4')
y = 380; x = 2
for lab, col, sw, d in (('power', PW, 2.6, ''), ('logic', BL, 1.5, ''), ('track', GN, 2.4, ''), ('not designed', GR, 1.5, '5 4')):
    s.l(x, y - 4, x + 26, y - 4, col, sw, d); s.t(x + 32, y, lab, 12, INK); x += 44 + len(lab) * 6.6
x = 2
for kk in ('built', 'bought', 'designed', 'proposed', 'unknown'): x += tag(s, x, 404, kk, 'start') + 6
s.l(0, 422, 960, 422, LG, 1)
# ---------------- bottom band: case rev 4 and board v1 ----------------------------------------
s.t(2, 442, 'Case rev 4, front and section', 13.5, INK, 600); tag(s, 196, 442, 'designed', 'start')
k = 1.0; fx, fy = 10, 454
s.r(fx, fy, 90 * k, 140 * k, '#fff', INK, 1.5, 6)
s.c(fx + 45, fy + 52, 36, '#e6e6fb', BL, 3); s.c(fx + 45, fy + 52, 26, '#fff', GR, 1)
s.t(fx + 45, fy + 102, 'TAP CARD', 12, BL, 600, 'middle', 0); s.t(fx + 45, fy + 116, 'FOR', 12, BL, 600, 'middle', 0); s.t(fx + 45, fy + 130, 'HAPPINESS', 12, BL, 600, 'middle', 0)
for x in (fx + 23, fx + 51): s.r(x, fy + 140 - 3, 15, 3, INK, INK, 0)
sx = 150
s.r(sx, fy + 6, 10, 128, '#fff', INK, 1.4); s.r(sx + 10, fy + 30, 6, 46, '#e6e6fb', BL, 1); s.r(sx + 16, fy + 30, 8, 46, '#3c3c44', INK, 1)
s.r(sx + 24, fy, 40, 140, '#fff', INK, 1.4); s.r(sx + 64, fy + 46, 6, 48, LG, GR, 1, 0, '3 2')
for y in (fy + 16, fy + 118): s.r(sx + 10, y, 4, 8, RD, RD, 0)
def lb(x, y, x2, y2, a, b=''):
    s.lead(x - 4, y - 4, x2, y2); s.t(x, y, a, 12.5, INK, 600);
    if b: s.t(x, y + 15, b, 12, GR)
lb(244, 470, sx + 5, fy + 20, 'front plate with shield and diffuser,', 'one print, white and blue')
lb(244, 506, sx + 20, fy + 50, 'reader carrier, dark; reader behind', 'the window, antenna to the front')
lb(244, 542, sx + 12, fy + 120, '8 magnets 8 x 3: plate to box', '')
lb(244, 564, sx + 50, fy + 100, 'back box: perfboard, 40 mm deep', '')
lb(244, 586, sx + 66, fy + 70, 'single-gang low-voltage bracket, 2 x #6-32', '')
s.t(244, 602, 'face about 90 x 140 mm; two USB-C openings in the bottom', 12, GR)
# board v1
BX = 556
s.r(BX, 432, 404, 174, '#fff', BL, 1.4, 0, '5 3')
s.t(BX + 8, 452, 'Board v1, 54 x 46 mm, to replace the perfboard', 13, INK, 600, 'start', 0); tag(s, BX + 398, 452, 'designed')
V = ['J3 PN532 (6-pin); J4 ring through a 74AHCT1G125 buffer,', '330 ohm, 10 k and 470 uF; J5 serial backup',
     'BZ1 12 mm buzzer on GP12 through Q1; no buzzer code yet', 'F1 0.75 A resettable fuse (PTC) on the 5 V rail',
     'JP1 USB: the Pi powers everything through the Zero, about 0.5 A;', 'JP1 EXT: a USB-C charger in J6 powers reader, ring, buzzer',
     'passes the design rule check; not ordered, built or tested']
for i, l in enumerate(V): s.t(BX + 8, 470 + i * 15.5, l, 12, GR if i < 6 else INK, 400, 'start', 0)
s.t(BX + 8, 581, 'Conflict: the isolator gives 5 V 100 mA on its isolated side; the', 12, RD, 400, 'start', 0)
s.t(BX + 8, 597, 'host rule bars Pi USB 5 V. JP1 USB as drawn does not suit it.', 12, RD, 400, 'start', 0)

foot = ("Station e-stop ES6 at the order station: required by the host, proposed by the coordinator (2 NC), wiring not designed; the station has no motor. "
        "Board v1.1 is approved as a design and v1.2 is in work; neither file is in the order station files. "
        "Sources: order station hardware, firmware, protocol, perfboard wiring and case files (designer, 18 to 19 December, read 27 December); host decisions of 22 to 25 December; stop design draft (proposed).")
finish(__file__, land('Order Station: Hardware, Power and Logic', s.html(), foot=foot))
