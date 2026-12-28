import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

steps = [('Remove the cause', 'release every button; operator', 'each pressed button needs its own release', ''),
         ('All throttles to 0', 'also hand throttles; operator', 'a throttle not at 0 is ignored until seen at 0', ''),
         ('RESET M', 'SR-M, K-S', 'machines powered, still', 'refused: a K-S contact welded; RESET held'),
         ('RESET 1 and 2, at the hatches', 'hatch safety relays, K4', 'both hatches proven open; track stays off', ''),
         ('RESET T', 'SR-T, K-T', 'both boards start STOPPED, outputs off', 'refused while a hatch is not open'),
         ('RESET A and B', 'station safety relays', 'relays in; RESET starts no machine', ''),
         ('Confirm trains and cans', '"clear stop", then "power on"', 'R.O.N.A.L.D. sends speed 0 to every loco first', 'a person starts the run')]
s = S(720, 482); RH = 54
s.t(2, 12, 'Return after a master stop: seven steps', 12.5, INK, 600)
s.t(300, 12, 'Check before the next step', 12.5, GR, 400)
for i, (a, sub, chk, ref) in enumerate(steps):
    y = 24 + i*RH
    s.c(14, y+22, 13, BL, BL, 0); s.t(14, y+27, str(i+1), 13.5, '#fff', 600, 'middle', 0)
    s.r(36, y, 254, 44, '#fff', GR, 1.3); s.t(44, y+17, a, 12.5, INK, 600, 'start', 0); s.t(44, y+34, sub, 12, GR, 400, 'start', 0)
    s.r(300, y, 420, 44, GNF, GN, 1.3)
    s.p(f'M310 {y+16}l5 6l9 -11', GN, 2.2)
    s.t(332, y+19, chk, 12.5, INK, 400, 'start', 0)
    if ref: s.t(332, y+36, ref, 12, RD if ref.startswith('refused') else GR, 600 if ref.startswith('refused') else 400, 'start', 0)
    if i < 6: s.ar(14, y+36, 14, y+RH+8, BL, 1.4)
y = 24 + 7*RH + 8
s.t(2, y+4, 'Shorter returns', 12.5, INK, 600)
for k, (lab, nums) in enumerate([('After a hatch stop or a shut hatch', [1, 2, 4, 5, 7]), ('After EST', [1, 2, 5, 7])]):
    yy = y + 22 + k*24; s.t(2, yy+4, lab, 12.5, INK)
    for j, n in enumerate(nums):
        s.c(250 + j*30, yy, 11, BL, BL, 0); s.t(250 + j*30, yy+4.5, str(n), 12.5, '#fff', 600, 'middle', 0)
    if k == 0: s.t(250 + 5*30, yy+4, 'step 4 for that hatch only', 12, GR)
b = [s.html()]
b.append('<h2>R.O.N.A.L.D. at Every Stop <span>proposed rule; the wires stop everything without it</span></h2>')
b.append(table(['When', 'R.O.N.A.L.D.'],
               [('Any stop report, a dead track output, a silent board or node, or a lost link to the command station', 'sets every speed to 0 in its memory, deletes every waiting movement order, refuses new ones'),
                ('After that', 'keeps "stopped" until a person gives "clear stop"; a returning link or supply never ends it'),
                ('"Clear stop"', 'sends speed 0 to every loco before "power on" is accepted'),
                ('A hatch shut on purpose', 'the same, shown as "hatch shut"')], (300, None)))
b.append('<h2>Stored Speeds Are Lost Only If</h2>')
b.append(ul(['<b>No 5 V wire</b> in the USB lead to the command station (W88); with it the board stays awake on USB power. ' + st('proposed'),
             '<b>The command station program starts STOPPED</b>, outputs off, after its 15 V returns.',
             '<b>The decoder</b> does not remember a speed itself. A loco that still moves after the return stays off the layout.',
             '<b>Only the plus is switched;</b> the supplies float. No fuse in the 15 V lines unless the supply can hold more than 5 A in a short.',
             '<b class="rd">Not verified:</b> bench tests ST2 (fast stop and RESET empties the command station), ST4 (no loco moves on return), ST7 (board dead with 15 V cut and USB in).',
             '<b>Today, test track:</b> after a hand power cut the command station keeps the stored speed. Power returns only after the stop sequence has run.']))
foot = 'Proposed design, paper only, not built or tested. Sources: stop design draft of 25 December, sections 3.1, 3.2, 3.6, 3.7 and 7 (proposed); supervised drive document on main; host decision on restarts.'
finish(__file__, port('Return After a Stop', ''.join(b), foot=foot))
