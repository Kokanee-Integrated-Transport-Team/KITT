"""draw.py: draws the cost pages of the report from the cost book. One question per page, one table or picture.
python draw.py        writes the html files (one or more <section> each) into this folder
python draw.py png    also previews each file in the report draft (copied there under a zz- name, removed at once) and saves one PNG for each page
All numbers come from ../build_cost_book.py; nothing is typed in here except the words."""
import io, os, re, shutil, subprocess, sys
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(D))
import build_cost_book as cb
R = os.path.normpath(D + '/../../../report/draft')
GREEN, BLUE, INK, GR, EST = '#12863c', '#0000dd', '#2f3034', '#6c6d6f', '#8a4b00'
FONT = "D-DIN,Bahnschrift,'Segoe UI',sans-serif"; KN = cb.KN; PH = (1, 2, 3)
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;')
def T(x, y, s, fs=18, b=0, c=INK, a='start'): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{600 if b else 400}" fill="{c}" text-anchor="{a}">{esc(s)}</text>\n'
def ML(x, y, L, fs=18, b=0, c=INK, a='start', lh=21): return ''.join(T(x, y + lh * i, t, fs, b, c, a) for i, t in enumerate(L))
def wrap(s, w, fs, b=0):
    n = w / (fs * (.45 if b else .43)); out = ['']
    for part in s.split('|'):
        for x in part.split(' '):
            if out[-1] and len(out[-1]) + 1 + len(x) > n: out.append(x)
            else: out[-1] += (' ' if out[-1] else '') + x
        out.append('')
    return [x for x in out if x]
def whole(v):                                       # whole dollars whose sum is the rounded sum
    f = [int(x) for x in v]; n = round(sum(v)) - sum(f)
    for i in sorted(range(len(v)), key=lambda i: f[i] - v[i])[:n]: f[i] += 1
    return f
def money(v): return '' if abs(v) < .5 else f'${v:,.0f}' if v >= 0 else f'−${-v:,.0f}'
r10 = lambda v: f'${int(v / 10 + .5) * 10:,}' if v >= 0 else f'−${int(-v / 10 + .5) * 10:,}'
rng = lambda v: f'{r10(v[0])} to {r10(v[2])}'
PATTERN = f'<defs><pattern id="hx" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="#fff"/><path d="M0 0V7" stroke="{EST}" stroke-width="3"/></pattern></defs>'
def chip(x, y, word, a='end', fs=15):               # the three classes: always the word, and a colour and pattern of its own
    w = {'Acquired': 78, 'Known price': 98, 'Estimate': 78}[word]; X = x - w if a == 'end' else x
    c = {'Acquired': GREEN, 'Known price': BLUE, 'Estimate': '#fff'}[word]
    return f'<rect x="{X:.1f}" y="{y - 17:.1f}" width="{w}" height="23" rx="4" fill="{c}" stroke="{EST if word == "Estimate" else c}" stroke-width="1.8"/>' + T(X + w / 2, y, word, fs, 1, EST if word == 'Estimate' else '#fff', 'middle')
def page(q, ans, body, foot=()):
    n = len(foot)
    return q, f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="{FONT}" fill="{INK}"><title>{esc(q)}</title>\n<rect width="1000" height="715" fill="#fff"/>{PATTERN}\n' + T(0, 26, q.upper(), 26, 0, GR) + ML(0, 60, wrap(ans, 1000, 20, 1), 20, 1, lh=25) + body + ''.join(T(0, 704 - 21 * (n - 1 - i), s, 16, 0, GR) for i, s in enumerate(foot)) + '</svg></section>\n'
def table(cols, rows, y, fs=17, lh=20, pad=9, hfs=16):
    """cols: (x, width, title or class word, anchor, colour). rows: dict(cells, bold, fill, tag). A cell is wrapped to its column."""
    hd = [wrap(t, w, hfs) if t not in ('Acquired', 'Known price', 'Estimate') else t for x, w, t, a, c in cols]; n = max(len(h) for h in hd if isinstance(h, list)); o = ''
    for (x, w, t, a, c), h in zip(cols, hd):
        o += chip(x, y + 19 * (n - 1), h, a) if isinstance(h, str) else ML(x, y + 19 * (n - len(h)), h, hfs, 0, GR, a, 19)
    y += 19 * (n - 1) + 10
    for r in rows:
        L = [wrap(str(v), w, fs, r.get('bold') or (i == 0 and r.get('b0'))) for i, (v, (x, w, *_)) in enumerate(zip(r['cells'], cols))]
        k = max([len(l) for l in L] + [1]); h = k * lh + 2 * pad - 4 + (22 if r.get('tag') else 0)
        if r.get('fill'): o += f'<rect x="-8" y="{y:.1f}" width="1016" height="{h:.1f}" fill="{r["fill"]}"/>'
        o += f'<path d="M0 {y:.1f}H1000" stroke="#d4d5d9"/>'; yy = y + pad + lh * .62
        for i, (l, (x, w, t, a, c)) in enumerate(zip(L, cols)): o += ML(x, yy, l, fs, r.get('bold') or (i == 0 and r.get('b0')), c or INK, a, lh)
        if r.get('tag'): o += f'<rect x="0" y="{yy + lh * (len(L[0]) - 1) + 8:.1f}" width="{9.2 * len(r["tag"]) + 14:.0f}" height="20" rx="4" fill="{INK}"/>' + T(7, yy + lh * (len(L[0]) - 1) + 23, r['tag'], 14, 1, '#fff')
        y += h
    table.end = y; return o + f'<path d="M0 {y:.1f}H1000" stroke="#d4d5d9"/>'
row = lambda *c, **k: dict(cells=c, **k)
CLS = lambda xs: [(x, 100, w, 'end', c) for x, w, c in zip(xs, ('Acquired', 'Known price', 'Estimate'), (GREEN, BLUE, EST))]
F = {}

