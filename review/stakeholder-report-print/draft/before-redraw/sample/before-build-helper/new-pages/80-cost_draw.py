"""80-cost_draw.py: draws the cost pages (80-cost.html) and the parts list (91-parts-list.html) from the cost book. One question per page.
python -I 80-cost_draw.py    writes both files here and in ../chapters.
Three groups only: acquired (paid), price in the project records (still to buy), price not known yet. An estimate in the cost book counts as "not known yet",
except cables and small wiring parts, which the owners accept as estimates: shown apart, metres times price per metre.
All amounts come from layout-study/cost-book/cost-book.csv, cost-book-sidings.csv and cost-book.json (what was paid); nothing is typed in here except the words."""
import csv, io, json, os, re
D = os.path.dirname(os.path.abspath(__file__)); CB = os.path.normpath(D + '/../../../layout-study/cost-book') + '/'
GREEN, BLUE, INK, GR, LINE, AMB = '#12863c', '#0000dd', '#2f3034', '#6c6d6f', '#d4d5d9', '#8a4b00'
FONT = "D-DIN,Bahnschrift,'Segoe UI',sans-serif"; PH = (1, 2, 3)
rd = lambda f: list(csv.DictReader(io.open(CB + f, encoding='utf-8-sig'))); fl = lambda s: float(s or 0)
esc = lambda s: str(s).replace('&', '&amp;').replace('<', '&lt;')
def T(x, y, s, fs=18, b=0, c=INK, a='start'): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{600 if b else 400}" fill="{c}" text-anchor="{a}">{esc(s)}</text>\n'
def ML(x, y, L, fs=18, b=0, c=INK, a='start', lh=21): return ''.join(T(x, y + lh * i, t, fs, b, c, a) for i, t in enumerate(L))
def wrap(s, w, fs, b=0):
    n = w / (fs * (.45 if b else .43)); out = ['']
    for part in str(s).split('|'):
        for x in part.split(' '):
            if out[-1] and len(out[-1]) + 1 + len(x) > n: out.append(x)
            else: out[-1] += (' ' if out[-1] else '') + x
        out.append('')
    return [x for x in out if x]
r10 = lambda v: f'${int(v / 10 + .5) * 10:,}'
money = lambda v: '' if abs(v) < .005 else f'${v - 1e-6:,.0f}' if v >= 1 else '$1'
ft = lambda m: f'{m:g} m ({m / .3048:.0f} ft)'
def whole(v):                                                     # whole dollars whose sum is the rounded sum
    f = [int(x) for x in v]; n = round(sum(v)) - sum(f)
    for i in sorted(range(len(v)), key=lambda i: f[i] - v[i])[:n]: f[i] += 1
    return f
def page(q, ans, body, foot=()):
    n = len(foot)
    return f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="{FONT}" fill="{INK}"><title>{esc(q)}</title>\n<rect width="1000" height="715" fill="#fff"/>\n' + T(0, 26, q.upper(), 26, 0, GR) + ML(0, 60, wrap(ans, 1000, 20, 1), 20, 1, lh=25) + body + ''.join(T(0, 704 - 21 * (n - 1 - i), s, 16, 0, GR) for i, s in enumerate(foot)) + '</svg></section>\n'
W = {'Acquired': (82, GREEN), 'Price in the records': (150, BLUE), 'Not known yet': (114, AMB)}
def chip(x, y, word, a='end', fs=15):
    w, c = W[word]; X = x - w if a == 'end' else x; open_ = word == 'Not known yet'
    return f'<rect x="{X:.1f}" y="{y - 17:.1f}" width="{w}" height="23" rx="4" fill="{"#fff" if open_ else c}" stroke="{c}" stroke-width="1.8"/>' + T(X + w / 2, y, word, fs, 1, c if open_ else '#fff', 'middle')
def table(cols, rows, y, fs=17, lh=20, pad=9, hfs=16):
    """cols: (x, width, title or chip word, anchor, colour). rows: dict(cells, bold, fill, b0, colours)."""
    hd = [t if t in W else wrap(t, w, hfs) for x, w, t, a, c in cols]; n = max([len(h) for h in hd if isinstance(h, list)] + [1]); o = ''
    for (x, w, t, a, c), h in zip(cols, hd): o += chip(x, y + 19 * (n - 1), h, a) if isinstance(h, str) else ML(x, y + 19 * (n - len(h)), h, hfs, 0, GR, a, 19)
    y += 19 * (n - 1) + 10
    for r in rows:
        L = [wrap(v, w, fs, r.get('bold') or (i == 0 and r.get('b0'))) for i, (v, (x, w, *_)) in enumerate(zip(r['cells'], cols))]; h = max([len(l) for l in L] + [1]) * lh + 2 * pad - 4
        if r.get('fill'): o += f'<rect x="-8" y="{y:.1f}" width="1016" height="{h:.1f}" fill="{r["fill"]}"/>'
        o += f'<path d="M0 {y:.1f}H1000" stroke="{LINE}"/>'
        for i, (l, (x, w, t, a, c)) in enumerate(zip(L, cols)): o += ML(x, y + pad + lh * .62, l, fs, r.get('bold') or (i == 0 and r.get('b0')), (r.get('colours') or {}).get(i) or c or INK, a, lh)
        y += h
    assert y < 664, ('table too long', y); table.end = y; return o + f'<path d="M0 {y:.1f}H1000" stroke="{LINE}"/>'
