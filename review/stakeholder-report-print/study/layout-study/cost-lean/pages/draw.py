"""draw.py: draft pages from the new cost book. One question per page. All numbers come from ../book/book.json.
python draw.py            writes the html files
python draw.py png 3      also previews the files whose name starts with 3 (all without a number), one PNG per page. The copy under a zz- name in the report draft is removed at once.
Start: ../../cost-book/pages/draw.py (its page and table functions)."""
import io, json, os, re, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(D + '/../../../report/draft')
B = json.load(io.open(D + '/../book/book.json', encoding='utf-8')); TOT, PH = B['totals'], (1, 2, 3)
src = io.open(D + '/../../cost-book/pages/draw.py', encoding='utf-8').read(); a, b = src.index("GREEN, BLUE, INK"), src.index("CLS = lambda xs")
exec(src[a:b].replace('KN = cb.KN; ', ''))
F = {}; WAIT = 'Waiting for the support design'
GREY = '<defs><pattern id="wt" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#e3e4e8"/><circle cx="3" cy="3" r="1.1" fill="#6c6d6f"/></pattern></defs>'
LEAN = 'Lean: the same purpose at a lower price, if every condition is accepted (see the decisions page).'

# ================================================================ 1. phases
t, l = TOT['today all'], TOT['lean all']; k = 780 / TOT['today 1']['to_spend'][1]; y = 158; g = GREY; x = 0
for w, f in (('Known price', BLUE), ('Estimate', 'url(#hx)'), (WAIT, 'url(#wt)')):
    g += f'<rect x="{x}" y="96" width="26" height="18" fill="{f}" stroke="{EST if w == "Estimate" else GR if w == WAIT else f}"/>' + T(x + 34, 111, w if w != WAIT else 'Shelves and supports: waiting for their design', 18); x += 175
for p in PH:
    n = {1: 'loop through the wellness room, with fridge and lifts', 2: 'loop around the kitchen', 3: 'line past the offices, with a lift at D'}[p]
    g += T(0, y, f'Phase {p}', 24, 1) + T(98, y, n, 18, 0, GR)
    for i, (s, nm) in enumerate((('today', 'Design of today'), ('lean', 'Lean'))):
        q = TOT[f'{s} {p}']; yy = y + 14 + i * 48; x = 120; g += T(0, yy + 24, nm, 17, i)
        for v, c in ((q['known'], BLUE), (q['estimate_rest'], 'url(#hx)'), (q['shelves'][1], 'url(#wt)')): w = v * k; g += f'<rect x="{x:.1f}" y="{yy}" width="{max(w - 2, 1):.1f}" height="36" fill="{c}" stroke="{GR if c.endswith("wt)") else EST if c.endswith("hx)") else BLUE}" stroke-width="1"/>'; x += w
        g += T(x + 8, yy + 25, r10(q['to_spend'][1]), 21, 1)
    y += 146
g += f'<rect x="-8" y="{y - 24}" width="1016" height="66" fill="#f1f1f4"/>' + T(0, y, 'All phases, still to spend', 20, 1) + T(0, y + 28, 'Low to high', 17, 0, GR) + ''.join(T(X, y, f'{n} {r10(q["to_spend"][1])}', 20, 1, INK, 'end') + T(X, y + 28, rng(q['to_spend']), 17, 0, GR, 'end') for X, n, q in ((720, 'Design of today', t), (1000, 'Lean', l)))
o = [page('What does each phase still cost?', f"{r10(l['to_spend'][1])} at the lean price, {r10(t['to_spend'][1])} with the design of today. {r10(l['shelves'][1])} of both waits for the support design.", g,
     (LEAN, f"Each phase shows only what it adds. {r10(l['acquired'])} is already acquired and not in the bars. Before tax and shipping, no labour except contractor work.", 'Estimates are from general knowledge: no seller was asked, nothing on site is measured.'))]
