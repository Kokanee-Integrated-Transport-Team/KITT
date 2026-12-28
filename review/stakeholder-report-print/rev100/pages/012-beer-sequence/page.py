import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

# Elevation from A to B. Rail and pickup heights to scale (250 px for 2.3 m), all else schematic.
s = S(960, 352)
FL, RA = 330, 80; PU = FL - round(1.061 / 2.3 * (FL - RA))          # floor, rail, pickup (1061 mm drawn; 961 mm the other option)
def num(x, y, n, c=BL):
    s.c(x, y, 10, c, c, 0); s.t(x, y + 4.3, str(n), 12, '#fff', 600, 'middle', 0)
def lock(x, y, k):
    pts = ' '.join(f'{x + 10*dx:.1f},{y + 10*dy:.1f}' for dx, dy in ((-.41, -1), (.41, -1), (1, -.41), (1, .41), (.41, 1), (-.41, 1), (-1, .41), (-1, -.41)))
    s.add(f'<polygon points="{pts}" fill="{RD}"/>'); s.t(x, y + 4.3, k, 12, '#fff', 600, 'middle', 0)
def man(x, top):
    s.c(x, top + 12, 12, '#fff', INK, 1.4); s.l(x, top + 24, x, FL - 52, INK, 1.4)
    s.l(x, FL - 52, x - 14, FL, INK, 1.4); s.l(x, FL - 52, x + 14, FL, INK, 1.4); s.l(x - 16, top + 52, x + 16, top + 44, INK, 1.4)
# heights
for y, a, b in ((RA, 'rail', '2.3 m (7 ft 6 in)'), (PU, 'pickup', '1061 or 961 mm'), (FL, 'floor', '')):
    s.t(0, y - 3, a, 12, GR); s.t(0, y + 11, b, 12, GR)
s.t(0, PU + 25, 'not chosen', 12, GR)
s.l(0, FL, 960, FL, INK, 1.4)
s.r(270, RA, 690, 7, LG, INK, 1)                                    # shelf and rail
# step 0
s.r(80, 4, 196, 44, BG, GR, 1); num(96, 26, 0, GR)
s.t(112, 21, 'No beer ordered', 12.5, INK, 600); s.t(112, 37, 'beer train waits; lift down', 12, GR)
# beer train at A
def train(x):
    s.r(x, RA - 16, 64, 11, '#fff', INK, 1.3); s.c(x + 12, RA - 3, 3.5, '#fff', INK, 1.2); s.c(x + 52, RA - 3, 3.5, '#fff', INK, 1.2)
    s.r(x + 70, RA - 22, 74, 17, LG, INK, 1.3); s.c(x + 84, RA - 3, 3.5, '#fff', INK, 1.2); s.c(x + 130, RA - 3, 3.5, '#fff', INK, 1.2)
train(296); s.r(316, RA - 28, 22, 12, '#fff', BL, 1.5, 5)
s.t(318, RA - 34, 'A', 12.5, INK, 600, 'end'); num(456, RA - 14, 3); num(480, RA - 14, 4); num(504, RA - 14, 7); lock(282, RA - 12, 'b')
# fridge and loading lift at A
s.r(214, 236, 70, 94, BG, INK, 1.3); s.t(249, 254, 'fridge', 12, INK, 400, 'middle')
s.r(304, RA + 7, 34, FL - RA - 7, '#fff', INK, 1.3); s.t(346, 196, 'loading', 12, INK); s.t(346, 210, 'lift at A', 12, INK)
s.r(230, 300, 20, 9, '#fff', BL, 1.5, 4); s.r(311, 300, 20, 9, '#fff', BL, 1.5, 4)
s.ar(258, 304, 308, 304, BL, 1.6); num(262, 280, 5)
s.ar(321, 296, 321, RA + 16, BL, 1.6); num(321, 160, 6); lock(352, 120, 'c')
# travel to B
s.ar(500, 44, 660, 44, BL, 1.8); num(580, 44, 8); s.t(580, 28, 'travel to B', 12, INK, 400, 'middle')
# train at B, unloader, wall lift
train(700); s.r(720, RA - 28, 22, 12, '#fff', BL, 1.5, 5); s.t(722, RA - 34, 'B', 12.5, INK, 600, 'end')
s.r(700, 6, 70, 26, '#fff', INK, 1.3); s.t(735, 23, 'unloader', 12, INK, 400, 'middle'); num(782, 19, 10); lock(686, 19, 'e')
num(862, RA - 14, 9); s.t(890, 30, 'train returns', 12, INK, 400, 'middle'); num(890, 48, 11)
s.r(722, RA + 7, 30, PU - RA + 20, '#fff', INK, 1.3); lock(770, 104, 'd')
s.ar(737, RA + 30, 737, PU - 8, BL, 1.6); num(737, 156, 12); s.r(727, PU - 4, 20, 9, '#fff', BL, 1.5, 4)
s.t(712, 188, 'wall lift', 12, INK, 400, 'end'); s.t(712, 202, 'at B', 12, INK, 400, 'end')
s.r(752, PU + 5, 46, 6, LG, INK, 1); s.t(775, PU + 26, 'tray', 12, GR, 400, 'middle')
man(880, 196); s.l(864, 240, 790, PU + 2, INK, 1.4); num(840, 212, 13); s.t(860, 270, 'recipient', 12, INK, 400, 'end'); s.t(860, 284, 'takes the can', 12, INK, 400, 'end')
# order station and person
man(104, 196); s.r(140, 214, 34, 34, '#fff', INK, 1.3); s.c(157, 231, 9, '#fff', INK, 1.2); s.l(120, 240, 140, 232, INK, 1.4)
num(157, 196, 1); s.t(0, 150, 'order station or', 12, INK); s.t(0, 164, 'KITT LINK dashboard', 12, INK)
# command station and R.O.N.A.L.D.
s.r(430, 132, 210, 42, '#fff', INK, 1.3); s.t(535, 149, 'Command station', 12.5, INK, 600, 'middle'); s.t(535, 165, 'moves trains; only through lined turnouts', 12, GR, 400, 'middle')
s.r(430, 210, 210, 54, '#fff', BL, 1.6); s.t(535, 228, 'R.O.N.A.L.D.', 12.5, INK, 600, 'middle')
s.t(535, 243, 'holds the order, plans the run,', 12, GR, 400, 'middle'); s.t(535, 257, 'releases each step', 12, GR, 400, 'middle')
num(416, 237, 2); lock(654, 237, 'a'); s.l(535, 210, 535, 174, BL, 1.3, '5 3'); s.l(535, 132, 535, RA + 7, BL, 1.3, '5 3')
s.p(f'M157 248V316H737V{PU + 11}', BL, 1.3, dash='5 3'); s.l(321, 316, 321, 310, BL, 1.3, '5 3'); s.l(535, 316, 535, 264, BL, 1.3, '5 3')
s.t(600, 342, 'dashed: wired data links, radios disabled', 12, BL, 400, 'start')