row = lambda *c, **k: dict(cells=c, **k)

# ---------------------------------------------------------------- the cost book, put into the three groups
WIRE = ('Track feeder, pair', 'Occupancy detector: lead', 'DCC tap: two', 'Plugs, crimps')            # small wiring parts, allowed as estimates
SUPP, LIFTD, OPEN = 'support and hatch designer', 'lift designer', 'open'
B = []
for r in rd('cost-book.csv'):
    x = dict(p=int(r['phase']), g=r['group'].split(' (')[0], n=r['component'], u=r['unit'], q=fl(r['quantity']), looks=not r['in the total'].startswith('yes'), acq=fl(r['acquired money (CAD)']), aq=fl(r['acquired quantity']), st=r['acquired state'], up=fl(r['unit price middle']), buy=fl(r['left to buy middle (CAD)']))
    if not x['q'] or x['n'].startswith('Anchor in'): continue                                          # anchors are part of the supports
    k = r['class of the unit price'] == 'KNOWN PRICE'
    x['c'] = 'acq' if r['class'] == 'ACQUIRED' else 'hand' if r['class'].startswith('IN HAND') else 'rec' if k else 'cable' if x['g'] == 'Cables' or x['n'].startswith(WIRE) else 'open'
    x['who'] = SUPP if x['g'] in ('Shelves and supports', 'Wall openings and hatches') else LIFTD if x['g'] == 'Lifts, fridge and unloaders' or x['n'].startswith('Order station') else OPEN
    B.append(x)
S = lambda c, p=None, f=lambda x: 1: sum((x['acq'] if c == 'acq' else x['buy']) for x in B if x['c'] == c and not x['looks'] and (p is None or x['p'] == p) and f(x))
ACQ, REC, CAB = ({p: S(c, p) for p in PH} for c in ('acq', 'rec', 'cable'))
assert [r10(ACQ[p]) for p in PH] == ['$2,650', '$460', '$100'] and [r10(REC[p]) for p in PH] == ['$3,230', '$2,600', '$3,050'], (ACQ, REC)
print('acquired', ACQ, 'records', REC, 'cables, estimate', CAB)
MAP = 'As drawn: the layout map, version 42 of 2026-12-25. The layout is not chosen; other options change these numbers.'
O = []

# ---------------------------------------------------------------- 1, 2 acquired
AL = [('Locomotives: 2 for the beer trains, 2 for the freight train', ('Locomotive for',), ''), ('Flat cars that carry the can', ('Flat car',), ''), ('Box cars for the freight train', ('Box car',), ''), ('Decoders for two locomotives, with small parts', ('Two decoders',), 'lot'), ('Flexible track', ('Flex track',), 'm'), ('Turnouts (track switches), large', ('Large turnout',), ''),
      ('Command stations, which power and control the track', ('Command station',), ''), ('USB isolators, which keep faults away from the computer, with leads', ('USB isolator, ', 'USB isolator: lead'), 'iso'), ('Tag readers, which identify a train', ('Tag reader (',), ''), ('Tags, one under each car or locomotive', ('Tag, 25',), ''), ('Train detectors (BD20)', ('Occupancy detector (BD20)',), ''),
      ('Servos and position switches', ('Turnout controller: servo', 'Turnout controller: position', 'Barrier arm electronics: position', 'Servo for an arm'), 'sw'), ('Motor shield, a second track output for a reversing section', ('Motor shield',), ''), ('Steel wire, buffer stop, multimeter and wire cutter', ('Steel wire', 'Buffer stop', 'Multimeter'), 'lot')]