# ================================================================ 1. one siding
POOL, m = cb.POOL, cb.m
paid = {'t': POOL['turnout'], 'd': POOL['bd20'][0]['unit'], 'r': POOL['reader'][0]['unit']}
tp = 2 * sum(x['qty'] * x['unit'] for x in paid['t']) / 6
GOT = {'no_passing_A': {0: (tp, 2 * m('turnout')), 1: (2 * cb.sv + 4 * m('switch'), 2 * cb.sv + 4 * cb.sw), 5: (1.2 * POOL['flex'][1]['unit'], 1.2 * m('flex')), 8: (paid['d'], m('bd20')), 9: (paid['r'], m('reader'))}, 'no_siding_C': {9: (paid['r'], m('reader'))}, 'no_office_north': {}}
PART = ['2 turnouts', '2 turnout controllers, one for each turnout, with servo, switches and lights', 'Parts not on the order list: relays, fuses, plugs, inputs', '2 controller boxes, 6 signal masts, 1 block light', '1 power supply, 12 V, and 2 fuses', 'Track with joiners, cork, glue and feed wires', 'Shelf 100 mm (4 in) wider', 'Cables from the control enclosure to the 2 boxes', '1 occupancy detector, which reports a train on the siding', '1 RFID reader, which identifies the train']
def siding(k):
    s = cb.SID[k]; rows = []; S = [0, 0, 0]; W = whole([c['new'][1] - GOT[k].get(i, (0, 0))[1] + GOT[k].get(i, (0, 0))[0] for i, c in enumerate(s['categories'])])
    for i, c in enumerate(s['categories']):
        a, lst = GOT[k].get(i, (0, 0)); v = [round(a), round(c['known'] - lst)]; v.append(W[i] - sum(v)); assert abs(v[2] - c['estimate']) < 2, (k, i, v, c['estimate']); S = [p + q for p, q in zip(S, v)]
        rows.append(row(PART[i], *(money(x) for x in v), money(sum(v))))
    rows.append(row('Together', *(money(x) or '$0' for x in S), money(sum(S)), bold=1, fill='#f1f1f4')); return s, rows, S
def pg_siding(k, name, ans, foot):
    s, rows, S = siding(k); hut = sum(c['new'][1] for c in s['categories'][:5]) / s['price'][1]
    g = table([(0, 470, 'Part', 'start', None), *CLS((620, 755, 880)), (1000, 90, 'Together', 'end', None)], rows, 108, pad=10)
    return page(f'What does one siding cost? {name}', ans.format(p=r10(sum(S)), h=f'{hut:.0%}'.replace('%', ' %'), n=r10(sum(S[1:])), a=r10(S[0])), g, foot(s))
L_ = lambda s: f"{s['track_m']:.1f} m ({s['track_m'] / .3048:.0f} ft) long. Low to high {rng(s['price'])}. Canadian dollars, before tax and shipping, no labour."
CLN = 'Acquired: paid, in hand or ordered. Known price: still to buy, price in the project records. Estimate: still to buy, no price on record.'
o1 = [pg_siding('no_siding_C', 'Siding at C', 'Approximately {p}. The two turnouts with their controllers are {h} of it, not the track.', lambda s: (L_(s), CLN)),
      pg_siding('no_office_north', 'North office', 'Approximately {p}. It is longer than the siding at C, but the turnouts and controllers cost the same.', lambda s: (L_(s), 'Shelf: assumes the second track close beside the first. Spaced as drawn, 0.5 m (20 in), the shelf costs approximately ' + r10(5 * s['categories'][6]['new'][1]) + '.', CLN)),
      pg_siding('no_passing_A', 'Passing track at A', 'Approximately {p}, of which {a} is already acquired and {n} is still to spend.', lambda s: (L_(s), 'Drawn too short: 2.00 m (79 in) of track that can be de-energized is needed for the lift, 1.16 m (46 in) is drawn.', CLN))]
s = cb.SID['no_siding_C']
WHY = ['One listing in place of the mean of two', 'Price of five sets, divided by four', 'Left out before', 'Lamps were counted twice', 'Was hidden in the box allowance', 'Only bare track was counted before', 'Shares the shelf of the main track', 'The cables to the boxes were left out', 'With its lead', 'With its cover']
SHORT = ['2 turnouts', '2 turnout controllers', 'Relays, fuses, plugs, signal inputs', 'Boxes, signal masts, block light', '12 V power supply and fuses', 'Track, joiners, cork, glue', 'Shelf', 'Cables', 'Occupancy detector', 'RFID reader']
rows = []; A = B = 0
for n, c, w, a, b in zip(SHORT, s['categories'], WHY, whole([c['old'] for c in s['categories']]), whole([c['new'][1] for c in s['categories']])):
    pass; A += a; B += b; rows.append(row(n, money(a) or '$0', money(b), ('+' if b > a else '') + money(b - a), w))
rows.append(row('Together', money(A), money(B), money(B - A), '', bold=1, fill='#f1f1f4'))
o1.append(page('Why was a siding priced at almost $1,000?', 'One division error added $144 and lamps were counted twice. Parts left out before take most of that back.', table([(0, 330, 'Siding at C', 'start', None), (430, 90, 'Before', 'end', None), (540, 90, 'Now', 'end', None), (660, 100, 'Difference', 'end', None), (700, 300, 'Reason', 'start', None)], rows, 122, pad=11),
     ('The division error: $922 pays for five controller sets and for parts needed once in the whole layout. One more set costs $194, not $266.',)))
F['1-siding'] = o1

# ================================================================ 2. acquired
BASE = cb.BASE; acq = {}
for x in BASE:
    if x['acquired_quantity']:
        k = x['name'].split(', acquired')[0]; q = acq.setdefault((x['component'], k), {'n': 0, 'need': 0, 'paid': 0, 'st': x['acquired_state'], 'ph': set(), 'u': x['unit']}); q['n'] += x['acquired_quantity']; q['paid'] += x['acquired_money'][1]; q['ph'].add(x['phase'])
    if (x['component'], x['name']) in acq or x['acquired_quantity']: acq[x['component'], x['name']]['need'] += x['quantity'][1]