GN = {'Lifts, fridge and unloaders': 'Lifts, fridge and unloaders', 'Turnout control': 'Turnout controllers', 'Stops and safety relays': 'Emergency stops and safety relays', 'Supplies and protection': 'Power supplies and protection', 'Track power and command': 'Track power and command', 'Control': 'Computer, enclosure, order station', 'Wall openings and hatches': 'Wall openings and hatches', 'Track': 'Track and turnouts', 'Detection': 'Detectors, RFID readers and tags', 'Printing, tools and site work': 'Site work, tools and printing'}
L = [x for x in B['lines'] if not x['optional'] and x['optional'] is not None]; gm = lambda s, q, p=None: sum(x[s]['buy'][1] + x[s]['acq'] for x in L if x['group'] == q and p in (None, x['phase'])); ac = lambda q: sum(x['lean']['acq'] for x in L if x['group'] == q)
gs = sorted({x['group'] for x in L}, key=lambda q: (q.startswith('Shelves'), -gm('lean', q))); c10 = lambda v: r10(v) if v > 4 else ''
rows = [row(GN.get(q.split(' (')[0], q.split(' (')[0]) + (' (waiting for their design)' if q.startswith('Shelves') else ''), *(c10(gm('lean', q, p)) for p in PH), r10(gm('lean', q)), r10(gm('today', q)), c10(ac(q)), fill='#e9eaee' if q.startswith('Shelves') else None) for q in gs]
rows.append(row('Together', *(r10(TOT[f'lean {p}']['total'][1]) for p in PH), r10(l['total'][1]), r10(t['total'][1]), r10(l['acquired']), bold=1, fill='#f1f1f4'))
big = [q for q in gs if not q.startswith('Shelves')][:2]
o.append(page('What makes up the price?', f"Lean {r10(l['total'][1])} for all phases, acquired parts included. Without shelves and supports {r10(l['rest'][1])}.", table([(0, 400, 'Part of the layout', 'start', None), (500, 90, 'Lean, Phase 1', 'end', None), (600, 90, 'Lean, Phase 2', 'end', None), (700, 90, 'Lean, Phase 3', 'end', None), (805, 90, 'Lean, all', 'end', None), (905, 90, 'Design of today, all', 'end', None), (1000, 85, 'Acquired', 'end', GREEN)], rows, 98, fs=17, lh=20, pad=8),
     ('Acquired: already paid, and contained in the other columns. Rounded to $10, so a sum may differ by $10.', 'Most of the rest is an estimate from general knowledge. No seller was asked.')))
F['1-phases'] = o

# ================================================================ 2. shelves and supports
SN = {'shelf_m': 'Shelf, fire-retardant plywood, 250 mm (10 in) wide, with edges', 'shelf_widening_m': 'Shelf 100 mm (4 in) wider, for a second track', 'carrier_m': 'Two steel rails under the shelf', 'support_hanger': 'Hanger under a beam, with braces and anchors', 'support_hanger_wide': 'Double hanger under a beam, with anchors', 'support_cross': 'Cross rail between two beams, with anchors', 'module_joint': 'Joint between two shelf pieces', 'steel_bonding': 'Ground bonding of the steel', 'cable_support_m': 'Cable duct or clips under the shelf'}
SH = {}
for x in L:
    if x['group'].startswith('Shelves') and x['component'] != 'anchor': e = SH.setdefault(x['component'], {'q': 0, 'v': [0, 0, 0], 'b': [0, 0, 0], 'u': x['unit']}); e['q'] += x['lean']['q']; e['v'][x['phase'] - 1] += x['lean']['buy'][1]; e['b'] = [i + j for i, j in zip(e['b'], x['lean']['buy'])]