rows = []; used = set()
for n, pre, kind in AL:
    X = [x for x in B if x['n'].startswith(pre)]; A = [x for x in X if x['c'] == 'acq']; st = {x['st'] for x in A}; assert len(st) == 1, (n, st); used |= {id(x) for x in A}
    if kind == 'iso': X = [x for x in X if 'lead' not in x['n']]
    a, q = sum(x['aq'] for x in X), sum(x['q'] for x in X)
    if kind == 'sw': f = lambda k, w: sum(x[k] for x in X if ('switch' in x['n']) == w); more = sum(x['q'] for x in B if x['n'].startswith('Position switch')); a, q = f"{f('aq', 0):g} and {f('aq', 1):g}", f"{f('q', 0):g} and {f('q', 1) + more:g}"
    elif kind == 'lot': a = q = '2' if n.startswith('Dec') else ''
    elif kind == 'm': a, q = f'{a:.1f} m ({a / .3048:.0f} ft)', f'{q:.0f} m ({q / .3048:.0f} ft)'
    else:
        if n.startswith('Loc'): q = sum(x['q'] for x in B if x['n'].startswith('Locomotive'))
        if n.startswith('Box'): q = 20                                                                    # 24 with the packs of six, 20 in the train
        a, q = f'{a:g}', f'{q:g}'
    rows.append(row(n, a, q, sum(x['acq'] for x in A), st.pop()))
assert not [x['n'] for x in B if x['c'] == 'acq' and id(x) not in used]
for r, v in zip(rows, whole([r['cells'][3] for r in rows])): c = list(r['cells']); c[3] = f'${v:,}'; r['cells'] = c
tot = sum(ACQ.values()); rows.append(row('Together', '', '', f'${tot:,.0f}', '', bold=1, fill='#f1f1f4')); ordd = S('acq', f=lambda x: x['st'] == 'ordered')
O.append(page('What has already been acquired?', f'Parts for {r10(tot)}: mostly trains, track and turnouts. No turnout controller, computer or fridge yet.',
    table([(0, 500, 'Part', 'start', None), (640, 130, 'Acquired', 'end', GREEN), (775, 125, 'Needed as drawn, all phases', 'end', None), (875, 80, 'Paid', 'end', None), (910, 90, 'State', 'start', None)], rows, 90, pad=8),
    (f'Acquired: paid, from receipts and orders. ${ordd:,.0f} of it is ordered and not yet delivered. An approval to buy is not counted.', 'Where one receipt covers several parts, its amount is divided among them.', 'As drawn: the layout map, version 42 of 2026-12-25. The layout is not chosen.')))
J = json.load(io.open(CB + 'cost-book.json', encoding='utf-8'))['paid']; by = {}
for u in J['not_counted']: by[u['kind']] = by.get(u['kind'], 0) + u['paid']
by['spare'] += J['spare_parts']; assert abs(sum(by.values()) + tot - J['total']) < .05
KW = [('destroyed', 'Destroyed in the fault of December 2026', 'First main computer, first command station'), ('unclear', 'Contents or use not recorded', 'Fridge controls and hardware, some rolling stock, a power cord, infrared sensors'), ('spare', 'Spare, or not needed in the layout', 'Servo controller, a flat car, a clock module, a USB cable, 3 buffer stops, 7 tags'), ('lots', 'Material, quantity left not recorded', 'Printing filament, solder, wire, rail joiners, glue, connectors')]
v = whole([tot] + [by[k] for k, *_ in KW])
O.append(page('What else has been paid for?', f'{r10(J["total"] - tot)} of the ${J["total"]:,.2f} paid to date is for things that do not reduce what is still to buy.',
    table([(0, 370, 'Group', 'start', None), (390, 470, 'Contents', 'start', None), (1000, 100, 'Paid', 'end', None)], [row('Parts of the layout', 'See the page before', f'${v[0]:,}', b0=1)] + [row(b, c, f'${m:,}', b0=1) for (k, b, c), m in zip(KW, v[1:])] + [row('Paid to date', '', f'${J["total"]:,.2f}', bold=1, fill='#f1f1f4')], 112, fs=20, lh=25, pad=17, hfs=17),
    ('Source: receipts and orders in the expense record. Materials may cover some of the parts still to buy; a count of what is in hand settles it.', 'Preliminary amounts: the isolator order (shipping, duty and tax missing), the third pack of tag readers, the currency of the tag order.')))

