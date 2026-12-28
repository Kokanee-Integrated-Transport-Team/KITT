import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

R = lambda t: f'<span class="rd">{t}</span>'
fails = [
    (R('No can on the car'), 'beam 1, step 2', 'no lift; train released; NO CAN, not a fault'),
    (R('Two cans'), 'TOP beam; TRAY beam', 'no cycle, alarm after 90 s; cart stops 15 to 20 mm high'),
    (R('Can jams or misses cart'), 'TOP beam, 3 s', 'CAN LOST; plates HOME; train held until reset'),
    (R('Power lost mid cycle'), 'at power-up', 'plates open slowly, never close; lift homes up; can aboard: not defined'),
    (R('Train moves in a cycle'), 'car sensor or Pi', 'plates HOME, STOP to the Pi, alarm; train side not designed'),
    (R('Top switch lead broken'), 'reads not made', 'homing stalls on the top pads up to about 137 s; fix not defined'),
    (R('Hand between plates'), 'time limit only', '48 N for 1.1 s (56 N at full current), held up to 1.5 s, then open'),
    (R('Hand at the catch tray'), 'nothing', 'entry edge up to 108 N at stall, screws, under the cart; no guard'),
    (R('STOP pressed'), 'GP44, each board', 'driver off, plates stay; gondola may creep until T5 passes'),
    (R('Hand on the gondola'), 'nothing', '50 N on the front edge: 96 % of the cart moment rating'),
    (R('Can lying on the track'), 'nothing', 'not detected for certain (coordinator finding)')]
t1 = table(['Case', 'Seen by', 'Action in the design (estimates)'], fails, (160, 124, None))
conf = [
    ('Lift STOP, can aboard', 'lift kit script: driver off', 'wall lift files: hold at 0.15 A', 'full can may run down on a stop'),
    ('Stop and J2', 'host: stop cuts motor power', 'electronics: link plug, relay asked', 'stop by wire or firmware only'),
    ('Safe state on STOP', 'host: plates open, can lowered', 'bench script: driver off only', 'trapped hand held (host governs)'),
    ('Fan voltage', 'electronics list: 24 V fan', 'Rev H J7: 5 V output', 'fan to buy (board governs)'),
    ('Lamp colours', 'lift kit: blue, white, green', 'sequence: white, red, green, flash', 'what the recipient sees'),
    ('Track to wall at B', 'unloader fit: 193 mm', 'host plan: about 183 mm', 'unloader fit to the car'),
    ('Lift motor lead', '4 x 0.20 mm² (24 AWG)', 'lift lists: 22 to 24 AWG, screen', 'cable to buy'),
    ('Rail height at B', 'model 2400; note 2642 mm', 'planning about 2300 mm', 'C-beam length and cut'),
    ('TRAIN CLEAR loop', 'P3: 2 switches in series', 'not in the electronics lead table', 'proof plates clear the train'),
    ('TRAIN OK unpowered', 'designer: reads not OK', 'level during a reset not verified', 'dead board must hold the train')]
t2 = table(['Topic', 'One source', 'Other source', 'Why it matters'], conf, (134, 178, 214, None))
nk1 = [('24 V supply: outlet, breaker, place', 'host'), ('Fuse per branch at the strip', 'lift designer'), ('Station firmware, both boards', 'lift designer'),
       ('Messages and link to the Pi', 'coordinator'), ('Input split, boards A and B', 'lift designer'), ('Car and can-on-car sensors', 'lift designer'),
       ('Spring that opens the plates', 'lift designer'), ('Brake or accepted alternative', 'lift designer, host'), ('Stop button type, contacts', 'coordinator, host')]
nk2 = [('TRAIN OK and loop, train side', 'coordinator'), ('Rail cut, unloader-clear switch', 'coordinator'), ('Catch under the hand-over', 'lift designer'),
       ('Hand sensor at the wall lift', 'lift designer'), ('Board B in station or at lift', 'host'), ('Motor labels: current, torque', 'lift designer'),
       ('Room heights, studs, services', 'host'), ('Theme and cart shell', 'host'), ('Stop pod place, second pod', 'host')]
nk = f'<div class="row" style="gap:20px"><div style="flex:1">{table(["Not known", "Who finds out"], nk1, (208, None))}</div><div style="flex:1">{table(["Not known", "Who finds out"], nk2, (208, None))}</div></div>'
# small drawing: what is proven at each hand-over, and what is missing
s = S(720, 52)
items = [('car in place', 'not designed', RD), ('plates closed', 'HOME switches', GN), ('can in gondola', 'TOP beam', GN), ('plates open', 'HOME switches', GN),
         ('unloader clear', 'not designed', RD), ('tray empty', 'beam not chosen', RD)]
w = 112
for i, (a, b, c) in enumerate(items):
    x = i * (w + 9.6); s.r(x, 4, w, 42, '#fff', c, 1.5, 0, '' if c == GN else '5 3')
    s.t(x + w / 2, 23, a, 12.5, INK, 600, 'middle', 0); s.t(x + w / 2, 39, b, 12, c, 400, 'middle', 0)
    if i: s.ar(x - 9, 27, x - 1, 27, GR, 1.2)
body = ('<h2 style="margin-top:0">Proof at Each Hand-Over</h2>' + s.html() + '<h2 style="margin-top:4px">Failure Cases</h2>' + t1 + '<h2 style="margin-top:4px">Sources That Disagree</h2>' + t2 + '<h2 style="margin-top:4px">Not Known</h2>' + nk
        + ul(['<b>Coordinator proposal (not decided):</b> plate-open relays, two wall lift "ready" relays, rail relays at B and a zone node for the dashed links; 24 V worst case 1.6 A unloader, 2.2 A wall lift (estimate).']))
foot = ("Green: proven by a sensor in the design; red dashed: no sensor designed. "
        "Sources: lift designer's sequence, bench kit, lift kit, wall lift, catch tray and electronics files (draft, 26 December); pinch study; lift designer's statements of 27 December; host decisions of 22 to 25 December; lift and hatch design draft (proposed).")
finish(__file__, port('Unloader and Wall Lift: Failures, Conflicts, Not Known', body, foot=foot))