qt = lambda e, k: f"{e['q']:.0f} m ({e['q'] / .3048:.0f} ft)" if e['u'].startswith('m') else '3 phases' if k == 'steel_bonding' else f"{e['q']:.0f}"
rows = [row(SN[k], qt(e, k), *(c10(v) for v in e['v']), r10(e['b'][1]), rng(e['b'])) for k, e in sorted(SH.items(), key=lambda z: -z[1]['b'][1])]
rows.append(row('Together', '', *(r10(TOT[f'lean {p}']['shelves'][1]) for p in PH), r10(l['shelves'][1]), rng(l['shelves']), bold=1, fill='#f1f1f4'))
ban = f'<rect x="-8" y="78" width="1016" height="38" rx="4" fill="{INK}"/>' + T(8, 103, 'Design in work by the track support designer. The price follows from that design and replaces this table.', 19, 1, '#fff')
F['2-shelves'] = [page('What is in the price of the shelves and supports?', f"Steel rails, hangers and cross rails are most of the {r10(l['shelves'][1])}. All of it is an estimate for a draft.", ban + table([(0, 400, 'Part', 'start', None), (505, 120, 'Quantity', 'end', None), (595, 85, 'Phase 1', 'end', None), (685, 85, 'Phase 2', 'end', None), (775, 85, 'Phase 3', 'end', None), (860, 80, 'All', 'end', None), (1000, 135, 'Low to high', 'end', None)], rows, 146, fs=17, lh=20, pad=11),
     ('Lengths are from the map, not measured. The same figures stand in both columns, design of today and lean.', 'The concrete scan, the drill hire and the ceiling test also follow from the supports. They are priced under site work.'))]

# ================================================================ 3. layouts
def chart(p, rng_x, sx, rng_y, sy, pts, dy=0):
    X = lambda v: 80 + (v - rng_x[0]) / (rng_x[1] - rng_x[0]) * 880; Y = lambda v: 585 - (v - rng_y[0]) / (rng_y[1] - rng_y[0]) * (585 - 150); g = ''
    v = rng_x[0]
    while v <= rng_x[1] + 1: g += f'<path d="M{X(v):.1f} 150V585" stroke="#e6e7ea"/>' + T(X(v), 607, f'${v:,.0f}', 16, 0, GR, 'middle'); v += sx
    v = rng_y[0]
    while v <= rng_y[1] + 1e-6: g += f'<path d="M80 {Y(v):.1f}H960" stroke="#e6e7ea"/>' + T(70, Y(v) + 5, f'{v:.1f}', 16, 0, GR, 'end'); v += sy
    g += '<path d="M80 150V585H960" fill="none" stroke="#6c6d6f"/>' + T(80, 132, 'Average beer, minutes from order to delivery. Lower is faster', 17, 0, GR) + T(960, 630, 'Total price, lean, preceding phases included', 17, 0, GR, 'end')
    LP = {x['name']: x for x in B['layouts'] if x['phase'] == p}; lab = ''
    for n, (short, dx, dyy, an, kind) in pts.items():
        x = LP[n]; m, q, ow = x['time']['mean'], x['lean']['total'][1], x['lean'].get('own'); px, py = X(q), Y(m); hollow = not x['time']['laps'] or max(x['time']['laps']) < .5; c = {'rec': GREEN, 'drawn': INK}.get(kind, BLUE)
        assert 80 <= px <= 985 and 150 <= py <= 585, (n, q, m)
        if ow: g += f'<path d="M{px:.1f} {py:.1f}H{X(q + ow):.1f}m0 -6v12" stroke="{c}" stroke-width="2" fill="none"/>'
        lx, ly = px + dx, py + dyy
        if abs(dx) + abs(dyy) > 45: g += f'<path d="M{px:.1f} {py:.1f}L{lx + (0 if an == "middle" else -5 if an == "start" else 5):.1f} {ly + (8 if dyy < 0 and an == "middle" else -16 if an == "middle" else -5):.1f}" stroke="{GR}" stroke-width="1"/>'
        g += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="9" fill="#fff" stroke="#fff" stroke-width="4"/><circle cx="{px:.1f}" cy="{py:.1f}" r="8" fill="{"#fff" if hollow else c}" stroke="{c}" stroke-width="3"/>'
        s2 = f"{r10(q)}{' to ' + r10(q + ow) if ow else ''}, {m:.1f} min"; up = 20 if an == 'middle' and dyy < 0 else 0
        lab += T(lx, ly - up, short, 17, 1, INK, an) + T(lx, ly + 20 - up, s2, 16, 0, INK, an)
        if kind == 'rec': lab += T(lx, ly + 40 - up, 'Recommended', 16, 1, GREEN, an)
    return g + lab
