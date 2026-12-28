import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

cols = [('Track', ''), ('Fridge and', 'loading lift, A'), ('Unloader and', 'wall lift, B'), ('Wall', 'hatches'), ('Pi, huts,', 'nodes')]
rows = [('Master stop', 'MS1, ES5, MS2, ES6', ['all off', 'off', 'off', 'both open', 'on']),
        ('Track stop', 'EST', ['all off', 'on', 'on', 'on', 'on']),
        ('Hatch stop', 'ES3 at hatch 1, ES4 at hatch 2', ['all off', 'on', 'on', 'that one opens', 'on']),
        ('Stop at A', 'ES1', ['off at A', 'off', 'on', 'on', 'on']),
        ('Stop at B', 'ES2a, ES2b', ['off at B', 'on', 'off', 'on', 'on']),
        ('On-screen stop', 'KITT LINK, not an e-stop', ['by command', 'on', 'on', 'on', 'needs the Pi'])]
s = S(720, 318)
X0, W, G, H, Y0 = 196, 96, 7, 34, 42
for j, (a, b2) in enumerate(cols):
    cx = X0 + j*(W+G) + W/2
    s.t(cx, 14 if b2 else 30, a, 12.5, GR, 400, 'middle');
    if b2: s.t(cx, 30, b2, 12.5, GR, 400, 'middle')
for i, (n, sub, cells) in enumerate(rows):
    y = Y0 + i*(H+9)
    s.t(2, y+15, n, 13.5, INK, 600); s.t(2, y+30, sub, 12, GR)
    for j, c in enumerate(cells):
        x = X0 + j*(W+G); off = c not in ('on', 'needs the Pi')
        red = off and i < 5
        s.r(x, y, W, H, RD if red else ('#fff' if i == 5 and j == 0 else BG), RD if i == 5 and j == 0 else 'none', 1.4, 3, '4 3' if i == 5 and j == 0 else '')
        s.t(x+W/2, y+H/2+4.5, c, 12.5 if len(c) < 14 else 12, '#fff' if red else (RD if i == 5 and j == 0 else GR), 600 if red else 400, 'middle', 0)
s.t(0, 314, 'Red: power removed by wire. Station stops also remove the brake feed: brakes grip, the unloader springs open.', 12, GR)
b = [s.html()]
tl = S(720, 132); K = 500/250
tl.t(0, 12, 'Steps of three stops, to scale (estimates)', 12.5, INK, 600)
for k in range(0, 251, 50):
    x = 196 + k*K; tl.l(x, 22, x, 112, LG, 1); tl.t(x, 128, f'{k} ms', 12, GR, 400, 'middle')
bars = [('Station: motor off', [('SR', 20, 0), ('capacitor 10 to 50', 50, 1)], 'under 0.1 s'),
        ('Master: brakes grip', [('SR-M', 20, 0), ('K-S', 10, 0), ('brake', 50, 0)], '0.1 s'),
        ('Master: all track dead', [('SR-M', 20, 0), ('SR-T', 20, 0), ('K-T', 10, 0), ('board capacitors, up to 100', 100, 1)], '0.15 to 0.25 s')]
for i, (n, segs, tot) in enumerate(bars):
    y = 28 + i*28; x = 196; tl.t(2, y+14, n, 12.5, INK)
    for lab, ms, var in segs:
        w = ms*K; tl.r(x, y, w, 20, BG if var else '#fff', GR, 1.2, 0, '4 3' if var else ''); tl.t(x+w/2, y+14.5, lab, 12, INK, 400, 'middle', 0); x += w
    tl.t(x+8, y+14, tot, 12, GR)
b.append('<div style="margin-top:12px">' + tl.html() + '</div>')
t = [('Station: motor off', 'SR 20; board capacitor 10 to 50', 'under 0.1 s'),
     ('Station: rails there dead', 'SR 20; K-R 10', '0.03 s'),
     ('Hatch stop or panel leaving open: hatch output dead', 'SR 20; K4 10', '0.03 s'),
     ('Hatch stop: all track dead', 'SR 20; K4 10; SR-T 20; K-T 10; board capacitors to 100', 'under 0.2 s'),
     ('Master: brakes grip, hatch magnets off', 'SR-M 20; K-S 10; brake 50', '0.1 s'),
     ('Master: all track dead', 'SR-M 20; SR-T 20; K-T 10; board capacitors to 100', '0.15 to 0.25 s'),
     ('Master, second way: hatch output dead', 'SR-M 20; K-S 10; K4 10', '0.05 s'),
     ('EST: all track dead', 'SR-T 20; K-T 10; board capacitors to 100', 'under 0.2 s')]
b.append('<h2>Time From Button to Dead Circuit <span>estimates of the stop design; steps in ms</span></h2>')
b.append(table(['From the button to', 'Steps, ms', 'Total, as stated'], t, (276, 330, None)))
b.append(ul(['<b>78 mm (3 in)</b> of travel at 60 scale mph (0.31 m/s) in 0.25 s, plus the run-on of the locomotive, not measured.',
             '<b>Hatch first:</b> the K4 rail contacts cut the output that feeds the hatches in 0.03 s, ahead of the panel. A third K4 contact in each SR-T channel then cuts all other track.',
             '<b>A shut hatch acts as a hatch stop</b> on the track: all track stays off until the hatch is open, RESET 1 or 2, then RESET T.',
             '<b>Stays energized after a master stop:</b> R.O.N.A.L.D., turnout huts, zone nodes, the stop circuit, the 15 V and 24 V supplies up to K-T and K-S inside the enclosure, the fridge 120 V.',
             '<b>Any master button opens both hatches</b> and ends privacy in the wellness room.',
             '<b>Bench test ST3</b> measures each button, and each of the three track outputs and the programming track by itself. ' + st('proposed')]))
foot = ('Phase 1 at full size: three track outputs on two EX-CSB1 boards (proposed). SR: safety relay; K-R: rail relay at A or B; K4: hatch relay; K-S, K-T: machine and track relays. Proposed design, paper only, not built or tested. '
        'Sources: stop design draft of 25 December, sections 2, 3.1 and 3.4 (proposed).')
finish(__file__, port('Stop Chain: What Each Stop Removes, and How Fast', ''.join(b), foot=foot))
