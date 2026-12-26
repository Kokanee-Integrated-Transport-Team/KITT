"""Order station pair 1: from the card to the main computer."""
from kit import *
import math
def ring(s, x, y, r, c, on, d=.105):
    for k in range(24):
        a = math.radians(k*15 - 90); v = on(k); s.add(f'<circle cx="{x+r*math.cos(a):.1f}" cy="{y+r*math.sin(a):.1f}" r="{r*d:.1f}" fill="{c if v else "#e3e4e8"}"' + (f' opacity="{v:.2f}"' if v and v < 1 else '') + '/>')
def a():
    s = S(372, 560); K = 2.55; X0, Y0 = 128, 216; px = lambda z: X0 + z*K; py = lambda y: Y0 - y*K             # z from the front face, y up; ring centre at y -4
    R = lambda z0, z1, y0, y1, f, st=INK, sw=1: s.r(px(z0), py(y1), (z1 - z0)*K, (y1 - y0)*K, f, st, sw)
    R(44, 52, -78, 78, 'url(#ha)', GR, .8)                                                                    # wall
    R(41, 44, -70, 70, LG); R(4, 44, 67.6, 70, LG); R(4, 44, -70, -67.6, LG)
    R(41, 52, -23, 23, '#fff', GR, .8)
    for y0, y1 in ((29.2, 70), (-70, -37.2)): R(0, 4, y0, y1, '#fff', INK, 1.3)
    R(0, 2, -34.4, 26.4, '#cfe0f5', INK, 1); R(2, 11, 26.4, 29.2, BL, BL, .5); R(2, 11, -37.2, -34.4, BL, BL, .5)
    for q in (1, -1):
        y = -4 + q*32.5; R(11, 12.6, y - 3.5, y + 3.5, '#2b6b3f', INK, .8); R(9.4, 11, y - 2.5, y + 2.5, '#6f9bff', BL, .8)
    R(12.6, 14.4, -44, 36, LG, INK, .9); R(14.4, 16, -24.2, 16.2, RD, INK, .9); R(16, 17.2, -8.5, .5, INK)
    R(37.4, 39, 26.5, 66.5, '#2b6b3f', INK, .8); R(28, 37.4, 30, 33, INK); R(28, 37.4, 45, 48, INK); R(26.4, 28, 28, 54, '#28418f', INK, .8); R(24, 26.4, 36, 44, INK)
    # field: two loops through card and reader, dashed
    cy = py(-4)
    for q in (1, -1):
        for rz, ry in ((8, 5), (17, 10), (28, 15)): s.add(f'<ellipse cx="{px(14)}" cy="{cy - q*17*K:.1f}" rx="{rz*K:.1f}" ry="{ry*K:.1f}" fill="none" stroke="{GN}" stroke-width="1.3" stroke-dasharray="5 4"/>')
    R(-5, -3.6, -31, 23, AM, AMD, 1.1); s.r(px(-3.6), cy + 14*K, 2.4, 5*K, INK); s.r(px(-3.6), cy - 19*K, 1.6, 33*K, AMD)
    def L(y, h, sub, z, yy): s.t(0, y, h, 12.5, INK, 600); s.tt(0, y + 15, sub, 12, dy=14.5, head=0); s.lead(len(h)*6.7 + 3, y - 4, px(z), py(yy))
    L(70, 'Front plate', ['90 x 140, 4 thick'], 2, 52); L(126, 'Card', ['coil and chip', 'inside, no', 'battery'], -4.3, 21); L(206, 'Magnetic field', ['13.56 MHz'], -11.5, 5); L(262, 'Window', ['2 mm of white', 'plastic, \u00d8 66'], 1, -25); L(336, 'Light shield', ['stops light', 'inside the case'], 6, -36)
    xr = 272
    def Q(y, h, sub, z, yy): s.t(xr, y, h, 12.5, INK, 600); s.tt(xr, y + 15, sub, 12, dy=14.5, head=0); s.lead(xr - 4, y - 4, px(z), py(yy))
    Q(56, 'Controller', ['ESP32-S3-Zero', 'on a small board'], 27, 50); Q(126, '24 lights', ['shine through', 'the window'], 11, 29); Q(196, 'Reader', ['PN532, 43 x 40,', 'antenna along', 'its edge'], 15.2, 6); Q(272, 'Carrier', ['plastic: metal', 'would kill the', 'field'], 13.5, -41); Q(348, 'Cable entry', ['through the wall'], 47, -18)
    s.dim(px(-3.6), py(-82), px(14.4), py(-82), '18', ty=py(-82) + 15); s.dim(px(14.4), py(-82), px(44), py(-82), '30', ty=py(-82) + 15); s.t(px(50), py(-82) + 4, 'mm, card 3.6 off the window', 12, GR)
    # data path
    y = 478; bx = [(0, 78, ['controller'], 'station'), (118, 66, ['USB', 'adapter'], ''), (208, 60, ['isolator'], ''), (292, 80, ['main', 'computer'], '')]
    for x, w, t, _ in bx: s.r(x, y, w, 40, '#fff' if x != 208 else '#eefaf0', INK if x != 208 else GN, 1.4, 3); s.tt(x + w/2, y + 24 - 7*(len(t) - 1), t, 12.5, INK, 'middle', head=0)
    for i in (-9, 0, 9): s.l(78, y + 20 + i, 118, y + 20 + i, BL, 1.5)
    s.l(184, y + 20, 208, y + 20, BL, 1.8); s.l(268, y + 20, 292, y + 20, BL, 1.8); s.t(98, y - 8, '3 wires, 5 m', 12, BL, 400, 'middle'); s.t(280, y - 8, 'USB', 12, BL, 400, 'middle')
    s.t(0, y + 58, 'own 5 V supply', 12, GR); s.t(238, y + 58, 'data only: no common', 12, GR, 400, 'middle'); s.t(238, y + 72, 'metal path', 12, GR, 400, 'middle')
    T = table(['', 'What happens', 'How it works', 'Time', 'If it fails'], [
      ['1', '<b>Card gets power</b>', 'The antenna of the reader makes a magnetic field that changes 13.56 million times a second. It induces a voltage in the coil of the card: enough to run its chip.', 'searched every 0.15 s', 'nothing lights up; hold it closer'],
      ['2', '<b>Card answers</b>', 'The chip switches a load on its coil on and off in the rhythm of its number. The reader feels this as a tiny change of its own field.', '2 to 4 ms', 'other kinds of card (125 kHz) stay unseen'],
      ['3', '<b>Station asks</b>', 'The controller checks the number, gives the tap an order number and sends one line of text: <b>TAP 12 04A1B2C3</b>. The ring turns blue.', '17 ms', 'line silent: tap ignored, slow red light'],
      ['4', '<b>Computer decides</b>', 'Is the card on the list? Is a beer free? If yes, the order is stored on disk first and answered after that: <b>OK 12</b>, <b>QUEUED 12</b> or <b>NO 12</b>.', '4 s at most', 'no answer: two red flashes, order forgotten'],
      ['5', '<b>Ring shows it</b>', 'Green: the delivery has begun. Amber: other orders come first. Red, twice: refused.', '6 to 10 ms', 'card can be tapped again'],
      ['6', '<b>Order is closed</b>', 'After the can is taken, the computer sends <b>DONE 12</b>; the ring breathes blue again.', 'see beer delivery time', 'order stays open on the screen']], (18, 102, 250, 76, 112))
    B = ul(['<b>Why the station does not decide:</b> it has no list and keeps no names. Taken off the wall, it gives nothing away and can order nothing.',
            '<b>Why an isolator:</b> station and computer have separate supplies. It passes the data without a common metal path, so a fault on one side cannot damage the other.',
            '<b>A tap never moves a train.</b> It only puts an order in the queue; an operator starts every run.',
            '<b class="rd">The card number can be copied.</b> It limits beers, it must not open doors.',
            '<b>State:</b> reader and ring work on the bench. Case, link and isolator are not tested; the program in the main computer that receives a tap is not written.'])
    return page('How does a tapped card become an order?', 'The reader powers the card through its magnetic field and reads its number. The station only asks; the main computer decides, and the ring of lights shows the answer.',
        s.at(0, 44) + box(402, 50, 558, T) + box(402, 466, 558, B), NEXT + 'Section from the side, to scale, from the print files (third version of the light parts, not printed yet). Times 2, 3 and 5: calculated; 1 and 4: set in the station program.')
