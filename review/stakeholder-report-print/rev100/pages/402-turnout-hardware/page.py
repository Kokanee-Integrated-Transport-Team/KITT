import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Turnout hut connection diagram: every device, power from the supply to each load, logic pin to pin, track lines.
# Facts: rev100/facts/B-turnouts.md sections 2 to 4 and 9; sources.md beside this file.
TAG = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN')}
TR = '#1a7f37'
def tag(s, x, y, k, rest=''):
    c, t = TAG[k]; w = len(t) * 7.1 + 8
    s.r(x, y - 11, w, 14.5, '#fff', c, 1, 2); s.t(x + 4, y, t, 12, c, 600, 'start', 0)
    if rest: s.t(x + w + 4, y, rest, 12, GR, 400, 'start', 0)
def dev(s, x, y, w, h, head, lines=(), st=None, rest='', col=GR, dash='', ty=None):
    s.r(x, y, w, h, '#fff', col, 1.4, 3, dash); s.t(x + 6, y + 14, head, 12.5, INK, 600, 'start', 0)
    if st: tag(s, x + 6, y + 28 if ty is None else ty, st, rest)
    o = 2 if st and ty is None else 1
    for i, l in enumerate(lines): s.t(x + 6, y + 14 + 13.5 * (i + o), l, 12, GR, 400, 'start', 0)
