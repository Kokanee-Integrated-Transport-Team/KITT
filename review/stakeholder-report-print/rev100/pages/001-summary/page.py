import os, sys, re, io, math, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

# Track lengths from the layout map path data, as on the Layout Plan by Phase page (100-layout-map): 36.1 map units per metre
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..', '..'))
src = io.open(os.path.join(ROOT, 'layout-map', 'index.html'), encoding='utf-8').read(); i0 = src.index('const P={N1:')
P = dict(re.findall(r"(\w+):'(M[^']+)'", src[i0:src.index('};', i0)]))
KIT = set('N1 L1 L3 E1 E2 CM CR NW NL S1 WLOW WC WB WJ WTOP'.split()); OFF = set('ARRS SM SS UT NM NS NB NA WYE'.split())
ph = lambda k: 3 if k in OFF else 2 if k in KIT else 1
def length(d):
    n = [float(v) if v[-1] not in 'MHVQLCA' else v for v in re.findall(r'[MHVQLCA]|-?[\d.]+', d)]; x = y = s = 0.0; i = 0; c = ''
    while i < len(n):
        if isinstance(n[i], str): c = n[i]; i += 1
        if c in 'ML': q = (n[i], n[i + 1]); s += math.dist((x, y), q) if c == 'L' else 0; x, y = q; i += 2; c = 'L' if c == 'M' else c
        elif c == 'H': s += abs(n[i] - x); x = n[i]; i += 1
        elif c == 'V': s += abs(n[i] - y); y = n[i]; i += 1
        elif c == 'A': s += math.pi * n[i]; x, y = n[i + 5], n[i + 6]; i += 7
        else:
            k = 2 if c == 'Q' else 3; pt = [(x, y)] + [(n[i + 2*j], n[i + 2*j + 1]) for j in range(k)]; i += 2*k; last = pt[0]
            for m in range(1, 201):
                t = m/200; w = pt
                while len(w) > 1: w = [((1 - t)*a[0] + t*b[0], (1 - t)*a[1] + t*b[1]) for a, b in zip(w, w[1:])]
                s += math.dist(last, w[0]); last = w[0]
            x, y = pt[-1]
    return s
net = [sum(length(v) for k, v in P.items() if k not in ('L3', 'CR', 'NL') and ph(k) <= n)/36.1 for n in (1, 2, 3)]
SE = sum(length(P[k]) for k in ('E1', 'CM', 'E2', 'NW', 'S1'))/36.1          # kitchen east and south sides: second track beside them
dbl = [0, SE, SE]
ft = lambda m: f'{m:.0f} m ({m*3.2808:.0f} ft)'

# newest simulation results (night shift, map version ee499000)
R = os.path.join(ROOT, 'night-shift', 'results')
def row(f, setup):
    d = json.load(io.open(os.path.join(R, f), encoding='utf-8')); r = next(x for x in d['table'] if x['setup'] == setup); return r, d
p1, d1 = row('compare-against-7.ee499000-97e9.json', 'rest 0 s'); p2, d2 = row('compare-phase2-6.ee499000-97e9.json', '2 beer trains'); p3, d3 = row('compare-layouts-7.ee499000-97e9.json', 'as drawn')

# drawing: network track per phase, single track and the added second track
s = S(720, 104); k = 4.2; x0 = 90
for i, (n, c) in enumerate(((1, '#1a9fd8'), (2, '#0000dd'), (3, '#f08519'))):
    y = 8 + i * 30; a = net[i] * k; b = dbl[i] * k
    s.t(0, y + 13, f'Phase {n}', 12.5, INK, 600); s.r(x0, y, a, 18, c, 'none'); s.t(x0 + 6, y + 13, f'{net[i]:.0f} m', 12, '#fff', 600, 'start', 0)
    if b: s.r(x0 + a, y, b, 18, '#fff', c, 1.6, 0, '4 2'); s.t(x0 + a + b + 6, y + 13, f'+ {dbl[i]:.0f} m = {net[i] + dbl[i]:.0f} m', 12, INK)
s.t(0, 100, 'Solid: network as drawn, single track. Dashed: second track beside the kitchen east and south sides.', 12, GR)