KEY = 'Full circle: the long trains pass the wellness room. Open circle: hardly or never. Line to the right: price if the cut-off needs a shelf of its own.'
SIM = f"Beer times: simulated with single orders and {B['stop']} s stops. Prices: mostly estimates; the difference between two layouts is surer than the total."
SEC = {(x['phase'], x['what']): x for x in B['seconds']}; ps = lambda p, w, k='per_second': f"${SEC[p, w][k]:.0f}"; sc = lambda p, w: f"{SEC[p, w]['seconds']:.0f} s"
D1, D2, D3 = 'As drawn', 'As drawn, with the siding at C', 'Without the siding at C'
CO, TB = 'Long cut-off, without the siding at C', 'Short leg beside the wellness room, without the siding at C'
o = [page('Which layout for Phase 1?', f"As drawn, with the passing track at A. It makes the beer {sc(1, 'Passing track at A')} faster: approximately {ps(1, 'Passing track at A')} for each second.",
      chart(1, (20000, 21600), 400, (2.6, 3.6), .2, {D1: ('As drawn, with the passing track at A', -20, -14, 'end', 'rec'), 'Without the passing track at A': ('Without the passing track at A', 20, -4, 'start', '')}),
      ('The track at A also gives more laps, 16 in place of 10 per hour, and Phase 3 needs it.', SIM, 'All trains the same way round. The freight train now runs against the beer train; that is not yet simulated for both layouts.')),
     page('Which layout for Phase 2?', f"Without the siding at C: it buys no time. The next faster beer costs {ps(2, CO)} to {ps(2, CO, 'own')} for each second.",
      chart(2, (28000, 33000), 1000, (2.0, 4.0), .5, {D3: ('Without the siding at C', -30, 34, 'end', 'rec'), D2: ('As drawn, with the siding at C', 22, -48, 'start', 'drawn'), 'Without C and without the passing track at A': ('Without C and without the passing track at A', 22, -4, 'start', ''), 'Without C, with a short leg beside the wellness room': ('Without C, with a short leg', 110, 4, 'start', ''), 'Without C, with the long cut-off': ('Without C, with the long cut-off', -30, 60, 'middle', ''), 'As drawn, with a kitchen south siding': ('With a kitchen south siding', 22, -8, 'start', ''), 'Loading at Creston, unloading at Nelson': ('Loading at Creston, unloading at Nelson', -20, 4, 'end', '')}),
      (KEY, 'Creston and Nelson: other places, so other people get the faster beer. If C becomes an unloading place, its siding has to stay.', SIM)),
     page('Which layout for Phase 3?', f"Without the siding at C. The south office siding stays: {sc(3, 'South office siding')} faster, {ps(3, 'South office siding')} for each second. No other piece priced here makes the beer measurably faster.",
      chart(3, (46000, 56000), 2000, (1.0, 3.0), .5, {D3: ('Without the siding at C', -22, 4, 'end', 'rec'), D2: ('As drawn, with the siding at C', -10, -70, 'middle', 'drawn'), 'Without C and without the south office siding': ('Without C and without the south office siding', 22, -4, 'start', ''), 'As drawn, with a short leg at the offices': ('Short leg at the offices', 60, -120, 'start', ''), 'As drawn, with a short leg beside the wellness room': ('Short leg beside the wellness room', -10, 60, 'end', ''), 'Without C, with a kitchen south siding and the long cut-off': ('Without C, south siding and cut-off', 70, 92, 'start', ''), 'As drawn, with the whole New track proposal': ('Whole New track proposal', 0, -44, 'middle', '')}),
      (KEY, 'The long trains rest in turn: one runs, the other stands. If they must never rest, the siding at C is worth keeping.', SIM))]