# ---------------------------------------------------------------- 3 prices per phase
k = 640 / max(ACQ[p] + REC[p] for p in PH); g = ''; y = 128
NOT = {1: ('Shelves, supports, hatches, fridge, lifts, unloader, safety relays,', 'control enclosure, 24 V supplies, small parts, site work'), 2: ('Shelves, supports, one wall opening, safety relays, small parts, site work',), 3: ('Shelves, supports, lift and unloader at D, safety relays, 24 V supplies,', '13 of 16 passenger cars, small parts, site work')}
NAME = {1: 'loop through the wellness room, with fridge and lifts', 2: 'loop around the kitchen', 3: 'line past the offices, with a lift at D'}
for p in PH:
    g += T(0, y, f'Phase {p}', 24, 1) + T(98, y, NAME[p], 18, 0, GR); x = 0
    for m, c in ((ACQ[p], GREEN), (REC[p], BLUE)): g += f'<rect x="{x:.1f}" y="{y + 13}" width="{m * k:.1f}" height="34" fill="{c}" stroke="#fff"/>'; x += m * k
    g += chip(0, y + 74, 'Acquired', 'start') + T(92, y + 75, r10(ACQ[p]), 20, 1) + chip(210, y + 74, 'Price in the records', 'start') + T(370, y + 75, r10(REC[p]) + ' still to buy', 20, 1) + T(1000, y + 75, f'cables and small wiring, estimated: {r10(CAB[p])}', 18, 0, GR, 'end')
    g += chip(0, y + 105, 'Not known yet', 'start') + ML(124, y + 106, NOT[p], 18, 0, INK, lh=22); y += 180
O.append(page('What has a price, for each phase?', f'To buy at recorded prices: {r10(REC[1])} in Phase 1, {r10(REC[2])} in Phase 2, {r10(REC[3])} in Phase 3. More has no price yet.', g,
    ('Price in the records: from quotes, lists or shop pages, not confirmed since. Where two prices are on record, the middle. Before tax and shipping.', 'Each phase shows only what it adds. ' + MAP)))

# ---------------------------------------------------------------- 4 what the recorded prices contain
GP = [('Turnout controllers, with servos and 12 V supplies', lambda x: x['g'] == 'Turnout control' or x['n'].startswith('12 V supply')), ('Track and turnouts', lambda x: x['g'] == 'Track'), ('Trains: wheel resistors, 18 box cars, a locomotive, 3 passenger cars', lambda x: x['g'] == 'Trains'), ('Main computer with network adapter and small parts', lambda x: x['g'] == 'Control'),
      ('Lifts and unloaders: priced mechanical and control parts', lambda x: x['g'] == 'Lifts, fridge and unloaders'), ('Hatch controllers', lambda x: x['g'] == 'Wall openings and hatches'), ('Train detectors and tag readers', lambda x: x['g'] == 'Detection'), ('GFCI protection and one USB isolator', lambda x: x['n'].startswith(('GFCI', 'USB'))),
      ('Barrier arms: priced electronic parts', lambda x: x['g'] == 'Barrier arms'), ('Label maker and crimp tool', lambda x: x['g'].startswith('Printing'))]
M = [[S('rec', p, f) for p in PH] for _, f in GP]; assert all(abs(sum(m[i] for m in M) - REC[p]) < .01 for i, p in enumerate(PH)), M
C = [whole([m[i] for m in M]) for i in range(3)]; order = sorted(range(len(GP)), key=lambda j: -sum(M[j]))
rows = [row(GP[j][0], *(f'${C[i][j]:,}' if C[i][j] else '' for i in range(3))) for j in order] + [row('Together, without the parts not known yet', *(f'${sum(c):,}' for c in C), bold=1, fill='#f1f1f4')]
lk = [sum(x['buy'] for x in B if x['c'] == 'rec' and x['looks'] and x['p'] == p) for p in PH]
O.append(page('Which parts have a price in the records?', 'Turnout controllers in every phase, the computer in Phase 1, box cars in Phase 2, track in Phase 3.',
    table([(0, 540, 'Still to buy, price in the records', 'start', None), (690, 120, 'Phase 1', 'end', BLUE), (845, 120, 'Phase 2', 'end', BLUE), (1000, 120, 'Phase 3', 'end', BLUE)], rows, 112, fs=18, lh=22, pad=12),
    ('GFCI protection: switches off when a small current leaks to ground. Detailed list: see Parts List by Phase.', f'Not in the sums, for looks only: clocks for the street lamps, ${lk[0]:,.0f}, ${lk[1]:,.0f} and ${lk[2]:,.0f}. The other pages round to $10.')))

