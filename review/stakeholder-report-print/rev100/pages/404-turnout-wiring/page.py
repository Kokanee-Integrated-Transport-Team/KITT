import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Every conductor from the turnout to its hut: colour where a source gives one, plug and pin, and every part it meets in the hut
# (fuse, relay contact, resistor, transistor, controller pin). Facts: sources.md (fact sheet B and the hardware check connection table).
TAG = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN')}
def tag(s, x, y, k, rest=''):
    c, t = TAG[k]; w = len(t) * 7.1 + 8
    s.r(x, y - 11, w, 14.5, '#fff', c, 1, 2); s.t(x + 4, y, t, 12, c, 600, 'start', 0)
    if rest: s.t(x + w + 4, y, rest, 12, GR, 400, 'start', 0)
OR, BRN, TRK, PW = '#e07b00', '#7a4a1e', '#1a7f37', INK
X0, PX, PW_, DX = 150, 404, 30, 446           # conductor start, plug x, plug width, destination text
s = S(960, 534)
s.t(2, 12, 'At the turnout', 12.5, INK, 600); s.t(X0, 12, 'Conductor: colour or function', 12.5, INK, 600); s.t(PX - 6, 12, 'Pin', 12.5, INK, 600); s.t(DX, 12, 'Path in the hut, from the plug to the controller pin or rail', 12.5, INK, 600)
s.l(0, 19, 960, 19, GR, .8)
def group(y, spec, plug, rows, gap=22):
    s.t(X0, y, spec, 12, GR); s.t(DX, y, plug, 12, GR)
    ys = [y + 18 + gap * i for i in range(len(rows))]
    s.r(PX, ys[0] - 9, PW_, ys[-1] - ys[0] + 18, '#fff', INK, 1.4, 2)
    for yy, (c, w, dash, lab, pin, dest) in zip(ys, rows):
        s.l(X0, yy, PX, yy, c, w, dash); s.t(X0 + 6, yy - 4, lab, 12, INK)
        s.t(PX + PW_ / 2, yy + 4, pin, 12, INK if pin != '-' else GR, 600, 'middle', 0)
        s.l(PX + PW_, yy, DX - 4, yy, c, w, dash); s.t(DX, yy + 4, dest, 12, INK)
    return ys
def name(y, lines, k, rest):
    for i, l in enumerate(lines): s.t(2, y + 14 * i, l, 12.5, INK, 600)
    tag(s, 2, y + 14 * len(lines) + 3, k, rest)
# servo
ys = group(36, 'Servo lead, integral, 0.26 m; size not published', "plug: servo's own 3-pin, 2.54 mm header; pin order not recorded", [
    (RD, 2.2, '', 'red: +5 V, only during a move', '-', '1.1 A resettable fuse, K-SV contact (order not decided), K-KA, accessory 5 V'),
    (OR, 2.2, '', 'orange (yellow on one page): pulse', '-', '1 kohm, Mega D9: 50 Hz position pulse; held low whenever D6 is off'),
    (BRN, 2.2, '', 'brown: 0 V', '-', 'hut 0 V, not switched')])
y = ys[0] - 8
s.r(30, y + 2, 60, 30, '#2f3034', 'none', 0, 3); s.r(22, y + 11, 76, 7, '#2f3034', 'none', 0, 2); s.c(76, y + 2, 6, '#fff', INK, 1.4); s.l(76, y + 2, 76, y - 9, INK, 2)
for i, c in enumerate((RD, OR, BRN)): s.l(90, y + 13 + 5 * i, 114, y + 13 + 5 * i, c, 2.2)
name(y + 50, ['Servo Adeept AD002'], 'bought', 'not connected')
# position switches
ys = group(130, '4 x 0.20 mm2 (24 AWG), under 0.3 m; colours not set', 'plug: Molex KK 254 class, 4 pins, locking ramp; pin order proposed', [
    (PW, 2.2, '', '+5 V contact feed, to SW-N common', '1', '0.5 A resettable fuse, accessory 5 V behind K-KA (keep-alive)'),
    (BL, 1.4, '', 'A: SW-N NO + SW-R NC, joined at switches', '2', '10 kohm to Mega D30; 10 kohm to 0 V. 1 = points at main'),
    (BL, 1.4, '', 'B: SW-N NC + SW-R NO, joined at switches', '3', '10 kohm to Mega D31; 10 kohm to 0 V; gate of the K-RT coil MOSFET'),
    (BL, 1.4, '', 'X: SW-R common', '4', '10 kohm to D28; 100 ohm 1 W to 0 V; coil pin 1 of K-FE and K-RT. 1 = proven')])