def pl(p, names):
    out = []; W = {(x['phase'], x['load'], x['un']): x for x in B['layouts'] if x['kind'] == 'places' or x['name'].startswith('As drawn, with the siding at C')}
    for lo, un, n, d in names:
        x = W[p, lo, un]; q = x['time']; df = x['lean']['diff']; out.append(row(n, f'Phase {p}', 'as drawn' if (lo, un) == ('A', 'b' if p == 2 else 'bd') else 'same' if abs(df) < 5 else ('+' if df > 0 else '') + r10(df), f"{q['mean']:.1f} min", f"{int(q['free'] + .5)} %", ' / '.join(f'{v:.1f}' for v in q['laps']), d, b0=1, fill='#f1f1f4' if (lo, un) == ('A', 'b' if p == 2 else 'bd') else None))
    return out
rows = pl(2, [('A', 'b', 'A to B', 'The cheapest with one lift place'), ('A', 'bc', 'A to B and C', 'C is far from everywhere, needs longer track'), ('Creston', 'n', 'Creston to Nelson', 'Fastest for the money; B is no longer served'), ('both', 'b', 'A and Creston to B', 'Second fridge and lift')]) + pl(3, [('A', 'bd', 'A to B and D', 'A loaded can waits at D'), ('A', 'b', 'A to B', 'No beer at the offices'), ('A', 'bdn', 'A to B, D and Nelson', 'One more set of machines'), ('A', 'bcdn', 'A to B, C, D and Nelson', 'Two more sets of machines'), ('Creston', 'n', 'Creston to Nelson', 'One place only')])
pc = {x['option']: x for x in B['pieces']}
o.append(page('What do other loading and unloading places cost?', f"Approximately {r10(pc['unload_C']['lean'][1])} for each unloading place, {r10(pc['load_creston_extra']['lean'][1])} for a second loading place.", table([(0, 235, 'From, to', 'start', None), (245, 80, 'Phase', 'start', None), (430, 105, 'Price against drawn', 'end', None), (520, 80, 'Average beer', 'end', None), (610, 80, 'Never wait', 'end', None), (715, 90, 'Full laps per hour', 'end', None), (740, 260, 'Note', 'start', None)], rows, 106, fs=17, lh=20, pad=8),
      ('Lean prices, needed sidings included. Where machines move to another place, their longer cables are not priced.', 'Never wait: not held behind a long train. Full laps: freight / passenger train. Each place serves other people.', SIM)))
F['3-layouts'] = o

# ================================================================ 4. decisions
SH4 = {'beams': ('Tested light beams in place of light curtains at the wall hatches', 'A finger or flat hand is no longer seen, only a fist or an arm', 'Owners, after a second safety check'), 'scan': ('One concrete scan for all phases', 'Layout and every drill hole fixed before Phase 1 is constructed', 'Owners, support designer, second engineer'), 'module': ('One safety relay module for each station', 'One failed module stops both machines of the station', 'Owners, after a second safety check'), 'guard': ('Lift guards with plywood sides, clear front', 'Plywood sides are enough', 'Lift designer'),
       'outlet': ('Fridge on the circuit of the trains', 'The fridge can stop the trains. The project reviews advise against it', 'Owners'), 'memory': ('Main computer with 8 GB of memory, not 16 GB', 'Measured use shows that 8 GB is enough', 'Owners'), 'borrow': ('Force gauge and bench supply borrowed', 'The firm has both', 'Owners'), 'spool': ('Paid printing filament used first', 'Approximately 3 kg (6.6 lb) is left', 'Owners: weigh the spools'), 'fridgeparts': ('Paid fridge parts used', 'The parts fit the dispenser', 'Lift designer'), 'late': ('Four turnout controllers bought later', 'Two controllers can read all detectors of Phase 1', 'Control designer')}