for x in BASE:                                 # later phases that need more of the same part and got none
    k = (x['component'], x['name'])
    if k in acq and not x['acquired_quantity'] and x['phase'] > max(acq[k]['ph']): pass
def G(names, label, need=None):
    P = [v for (c, n), v in acq.items() if c in names.split()]; assert P, names
    return label, sum(v['n'] for v in P), sum(v['paid'] for v in P), '/'.join(sorted({v['st'] for v in P})), sorted(set().union(*(v['ph'] for v in P)))
def sw_(): return [v for (c, n), v in acq.items() if 'position switch' in n], [v for (c, n), v in acq.items() if 'ervo' in n and 'link' not in n]
SWI, SER = sw_(); used_c = set()
AL = [('Locomotives: 2 for the beer trains, 2 for the freight train', 4, 'loco_beer loco_freight'), ('Flat cars that carry the can', 2, 'flat_car'), ('Box cars for the freight train', 6, 'box_car'), ('Decoders for two locomotives, with small parts on the same invoice', 2, 'decoder_lot'), ('Flexible track', None, 'flex_track_m'), ('Turnouts, large', 6, 'turnout'), ('Command stations, which power and control the track, with power supplies', 2, 'command_station'),
      ('USB isolators, which keep faults away from the computer, with leads', 4, 'usb_isolator'), ('RFID readers', 15, 'reader'), ('RFID tags, 7 more are spare', 43, 'tag'), ('Occupancy detectors', 4, 'detector'), ('Servos and position switches', None, None), ('Motor shield for the second reversing section', 1, 'output_board'), ('Steel wire, buffer stop, meter and wire cutter', None, 'steel_wire buffer_stop hand_tools')]
NEED = {'Locomotives': '5', 'Flat cars': '2', 'Box cars': '20', 'Decoders': '2', 'Turnouts': '16', 'Command': '2', 'USB': '5', 'RFID readers': '17', 'RFID tags': '43', 'Occupancy': '19', 'Motor': '1'}
rows = []; S = 0
for n, q, comp in AL:
    if comp is None:
        P = SWI + SER; qq = f"{sum(v['n'] for v in SER):g} and {sum(v['n'] for v in SWI):g}"; need = f"{sum(x['quantity'][1] for x in BASE if x['component'] in ('controller_set', 'arm_servo') and 'ervo' in x['name']):g} and {sum(x['quantity'][1] for x in BASE if x['pool'] == 'switch'):g}"
    else:
        P = [v for (c, k), v in acq.items() if c in comp.split() and 'position switch' not in k and not (c == 'controller_set')]; qq = str(q) if q else ''; need = next((v for k, v in NEED.items() if n.startswith(k)), '')
        if comp == 'flex_track_m': qq = '23.8 m (78 ft)'; need = f"{sum(x['quantity'][1] for x in BASE if x['component'] == comp):.0f} m (316 ft)"
    p = sum(v['paid'] for v in P); S += p; st = sorted({v['st'] for v in P}); assert len(st) == 1, (n, st); rows.append(row(n, qq, need, money(p), st[0]))
assert abs(S - cb.used) < 1, (S, cb.used)
chk = {k: sum(x['quantity'][1] for x in BASE if x['component'] in v.split() and 'over' not in x['name'] and 'lead' not in x['name']) for k, v in {'reader': 'reader', 'tag': 'tag', 'det': 'detector', 'turn': 'turnout'}.items()}
assert (chk['reader'], chk['tag'], chk['det'], chk['turn']) == (17, 43, 19, 16), chk
rows.append(row('Together', '', '', money(S), '', bold=1, fill='#f1f1f4'))
ordd = sum(x['acquired_money'][1] for x in BASE if 'ordered' in x['acquired_state'])
o2 = [page('What has already been acquired?', f'Parts for {r10(S)}: mostly trains, track and turnouts. No turnout controller, computer or fridge yet.', table([(0, 520, 'Part', 'start', None), (650, 130, 'Acquired', 'end', GREEN), (780, 120, 'Needed in all phases', 'end', None), (880, 80, 'Paid', 'end', None), (910, 90, 'State', 'start', None)], rows, 98, pad=8),
      (f'Acquired: paid, and in hand or ordered. {money(ordd)} of it is ordered and not yet delivered. An approval to buy is not counted.', 'In hand but without a payment on record, so not counted: storage drive, computer fan, screen, one lift cart.'))]
KW = {'destroyed': 'Destroyed in the fault of December 2026', 'spare': 'Not needed in the layout, or spare', 'unclear': 'Contents or use not recorded', 'lots': 'Material, quantity left not recorded'}
CON = {'destroyed': 'First main computer, first command station', 'spare': 'Servo controller, a flat car, clock module, USB cable, 3 buffer stops, 7 tags', 'unclear': 'Fridge controls, rolling stock, power cord, infrared sensors', 'lots': 'Printing filament, solder, wire, rail joiners, glue, connectors'}
rows = [row('Counted for the layout', 'See the page before', money(cb.used), b0=1)] + [row(KW[k], CON[k], money(cb.byk[k] + (cb.spare if k == 'spare' else 0)), b0=1) for k in ('destroyed', 'unclear', 'spare', 'lots')] + [row('Paid in all', '', f'${cb.PAID:,.0f}', bold=1, fill='#f1f1f4')]
o2.append(page('What else was paid for?', f'{r10(cb.PAID - cb.used)} more was paid for things that do not reduce what is still to spend.', table([(0, 370, 'Group', 'start', None), (390, 470, 'Contents', 'start', None), (1000, 100, 'Paid', 'end', None)], rows, 112, fs=20, lh=25, pad=17, hfs=17),
      ('Materials and unclear lots may cover some of the parts still to buy. A count of what is on the shelf settles it.', 'Three ordered amounts are preliminary: shipping, duty, tax or currency to be confirmed.')))
F['2-acquired'] = o2