def path(s, c, w, pts, dash=''): s.p('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in pts), c, w, dash=dash)
pw = lambda s, *p, dash='': path(s, INK, 2.2, p, dash)
lg = lambda s, *p, dash='': path(s, BL, 1.3, p, dash)
tk = lambda s, *p, dash='': path(s, TR, 3, p, dash)
def dot(s, x, y, c=INK): s.c(x, y, 3.2, c, c, 0)
def fuse(s, x, y, lab):
    s.r(x, y - 5, 26, 10, '#fff', INK, 1.3); s.l(x, y, x + 26, y, INK, 1); s.t(x + 13, y - 8, lab, 12, INK, 400, 'middle')

s = S(960, 612)
HX, HY, HW, HH = 200, 4, 514, 604
s.r(HX, HY, HW, HH, '#fafafc', GR, 1.6, 6, '7 4')
PL = HX + HW
RX, RW = 732, 228
BR, BG, BA = 356, 428, 520            # readers, logic, accessory rail buses
MX, MW = 210, 136
ME = MX + MW

# ---------- left column ----------
dev(s, 0, 0, 172, 60, 'Hut supply', ['24 V main, buck converter'], 'unknown', 'ratings, models')
s.tt(0, 76, ['Feed to the hut: one 24 V main', 'with buck converters (host);', 'draft: 12 V GST40A12 per 2 huts', '2 A fast fuse, 5 x 20, at supply', '0.82 mm2 (18 AWG) pair, to 3 m'], 12, GR, dy=13.5)
pw(s, (172, 26), (HX + 12, 26)); fuse(s, 174, 26, '2 A')
dev(s, 0, 146, 180, 72, 'CSB1 command station', ['CS-MAIN trip 3000 mA (draft', 'build; 3.0 or 2.0 A not decided)', 'same bus feeds the stock rails'], 'bought', 'two')
tk(s, (180, 156), (MX, 156)); tk(s, (186, 166), (MX, 166), dash='6 4')
s.t(188, 192, 'tap B: far', 12, TR) if 0 else None
dev(s, 0, 230, 180, 44, '15 V 5 A kit supply', ['with each CSB1'], 'bought'); s.ar(90, 230, 90, 220, INK, 1.4)
dev(s, 0, 286, 180, 44, 'TRACK POWER STOP', ['part not confirmed'], 'unknown'); s.ar(90, 286, 90, 276, INK, 1.4)
s.tt(0, 346, ['Wall duplex 15 A: one half to the', 'stop, the other to the power bar.'], 12, GR, dy=13.5, head=0)
ly = 382; s.t(0, ly, 'Legend', 12.5, INK, 600)
for i, (f, lab) in enumerate(((pw, 'power: hut feed or 5 V'), (lg, 'logic, pin to pin'), (tk, 'track, 15 V DCC'))):
    y = ly + 18 + 15 * i; f(s, (0, y - 4), (32, y - 4)); s.t(40, y, lab, 12)
y = ly + 63; pw(s, (0, y - 4), (32, y - 4), dash='5 4'); s.t(40, y, 'dashed: not designed', 12)
y += 15; dot(s, 16, y - 4); s.t(40, y, 'dot: joined; crossing: not', 12)
y += 15; s.r(0, y - 10, 32, 12, '#fff', BL, 1.4, 2); s.t(40, y, 'blue box: relay', 12)
for i, k in enumerate(('built', 'bought', 'designed', 'proposed', 'unknown')): tag(s, (i % 2) * 96, ly + 130 + 19 * (i // 2), k)
s.tt(0, ly + 190, ['K-KA opens about 100 ms after', 'the D7 pulses stop: servo, contact', 'feed, frog relays, lamps dead.'], 12, INK, dy=13.5, head=0)

# ---------- 12 V and the three 5 V rails ----------
dev(s, HX + 12, 12, 104, 44, 'Schottky 3 A', [], 'unknown')
pw(s, (HX + 116, 26), (BA + 30, 26))
for x, lab, sub in ((BR, 'OKI 3', 'readers'), (BG, 'OKI 1', 'logic'), (BA, 'OKI 2', 'accessory')):
    dot(s, x, 26); pw(s, (x, 26), (x, 38)); s.r(x - 32, 38, 64, 32, '#fff', INK, 1.4, 3)
    s.t(x, 51, lab, 12.5, INK, 600, 'middle', 0); s.t(x, 65, sub, 12, GR, 400, 'middle', 0)
pw(s, (BA, 70), (BA, 80)); dev(s, BA - 70, 80, 168, 40, 'K-KA keep-alive, G2R-2', ['coil: D7, HC123, TL7705A'], col=BL)
pw(s, (BA, 120), (BA, 472)); pw(s, (BG, 70), (BG, 568)); pw(s, (BR, 70), (BR, 520))

# ---------- DCC taps and Mega ----------
dev(s, MX, 120, MW, 50, 'DCC taps A, B', ['6N137 to D3, A12', '3.81 mm plugs, coded'], col=INK)
lg(s, (MX + 50, 170), (MX + 50, 182))
s.r(MX, 182, MW, 422, '#fff', INK, 1.6, 4)
cy = 400
s.t(MX + 16, cy, 'ARDUINO MEGA 2560 + KS0006 SHIELD', 12.5, INK, 600, 'middle', 0, -90)
s.add(f'<g transform="rotate(-90 {MX+16} 236)">'); tag(s, MX + 16 - 36, 236 + 16, 'designed'); s.add('</g>')
pw(s, (BG, 178), (ME - 16, 178), (ME - 16, 182)); dot(s, BG, 178); s.t(366, 173, '5V LINK', 12, INK, 600)
lg(s, (ME, 194), (440, 194), (440, 100), (BA - 70, 100));
def pin(y, txt):
    for i, t in enumerate(txt.split('|')): s.t(ME - 6, y + 4 + 13 * i, t, 12, BL, 600, 'end', 0)
pin(194, 'D7')

# r1 servo
p = 204
pw(s, (BA, p), (RX, p)); dot(s, BA, p); fuse(s, 532, p, '1.1 A'); dev(s, 584, p - 12, 108, 24, 'K-SV, G2R-2', [], col=BL)
lg(s, (ME, p + 16), (638, p + 16), (638, p + 12)); pin(p + 16, 'D6')
lg(s, (ME, p + 30), (RX, p + 30)); pin(p + 30, 'D9')
dev(s, RX, p - 14, RW, 48, 'Servo, Adeept AD002', ['own 3-wire lead 0.26 m'], 'bought', 'fitted, not connected')
# r2 position switches
p = 258
pw(s, (BA, p), (RX, p)); dot(s, BA, p); fuse(s, 532, p, '0.5 A'); s.t(570, p - 6, '+5 V to SW-N common', 12, GR)
lg(s, (ME, p + 16), (RX, p + 16)); pin(p + 16, 'D30, D31, D28'); s.t(570, p + 30, 'wires A, B, X', 12, BL)
dev(s, RX, p - 14, RW, 44, 'SW-N, SW-R microswitches', ['4 x 0.20 mm2 (24 AWG), Molex KK 4-pin'], 'bought', 'not fitted')
# r3 frog relays and frog (track side)
lg(s, (ME, 334), (540, 334)); pin(334, 'D8')
dev(s, 540, 316, 72, 38, 'K-FE', ['X; gate D8'], col=BL); dev(s, 622, 302, 84, 40, 'K-RT', ['X; gate B'], col=BL)
tk(s, (706, 310), (RX, 310)); tk(s, (706, 326), (RX, 326)); tk(s, (622, 334), (612, 334))
tk(s, (576, 354), (576, 362), (RX, 362))
dev(s, RX, 294, RW, 76, 'Turnout: stock rails and frog', ['Peco SL-E88 or SL-E89, laid', 'red rail to K-RT NC, black to NO', 'frog from K-FE; 3 x 0.82 mm2 (18 AWG)'], 'bought')
# r4 IR beams
p = 390
pw(s, (BG, p), (RX, p)); dot(s, BG, p); fuse(s, 532, p, '0.25 A')
lg(s, (ME, p + 16), (RX, p + 16)); pin(p + 16, 'D10, D25 to D27|D34 to D36'); s.t(570, p + 30, '38 kHz, enables, outputs', 12, BL)
lg(s, (PL, p + 23), (RX, p + 23), dash='5 4')
dev(s, RX, p - 14, RW, 44, '3 IR beams, TSAL6200, TSSP4038', ['6-pin plug drawn; 8 conductors needed'], 'designed', 'draft')
# r5 BD20
p = 438
pw(s, (BG, p), (RX, p)); dot(s, BG, p); fuse(s, 532, p, '0.5 A')
lg(s, (ME, p + 16), (RX, p + 16)); pin(p + 16, 'D32, D33; D11, D12'); s.t(570, p + 30, 'LOW = occupied; loop-back', 12, BL)
dev(s, RX, p - 14, RW, 44, '2 x BD20 occupancy detector', ['4-core 24 AWG to 1.1 m, JST PH'], 'bought', '4 in hand')
# r6 lamps
p = 486
pw(s, (BA, 472), (BA, p), (RX, p)); fuse(s, 532, p, '0.5 A')
lg(s, (ME, p + 16), (584, p + 16)); pin(p + 16, 'D37 to D48|D49, A0 to A2')
dev(s, 584, p + 6, 108, 22, '2 x TBD62083APG', [], col=INK); lg(s, (692, p + 16), (RX, p + 16))
dev(s, RX, p - 14, RW, 44, '16 lamps: 12 signal, 4 block light', ['20-way ribbon, 2 x 10 IDC'], 'designed', 'draft')
# r7 readers
p = 534
pw(s, (BR, 520), (BR, p), (RX, p)); fuse(s, 532, p, '0.75 A')
lg(s, (ME, p + 16), (RX, p + 16)); pin(p + 16, 'D14 to D19'); s.t(570, p + 30, 'Serial 3, 2, 1', 12, BL)
dev(s, RX, p - 14, RW, 44, '3 x PN532 RFID reader', ['4-core shielded, JST XH 4-pin'], 'bought', '15 ordered')
# r8 CAN
p = 580
pw(s, (BG, 568), (BG, p), (560, p))
lg(s, (ME, p + 10), (560, p + 10)); pin(p + 10, 'D2, D50 to D53')
dev(s, 560, p - 8, 132, 26, 'MCP2515, ISO1042', [], col=INK); lg(s, (692, p + 5), (RX, p + 5))
dev(s, RX, 568, RW, 44, 'Next hut; R.O.N.A.L.D. via SH-C30G', ['Cat5e UTP, 2 x RJ45, 125 kbit/s'], 'designed', 'draft')
# notes, top right
s.tt(RX, 14, ['Turnout hut (dashed outline)', 'one per turnout, 48 x 236 x 97 mm'], 12.5, INK, dy=14); tag(s, RX, 46, 'proposed', 'fit not verified')
s.tt(RX, 70, ['Controller Mega 2560 (KS0002)', 'with KS0006 sensor shield'], 12.5, INK, dy=14); tag(s, RX, 102, 'designed', 'purchase approved')
s.tt(RX, 126, ['Regulators OKI-78SR-5/1.5; relays G2R'], 12.5, INK); tag(s, RX, 144, 'designed', 'draft, not ordered')
tag(s, RX, 170, 'bought', 'clock DS3231 (1), TC-01 only')

finish(__file__, land('Turnout Hut: Hardware, Power and Logic', s.html(),
    foot='Drawn for hut TC-01 of the test oval: controller pin use the same on all four huts; TC-03 and TC-04 read one BD20 each; clock on TC-01 only. PN532: 15 ordered, first 10 due 5 January 2027, delivery not recorded. Hut supply converter output and ratings not known yet. Values: test-oval system draft, marked do not build. The stop cuts track power only. No hut exists.<br>Sources: test-oval system draft of 24 December (sections 4, 6); host decisions of 22 to 27 December; part sheets; purchase record.'))