S = B['savings']; rows = [row(SH4[x['id']][0], SH4[x['id']][1], r10(x['all']) if x['id'] != 'late' else f"{r10(x['save'][0])} later", SH4[x['id']][2], b0=1) for x in S]
rows.append(row('Together', '', r10(t['total'][1] - l['total'][1]), '', bold=1, fill='#f1f1f4')); sfe = sum(x['all'] for x in S if x['id'] in ('beams', 'module'))
o = [page('What has to be decided to reach the lean price?', f"Ten conditions, together {r10(t['total'][1] - l['total'][1])}. None is certain today. {r10(sfe)} needs a second safety check first.", table([(0, 345, 'Change', 'start', None), (365, 330, 'What has to be accepted or confirmed', 'start', None), (785, 85, 'Saves', 'end', None), (805, 195, 'Who settles it', 'start', None)], rows, 98, fs=17, lh=20, pad=8),
      ('Without a yes, the line returns to the price of the design of today. The later controllers save nothing: the money moves to Phase 3, plus $10 for lamps.', 'Light curtain: a sheet of light beams that stops the panel. Safety relay module: built to fail with its contacts open.'))]
C = {c['choice']: [float(c[k]) for k in ('low', 'middle', 'high')] for c in B['choices']}; cc = lambda n: next(v for k, v in C.items() if k.startswith(n)); hb = cc('Hatch panels: motors with tested'); d0 = pc['unload_D_out']['lean']
rows = [row(n, r10(v[1]), rng(v), w, b0=1) for n, v, w in (('No hatch panels for now, framed openings only', hb, 'The two wall openings stay open. The panels can be added later'), ('No unloading place D at the offices', d0, 'Beers are collected at B, not at the offices'), ('No passenger train PASS-01', cc('PASS-01 with all'), 'One train fewer to look at. It carries no beer'), ('Fridge at A left for later', cc('Fridge at A'), 'Cans are placed on the lift by hand'), ('No further box cars', cc('18 more'), 'A freight train of 6 cars in place of 20. It carries no beer'), ('No barrier arms', cc('Barrier arms'), 'No visible sign of the closed track. The de-energized rails are the real barrier'))]
sd = next(x for x in B['pieces'] if x['option'] == 'no_siding_C')['lean']; rows.insert(4, row('No siding at C', r10(sd[1]), rng(sd), 'No measurable loss for the beer, if C does not become an unloading place', b0=1))
o.append(page('What else would lower the price?', 'Only a smaller scope. Each of these is contained in the lean price.', table([(0, 350, 'Left out', 'start', None), (445, 80, 'Saves', 'end', None), (600, 140, 'Low to high', 'end', None), (630, 370, 'What is given up', 'start', None)], rows, 106, fs=18, lh=22, pad=14),
      ('Middle figures at lean prices, mostly estimates. Hatches with motors, barrier arms and the 20-car train are decisions already taken.', 'The figures overlap a little: place D contains two of the six barrier arms.')))
F['4-decisions'] = o

for f, P in F.items(): io.open(f'{D}/{f}.html', 'w', encoding='utf-8', newline='\n').write('<!-- DRAFT, not part of the report. Made by layout-study/cost-lean/pages/draw.py -->\n' + ''.join(s for _, s in P))
bad = re.findall(r'[\u2013\u2014!]|\babout\b|cupboard|D-\d{2,}|electrician', re.sub(r'<!--|-->', '', ''.join(s for P in F.values() for _, s in P))); print({f: len(P) for f, P in F.items()}, 'words to check:', [b for b in bad if b != 'D-DIN'])
if 'png' in sys.argv:
    s = src[src.index("    PS = "):]; s = '\n'.join(q[4:] if q.startswith('    ') else q for q in s.split('\n')).replace('zz-cost-', 'zz-lean-'); exec(s)