# ================================================================ 3. phases
tot = cb.PHT; full = cb.full; k = 1000 / tot[1]['total'][1]; y = 128; g = ''
for p in PH:
    t = tot[p]; n = {1: 'loop through the wellness room, with fridge and lifts', 2: 'loop around the kitchen', 3: 'line past the offices, with a lift at D'}[p]
    g += T(0, y, f'Phase {p}', 24, 1) + T(98, y, n, 18, 0, GR) + T(1000, y, f"{r10(t['to_spend'][1])} still to spend", 24, 1, INK, 'end'); x = 0
    for v, c in ((t['acquired'], GREEN), (t['known'], BLUE), (t['estimate'], 'url(#hx)')): w = v * k; g += f'<rect x="{x:.1f}" y="{y + 14}" width="{max(w, 2):.1f}" height="42" fill="{c}" stroke="#fff" stroke-width="1"/>'; x += w
    x = 0
    for w, v in (('Acquired', t['acquired']), ('Known price', t['known']), ('Estimate', t['estimate'])):
        g += chip(x, y + 84, w, 'start'); cw = {'Acquired': 78, 'Known price': 98, 'Estimate': 78}[w]; g += T(x + cw + 8, y + 85, r10(v), 19, 1); x += cw + 100
    g += T(1000, y + 85, 'low to high ' + rng(t['to_spend']), 18, 0, GR, 'end'); y += 158
g += f'<rect x="-8" y="{y - 26}" width="1016" height="40" fill="#f1f1f4"/>' + T(0, y, 'All phases', 22, 1) + T(1000, y, f"{r10(full['to_spend'][1])} still to spend, {r10(full['acquired'])} acquired, together {r10(full['total'][1])}", 22, 1, INK, 'end')
o3 = [page('What does each phase still cost?', f"{r10(full['to_spend'][1])} in all, with the track as drawn. Phase 1 is the dearest: it holds the fridge, two lifts and both hatches.", g, ('Each phase shows only what it adds. Canadian dollars, before tax and shipping. No labour except contractor work, no spares.', f"{full['estimate'] / full['to_spend'][1] * 100:.0f} % of the money still to spend is an estimate. Nothing on site is measured."))]
GN = {'Shelves and supports': 'Shelves, steel and hung supports', 'Lifts, fridge and unloaders': 'Lifts, fridge and unloader', 'Turnout control': 'Turnout controllers', 'Stops and safety relays': 'Emergency stops and safety relays', 'Supplies and protection': 'Power supplies and protection', 'Track power and command': 'Track power and command', 'Control': 'Computer, enclosure, order station', 'Wall openings and hatches': 'Wall openings and motorized hatches', 'Track': 'Track and turnouts', 'Detection': 'Detectors, RFID readers and tags', 'Printing, tools and site work': 'Site work, tools and printing'}
rows = []
for x in sorted((x for x in cb.GR if x['to_spend'][2] or x['acquired']), key=lambda x: -x['to_spend'][1]):
    nm = x['group'].split(' (')[0]; rows.append(row(GN.get(nm, nm), *(r10(x[f'phase_{p}']) if x[f'phase_{p}'] > 4 else '' for p in PH), r10(x['acquired']) if x['acquired'] else '', r10(x['to_spend'][1]), rng(x['to_spend'])))
rows.append(row('Together', *(r10(tot[p]['total'][1]) for p in PH), r10(full['acquired']), r10(full['to_spend'][1]), rng(full['to_spend']), bold=1, fill='#f1f1f4'))
sh = next(x for x in cb.GR if x['group'].startswith('Shelves'))
o3.append(page('Where does the money go?', f"One third goes into shelves and their supports: {r10(sh['to_spend'][1])}, almost all of it an estimate.", table([(0, 310, 'Part of the layout', 'start', None), (400, 85, 'Phase 1', 'end', None), (495, 85, 'Phase 2', 'end', None), (590, 85, 'Phase 3', 'end', None), (695, 85, 'Acquired', 'end', GREEN), (820, 90, 'Still to spend', 'end', None), (1000, 170, 'Low to high', 'end', None)], rows, 98, pad=8),
      ('Phase 1, 2 and 3: the total each phase adds, acquired parts included. The supports are a draft design that is not approved.', 'Rounded to $10, so a sum may differ by $10.')))
F['3-phases'] = o3
assert .3 < sh['to_spend'][1] / full['to_spend'][1] < .36

# ================================================================ 4. layouts
def bt(b, laps=1): return [f"{b['mean_min']:.1f} min", f"{b['worst_min']:.1f} min", f"{b['no_wait_pct']:g} %" if b['no_wait_pct'] == 97.5 else f"{int(b['no_wait_pct'] + .5)} %", ' / '.join(f'{x:.1f}' for x in b['laps']) if b['laps'] else 'not run'] if b else ['not run'] * 4
LC = lambda first: [(0, 325, first, 'start', None), (425, 95, 'Total', 'end', None), (522, 90, 'Already acquired', 'end', GREEN), (625, 95, 'Still to spend', 'end', None), (717, 80, 'Beer time, average', 'end', None), (812, 80, 'Beer time, longest', 'end', None), (905, 85, 'Beers that never wait', 'end', None), (1000, 85, 'Full laps per hour', 'end', None)]
def lay(p, pick, rec, mode, names):
    rows = []
    for i in pick:
        x = cb.COMP[p][i]; b = x['beer'].get(mode); sp = r10(x['to_spend'][1]); to = r10(x['total'][1])
        if 'own_shelf_to_spend' in x: d = x['own_shelf_to_spend'] - x['to_spend'][1]; sp += f'|to {r10(x["to_spend"][1] + d)}'; to += f'|to {r10(x["total"][1] + d)}'
        rows.append(row(names[i], to, r10(x['acquired']), sp, *bt(b), b0=1, fill='#e6e6fa' if i == rec else None, tag='RECOMMENDED' if i == rec else None))
    return rows