# interlocks a to e
L = [('a', 'Before the run starts', ['route blocks clear; lift at the', 'bottom, heartbeat live'], 'R.O.N.A.L.D., from detector', 'and lift reports', 'order stays queued'),
     ('b', 'Before the lift rises', ['own tag read at the mark;', 'beams set; rails at A dead'], 'tag reader, beams,', 'zone node A', 'lift stays below the track'),
     ('c', 'Before leaving A', ['can on the car; empty cart at', 'the bottom (as on main)'], 'lift board: beer-on-train', 'sensor; DONE, STATE BOTTOM', 'train held, rails at A dead'),
     ('d', 'Before unloading at B', ['car in position; wall lift cart', 'at the top and empty'], 'sensor at B (not designed),', 'wall lift top beam', 'unloader waits, train held'),
     ('e', 'Before leaving B', ['plates home; no can left', 'on the car'], 'unloader board: HOME', 'switches, can-on-car sensor', 'train held; alarm holds')]
q = S(960, 108); w = 184
for i, (k, head, cond, by1, by2, no) in enumerate(L):
    x = i * (w + 10); q.r(x, 0, w, 106, '#fff', GR, 1.2)
    pts = ' '.join(f'{x + 16 + 9*dx:.1f},{15 + 9*dy:.1f}' for dx, dy in ((-.41, -1), (.41, -1), (1, -.41), (1, .41), (.41, 1), (-.41, 1), (-1, .41), (-1, -.41)))
    q.add(f'<polygon points="{pts}" fill="{RD}"/>'); q.t(x + 16, 19.3, k, 12, '#fff', 600, 'middle', 0); q.t(x + 31, 19.5, head, 12.5, INK, 600, 'start', 0)
    for j, c in enumerate(cond): q.t(x + 8, 36 + 14*j, c, 12, INK, 400, 'start', 0)
    q.t(x + 8, 68, by1, 12, BL, 400, 'start', 0); q.t(x + 8, 82, by2, 12, BL, 400, 'start', 0)
    q.t(x + 8, 100, 'If not: ' + no, 12, RD, 400, 'start', 0)
ops = (f'<div class="row" style="gap:24px;margin-top:6px"><div style="flex:1.15"><h2>Operator: testing and commissioning, until acceptance</h2>' + ul([
        'Attends every run, within reach of a stop button.',
        'Types CHECKED, then ON and GO, on the keyboard of the main computer (wired keyboard proposed, not decided); only ON typed in that run powers the track (rule built in the software).',
        'After a stop: removes the cause, resets the stop relays in order, then types clear stop and power on (stop design).']) +
       '</div><div style="flex:1"><h2>Normal operation: after acceptance</h2>' + ul([
        'Operator starts the system and the run: reset, train positions, power on, start.',
        'R.O.N.A.L.D. then starts each delivery from the order queue, unattended, until the operator ends the run or a stop occurs.',
        'No automatic start after a power cut, a restart or a stop (decided).',
        'A stop is reset only by a person at the reset buttons; no message can reset it.']) + '</div></div>')
body = s.html() + '<div style="margin-top:4px"></div>' + q.html() + ops
lead = 'Steps 0 to 13, as listed on the preceding page. Blue: step. Red: interlock; each one is released by the device named in blue.'
foot = ('Rail and pickup heights to scale: pickup 1061 mm (3 ft 6 in) drawn, or 961 mm (3 ft 2 in); all else schematic. Preliminary; not constructed or tested as a system. '
        'Interlock c: release with the empty cart below the track is decided for later, after the second safety check. Step 13: TAKEN typed at the keyboard closes the order (proposed). '
        'Sources: delivery-run design on main; loading lift program and unloader sequence (lift designer); lift and hatch design and stop design (proposed); host decisions to 27 December.')
finish(__file__, land('Beer Delivery Sequence: Elevation', body, lead=lead, foot=foot))