# ---------------------------------------------------------------- 5 no price yet
D26 = 'Saturday 26 December'
NO = [('Shelves, steel rails, hung supports, cable clips', SUPP, D26, lambda x: x['g'] == 'Shelves and supports'), ('Wall openings and hatches: panels, drives, light curtains', SUPP, D26, lambda x: x['g'] == 'Wall openings and hatches'), ('Fridge with dispenser, loading lift, wall lifts, unloaders, guards', LIFTD, D26, lambda x: x['g'] == 'Lifts, fridge and unloaders'), ('Order station: case, mounting, supply', LIFTD, D26, lambda x: x['n'].startswith('Order st')),
      ('Emergency stop buttons and safety relays', OPEN, '', lambda x: x['g'] == 'Stops and safety relays'), ('Barrier arms: arms, warning lamps, timer', OPEN, '', lambda x: x['g'] == 'Barrier arms'), ('Control enclosure, 24 V supplies, fuses, alarm, 120 V receptacle', OPEN, '', lambda x: x['g'] in ('Supplies and protection', 'Track power and command') or x['n'].startswith(('Control encl', 'Call card', 'Hut 0', 'Adapter for'))),
      ('Turnout controllers: boxes, signals and small parts', OPEN, '', lambda x: x['g'] in ('Turnout control', 'Signals', 'Detection')), ('Track: joiners, cork, glue', OPEN, '', lambda x: x['g'] == 'Track'), ('Passenger cars: 13 of 16', OPEN, '', lambda x: x['n'].startswith('Passenger')), ('Computer leads, printing filament, tools', OPEN, '', lambda x: x['n'].startswith(('Computer', 'Network', 'Printing', 'Label', 'Crimp', 'Programmer', 'Force gauge', 'Can cradle'))), ('Site work: ceiling material test, concrete scan, platform rental', OPEN, '', lambda x: x['n'].startswith(('Asbestos', 'Concrete', 'Hire')))]
U = [x for x in B if x['c'] == 'open' and not x['looks']]; rows = []
for x in U: h = [n for n, w, d, f in NO if f(x)]; assert len(h) == 1, (x['n'], h); assert x['who'] == next(w for n, w, d, f in NO if f(x)), x['n']
for n, w, d, f in NO: ph = sorted({x['p'] for x in U if f(x)}); rows.append(row(n, ', '.join(map(str, ph)), w, d, b0=1, colours={2: AMB} if w == OPEN else {2: GREEN}))
O.append(page('What has no price yet, and who prices it?', 'Two designers have been asked for prices by Saturday 26 December. The other parts are open.',
    table([(0, 500, 'Not known yet', 'start', None), (505, 70, 'Phase', 'start', None), (575, 215, 'Who prices it', 'start', None), (800, 200, 'Asked, due', 'start', None)], rows, 112, fs=17, lh=20, pad=11),
    ('Safety relay: built to fail with its contacts open. Light curtain: a sheet of light beams that stops the hatch.', 'No figure is given for these parts. Quantities: see Parts List by Phase.')))

# ---------------------------------------------------------------- 6 cables
CN = [('Track bus', 'Track supply (bus), 2 x 2.1 mm² (14 AWG)'), ('Detected', 'Supply of each block, 2 x 1.3 mm² (16 AWG)'), ('24 V machine', 'Machines, 24 V, 1.3 or 2.1 mm² (16 or 14 AWG)'), ('12 V feed, 2 x 0.82', 'Turnout controllers, 12 V, 2 x 0.82 mm² (18 AWG)'), ('12 V feed to', 'The same to the offices, 2 x 1.3 mm² (16 AWG)'), ('DCC tap, 2', 'Track signal to each controller, 0.33 mm² (22 AWG)'), ('Stop, reset', 'Stop, reset and motor, 0.33 mm² (22 AWG)'), ('Sensor and', 'Sensors and control, 0.20 mm² (24 AWG)'), ('Reader cable', 'Tag readers, shielded, 0.20 mm² (24 AWG)'), ('Signal and lamp', 'Signals and lamps, 0.05 to 0.13 mm² (30 to 26 AWG)'), ('Brake, magnet', 'Brakes, magnets, lamps, 0.52 mm² (20 AWG)'), ('Network cable', 'Network cable (Cat5e) with plugs'), ('Lift cable', 'Lift cable (Cat5e) with screw plugs')]
WN = [('Track feeder', 'Track feed wire, pair'), ('Occupancy detector: lead', 'Lead and test wire of a train detector'), ('DCC tap: two', 'Resistors and fuse at each track signal cable'), ('Plugs', 'Plugs, crimps, sleeves, labels')]
K = [x for x in B if x['c'] == 'cable']; assert all(any(x['n'].startswith(a) for a, _ in CN + WN) for x in K)
def crow(a, n, m):
    X = {x['p']: x for x in K if x['n'].startswith(a)}; u = next(iter(X.values()))['up']; c = [n, f'${u:.2f} (${u * .3048:.2f})' if m else f'${u:.2f} a lot' if a == 'Plugs' else f'${u:.2f} each']
    for p in PH: c += [(f"{X[p]['q']:.0f} m ({X[p]['q'] / .3048:.0f} ft)" if m else f"{X[p]['q']:g}"), f"${X[p]['buy']:.0f}"] if p in X else ['', '']
    return row(*c)