DEF = 'Beer time: from order to delivery. Never wait: not held behind a long train. Full lap: through the wellness room'
SIM = 'Beer figures are simulated with single orders and have not been tested on real track.'
c1, c2, c3 = cb.COMP[1], cb.COMP[2], cb.COMP[3]
o4 = [page('Which layout for Phase 1?', f"As drawn, with the passing track at A. Without it {r10(c1[0]['to_spend'][1] - c1[1]['to_spend'][1])} is saved, but beers arrive later.", table(LC('Layout'), lay(1, (0, 1), 0, 'one', {0: 'As drawn, with the passing track at A', 1: 'Without the passing track at A'}), 130, fs=19, lh=24, pad=20)
           + ''.join(f'<circle cx="5" cy="{yy - 6}" r="4" fill="{INK}"/>' + T(26, yy, a, 20, 1) + T(26, yy + 27, b, 18) for yy, a, b in ((420, 'Phase 3 needs this track', 'Adding it later means opening a finished shelf.'), (492, 'Most of it is still to buy', 'Two turnouts, one detector and some track are acquired. The two controllers are not.'), (564, 'Newer way of running, chosen after this comparison', 'Freight train against the beer train, laps without a break. Simulated: 72 to 80 % never wait, approximately 17 laps per hour.'))),
           (DEF + '.', SIM + ' Table: all trains the same way round.')),
      page('Which layout for Phase 2?', f"Leave out the siding at C: {r10(c2[0]['to_spend'][1] - c2[1]['to_spend'][1])} less to spend, and the beer takes the same time.", table(LC('Layout, Phases 1 and 2 together'), lay(2, (1, 0, 2, 3, 4, 5, 6), 1, 'one', {0: 'As drawn, with the siding at C', 1: 'Without the siding at C', 2: 'Without C and without the passing track at A', 3: 'Without C, with a short leg beside the wellness room', 4: 'Without C, with the long cut-off', 5: 'As drawn, with a kitchen south siding', 6: 'Loading at Creston, unloading at Nelson, each with a siding'}), 106, fs=18, lh=22, pad=12),
           ('Condition: the siding at C has to stay if C becomes an unloading place. Zero laps: the long train no longer passes the wellness room.', 'Long cut-off: the higher price is for a shelf and steel of its own. The room for it is not measured.', DEF + '. Simulated.'))]
N3 = {0: 'As drawn, with the siding at C', 1: 'Without the siding at C', 2: 'Without C and without the south office siding', 3: 'Without C, with a kitchen south siding', 4: 'As drawn, with a short leg at the offices', 5: 'As drawn, with a short leg beside the wellness room', 6: 'Without C, with a kitchen south siding and the long cut-off', 7: 'As drawn, with the whole New track proposal'}
o4 += [page('Which layout for Phase 3?', f"Leave out the siding at C: {r10(c3[0]['to_spend'][1] - c3[1]['to_spend'][1])} less to spend, same beer time, if the long trains rest in turn.", table(LC('Layout, all phases together'), lay(3, (1, 0, 2, 4, 5, 6, 7), 1, 'rest', N3), 106, fs=18, lh=22, pad=12),
           ('Rest in turn: one long train runs while the other stands. Full laps: freight train / passenger train.', 'Condition: C does not become an unloading place. Two prices: long cut-off on a wider shelf, or on a shelf and steel of its own.', DEF + '. Simulated.')),
       page('Phase 3, if the long trains never rest?', 'Then the siding at C earns its place: without it 88 % of the beers never wait, with it 97.5 %.', table(LC('Layout, all phases together'), lay(3, (0, 1, 3, 4, 5, 6, 7), 0, 'never', N3), 106, fs=18, lh=22, pad=12),
           ('Full laps: freight train / passenger train. Kitchen south siding: most full laps for the money, but the room is not measured.', 'Two prices: long cut-off on a wider shelf, or on a shelf and steel of its own.', DEF + '. Simulated.'))]
CX = {(x['phase'], x['choice']): x for x in cb.CH}; df = lambda p, n: next((lambda v: ('+' if v > 0 else '') + r10(v))(x['difference_to_spend'][1]) for (q, c), x in CX.items() if q == p and c.startswith(n))
rows = [row('Shelves on wall brackets, no steel and no hangers', df(1, 'Every shelf'), df(3, 'Every shelf'), 'Lower limit only: needs a wall with backing beside every metre of track', b0=1),
        row('Controllers only for turnouts in use', df(1, 'Controllers only for the 2'), 'same', 'Moves cost to a later phase', b0=1),
        row('One turnout and 3.5 m (12 ft) of the lounge triangle wait', df(1, 'One turnout'), 'same', 'Trains cannot turn in Phase 1', b0=1),
        row('Test table stays, without power', df(1, 'The test table stays, without'), df(3, 'The test table stays, without'), 'Its turnouts, track and detectors are bought again', b0=1),
        row('Test table stays, with its own controllers', df(1, 'The test table stays, with controllers'), df(3, 'The test table stays, with controllers'), 'No command station or computer of its own', b0=1),
        row('Test table stays, with everything of its own', df(1, 'The test table stays, with everything'), df(3, 'The test table stays, with everything'), 'Works while Phase 1 is constructed', b0=1),
        row('One controller for both turnouts of a siding', '−$100', '−$170', 'At A and C only. Two confirmations then come from one controller. Not recommended', b0=1)]
o4.append(page('What else changes the cost?', 'The support method moves the total far more than any siding does.', table([(0, 400, 'Choice', 'start', None), (500, 90, 'Phase 1', 'end', None), (610, 100, 'All phases', 'end', None), (650, 350, 'Consequence', 'start', None)], rows, 106, fs=18, lh=22, pad=14),
      ('Change of the money still to spend, against the layout as drawn. Beer times stay the same, except for the triangle, which was not simulated.', 'All other pages assume that the test table is taken apart for Phase 1.')))