def b():
    # coupling principle
    s = S(470, 212); y = 62
    s.r(0, 26, 74, 74, BG, INK, 1.4, 3); s.tt(37, 58, ['reader', 'chip', 'PN532'], 12.5, INK, 'middle', head=0)
    def coil(x, y0, n, d, c): s.p(f'M{x} {y0}' + ''.join(f'q{d} 5 0 10' for _ in range(n)), c, 1.8)
    s.p('M74 38H132M74 88H132', INK, 1.5); s.p('M132 38V38M132 88V88', INK, 1.5); coil(132, 38, 5, 16, INK); s.p('M100 38V58M92 58H108M92 63H108M100 63V88', INK, 1.4)
    for i in range(3): s.ar(152, 45 + i*18, 196, 45 + i*18, GN, 1.6, 1)
    s.t(174, 28, 'field, both ways', 12, GN, 400, 'middle'); coil(212, 38, 5, -16, AMD); s.p('M212 38H414M212 88H414', AMD, 1.5); s.p('M240 38V58M232 58H248M232 63H248M240 63V88', AMD, 1.4)
    s.r(276, 48, 46, 30, '#fff', AMD, 1.3); s.p('M299 38V48M299 78V88', AMD, 1.4); s.t(299, 67, 'load', 12, AMD, 400, 'middle', 0); s.r(346, 30, 100, 66, '#fff', AMD, 1.5, 3); s.tt(396, 52, ['chip of the card', 'takes power,', 'switches the load'], 12, INK, 'middle', head=0, dy=15)
    s.p('M346 63H324', AMD, 1.3, dash='3 3'); s.t(104, 114, 'antenna circuit', 12, INK, 400, 'middle'); s.t(236, 114, 'coil and capacitor,', 12, AMD, 400, 'middle'); s.t(236, 128, 'both tuned to 13.56 MHz', 12, AMD, 400, 'middle')
    # field strength over time
    yb = 176; s.t(0, yb - 26, 'Field', 12, INK, 600); pts = []
    for i in range(0, 941):
        x = i/2; amp = 14
        if 90 < x < 205 and (int((x - 90)/12) in (1, 2, 5, 7)) and (x - 90) % 12 < 4: amp = 0
        if 285 < x < 420 and (int((x - 285)/12) % 3 != 1): amp = 14 - (2.6 if int(x/2) % 2 else 0)
        pts.append(f'{x:.1f} {yb + amp*math.sin(x*1.9):.1f}')
    s.p('M' + 'L'.join(pts), GN, .8); s.t(148, yb + 32, 'question: field off for 3 \u00b5s', 12, INK, 400, 'middle'); s.t(352, yb + 32, 'answer: ripple of 848 kHz', 12, INK, 400, 'middle')
    A = table(['On the air, 106 kbit/s', 'Bytes', 'Example'], [
      ['reader: anyone there?', '1', '26'], ['card: yes, my kind', '2', '04 00'], ['reader: tell the number', '2', '93 20'], ['card: number, check byte', '5', '04 A1 B2 C3 D4'], ['reader: number selected?', '9', '93 70, number, checks'], ['card: yes', '3', '08, checks']], (170, 44, 170), (1,))
    # station circuit
    c = S(476, 226)
    c.ter(12, 24); c.t(4, 14, '5 V, 2 A', 12.5, INK, 600); c.row(24, 15, 262, []); c.t(30, 40, 'plug-in supply', 12, GR)
    c.dot(110, 24); c.p('M110 24V60', INK, 1.5); c.r(62, 60, 96, 74, '#fdf0f1', INK, 1.3, 3); c.tt(110, 80, ['Reader', 'PN532', '5 V, 0.1 A'], 12.5, INK, 'middle')
    c.p('M262 24V44', INK, 1.5); c.dot(262, 24); c.p('M256 44H268L262 55zM256 55H268M262 55V72', INK, 1.4, '#fff'); c.t(274, 53, 'D2 1N5819', 12)
    c.r(214, 72, 96, 108, BG, INK, 1.4, 3); c.tt(262, 94, ['Controller', 'ESP32-S3', '3.3 V logic', '0.1 A'], 12.5, INK, 'middle')
    c.p('M262 24H392V44', INK, 1.5); c.p('M386 44H398L392 55zM386 55H398M392 55V72', INK, 1.4, '#fff'); c.t(404, 53, 'D1 1N4001', 12)
    c.r(350, 72, 84, 62, '#fff', INK, 1.3, 3); c.tt(392, 92, ['Ring', '24 lights', '4.2 V, 0.3 A'], 12, INK, 'middle')
    for i, q in enumerate(('clock 1', 'in 2', 'out 4', 'select 5')): c.l(158, 82 + i*14, 214, 82 + i*14, BL, 1.4)
    c.t(186, 74, 'pins 1, 2, 4, 5', 12, BL, 400, 'middle'); c.t(186, 152, '4 data wires', 12, BL, 400, 'middle'); c.t(186, 166, '1 Mbit/s', 12, BL, 400, 'middle')
    c.p('M310 112H319M345 112H350', BL, 1.5); c.r(319, 107.5, 26, 9, '#fff', BL, 1.3); c.t(332, 134, '220 \u03a9', 12, BL, 400, 'middle')
    for i, q in enumerate(('pin 7 sends', 'pin 8 receives', '0 V')): c.p(f'M{232+i*30} 180V{190+i*13}H340', BL if i < 2 else INK, 1.5); c.t(346, 194 + i*13.5, q, 12, BL if i < 2 else INK)
    c.t(428, 208, 'to the USB', 12, GR); c.t(428, 221, 'adapter', 12, GR)
    c.t(0, 200, 'All 0 V joined on the board;', 12, GR); c.t(0, 214, 'pins: numbers of the controller', 12, GR)
    P = table(['Between controller and reader', 'Bytes on the wires (hexadecimal)'], [
      ['\u201cFind one card of type A\u201d', '00 00 FF 04 FC D4 <b>4A 01 00</b> E1 00'],
      ['answer, 1 card found', '00 00 FF 0C F4 D5 <b>4B 01</b> 01 00 04 08 <b>04 04 A1 B2 C3</b> B4 00']], (176, 294))
    W = table(['Current from the 5 V supply', 'mA'], [['Reader; controller (estimates)', '100 + 100'], ['Ring, limited by the program', '300'], ['Ring at rest, breathing blue', '9 to 122'], ['<b>Worst case</b>', '<b>500</b>']], (200, 70), (1,))
    F = table(['What fails', 'What the station does', 'Remedy'], [
      ['Reader dead or a wire off', 'steady dim red, tries again every 5 s', 'replace; reader plugs in with 6 wires'],
      ['Damaged data', 'length and check bytes do not fit: reading dropped', 'next search 0.15 s later'],
      ['Card stays on the window', 'counted once; must be away for 1.5 s', 'none needed'],
      ['Two cards at once', 'the reader is asked for one card only', 'hold one card'],
      ['Supply of the station fails', 'ring dark, computer hears no life sign', 'orders at the screen still work']], (136, 206, 180))
    N = ul(['<b>Why diode D1 feeds the ring:</b> the lights accept data from 0.7 x supply. At 5 V that is 3.5 V, more than the 3.3 V of the controller. The diode takes 0.8 V: 0.7 x 4.2 = 2.9 V, so 3.3 V is enough.',
            '<b>Why D2:</b> a computer plugged in for service cannot feed reader and ring.', '<b>Speed on the cable:</b> 9,600 bit/s. One bit lasts 104 \u00b5s and crosses 5 m in 0.03 \u00b5s: long cable, no errors expected.',
            '<b class="rd">Open:</b> reading distance through the case (card touching: 14 mm to the antenna) not measured. The drawn replacement board has its two sockets mirrored: not to be ordered.'])
    return page('How does a tapped card become an order? In detail', 'One reading: six short messages through the air, eleven bytes to the reader and twenty back. The circuit has three users on one 5 V supply.',
        box(0, 50, 470, '<h2>How a card without a battery talks</h2>') + s.at(0, 64) + box(490, 50, 470, '<h2>Circuit of the station <span>hand-made board, works on the bench</span></h2>') + c.at(486, 70) + box(0, 286, 400, A) +
        box(490, 304, 470, P) + box(0, 440, 270, W) + box(490, 388, 470, N) + box(0, 552, 470, F), 'Air messages: standard ISO/IEC 14443-3, card with a 4-byte number; example values. Together 1.9 ms, 3.6 ms with a 7-byte number, waiting times not included. Currents: station program and its notes; not measured.')