cs, ws = [S('cable', p, lambda x: x['g'] == 'Cables' and not x['n'].startswith('Plugs')) for p in PH], [S('cable', p, lambda x: x['g'] != 'Cables' or x['n'].startswith('Plugs')) for p in PH]
sm = lambda n, v: row(n, '', *sum((['', f'${a:,.0f}'] for a in v), []), bold=1, fill='#f1f1f4')
O.append(page('What do the cables cost?', f'Estimated {r10(CAB[1])}, {r10(CAB[2])} and {r10(CAB[3])} for Phases 1, 2 and 3: metres times an assumed price per metre.',
    table([(0, 372, 'Cable', 'start', None), (475, 100, 'Per metre (per foot)', 'end', None), *sum(([(a, 110, f'Phase {p}', 'end', None), (a + 53, 48, 'Cost', 'end', None)] for p, a in zip(PH, (592, 766, 942))), [])], [crow(a, n, 1) for a, n in CN] + [sm('Cables together', cs)] + [crow(a, n, 0) for a, n in WN] + [sm('Small wiring parts together', ws)], 90, fs=16, lh=17, pad=6, hfs=15),
    ('Metres: from the layout map and the wire lists, not measured on site. No price per metre is on record: assumed values.', 'An estimate, accepted by the owners for cables and small wiring parts only, and in no other sum of this report.')))

# ---------------------------------------------------------------- 7 one siding
Q = [x for x in rd('cost-book-sidings.csv') if x['siding'] == 'Siding at C' and x['in the price'] == 'yes']; kn = lambda *a: sum(fl(x['known price part']) for x in Q if x['component'].startswith(a)); qt = lambda a: next(fl(x['quantity']) for x in Q if x['component'].startswith(a))
rd_, buy = kn('Tag reader'), kn(''); buy -= rd_
R_ = [('2 turnouts', kn('Large turnout'), ''), ('2 turnout controllers, with servos and switches', kn('Turnout controller') , 'circuit board, relays, fuses, plugs'), ('1 power supply, 12 V', kn('12 V supply'), 'cord, adapter, 2 fuses'), (f"Track, {qt('Flex'):g} m ({qt('Flex') / .3048:.0f} ft)", kn('Flex track'), 'joiners, cork, glue'), ('1 train detector', kn('Occupancy'), ''), ('1 tag reader', 0, 'cover'), ('2 controller boxes, 6 signal masts, 1 block light', 0, 'all of it'), ('Shelf 100 mm (4 in) wider', 0, 'all of it: support and hatch designer')]
assert abs(sum(v for _, v, _ in R_) - buy) < .01 and round(buy) == 501 and round(rd_) == 9
rows = [row(n, f'${rd_:.0f}' if 'tag reader' in n else '', f'${m}' if m else '', z) for (n, _, z), m in zip(R_, whole([v for _, v, _ in R_]))] + [row('Together, without the parts not known yet', f'${rd_:.0f}', f'${buy:.0f}', '', bold=1, fill='#f1f1f4')]
cab = [x for x in Q if fl(x['estimate part']) and x['unit'] == 'm' and x['component'].startswith(tuple(a for a, _ in CN))]; cm, cc = sum(fl(x['quantity']) for x in cab), sum(fl(x['estimate part']) for x in cab)
O.append(page('What does one siding cost? Example: siding at C', f'${rd_:.0f} is acquired and ${buy:.0f} is still to buy at prices in the records. Boxes, cables and small parts are extra.',
    table([(0, 440, 'Part', 'start', None), (530, 82, 'Acquired', 'end', GREEN), (700, 150, 'Price in the records', 'end', BLUE), (740, 260, 'Not known yet', 'start', AMB)], rows, 116, fs=18, lh=22, pad=13) + T(0, table.end + 34, f'Cables, shown apart: {cm:.0f} m ({cm / .3048:.0f} ft), estimated ${int(cc + .5)}. Metres times price per metre: see the page before.', 18, 0, INK),
    ('Siding: a second track beside the main track, 2.9 m (10 ft) long here, where one train lets another pass.', 'Whether the siding at C is constructed is not decided. The other sidings need the same parts; only track, shelf and cables differ.')))
F = {'80-cost': O}