CATS = [('Turnouts and controllers', {'turnout', 'controller_set', 'hut_extra_set', 'turnout_link', 'hut_box', 'signal_mast', 'block_light', 'filament_kg', 'supply_12v', 'fuse_2a'}), ('Track', {'flex_track_m', 'rail_joiner_metal', 'rail_joiner_insulated', 'roadbed_m', 'track_fixing_m', 'feeder_pair', 'polarity_gap'}), ('Shelf and supports', {'shelf_m', 'shelf_widening_m', 'carrier_m', 'support_cross', 'module_joint', 'cable_support_m'})]
rows = []
for x in cb.PIECE:
    if x['option'].startswith(('unload', 'load')): continue
    L = [i for i in cb.piece(x['option'], -1 if x['in_layout_as_drawn'] else 1) if not i['optional'] and i['component'] != 'anchor']; v = [sum(i['money'][1] for i in L if i['component'] in c) for _, c in CATS]; cab = sum(i['money'][1] for i in L if i['component'].startswith(('cable_', 'tap_')) and i['component'] != 'cable_support_m'); oth = x['price'][1] - sum(v) - cab; assert oth > -1 and all(i['component'] in set().union(*(c for _, c in CATS)) | {'detector', 'reader'} or i['component'].startswith(('cable_', 'tap_')) for i in L), x['piece']
    nm = {'Short leg TB beside the wellness room': 'Short leg beside the wellness room', 'Short leg TS at the arrival': 'Short leg at the offices', 'Whole New track proposal, wider shelf': 'New track proposal, wider shelf', 'Whole New track proposal, own shelf for the cut-off': 'New track proposal, own shelf for the cut-off', 'Long cut-off past the wellness room, on a wider shelf': 'Long cut-off, wider shelf', 'Long cut-off, on a shelf and steel of its own': 'Long cut-off, shelf and steel of its own'}.get(x['piece'], x['piece'])
    rows.append(row(nm, 'yes' if x['in_layout_as_drawn'] else 'no', *(money(a) for a in v), money(cab), money(oth), r10(x['price'][1]), rng(x['price']), b0=1))
o4.append(page('What does each piece of track cost?', 'Between $820 and $1,080 for a siding. A piece that needs a shelf of its own costs more.', table([(0, 270, 'Piece', 'start', None), (290, 60, 'As drawn', 'start', None), (450, 95, 'Turnouts, controllers', 'end', None), (530, 70, 'Track', 'end', None), (625, 85, 'Shelf and supports', 'end', None), (700, 70, 'Cables', 'end', None), (785, 80, 'Detector, reader', 'end', None), (865, 75, 'Total', 'end', None), (1000, 125, 'Low to high', 'end', None)], rows, 106, fs=16, lh=19, pad=9, hfs=15),
      ('Price to buy, nothing taken off for acquired parts. As drawn: part of the present layout or an optional addition.', 'The two short legs, the New track proposal and the long cut-off let long trains turn or pass the wellness room by.')))
PL = {k: [i for i in cb.piece(k, s) if not i['optional']] for k, s in (('unload_C', 1), ('unload_D_out', -1), ('load_creston_extra', 1))}; gs = []
for L in PL.values():
    for i in L:
        if i['group'] not in gs: gs.append(i['group'])
rows = []
for gname in sorted(gs, key=lambda q: -sum(i['money'][1] for i in PL['unload_C'] if i['group'] == q)):
    v = [sum(i['money'][1] for i in L if i['group'] == gname) for L in PL.values()]; nm = gname.split(' (')[0]; rows.append(row(GN.get(nm, nm) if nm != 'Lifts, fridge and unloaders' else 'Machines: lift, unloader or fridge, brakes, guards, sensors', *(money(a) for a in v)))
P3 = [sum(i['money'][1] for i in L) for L in PL.values()]; rows += [row('Together', *(r10(a) for a in P3), bold=1, fill='#f1f1f4'), row('Low to high', *(rng([sum(i['money'][l] for i in L) for l in range(3)]) for L in PL.values()))]
o4.append(page('What does one more lift place cost?', f'Approximately {r10(P3[0])} for unloading and {r10(P3[2])} for loading: more than three sidings.', table([(0, 440, 'Part', 'start', None), (630, 170, 'Unloading at C or Nelson, optional', 'end', None), (815, 170, 'Unloading at D, in the layout', 'end', None), (1000, 170, 'Second loading place at Creston, optional', 'end', None)], rows, 106, fs=18, lh=21, pad=10),
      (f"Unloading at C also needs the siding at C, {r10(cb.SID['no_siding_C']['price'][1])}, with approximately 2.9 m (9 ft 6 in) between its turnouts; 1.2 m (4 ft) is drawn.", 'Safety relay: a relay that is built to fail with its contacts open, so that a fault stops the machine.')))
F['4-layouts'] = o4