y = ys[0] - 6
s.r(12, y + 12, 100, 7, '#9a9ca1', 'none', 0, 2); s.t(62, y + 8, 'tie bar', 12, GR, 400, 'middle')
for x, n in ((2, 'SW-N'), (98, 'SW-R')): s.r(x, y + 2, 26, 26, '#fff', BL, 1.4, 2); s.t(x + 13, y + 42, n, 12, INK, 600, 'middle')
name(y + 60, ['Two change-over', 'microswitches'], 'bought', '16 in hand')
# frog
ys = group(248, '3 x 0.82 mm2 (18 AWG), under 0.3 m; 15 V DCC', 'plug: 3.81 mm screw terminal, 3 poles; pin order proposed', [
    (TRK, 3, '', 'from the red (inner) stock rail', '1', 'K-RT rest contact (NC), relay pins 2 and 7'),
    (TRK, 3, '', 'from the black (outer) stock rail', '2', 'K-RT work contact (NO), relay pins 4 and 5'),
    (TRK, 3, '', 'to the frog', '3', 'K-FE common (pins 3, 6); K-FE NO (4, 5) from K-RT common (3, 6)')])
y = ys[0] - 6
s.l(2, y + 4, 124, y + 4, RD, 3); s.l(2, y + 34, 124, y + 34, INK, 3); s.p(f'M34 {y+34}L100 {y+14}', TRK, 3); s.c(100, y + 14, 4, TRK, TRK, 0)
s.t(104, y + 28, 'frog', 12, TRK, 600)
name(y + 54, ['Peco SL-E88 or SL-E89'], 'bought', 'laid')
s.t(DX, ys[-1] + 22, 'Coils: X to pin 1; pin 8 to a coil MOSFET (not selected), then 0 V; gates D8 (K-FE),', 12, GR)
s.t(DX, ys[-1] + 37, 'wire B (K-RT); 1N4148 across each coil. No fuse here: the command station trip is the only protection', 12, GR)
s.t(DX, ys[-1] + 52, '(3000 mA in the test-oval draft build; 3.0 or 2.0 A not decided).', 12, GR)
# IR beams
ys = group(378, '8 x 0.20 mm2 (24 AWG), under 0.3 m; colours not set', 'plug: draft 2 x 3 IDC (6 pins); 8 needed, 8-pin proposed; pin order not set', [
    (PW, 2.2, '', '+5 V: emitters (180 ohm), receiver VS pin 3', '-', '0.25 A resettable fuse, logic 5 V (always on); 180 ohm place not recorded'),
    (PW, 1.4, '', '0 V: receiver GND pin 2', '-', 'hut 0 V'),
    (BL, 1.4, '5 3', 'emitter return, beam 1', '-', 'drain of the beam 1 2N7000, gate D25; its source to the common 2N7000'),
    (BL, 1.4, '5 3', 'emitter return, beam 2', '-', 'drain of the beam 2 2N7000, gate D26'),
    (BL, 1.4, '5 3', 'emitter return, beam 3', '-', 'drain of the beam 3 2N7000, gate D27'),
    (BL, 1.4, '', 'receiver OUT pin 1, beam 1', '-', 'Mega D34: LOW = beam seen; pull-up only 33 kohm inside the receiver'),
    (BL, 1.4, '', 'receiver OUT pin 1, beam 2', '-', 'Mega D35'),
    (BL, 1.4, '', 'receiver OUT pin 1, beam 3', '-', 'Mega D36')], gap=16)
s.t(DX, ys[-1] + 21, 'Common 2N7000: gate D10 (38 kHz carrier), source to 0 V; one beam lit at a time.', 12, GR)
y = ys[0] - 6
for i, x in enumerate((4, 46, 88)):
    s.r(x, y + 2, 9, 20, INK, 'none', 0, 1); s.r(x + 24, y + 2, 9, 20, INK, 'none', 0, 1); s.l(x + 9, y + 12, x + 24, y + 12, RD, 1.6, '3 2')
name(y + 40, ['3 IR beams: TSAL6200', 'sender, TSSP4038', 'receiver, 38 kHz'], 'designed', 'draft')
body = s.html() + '<div style="margin-top:2px">' + ul([
    '<b>Plugs:</b> families differ by job, so a plug of one job does not seat in the socket of another (to be tried on the first finished hut, bench step 7).',
    '<b>Alike plugs:</b> the two BD20 plugs are alike and the three reader plugs are alike: a swap there is found at commissioning; labelled.',
    '<b>Broken conductor:</b> +5 V, A or X open, or the frog conductor open: frog dead. B open: K-RT stays off, so at reverse the frog is fed from the red rail and the next wheel trips the track output (hardware check; nothing proves that K-RT pulled in).']) + '</div>'
finish(__file__, land('Turnout to Hut: Wiring', body,
    foot='Plug part numbers not selected; nothing made. Other cables into the hut (12 V feed, DCC taps, BD20, RFID readers, lamps, CAN): see Turnout Hut: Hardware, Power and Logic.<br>Sources: test-oval system draft of 24 December (sections 4.3, 5, 6.3 to 6.6; marked do not build); hardware check of 25 December (connection table, plug pin order); host-question sheets of 25 December (servo colours); host decisions of 24 to 27 December.'))