# ================================================================ 91 parts list
GN = {'Shelves and supports': 'Shelves and supports', 'Lifts, fridge and unloaders': 'Lifts, fridge and unloaders', 'Turnout control': 'Turnout controllers', 'Cables': 'Cables', 'Stops and safety relays': 'Emergency stops and safety relays', 'Supplies and protection': 'Power supplies and protection', 'Control': 'Computer, enclosure, order station', 'Track': 'Track and turnouts', 'Detection': 'Train detectors, tag readers and tags', 'Printing, tools and site work': 'Printing, tools and site work'}
RE = [(r'Occupancy detector', 'Train detector'), (r' \(plastic is in the filament\)', ''), (r', screws only', ': screws'), (r'Turnout controller, parts in no order list \(relay, fuses, plugs, track signal inputs\)', 'Turnout controller: relay, fuses, plugs, track signal inputs'), ('Clock module with coin cell, switches the street lamps', 'Clock for the street lamps'), ('Wire link and lock for a turnout that is laid but not yet used', 'Link and lock for a turnout not yet in use'), ('Servo link, bracket screws, frog wire and rail bonds', 'Servo link, screws, frog wire and rail bonds'), ('Programming track, 0.3 m (12 in), with changeover switch'.replace('(', r'\(').replace(')', r'\)'), 'Programming track, 300 mm (12 in), with switch'),
      (r'Soft start for the rails of a lift section \(.*\)', 'Soft start for the track at a lift: limits the inrush current'), ('Terminal strips, plug leads, series resistor and adapters at the boards', 'Terminals, leads and resistor at the boards'), ('DCC tap: two flameproof resistors, small fuse and holder', 'Track signal cable: resistors and fuse'), ('DCC tap, 2 x', 'Track signal cable, 2 x'), ('GFCI protection .*', 'GFCI protection, trips on a small leakage current'), ('Hut 0: controller for lamps and stop status, with 9 V supply', 'Controller for lamps and stop status, 9 V supply'), (r'Computer small parts \(.*?\)', 'Computer supply, card, hub, keyboard, leads'), (r'Network adapter \(CAN\) with terminal board and end plugs', 'Network adapter with terminals and end plugs'), (r'Adapter for the lift cable \(RS-485\)', 'Adapter for the lift cable'),
      ('Call card: alarm battery, charger, key switch, two lamps, sounder', 'Alarm: battery, charger, key switch, lamps, sounder'), ('Small relay, .*', 'Small relay that confirms the 15 V supply'), ('Certified relay box', 'Certified relay box'), ('FLOW light panel with 5 V converter', 'Light panel'), ('Fridge dispenser: box, ramps, barrel with gear, door, fan, sensors', 'Fridge dispenser: box, ramps, barrel, door, sensors'), ('Hatch: frame, sliding panel, spring, guide, damper, seal, magnet', 'Hatch: frame, panel, spring, guide, damper, seal'), ('Contact edge with evaluation unit', 'Contact edge, stops the hatch at a touch'), ('Shelf board 250 mm .*', 'Shelf, 250 mm (10 in) wide, with edges, painted'), (r'Shelf 100 mm \(4 in\) wider, .*', 'Shelf 100 mm (4 in) wider, for a second track'), ('Support type H, hung under a beam.*', 'Hanger under a beam, with braces and 8 anchors'), ('Support type H, double.*', 'Hanger, double and wide, with anchors'), ('Support type R, .*', 'Cross rail between two beams, with 4 anchors'), ('Earth bonding of the steel', 'Ground bonding of the steel'),
      ('Track bus, 2', 'Track supply (bus), 2'), ('24 V machine feed, .*', '24 V cable to the machines, 1.3 or 2.1 mm² (16 or 14 AWG)'), ('Stop, reset and motor cable, .*', 'Stop, reset and motor cable, 0.33 mm² (22 AWG)'), ('Sensor and control cable, .*', 'Sensor and control cable, 0.20 mm² (24 AWG)'), ('Reader cable, shielded, .*', 'Tag reader cable, shielded, 0.20 mm² (24 AWG)'), ('Signal and lamp wire, .*', 'Signal and lamp wire, 0.05 to 0.13 mm² (30 to 26 AWG)'), ('Brake, magnet and call lamp cable, .*', 'Brake, magnet and lamp cable, 0.52 mm² (20 AWG)'), ('Track feeder, pair.*', 'Track feed wire, pair, 0.52 mm² (20 AWG)'), ('Two decoders, with .*', 'Two decoders, with small parts on the invoice'), ('Passenger car, other types .*', 'Passenger car: dome, sleeper, diner, Park car'), ('Axle with a detection resistor', 'Resistors for car axles, one lot of 200'), ('Asbestos test of the ceiling finish', 'Ceiling material test'), ('Hire of', 'Rental of'), ('Force gauge, 24 V bench supply; oscilloscope borrowed', 'Force gauge and 24 V bench supply'), ('Command station or booster, each with 15 V supply', 'Command station with 15 V supply'), ('Main computer 16 GB', 'Main computer, 16 GB,'), ('Motor shield, second.*', 'Motor shield for the second reversing section'), ('Light barrier 24 V, with sender test', 'Light barrier, 24 V, with self-test'), ('Machine control board .Rev H.', 'Machine control board'), ('12 V supply 40 W, with mains cord and adapter', '12 V supply, 40 W, with cord and adapter'), ('Label maker and embossed tape tool', 'Label maker and embossed tape tool'), ('Crimp tools for plugs, ferrules and network plugs', 'Crimp tools for plugs and ferrules'), (', acquired$', ''), (', to buy$', '')]