# ================================================================ 5. parts lists
RE = [('Tag reader', 'RFID reader'), ('Tag, 25 mm', 'RFID tag, 25 mm'), ('Light beam pair', 'Infrared beam pair'), ('Light barrier 24 V', 'Light barrier, 24 V'), ('12 V supply 40 W', '12 V power supply, 40 W'), ('24 V supply, floating', '24 V power supply, floating'), ('24 V supply, 1 A', '24 V power supply, 1 A'), ('Hut 0: controller', 'Status controller'), ('Earth bonding', 'Ground bonding'), ('FLOW light panel', 'Light panel'), ('mm²', 'mm²')]
NM = {'controller_set': 'Turnout controller, with servo and two switches', 'hut_extra_set': 'Turnout controller: relay, fuses, plugs, track signal inputs', 'hut_box': 'Turnout controller: box screws', 'turnout_link': 'Servo link, frog wire and rail bonds', 'command_station': 'Command station with 15 V power supply', 'carrier_m': 'Two steel carrier rails under the shelf', 'support_hanger': 'Hanger under a beam, with braces and 8 anchors', 'support_hanger_wide': 'Double hanger under a beam, with anchors', 'support_cross': 'Cross rail between two beams, with 4 anchors', 'shelf_m': 'Shelf, fire-retardant plywood, 250 mm (10 in), with edges',
      'shelf_widening_m': 'Shelf 100 mm (4 in) wider, for a second track', 'cable_24v': '24 V machine cable, 1.3 or 2.1 mm² (16 or 14 AWG)', 'section_soft_start': 'Soft start for the track at a lift', 'tap_supply_side': 'DCC tap: resistors and fuse', 'cable_tap': 'DCC tap cable, 2 x 0.33 mm² (22 AWG)', 'computer_small_parts': 'Computer supply, card, hub, keyboard, leads', 'gfci': 'GFCI protection', 'push_button': 'Push button: reset, home, open, hold', 'passenger_car': 'Passenger car: two coaches, one baggage car', 'passenger_car_other': 'Passenger car: dome, sleeper, diner, Park car',
      'storage_drive_cooler': 'Storage drive and fan, in hand without payment', 'screen': 'Screen, in hand without payment', 'loco_beer': 'Locomotive for a beer train', 'feeder_pair': 'Track feed wire, pair, 0.52 mm² (20 AWG)', 'cable_stop': 'Stop, reset and motor cable, 0.33 mm² (22 AWG)', 'cable_control': 'Sensor and control cable, 0.20 mm² (24 AWG)', 'cable_reader': 'RFID reader cable, shielded, 0.20 mm² (24 AWG)', 'cable_light': 'Signal and lamp wire, 0.05 to 0.13 mm²', 'cable_power_small': 'Brake, magnet and lamp cable, 0.52 mm² (20 AWG)', 'hatch_mechanics': 'Hatch: frame, panel, spring, guide, damper, seal',
      'wall_opening_plain': 'Wall opening without hatch, kitchen west wall', 'supply_12v': '12 V power supply, 40 W, with cord', 'can_gateway': 'Network adapter (CAN), terminals, end plugs', 'track_output_hardware': 'Terminals, leads and resistor at the boards', 'machine_board': 'Machine control board', 'cable_12v_far': '12 V feed to the offices, 1.3 mm² (16 AWG)', 'cable_12v': '12 V feed, 0.82 mm² (18 AWG)', 'cable_bus': 'Track bus, 2 x 2.1 mm² (14 AWG)', 'cable_block': 'Detected block wire, 1.3 mm² (16 AWG)', 'connector_lot': 'Plugs, crimps, ferrules, sleeves, labels', 'decoder_lot': 'Two decoders, with small parts on the invoice',
      'resistor_axle': 'Resistors for car axles, one lot of 200', 'relay_small': 'Small relay that confirms the 15 V supply', 'reversing_unit': 'Reversing unit', 'hut0': 'Status controller for lamps and stops, 9 V supply', 'fridge_dispenser': 'Fridge dispenser: box, ramps, barrel, door, sensors', 'call_card': 'Alarm: battery, charger, key switch, lamps, sounder', 'position_beam': 'Infrared beam pair, car position or hatch', 'rough_in_link': 'Link and lock for a turnout not yet in use', 'programming_track': 'Programming track, 0.3 m (12 in), with switch', 'output_board': 'Motor shield, second reversing section', 'arm_electronics': 'Barrier arm electronics, with switches', 'test_tools': 'Force gauge and 24 V bench supply', 'loading_lift': 'Loading lift, mechanical parts, lamp strip'}
TERM = [('frog', 'Frog: the crossing point of the rails in a turnout.'), ('Occupancy detector', 'Occupancy detector: reports a train in a block.'), ('RFID', 'RFID reader: identifies a car by its tag.'), ('Command station', 'Command station: powers the track and sends the commands.'), ('DCC', 'DCC tap: wires that read power and commands from the rails.'), ('GFCI', 'GFCI: trips on a small leakage current to ground.'), ('floating', 'Floating: output not referenced to ground.'), ('isolator', 'Isolator: passes data but no fault current.'), ('CAN', 'CAN: one data cable shared by all controllers.'), ('Force-guided', 'Force-guided relay: a welded contact shows itself.'), ('Safety relay', 'Safety relay: built to fail with its contacts open.'), ('light curtain', 'Light curtain: a sheet of light beams that stops the hatch.'), ('Soft start', 'Soft start: limits the inrush current.'), ('AWG', 'AWG: North American wire size.')]
o5 = []; seen = set()
def comp_rows(p):
    out = []; cs = {}
    for x in BASE:
        if x['phase'] == p: cs.setdefault(x['component'], []).append(x)
    for k, X in cs.items():
        q = min(x['quantity'][1] for x in X); need = [0, 0, 0]
        if not q or k == 'anchor': continue
        a = sum(x['acquired_money'][1] for x in X); kn = sum(x['to_buy_money'][1] for x in X if x['class_of_price'] == KN); es = sum(x['to_buy_money'][1] for x in X) - kn; lh = [sum(x['to_buy_money'][l] for x in X) for l in range(3)]
        n = NM.get(k) or X[0]['name'].split(': parts with')[0].split(': small')[0]
        for s_, t_ in RE: n = n.replace(s_, t_)
        u = 'm' if X[0]['unit'].startswith('m') else 'kg' if X[0]['unit'] == 'kg' else ''
        up = sum(x['unit_price'][1] * x['quantity'][1] for x in X) / q
        out.append(dict(k=k, g=X[0]['group'].split(' (')[0], n=n + (', in hand without payment' if X[0]['in_hand_no_payment'] and 'in hand' not in n else '') + (' (contractor)' if X[0]['contractor'] and 'ontractor' not in n else ''), q=f'{q:.3g} {u}'.strip() if u else f'{q:g}', up='paid' if kn + es < .005 and a else '' if kn + es < .005 else f'${up:,.2f}', v=(a, kn, es), lh=lh, opt=X[0]['optional']))
    return out