heads = ['Phase, line', 'Adds', 'Network track, single', 'Added second track, kitchen SE', 'Network total, with second track']
rows = [('1, Windermere Line', 'loop through the wellness room; loading A, unloading B', ft(net[0]), 'none', ft(net[0])),
        ('2, Nelson Line', 'loop around the kitchen', ft(net[1]), ft(SE), ft(net[1] + SE)),
        ('3, BC Rail Port Line', 'loop past the offices; Fort Langley wye', ft(net[2]), 'as Phase 2', ft(net[2] + SE))]
times = [('Phase 1, BEER-01 with FREIGHT-01', f'{p1["middle_min"]:.1f} min', f'{p1["slow_tenth_min"]:.1f} min'),
         ('Phase 2, two beer trains', f'{p2["middle_min"]:.1f} min', f'{p2["slow_tenth_min"]:.1f} min'),
         ('Phase 3, as drawn', f'{p3["middle_min"]:.1f} min', f'{p3["slow_tenth_min"]:.1f} min')]
body = f'''<style>.pp table{{font-size:12px;line-height:1.2}}.pp p{{margin:0 0 4px}}</style>
<p><b>KITT</b> stands for Kokanee Integrated Transport Team. KITT is an automated DCC model railway, HO scale (1:87), on wall-mounted shelving approximately 2.3 m (7 ft 6 in) above the floor of the office.</p>
<p><b>Purpose.</b> To deliver a can of Kokanee Lager on order, from a mechanically cooled compartment to a defined delivery point within reach of the recipient. On each order a train collects one can at the fridge (A) and a wall lift lowers it to the recipient (B).
The control is built for unattended operation after acceptance: deterministic control at the lowest layer, separate subsystems with explicit interfaces, and operation without an internet connection. The main computer software, R.O.N.A.L.D. (Railway Operations Network for Automated Lager Delivery), plans each run; the command station alone moves the trains.</p>
<h2>Phases <span>each phase is a complete delivery system and extends the preceding one</span></h2>
{table(heads, rows, (118, 196, 120, 118, None))}
{s.html()}
<h2>Safety Provisions <span>to be designed with</span></h2>
{ul(['<b>Hardwired emergency stops</b> at every station and a <b>master stop</b>, both of which operate without software.',
     '<b>Interlocked sequence.</b> Each step starts only after a sensor or an operator confirms the preceding one; in the event of an unconfirmed condition the run stops.',
     '<b>De-energized lift zones.</b> Track at each lift is de-energized while the lift occupies the train&rsquo;s path, so no movement command can drive a train into it.'])}
<h2>Beer Delivery Time <span>simulated, newest results of 27 December 2026</span></h2>
<div class="row" style="gap:18px"><div style="flex:1">{table(['Case', 'Middle', 'Slowest tenth'], times, (210, 70, None))}</div>
<div style="flex:1.05">{ul(['Order to can at the recipient; half of the beers are faster than the middle, one in ten slower than the slowest tenth.',
     'Limits: planned lengths, assumed lift stops and orders; the program knows no real track. Not measured.'])}</div></div>
<h2>Key Decisions Required <span>see Decisions Required</span></h2>
{ul(['Layout: single track with handovers, or added double track; the south triangle and the hatch 2 triangle (as read from the host&rsquo;s sketch, to be confirmed).',
     'Track arrangement at hatch 2 and hatch state on loss of power.',
     'Reset method of the track emergency stop; track de-energized at the unloader while it occupies the train&rsquo;s path.',
     'Machines that must hold their load without power: brakes, or the waiver the lift designer asks for.'])}'''
lead = ''
foot = (f'Track: calculated from the layout map path data at 36.1 units per metre, &plusmn;15 %, as on the Layout Plan by Phase page; excludes the optional sidings at Creston and Nelson; the second track (kitchen east and south sides, {SE:.1f} m) is an assumption from the host&rsquo;s note. '
        'Times: night-shift simulation, map version ee499000, demand 3 single orders, bursts of 4 and 10 (Phases 1, 3) or 20 (Phase 2) orders an hour. Purpose: main repository description. No total cost is known yet; expenses to date $4,921.50 (CAD).')
finish(__file__, port('Executive Summary', body, foot=foot))
print('net', [round(v, 2) for v in net], 'SE', round(SE, 2), 'times', times)