def nm(s):
    for a, b in RE: s = re.sub(a, b, s)
    return s
def qty(x): return ft(x['q']) if x['u'].startswith('m') and x['u'] != 'm of shelf' or x['u'] == 'm of shelf' else f"{x['q']:g} kg ({x['q'] / .4536:.0f} lb)" if x['u'] == 'kg' else '1 lot' if 'Resistors' in nm(x['n']) or x['u'] == 'lot' else f"{x['q']:g}"
PL = []; N_ = {}
for p in PH:
    X = [x for x in B if x['p'] == p]; out = []; done = set()
    for x in X:
        if id(x) in done: continue
        base = re.sub(': (parts with a price in the records|small parts, estimated)$', '', x['n']); tw = [y for y in X if y is not x and y['g'] == x['g'] and re.sub(': (parts with a price in the records|small parts, estimated)$', '', y['n']) == base]
        n = nm(base); q = qty(x); c = x['c']; note = ', for looks only' if x['looks'] else ''
        if tw: done.add(id(tw[0])); a = x if x['c'] == 'rec' else tw[0]; st, pe, am = 'price in the records, in part (+)', f"${a['up']:,.2f}", money(a['buy']) + ' +'; col = BLUE; n += ': main parts' if base == 'Turnout controller' else ''
        elif c == 'acq': st, pe, am, col = 'acquired, ' + x['st'], 'paid', money(x['acq']), GREEN
        elif c == 'hand': st, pe, am, col = 'in hand, no payment on record', '', '', GREEN
        elif c == 'rec': st, pe, am, col = 'price in the records' + note, f"${x['up']:,.2f}" if q != '1 lot' else '', money(x['buy']), BLUE
        elif c == 'cable': st, pe, am, col = 'estimate, not in the sums', f"${x['up']:,.2f}", money(x['buy']), GR
        else: st, pe, am, col = 'not known yet: ' + x['who'] + note, '', '', AMB
        out.append((GN.get(x['g'], x['g']), row(n, q, st, pe, am, colours={2: col, 4: col, 3: GR})))
    N_[p] = len(out); COL = [(0, 432, 'Part', 'start', None), (535, 125, 'Quantity', 'end', None), (560, 300, 'Status', 'start', None), (908, 80, 'Price each, per m', 'end', None), (1000, 82, 'Amount', 'end', None)]
    fs, lh, pad = 16, 18, 5; nl = lambda r: max(len(wrap(c, w, fs)) for c, (x, w, *_) in zip(r['cells'], COL)) * lh + 2 * pad - 4; pages = [[]]; h = 0; g0 = None
    for gg, r in out:
        need = nl(r) + (24 if gg != g0 else 0)
        if h + need > 530: pages.append([]); h = 0; pages[-1].append(row(gg + (', continued' if gg == g0 else ''), '', '', '', '', bold=1)); h += 24; g0 = gg; need = nl(r)
        elif gg != g0: pages[-1].append(row(gg, '', '', '', '', bold=1)); g0 = gg
        pages[-1].append(r); h += need
    for j, P in enumerate(pages):
        foot = ['Acquired: paid. Price in the records: from quotes, lists or shop pages, not confirmed since, before tax and shipping.', '+: its small parts have no price yet. Open: no one is assigned to price it. Estimate: see What Do the Cables Cost.', 'Quantities as drawn: the layout map, version 42 of 2026-12-25, not measured on site. The layout is not chosen.']
        PL.append(page(f'What does Phase {p} need? Parts list, page {j + 1} of {len(pages)}', f'{r10(ACQ[p])} acquired, {r10(REC[p])} still to buy at prices in the records; the other parts have no price yet.', table(COL, P, 88, fs=fs, lh=lh, pad=pad, hfs=15), foot))
F['91-parts-list'] = PL; print('rows', N_)

for f, L in F.items():
    s = f'<!-- made by new-pages/80-cost_draw.py from layout-study/cost-book -->\n' + ''.join(L)
    for d in (D, D + '/../chapters'): io.open(f'{d}/{f}.html', 'w', encoding='utf-8', newline='\n').write(s)
    t = re.sub('<[^>]+>', ' ', s); print(f, len(L), 'pages; words to check:', re.findall(r'[\u2013\u2014!]|\babout\b|cupboard|D-\d{2,}|electrician|contractor|\b(?:we|our|us|you|your)\b|hut\b', t))