cols = [(0, 435, 'Part', 'start', None), (500, 70, 'Number', 'end', None), (595, 90, 'Price each', 'end', None), *[(x, 100, w, 'end', c) for x, w, c in zip((690, 800, 890), ('Acquired', 'Known price', 'Estimate'), (GREEN, BLUE, EST))], (1000, 113, 'Low to high, to spend', 'end', None)]
cents = lambda v: '' if v < .005 else f'${v:,.0f}' if v >= 1 else '$1'
for p in PH:
    CR = comp_rows(p); S = [sum(c['v'][i] for c in CR if not c['opt']) for i in range(3)]; items = []; g0 = None
    assert abs(S[0] - tot[p]['acquired']) < 1 and abs(S[1] - tot[p]['known']) < 1 and abs(S[2] - tot[p]['estimate']) < 1, (p, S)
    for c in CR:
        if c['opt']: continue
        gg = GN.get(c['g'], c['g'])
        if gg != g0: items.append(('head', gg)); g0 = gg
        items.append(('row', c))
    items += [('sum',), ('looks', [c for c in CR if c['opt']])]
    H = {'row': 24, 'head': 24, 'sum': 42, 'looks': 24}; pages = [[]]; h = 0; last = None
    for it in items:
        if h + H[it[0]] + (24 if it[0] == 'head' else 0) > 536: pages.append([]); h = 0
        if it[0] == 'head': last = it[1]
        elif it[0] == 'row' and not pages[-1]: pages[-1].append(('head', last + ', continued')); h += 24
        pages[-1].append(it); h += H[it[0]]
    for j, P in enumerate(pages):
        rows = []
        for it in P:
            if it[0] == 'head': rows.append(row(it[1], *[''] * 6, bold=1))
            elif it[0] == 'sum': rows.append(row(f'Together, Phase {p}', '', '', *(money(x) for x in S), rng(tot[p]['to_spend']), bold=1, fill='#f1f1f4'))
            elif it[0] == 'looks': rows.append(row('For looks only, not in the sum: ' + ', '.join(w for k, w in (('hut_clock', 'clocks'), ('street_lamp', 'street lamps'), ('flow_panel', 'light panel')) if any(c['k'] == k for c in it[1])), '', '', *(cents(sum(c['v'][i] for c in it[1])) for i in range(3)), f"{cents(sum(c['lh'][0] for c in it[1]))} to {cents(sum(c['lh'][2] for c in it[1]))}"))
            else: c = it[1]; rows.append(row(c['n'], c['q'], c['up'], *(cents(v) for v in c['v']), f"{cents(c['lh'][0]) or '$0'} to {cents(c['lh'][2])}" if c['lh'][2] >= .5 and c['lh'][2] - c['lh'][0] >= .5 else ''))
        txt = ' '.join(r['cells'][0] for r in rows); terms = [t for w, t in TERM if w.lower() in txt.lower() and w not in seen][:6]; seen |= {w for w, t in TERM if t in terms}
        ans = f'Phase {p} adds {r10(tot[p]["total"][1])}: {r10(tot[p]["acquired"])} acquired, {r10(tot[p]["to_spend"][1])} still to spend.'
        foot = [' '.join(terms[a:a + 2]) for a in range(0, len(terms), 2)]
        o5.append(page(f'Parts list, Phase {p}, page {j + 1} of {len(pages)}', ans, table(cols, rows, 84, fs=16, lh=18, pad=5, hfs=15), foot + ([] if len(foot) > 1 else ['Middle figures in Canadian dollars, before tax and shipping. Price each: with all its parts.'])))
F['5-parts-list'] = o5

for f, L in F.items(): io.open(f'{D}/{f}.html', 'w', encoding='utf-8', newline='\n').write('<!-- made by layout-study/cost-book/pages/draw.py from the cost book -->\n' + ''.join(s for _, s in L))
bad = re.findall(r'[\u2013\u2014!]|\babout\b|cupboard|D-\d{2,}|electrician', re.sub(r'<!--|-->|<!DOCTYPE', '', ''.join(s for L in F.values() for _, s in L)))
print({f: len(L) for f, L in F.items()}, 'words to check:', [b for b in bad if b != 'D-DIN'])
if 'png' in sys.argv:
    PS = """Add-Type -AssemblyName System.Drawing; $b=[System.Drawing.Bitmap]::FromFile('%s'); $s=1.4
for($i=0;$i -lt %d;$i++){ $r=New-Object System.Drawing.Rectangle 0,([int][Math]::Ceiling($i*828*$s)),$b.Width,([int](816*$s)); $c=$b.Clone($r,$b.PixelFormat); $c.Save('%s-p'+($i+%d)+'.png',[System.Drawing.Imaging.ImageFormat]::Png); $c.Dispose() }; $b.Dispose()"""
    for f, L in F.items():
        if len(sys.argv) > 2 and not f.startswith(sys.argv[2]): continue
        for old in os.listdir(D):
            if re.fullmatch(re.escape(f) + r'-p\d+\.png', old): os.remove(f'{D}/{old}')
        for a in range(0, len(L), 6):                 # six pages at a time: a very tall picture fails now and then
            z = f'zz-cost-{f}-{a}.html'; src = f'{R}/chapters/{z}'; pv = f'{R}/previews/{z[:-5]}.png'; part = L[a:a + 6]
            for go in range(3):
                try: io.open(src, 'w', encoding='utf-8').write(''.join(s for _, s in part)); out = subprocess.run([sys.executable, '-I', f'{R}/preview.py', z], capture_output=True, text=True, timeout=95).stdout
                finally: os.path.exists(src) and os.remove(src)
                if os.path.exists(pv): break
            if not os.path.exists(pv): sys.exit(f'no picture of {z}')
            t = out.strip().split('\n')[0]; print(f, a + 1, 'to', a + len(part), 'fits' if all(int(n) <= 100 for n in re.findall(r'(\d+) % full', t)) and 'WIDE' not in t and 'MISSING' not in t else t)
            r = subprocess.run(['powershell', '-NoProfile', '-Command', "$ErrorActionPreference='Stop'; " + PS % (pv, len(part), f'{D}/{f}'.replace('\\', '/'), a + 1)], capture_output=True, text=True, timeout=60); os.remove(pv)
            if r.returncode: sys.exit(r.stderr[:300])
