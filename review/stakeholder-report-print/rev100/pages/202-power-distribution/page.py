import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': GN, 'bought': AMD, 'designed': BL, 'proposed': GR, 'unknown': RD, 'existing': INK}
s = S(960, 300)

def dev(x, y, w, h, head, lines, k, show=1):
    s.r(x, y, w, h, '#fff', SC[k], 1.6)
    s.t(x + 7, y + 16, head, 12.5, INK, 600, 'start', 0)
    for i, l in enumerate(lines): s.t(x + 7, y + 31 + 14 * i, l, 12, GR, 400, 'start', 0)
    if show and k != 'existing': s.t(x + 7, y + 31 + 14 * len(lines), ST[k][1], 12, SC[k], 600, 'start', 0)

def pw(*pts, c=INK, sw=2.4, dash=''):
    s.p('M' + 'L'.join(f'{x} {y}' for x, y in pts), c, sw, dash=dash)

# ---------------- left: test oval ----------------
s.t(1, 15, 'Test oval: system definition draft, designed', 13.5, INK, 600)
dev(0, 28, 100, 46, 'Wall duplex', ['15 A, existing'], 'existing')
pw((100, 42), (160, 42)); s.t(112, 37, 'half 1', 12, GR)
dev(160, 26, 120, 60, 'Always-on bar', ['8 outlets, 15 A'], 'proposed')
pw((280, 56), (300, 56))
s.r(300, 26, 155, 112, '#fff', GR, 1.2, 0, '4 3')
for i, l in enumerate(['Pi supply 5.1 V 5.0 A', 'hut 0 supply 9 V 1 A', 'PSU-A, PSU-B 12 V 3.34 A', 'display, bench PC', 'two outlets free', 'none cut by the stop']):
    s.t(307, 43 + 16 * i, l, 12, INK if i < 3 else GR, 400, 'start', 0)
pw((50, 74), (50, 104)); s.t(56, 95, 'half 2', 12, GR)
dev(0, 104, 150, 76, 'TRACK POWER STOP', ['120 V 9 A, latching', 'part not confirmed'], 'proposed')
pw((150, 142), (178, 142))
dev(178, 118, 96, 46, 'Two-outlet tap', ['15 A'], 'proposed', 0)
pw((226, 164), (226, 196)); pw((226, 196), (120, 196), (120, 214)); pw((226, 196), (330, 196), (330, 214))
dev(40, 214, 160, 60, 'Supply 1: 15 V 5 A', ['75 W; to command station'], 'bought')
dev(250, 214, 160, 60, 'Supply 2: 15 V 5 A', ['75 W; to booster'], 'bought')
s.t(0, 294, 'Stop load 150 W, 1.25 A of its 9 A; no bar fed from another bar', 12, GR)

# ---------------- right: full size ----------------
X = 500
s.l(X - 22, 0, X - 22, 300, LG, 1)
s.t(X, 15, 'Full-size Phase 1: stop design and lift and hatch design, proposed', 13.5, INK, 600)
dev(X, 28, 118, 62, 'Receptacle', ['circuit N17, shared;', 'breaker not read'], 'existing')
G = [('G1 electronics', ['Pi, hut 0, stop loop 24 V 1 A,', 'alarm charger']),
     ('G2 track', ['15 V supplies 1, 2, then relays', 'K-T1, K-T2, then the boards']),
     ('G3 24 V main', ['one supply: bucks to 12 V huts;', 'machines too: host intent, not', 'designed; coordinator explores']),
     ('G4 tools', ['tool outlet'])]
pw((X + 118, 59), (X + 138, 59)); pw((X + 138, 46), (X + 138, 241))
for i, (g, ls) in enumerate(G):
    y = 28 + 58 * i
    pw((X + 138, y + 18), (X + 156, y + 18))
    dev(X + 156, y, 112, 46, g, ['GFCI: not chosen'], 'proposed', 0)
    pw((X + 268, y + 18), (X + 284, y + 18))
    for j, l in enumerate(ls): s.t(X + 290, y + 16 + 15 * j, l, 12, INK if j == 0 else GR, 400, 'start', 0)
