import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

PW, LO = INK, BL
s = S(960, 272)
def pw(d, dash=''): s.p(d, PW, 2.4, dash=dash)
def lo(d, dash=''): s.p(d, LO, 1.4, dash=dash)
def part(x, y, w, h, a, b=''):
    s.r(x, y, w, h, '#fff', BL, 1.5); s.t(x + w / 2, y + (17 if b else h / 2 + 4.5), a, 12.5, INK, 600, 'middle', 0)
    if b: s.t(x + w / 2, y + 32, b, 12, GR, 400, 'middle', 0)
def dot(x, y, lab='', dy=-8): s.c(x, y, 3.2, PW, PW, 0); lab and s.t(x, y + dy, lab, 12, INK, 600, 'middle')
def pin(x, y, lab, a='end', dx=-7): s.c(x, y, 3.4, '#fff', INK, 1.4); s.t(x + dx, y + 4, lab, 12, INK, 600, a)

# row 1: 24 V in to the 5 V rail
y = 26
part(0, 6, 96, 40, 'J1 24 V in', 'screw, 2 pole'); part(116, 6, 104, 40, 'F1 3 A slow', 'SMD fuse'); part(240, 6, 88, 40, 'D1 SS54', 'polarity')
part(366, 6, 150, 40, 'U1 LMR51430 buck', '24 to 5 V, 3 A'); part(554, 6, 84, 40, 'D2 SS14', '1 A'); part(656, 6, 84, 40, 'JP1', 'bridged')
pw('M96 26H116'); pw('M220 26H240'); pw('M328 26H366'); pw('M516 26H554'); pw('M638 26H656'); pw('M740 26H762')
dot(346, 26, 'VIN'); dot(536, 26, '+5V')
pw('M536 26V66'); s.t(548, 64, '+5V also: J7 fan, J8 and J9 LED supply,', 12, GR); s.t(548, 78, 'U3 buffer, JP2 sensor option for IN4', 12, GR)
s.ar(744, 26, 760, 26, PW, 2.0)

# row 3: motor feed
pw('M346 26V124H372'); pin(372, 124, ''); pin(420, 124, ''); s.t(372, 112, 'J2.1', 12, INK, 600, 'middle'); s.t(414, 112, 'J2.2', 12, INK, 600, 'middle')
s.t(372, 112, '', 12)
s.p('M372 128V170H420V128', GR, 2.0, dash='5 4')
s.t(396, 188, 'external loop: stop contacts', 12, GR, 400, 'middle'); s.t(396, 202, 'J2 open = no motor supply,', 12, GR, 400, 'middle'); s.t(396, 216, 'controller stays powered', 12, GR, 400, 'middle')
pw('M424 124H468'); dot(446, 124, 'VM')
part(468, 104, 100, 40, 'C1 470 uF', '35 V, on VM'); pw('M568 124H586')
part(586, 104, 152, 40, 'U2 TMC2209 driver', 'V1.3 to be confirmed')
lo('M762 124H742'); s.ar(750, 124, 739, 124, BL, 1.4)
pw('M662 144V170'); pin(662, 174, 'J3: B1, B2, A1, A2 to stepper', 'end', -9)

# serial
part(470, 222, 152, 40, 'U4 ISO7742', 'J5 side fed by adapter')
lo('M762 242H622'); lo('M470 242H432'); pin(428, 242, 'J5: VISO, GND_ISO, TXO, RXI', 'end', -9)

# STOP input
s.t(0, 84, 'J6 STOP input', 12.5, INK, 600)
s.t(0, 100, '+3V3', 12, GR); s.l(30, 96, 44, 96, PW, 1.6)
s.r(44, 90, 30, 12, '#fff', INK, 1.3); s.t(59, 117, 'R5 330', 12, GR, 400, 'middle')
s.l(74, 96, 96, 96, PW, 1.6); s.c(96, 96, 2.4, INK, INK); s.l(96, 96, 128, 96, GN, 2.2); s.c(128, 96, 2.4, INK, INK)
s.t(112, 84, 'button', 12, INK, 600, 'middle'); s.t(112, 117, 'closed = run', 12, GN, 400, 'middle')
s.l(128, 96, 160, 96, PW, 1.6); dot(160, 96)
s.r(176, 90, 30, 12, '#fff', INK, 1.3); s.t(191, 84, 'R7 1 k', 12, GR, 400, 'middle'); s.l(160, 96, 176, 96, PW, 1.6); s.l(206, 96, 232, 96, LO, 1.4); s.t(238, 100, 'GP44', 12, INK, 600)
s.l(160, 96, 160, 108, PW, 1.6); s.r(154, 108, 12, 22, '#fff', INK, 1.3); s.l(160, 130, 160, 140, PW, 1.6); s.l(152, 140, 168, 140, INK, 1.6)
s.t(174, 128, 'R6 4.7 k to 0 V', 12, GR)
s.t(0, 160, '**Open, cut, unplugged or unpowered: reads low = STOP**', 12, RD)
s.t(0, 175, 'About 3.1 V and 0.66 mA when closed', 12, GR)