dev(X, 262, 118, 34, 'Fridge receptacle', [], 'existing')
pw((X + 118, 279), (X + 156, 279), c=INK)
s.t(X + 162, 283, 'own circuit and GFCI; no KITT stop cuts it', 12, INK)
for i, l in enumerate(['GFCI grouping open:', 'one device (older draft),', 'two or three (check),', 'four (drawn here).', 'PROPOSED; none chosen']): s.t(X, 118 + 15 * i, l, 12, GR, 600 if i == 4 else 400)

rows = [
    ('Supply 1, kit', '15 V 5 A', 'own limit (behaviour not known); FET on the board; firmware trip', 'CS-MAIN 3.00 A trip, PROG 0.25 A, logic 0.15 A (E)', '3.40 A, 68 %', 'yes', st('bought')),
    ('Supply 2, kit', '15 V 5 A', 'as supply 1', 'A1 2.00 A, A2 2.00 A, logic 0.15 A (E)', '4.15 A, 83 %', 'yes', st('bought')),
    ('PSU-A, PSU-B', 'MEAN WELL GST40A12, 12 V 3.34 A', '2 A fast fuse per node at the supply', 'two nodes each, 0.82 mm2 (18 AWG) up to 3 m (10 ft)', 'worst 32.2 W of 40 W, 81 %', 'no', st('designed')),
    ('Pi supply', '27 W, 5.1 V 5.0 A', 'Pi supply own limits', 'Pi 5, fixed 1.2 m (3.9 ft) lead', 'not given', 'no', st('unknown')),
    ('Hut 0 supply', '9 V 1 A regulated', 'Mega regulator', 'Mega and lamp, 0.09 A (E)', '0.09 A of 1 A', 'no', st('designed')),
]
tbl = '<h2 style="margin-top:0">Test Oval Supplies <span>(load against rating sets the headroom; the last column decides what a stop removes)</span></h2>' + table(['Supply', 'Output', 'Protection', 'Loads, conductor', 'Budget', 'Cut by stop', 'Status'], rows, (88, 132, 196, 204, 112, 52, None))
left = ul(['<b>Mains, test oval:</b> 264.5 W, 2.2 A by supply ratings, before the display and bench PC; against the 15 A outlet rating; breaker size not read.',
           '<b>As shipped</b> each output trips at 5000 mA: the booster could ask 10.15 A and the command station 5.40 A of a 5 A supply. No feeder is plugged in until the KITT builds (3000 and 2000 mA) are flashed.',
           '<b>GFCI</b> (trips on a small leakage current to ground): required for the full layout, not before the test oval first runs. None fitted.'])
right = ul(['<b>Mains, full size:</b> 12 A allowed on the 15 A circuit. The last sums (about 4.5 A by loads, 7.8 A by supply plates) were made for six 24 V and four 12 V supplies; to be recalculated for the 24 V main, whose rating is not known.',
            '<b>Where the stop cuts:</b> test oval draft, 120 V side; older full-size draft, two mains contactors K-M; stop design (newest), 15 V and 24 V supply outputs, drawn for one supply per machine, to be revised for the 24 V main. None adopted.',
            '<b>Hut supplies stay on after every stop,</b> so the huts report dead track. Oval: PSU-A, PSU-B; whether it changes to the 24 V main: to be confirmed.'])
body = s.html() + f'<div style="margin-top:8px">{tbl}</div><div class="row" style="margin-top:8px;gap:26px"><div style="flex:1">{left}</div><div style="flex:1">{right}</div></div>'
foot = ('Wattages: supply ratings, not measured. (E): estimate from the draft. Pi supply: the old one if it passes its check after the fault, else a new one (approved, not ordered). '
        'Sources: test oval system definition, sections 3 and 4 (24 December); lift and hatch design and stop design (proposed, 25 December); full-size Phase 1 draft (24 December); host, to 28 December.')
finish(__file__, land('Power Distribution From the Wall', body, foot=foot))