# switch inputs
s.t(0, 204, 'Inputs IN1 to IN4, IN6', 12.5, INK, 600)
s.t(0, 220, '+3V3', 12, GR); s.l(30, 216, 44, 216, PW, 1.6); s.r(44, 210, 30, 12, '#fff', INK, 1.3); s.t(59, 236, '10 k', 12, GR, 400, 'middle')
s.l(74, 216, 118, 216, PW, 1.6); dot(100, 216); s.r(118, 210, 30, 12, '#fff', INK, 1.3); s.t(133, 204, '4.7 k', 12, GR, 400, 'middle'); s.l(148, 216, 180, 216, LO, 1.4)
s.l(166, 216, 166, 226, LO, 1.2); s.l(158, 226, 174, 226, INK, 1.6); s.l(158, 231, 174, 231, INK, 1.6); s.t(180, 236, '100 nF', 12, GR)
s.t(186, 220, 'GPx', 12, INK, 600)
s.l(100, 216, 100, 244, PW, 1.6); s.t(108, 252, 'switch to 0 V', 12, GR)
s.t(0, 268, 'Closed reads low; open or cut reads high', 12, GR)

# controller
s.r(762, 0, 198, 272, '#fff', BL, 2.0)
Z = ['**ESP32-S3-Zero**', 'Waveshare, in sockets J10, J11', 'plugs in after assembly; not in BOM', '**GP4** EN (low = on), **GP5** DIR', '**GP6** STEP, **GP43** UART (1 k)', '**GP44** STOP from J6', '**GP13, 12, 11, 10, 8**: IN1, 2,', '  3, 4, 6', '**GP9** fan, Q1 (JP3 1-2)', '**GP7, GP3**: LED data via U3', '**GP1** TX, **GP2** RX via U4', '**3V3** pin: rail for U2 logic,', '  pull-ups, STOP, U4 side 1', 'USB-C: bench programming only']
for i, l in enumerate(Z): s.t(770, 17 + 18.6 * i, l, 12.5 if i == 0 else 12, INK if i == 0 else GR, 400, 'start', 0)

X = lambda t: f'<span class="rd">{t}</span>'
rows = [
    ('J1', 'MKDS 1,5', 'V24, GND', '24 V supply, 1.31 mm2 (16 AWG)', ''),
    ('J2', 'XH 2', 'VIN, VM', 'motor supply loop', 'no motor supply'),
    ('J3', 'XH 4', 'B1, B2, A1, A2', 'stepper coils', ''),
    ('J5', 'XH 4', 'VISO, GND_ISO, TXO, RXI', 'adapter to the main computer, 115200 8N1', 'idle high'),
    ('J6', 'XH 2', 'STOP_V, STOP_C', 'stop button, or SR opto', X('STOP (program)')),
    ('J7', 'XH 2', '+5V, FAN_N', 'fan; proposed: K-RUN pulses', 'fan on'),
    ('J8, J9', 'XH 3', '+5V, LED out, GND', 'LED chain; J9 proposed: brake', 'data low'),
    ('J21 to J23', 'XH 2', 'IN1, IN2, IN3', 'bottom, beer on cart, top', 'reads high'),
    ('J24', 'XH 3', 'VSENS, IN4, GND', 'beer on train; JP2 open as made', 'reads high'),
    ('J25, J26', 'XH 2', 'IN5, IN6', 'IN5 not connected; IN6 reset', 'reads high'),
]
tab = table(['Socket', 'Part', 'Pins, pin 1 first', 'Lift use (Rev G code)', 'Cut wire or reset: result'], rows, (64, 64, 140, 190, None))
F = [('Back legends reversed:', 'count from the square pad (pin 1); on J5 the &ldquo;V&rdquo; sits at pin 4.'),
     ('Driver socket holes 0.8 mm:', 'a 0.64 mm square leg is 0.91 mm across corners; it does not fit.'),
     ('Driver fitted reversed:', '24 V reaches the 3V3 rail; the controller is lost.'),
     ('J3 and J5 one part (B4B-XH-A):', 'a serial lead fits the motor socket. Any 2-pin lead in J2 bridges the stop loop.'),
     ('STOP is program only:', 'no net joins J6 to EN or VM. A hung controller with step pulses running keeps stepping; only J2 or the supply stops it.'),
     ('Controller reset:', 'pins float, EN high, driver off, no holding torque: the cart can drop. GP43 boot text reaches the driver UART.'),
     ('J2 reclosed:', 'VIN falls to about 0.5 V; a controller reset is likely (not measured).'),
     ('24 V plugged live, J2 open:', 'may overshoot the 38 V limit of U1; 100 uF and a clamp at the terminal block proposed.'),
     ('Isolation:', 'ground pour 0.20 mm from U4 pin 16; J5 counts as functional isolation only; rated USB isolator required.')]
fl = '<ul>' + ''.join(f'<li><b class="rd">{a}</b> {b}</li>' for a, b in F) + '</ul>'
body = s.html() + f'<div class="row" style="margin-top:10px;gap:22px"><div style="flex:0 0 560px">{tab}</div><div style="flex:1">{fl}</div></div>'
foot = (st('designed') + ' ' + st('bought') + ' Board 100 x 40 mm, 2 layers. Designed 19 December, revised 20 December; design check 0 unconnected; not reviewed by another person; not built or tested. '
        'Ten boards ordered (BOUGHT), not received by any record. Proposed use: elevator, fridge, unloader pusher, unloader basket lift, spare. No board may move a motor before the program stop is approved. '
        'Sources: lift control board files of 20 December (schematic as code, parts lists); coordinator&rsquo;s board review of 24 December, confirmed by the lift designer 27 December; host decisions.')
finish(__file__, land('Lift Control Board Rev H', body, foot=foot))
