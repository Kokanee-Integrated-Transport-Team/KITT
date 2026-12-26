"""build_cost_book.py: the new version of the cost book, two columns for every line: 'design of today' and 'lean'.
  python take_times.py          beer times  -> beer-times.csv (only times)
  python build_cost_book.py     prices      -> cost-book.csv, totals.csv, lean-changes.csv, places-and-pieces.csv, layout-prices.csv (only prices)
                                both joined -> layouts.csv, cost-book.md, book.json (for the pages)
Change a price: lean_inputs.py. The support designer's price: SHELVES in lean_inputs.py."""
import csv, io, json, os, runpy, sys
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, D)
import lean_inputs as LI
E = {s: runpy.run_path(D + 'engine.py', init_globals={'SCEN': s}) for s in ('old', 'today', 'lean')}
PH = (1, 2, 3); KN = 'KNOWN PRICE'; SC = ('today', 'lean')
isS = lambda x: x['group'].startswith('Shelves')
def total(s, lines, f=lambda x: True):
    t = E[s]['tot'](lines, f=f)
    if s != 'old': t['total'] = [t['acquired'] + v for v in t['to_spend']]      # what is paid is paid, also in the low and the high case (the old book differs there by up to $56)
    if LI.SHELVES and s != 'old':                       # the support designer's price in place of today's lines
        for p in PH:
            X = [x for x in lines if x['phase'] == p and isS(x) and f(x)]
            if X:
                B = [sum(x['to_buy_money'][l] for x in E[s]['BASE'] if x['phase'] == p and isS(x)) for l in range(3)]
                for l in range(3): d = LI.SHELVES[p][l] - B[l]; t['total'][l] += d; t['to_spend'][l] += d
                t['estimate'] += LI.SHELVES[p][1] - B[1]
    return t
def wcsv(f, head, rs):
    with io.open(D + f, 'w', encoding='utf-8-sig', newline='') as h: w = csv.writer(h); w.writerow(head); w.writerows(rs)
g = lambda x: (f'{x:.2f}'.rstrip('0').rstrip('.') or '0') if isinstance(x, float) else x

# ------------------------------------------------------------ every line, two columns
ROW = {}
for s in E:
    for x in E[s]['BASE']:
        r = ROW.setdefault((x['phase'], x['component']), {'phase': x['phase'], 'component': x['component'], 'group': x['group'], 'unit': x['unit'], 'optional': x['optional'], 'name': E[s]['C'][x['component']]['name'], 'note': x['note']})
        z = r.setdefault(s, {'q': 0.0, 'acq': 0.0, 'known': 0.0, 'est': 0.0, 'buy': [0.0] * 3}); z['q'] = float(E[s]['C'][x['component']]['q'][x['phase']][1])
        z['acq'] += x['acquired_money'][1]; z['known' if x['class_of_price'] == KN else 'est'] += x['to_buy_money'][1]; z['buy'] = [a + b for a, b in zip(z['buy'], x['to_buy_money'])]; r['hand'] = r.get('hand') or bool(x['in_hand_no_payment'])
NIL = {'q': 0.0, 'acq': 0.0, 'known': 0.0, 'est': 0.0, 'buy': [0.0] * 3}
for r in ROW.values():
    for s in E: r.setdefault(s, dict(NIL))
    r['name'] = E['today']['C'].get(r['component'], {'name': r['name']})['name']
    k = r['component']; o, t, l = r['old'], r['today'], r['lean']; ne = lambda a, b: any(abs(i - j) > .005 for i, j in zip(a, b))
    r['new'] = LI.FORGOTTEN[k] if k in LI.FORGOTTEN else ''
    if not r['new'] and ne(o['buy'], t['buy']): r['new'] = LI.RANGE + {'stop_button_2': 'the cheapest type is not confirmed to be forced open', 'hatch_node': 'the hatch controllers stay in every case', 'loading_lift': 'one is reported constructed, then nothing is left to pay', 'drill_hire': 'nothing to pay if the firm has the tools'}[k]
    r['why'] = r['sv'] = ''
    if k != 'optional' and (ne(t['buy'], l['buy']) or abs(t['acq'] - l['acq']) > .005):
        r['sv'] = LI.WHY[k]; r['why'] = LI.LEAN[r['sv']][0]
        if k == 'filament_kg': r['sv'], r['why'] = (('spool', LI.LEAN['spool'][0] + '; 1.8 kg (4 lb) moves to Phase 3 with the controllers') if r['phase'] == 1 else ('late', LI.LEAN['late'][0]))
    r['req'] = ('Track on a shelf approximately 2.3 m (7 ft 6 in) above the floor', '', 'Track support designer', '') if isS(r) else LI.REQ.get(k, ('For looks only, in no total', 'All of it', 'Owners', 'None'))
if LI.SHELVES:                                          # one line for each phase in place of today's lines
    for r in ROW.values():
        if isS(r) and not r['optional']: [r[s].update(known=0.0, est=0.0, buy=[0.0] * 3) for s in SC]; G = r['group']
    for p in PH: ROW[p, 'support_design'] = {'phase': p, 'component': 'support_design', 'group': G, 'unit': 'phase', 'optional': False, 'name': 'Shelves and supports, price from the support design', 'note': '', 'hand': False, 'old': dict(NIL), **{s: {**NIL, 'q': 1.0, 'est': LI.SHELVES[p][1], 'buy': list(LI.SHELVES[p])} for s in SC}, 'new': '', 'why': '', 'sv': '', 'req': ('Track on a shelf approximately 2.3 m (7 ft 6 in) above the floor', '', 'Track support designer', '')}
LINES = sorted((r for r in ROW.values()), key=lambda r: (r['phase'], E['old']['ORDER'].index(r['group'])))
def cls(r):
    if isS(r): return LI.SHELF_NOTE
    z = r['lean'] if any(r['lean']['buy']) or r['lean']['acq'] else r['today']; w = [n for n, v in (('acquired', z['acq']), ('known price', z['known']), ('estimate', z['est'])) if v > .004]
    return 'in hand, no payment on record' if r['hand'] and not w else ' and '.join(w) or ('high figure only' if max(z['buy']) else 'no money')
wcsv('cost-book.csv', ['phase', 'group', 'component', 'unit', 'quantity today', 'quantity lean', 'class of the lean column', 'acquired today (CAD)', 'acquired lean (CAD)', 'today: to spend low', 'today: to spend middle', 'today: to spend high', 'today: known price', 'today: estimate', 'lean: to spend low', 'lean: to spend middle', 'lean: to spend high', 'lean: known price', 'lean: estimate', 'difference lean against today, middle', 'reason for the difference', 'how sure', 'who must accept it', 'changed against the old book', 'requirement that causes the cost', 'what falls away if it changes', 'who may change it', 'risk', 'in the total'],
     [[r['phase'], r['group'].split(' (')[0], r['name'], r['unit'], g(r['today']['q']), g(r['lean']['q']), cls(r), g(r['today']['acq']), g(r['lean']['acq']), *(g(v) for v in r['today']['buy']), g(r['today']['known']), g(r['today']['est']), *(g(v) for v in r['lean']['buy']), g(r['lean']['known']), g(r['lean']['est']),
       g(r['lean']['buy'][1] + r['lean']['acq'] - r['today']['buy'][1] - r['today']['acq']), r['why'], LI.LEAN[r['sv']][1] if r['sv'] else '', LI.LEAN[r['sv']][3] if r['sv'] else '', r['new'], *r['req'], 'no, for looks only' if r['optional'] else 'yes'] for r in LINES if r['optional'] is not None])

# ------------------------------------------------------------ totals
TOT = {}
for s in E:
    for p in (*PH, 'all'):
        f = lambda x: p == 'all' or x['phase'] == p
        a, sh = total(s, E[s]['BASE'], f), total(s, E[s]['BASE'], lambda x: f(x) and isS(x)); TOT[s, p] = {**a, 'shelves': sh['to_spend'], 'rest': [i - j for i, j in zip(a['total'], sh['total'])], 'known_rest': a['known'] - sh['known'], 'estimate_rest': a['estimate'] - sh['estimate']}
NAME = {'old': 'old cost book', 'today': 'design of today', 'lean': 'lean'}
wcsv('totals.csv', ['column', 'phase', 'total low', 'total middle', 'total high', 'acquired', 'to spend low', 'to spend middle', 'to spend high', 'of it known price', 'of it estimate, shelves and supports left out', 'of it shelves and supports, waiting for their design'],
     [[NAME[s], p, *(round(v) for v in t['total']), round(t['acquired']), *(round(v) for v in t['to_spend']), round(t['known']), round(t['estimate_rest']), round(t['shelves'][1])] for (s, p), t in TOT.items()])
SV = []
for k, (title, sure, cond, who, risk) in LI.LEAN.items():
    d = [sum(r['today']['buy'][1] + r['today']['acq'] - r['lean']['buy'][1] - r['lean']['acq'] for r in LINES if r['phase'] == p and r['sv'] == k and not r['optional']) for p in PH]
    if k in ('spool', 'late'):                          # the filament line of Phase 1 holds both
        m = 1.8 * 30 * (1 if k == 'late' else -1); d[0] += m
    SV.append({'id': k, 'title': title, 'sure': sure, 'cond': cond, 'who': who, 'risk': risk, 'save': d, 'all': sum(d)})
SV.sort(key=lambda x: -x['all'])
wcsv('lean-changes.csv', ['change', 'saves Phase 1', 'saves Phase 2', 'saves Phase 3', 'saves in all', 'how sure', 'what must be accepted', 'who', 'risk'], [[x['title'], *(round(v) for v in x['save']), round(x['all']), x['sure'], x['cond'], x['who'], x['risk']] for x in SV])

# ------------------------------------------------------------ layouts: prices only
r10 = lambda v: f'${int(v / 10 + .5) * 10:,}' if v >= 0 else f'−${int(-v / 10 + .5) * 10:,}'
def table_stays(s): return dict(table_stays=True, extra={'controller_parts_early': {1: [-4] * 3, 3: [4] * 3}} if s == 'lean' else None)
def triangle(s):
    e = E[s]['triangle'](); return dict(extra={k: v for k, v in e.items() if s != 'lean' or k not in E[s]['hut']})      # lean: its controller waits already
O1 = [('As drawn', (), 'base', '', {}), ('Without the passing track at A', ('no_passing_A',), 'no WQ', 'A third fewer laps. Phase 3 needs this track', {}),
      ('As drawn, the test table stays, without power', (), 'base', 'Turnouts, track, detectors and readers of the table are bought again', {'f': table_stays}),
      ('As drawn, 3.5 m (12 ft) of the lounge triangle waits for Phase 2', (), None, 'Trains cannot turn in Phase 1. The money moves to Phase 2', {'f': triangle})]
O2 = [('As drawn, with the siding at C', (), 'base', '', {}), ('Without the siding at C', ('no_siding_C',), 'no WB', 'Not possible if C becomes an unloading place', {}),
      ('Without C and without the passing track at A', ('no_siding_C', 'no_passing_A'), 'no WQ+WB', 'Phase 3 needs the track at A', {}),
      ('Without C, with a short leg beside the wellness room', ('no_siding_C', 'short_leg_TB'), 'no WB plus TB', 'The long train no longer passes the wellness room. It uses the lounge triangle: part of the late controllers is then needed in Phase 2', {}),
      ('Without C, with the long cut-off', ('no_siding_C', 'long_shortcut'), 'no WB plus CO', 'The long train no longer passes the wellness room. Room not measured. Higher price: shelf and steel of its own', {}),
      ('As drawn, with a kitchen south siding', ('siding_kitchen_south',), 'base plus S2', 'Room not measured', {})]
O3 = [('As drawn, with the siding at C', (), 'base', '', {}), ('Without the siding at C', ('no_siding_C',), 'no WB', 'If the long trains rest in turn', {}),
      ('Without C and without the south office siding', ('no_siding_C', 'no_office_south'), 'no WB+SS', '', {}), ('Without C, with a kitchen south siding', ('no_siding_C', 'siding_kitchen_south'), 'no WB plus S2', 'Room not measured', {}),
      ('As drawn, with a short leg at the offices', ('short_leg_TS',), 'base plus TS', 'Takes most full laps away', {}), ('As drawn, with a short leg beside the wellness room', ('short_leg_TB',), 'base plus TB', 'Long trains no longer pass the wellness room', {}),
      ('Without C, with a kitchen south siding and the long cut-off', ('no_siding_C', 'siding_kitchen_south', 'long_shortcut'), 'no WB plus S2+CO', 'Long trains no longer pass the wellness room. Room not measured. Higher price: shelf and steel of its own', {}),
      ('As drawn, with the whole New track proposal', ('new_track',), 'NT', 'Long trains no longer pass the wellness room. Higher price: shelf and steel of its own', {})]
OWN = {'long_shortcut': 'long_shortcut_own', 'new_track': 'new_track_own'}; U = {'b': 'B', 'c': 'C', 'd': 'D', 'n': 'Nelson'}; UB = {2: 'unload_C', 3: 'unload_Nelson'}
def places(p, load, un):
    """what is bought or moved for a set of places. Phase 1 has one set of unloading machines (B), Phase 3 a second one (D)"""
    o, n = [], []
    if 'n' in un: o.append('siding_nelson')
    if load != 'A': o += ['siding_creston', 'load_creston_instead' if load == 'Creston' else 'load_creston_extra']; n.append('Loading machines move from A to Creston' if load == 'Creston' else 'Second fridge and lift')
    sets = 1 if p == 2 else 2; more = len(un) - sets
    if more < 0: o.append('unload_D_out'); n.append('One set of unloading machines fewer')
    if more > 0: o += ['unload_C', 'unload_Nelson'][:more]; n.append(f"{more} more set{'s' if more > 1 else ''} of unloading machines")
    moved = [q for q in ('b', 'd') if q not in un and (q == 'b' or p == 3)]; use = [q for q in un if q not in ('b', 'd' if p == 3 else '')]
    if moved and use and not (more < 0 and moved == ['d']): n.append('Unloading machines move; their longer cables are not priced')
    elif moved == ['b'] and un == 'd': n.append('Unloading machines move from B; their longer cables are not priced')
    if 'c' in un: n.append('C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn')
    return tuple(o), '. '.join(n)
PR = []
def price(p, kind, name, o, key, note, load, un, f=None):
    x = {'phase': p, 'kind': kind, 'name': name, 'key': key, 'load': load, 'un': un, 'note': note, 'options': list(o)}
    for s in SC:
        k = f(s) if f else {}; x[s] = total(s, E[s]['book'](o, p, **k))
        x[s]['diff'] = x[s]['total'][1] - total(s, E[s]['book']((), p))['total'][1]
        if set(o) & set(OWN): x[s]['own'] = total(s, E[s]['book']([OWN.get(i, i) for i in o], p))['total'][1] - x[s]['total'][1]
    PR.append(x)
for p, L in ((1, O1), (2, O2), (3, O3)):
    for n, o, key, note, k in L: price(p, 'track', n, o, key, note, 'A', 'bd' if p == 3 else 'b', k.get('f'))
TM = list(csv.DictReader(io.open(D + 'beer-times.csv', encoding='utf-8-sig')))
for t in TM:
    p = int(t['phase']); lo, un = t['loading at'], t['unloading at']
    if t['layout key'] == 'base' and (lo, un) != ('A', 'bd' if p == 3 else 'b'):
        o, note = places(p, lo, un); w = lambda L: L[0] if len(L) == 1 else ', '.join(L[:-1]) + ' and ' + L[-1]
        price(p, 'places', f"Loading at {'A and Creston' if lo == 'both' else lo}, unloading at {w([U[c] for c in un])}", o, 'base', note, lo, un)
wcsv('layout-prices.csv', ['phase', 'kind', 'layout', 'layout key', 'loading at', 'unloading at', 'lean total low', 'lean total middle', 'lean total high', 'extra if the cut-off needs a shelf of its own', 'acquired', 'lean still to spend low', 'lean still to spend', 'lean still to spend high', 'lean against drawn', 'today total middle', 'today still to spend', 'today against drawn', 'note'],
     [[x['phase'], x['kind'], x['name'], x['key'] or 'not simulated', x['load'], x['un'], *(round(v) for v in x['lean']['total']), round(x['lean'].get('own', 0)) or '', round(x['lean']['acquired']), *(round(v) for v in x['lean']['to_spend']), round(x['lean']['diff']), round(x['today']['total'][1]), round(x['today']['to_spend'][1]), round(x['today']['diff']), x['note']] for x in PR])

# ------------------------------------------------------------ pieces and places by themselves
PC = []
OPN = [('no_passing_A', 'Passing track at A', -1), ('no_siding_C', 'Siding at C', -1), ('no_office_north', 'North office siding', -1), ('no_office_south', 'South office siding', -1), ('siding_creston', 'Creston siding', 1), ('siding_nelson', 'Nelson siding', 1), ('siding_kitchen_south', 'Kitchen south siding', 1), ('long_shortcut', 'Long cut-off, on a wider shelf', 1), ('long_shortcut_own', 'Long cut-off, on a shelf and steel of its own', 1), ('short_leg_TB', 'Short leg beside the wellness room', 1), ('short_leg_TS', 'Short leg at the offices', 1), ('new_track', 'Whole New track proposal, wider shelf', 1), ('new_track_own', 'Whole New track proposal, own shelf for the cut-off', 1), ('unload_C', 'Unloading place C', 1), ('unload_Nelson', 'Unloading place Nelson', 1), ('unload_D_out', 'Unloading place D', -1), ('load_creston_extra', 'Second loading place at Creston', 1), ('load_creston_instead', 'Loading moves from A to Creston', 1)]
def piece(s, o, k):
    e = E[s]; v = [0.0] * 3
    for c, ch in e['OPT'][o]['change'].items():
        if e['C'][c]['optional']: continue
        for l in range(3): v[l] += k * sum(e['t3'](n)[l] for n in ch.values()) * sum(e['price'][i][0][l] * f[l] for i, f in e['flat'](e['C'][c]['made']))
    return v
for o, n, k in OPN: PC.append({'option': o, 'name': n, 'drawn': k < 0, 'today': piece('today', o, k), 'lean': piece('lean', o, k)})
wcsv('places-and-pieces.csv', ['piece or place', 'in the layout as drawn', 'today low', 'today middle', 'today high', 'lean low', 'lean middle', 'lean high'], [[x['name'], 'yes' if x['drawn'] else 'no', *(round(v) for v in x['today']), *(round(v) for v in x['lean'])] for x in PC])

# ------------------------------------------------------------ prices and times joined
TK = {(int(t['phase']), t['long trains'], t['layout key'], t['loading at'], t['unloading at']): t for t in TM}
F = lambda v: float(v) if v not in ('', None) else None
def tm(x, mode):
    t = TK.get((x['phase'], mode, x['key'], x['load'], x['un'])) if x['key'] else None
    return {'mean': F(t['average beer min']), 'worst': F(t['longest beer min']), 'free': F(t['beers never held behind a long train %']), 'laps': [v for v in (F(t['full laps per hour freight']), F(t['full laps per hour passenger'])) if v is not None], 'change': [F(t[k]) for k in ('change of the average against the layout as drawn s', 'change low s', 'change high s')], 'stop': int(t['stop at each lift s'])} if t else None
for x in PR: x['time'] = tm(x, 'rest in turn' if x['phase'] == 3 else 'one long train'); x['never'] = tm(x, 'never rest') if x['phase'] == 3 else None
STOP = sorted({int(t['stop at each lift s']) for t in TM}); assert len(STOP) == 1, 'never mix times of two stop lengths'
lp = lambda t: ' / '.join(f'{v:.1f}' for v in t['laps']) if t else ''
wcsv('layouts.csv', ['phase', 'kind', 'layout', 'lean total', 'highest lean total if the cut-off needs a shelf of its own', 'lean still to spend', 'lean against drawn', 'average beer min', 'longest beer min', 'beers that never wait %', 'full laps per hour (freight / passenger)', 'change of the average s', 'change low s', 'change high s', 'never rest: average beer min', 'never rest: beers that never wait %', 'never rest: full laps', 'stop at each lift s', 'note'],
     [[x['phase'], x['kind'], x['name'], round(x['lean']['total'][1]), round(x['lean']['total'][1] + x['lean']['own']) if 'own' in x['lean'] else '', round(x['lean']['to_spend'][1]), round(x['lean']['diff']), *((t['mean'], t['worst'], t['free'], lp(t), *(('',) * 3 if t['change'][0] is None else t['change'])) if (t := x['time']) else ('not simulated', *[''] * 6)), *((n['mean'], n['free'], lp(n)) if (n := x['never']) else ('', '', '')), STOP[0], x['note']] for x in PR])
# dollars for one second, from the smaller to the larger layout, over the same simulated orders
def sec(p, a, b, what):
    X = {x['key']: x for x in PR if x['phase'] == p and x['kind'] == 'track' and x['key'] and 'test table' not in x['name']}; A, B = X[a], X[b]; d = B['lean']['total'][1] - A['lean']['total'][1]; s = A['time']['change'][0] - B['time']['change'][0]
    r = (B if a == 'base' else A)['time']['change'] if 'base' in (a, b) else None; ok = s > 0 and not (r and r[1] < 0 < r[2]) and abs(s) > 1.5      # a range that holds zero: no difference shown
    return {'phase': p, 'what': what, 'money': d, 'spend': B['lean']['to_spend'][1] - A['lean']['to_spend'][1], 'seconds': s, 'per_second': d / s if ok else None, 'own': (d + B['lean']['own']) / s if ok and 'own' in B['lean'] else None, 'range_s': r}
SEC = [sec(1, 'no WQ', 'base', 'Passing track at A'), sec(2, 'no WQ+WB', 'no WB', 'Passing track at A'), sec(2, 'no WB', 'no WB plus CO', 'Long cut-off, without the siding at C'), sec(2, 'no WB', 'no WB plus TB', 'Short leg beside the wellness room, without the siding at C'), sec(2, 'no WB', 'base', 'Siding at C'), sec(2, 'base', 'base plus S2', 'Kitchen south siding'),
       sec(3, 'no WB+SS', 'no WB', 'South office siding'), sec(3, 'no WB', 'base', 'Siding at C'), sec(3, 'base', 'base plus TS', 'Short leg at the offices'), sec(3, 'base', 'base plus TB', 'Short leg beside the wellness room'), sec(3, 'base', 'NT', 'Whole New track proposal')]
wcsv('price-of-a-second.csv', ['phase', 'piece', 'lean price (CAD)', 'beer faster by s', 'dollars for one second', 'dollars for one second, shelf of its own'], [[x['phase'], x['what'], round(x['money']), round(x['seconds'], 1), round(x['per_second'], 1) if x['per_second'] else 'no measurable gain', round(x['own'], 1) if x['own'] else ''] for x in SEC])
_t = next(x for x in PR if 'test table' in x['name']); _t['note'] = f"{r10(_t['lean']['to_spend'][1] - PR[0]['lean']['to_spend'][1])} more to spend: " + _t['note'][0].lower() + _t['note'][1:]
json.dump({'stop': STOP[0], 'totals': {f'{s} {p}': t for (s, p), t in TOT.items()}, 'savings': SV, 'layouts': PR, 'pieces': PC, 'seconds': SEC, 'lines': LINES, 'choices': list(csv.DictReader(io.open(D + 'inputs/choices.csv', encoding='utf-8-sig')))}, io.open(D + 'book.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1, default=lambda o: None)

# ------------------------------------------------------------ the page to read
sg = lambda v: 'same' if abs(v) < 5 else ('+' if v > 0 else '') + r10(v)
rng = lambda v: f'{r10(v[0])} to {r10(v[2])}'
o = []; W = o.append
def T(head, rs, left=1, tail=0): n = len(head); W('| ' + ' | '.join(head) + ' |'); W('|' + '|'.join('---' if i < left or i >= n - tail else '---:' for i in range(n)) + '|'); [W('| ' + ' | '.join(str(c) for c in r) + ' |') for r in rs]; W('')
A = {(s, p): TOT[s, p] for s in E for p in (*PH, 'all')}; X = lambda s, k, f=r10: [f(A[s, p][k][1] if isinstance(A[s, p][k], list) else A[s, p][k]) for p in (*PH, 'all')]
W('# KITT cost book, new version: design of today and lean\n')
W(f"**Design of today {r10(A['today', 'all']['total'][1])}. Lean {r10(A['lean', 'all']['total'][1])}, if every condition in section 2 is accepted.** The old book said {r10(A['old', 'all']['total'][1])}.\n")
W(f"- {r10(A['lean', 'all']['acquired'])} of each figure is already acquired.\n- Shelves and supports, {r10(A['lean', 'all']['shelves'][1])}, are the same in both columns: {LI.SHELF_NOTE}. One switch replaces them (`SHELVES` in `lean_inputs.py`).\n- Without shelves and supports: today {r10(A['today', 'all']['rest'][1])}, lean {r10(A['lean', 'all']['rest'][1])}.\n- Canadian dollars, before tax and shipping. No labour except contractor work, no spares, no contingency.\n- Estimates are from general knowledge. No seller was read, nothing on site is measured.\n")
W('## 1. Each phase, as drawn\n')
T(['', 'Phase 1', 'Phase 2', 'Phase 3', 'All phases'], [['Old cost book', *X('old', 'total')], ['**Design of today**', *X('today', 'total')], ['Design of today, low to high', *[rng(A['today', p]['total']) for p in (*PH, 'all')]], ['**Lean**', *X('lean', 'total')], ['Lean, low to high', *[rng(A['lean', p]['total']) for p in (*PH, 'all')]],
   ['Lean: already acquired', *X('lean', 'acquired')], ['Lean: still to spend', *X('lean', 'to_spend')], ['of that, known price', *X('lean', 'known')], ['of that, estimate', *X('lean', 'estimate_rest')], ['of that, shelves and supports, waiting for their design', *X('lean', 'shelves')]])
gs = list(dict.fromkeys(r['group'] for r in LINES)); gm = lambda s, q, p=None: sum(r[s]['buy'][1] + r[s]['acq'] for r in LINES if r['group'] == q and not r['optional'] and p in (None, r['phase']))
T(['Group', *[f'Phase {p}, {n}' for p in PH for n in SC], 'All, today', 'All, lean'], [[q.split(' (')[0], *(r10(gm(s, q, p)) for p in PH for s in SC), r10(gm('today', q)), r10(gm('lean', q))] for q in sorted(gs, key=lambda q: -gm('today', q)) if gm('today', q) > 1])
W('Added against the old book, in both columns:\n'); [W(f"- ${sum(r['today']['buy'][1] for r in LINES if r['component'] == k):,.0f}: {t[0].lower()}{t[1:]}.") for k, t in LI.FORGOTTEN.items()]; W('')
W('## 2. From today to lean\n')
T(['Change', 'Phase 1', 'Phase 2', 'Phase 3', 'All', 'How sure', 'What must be accepted', 'Who', 'Risk'], [[x['title'], *(r10(v) if abs(v) >= 5 else '$0' for v in (*x['save'], x['all'])), x['sure'], x['cond'], x['who'], x['risk']] for x in SV], 1, 5)
W('- A positive figure is money saved. None of them is certain today.\n- The late controllers move money, they save none.\n')
W('## 3. Layouts: price against beer time\n')
W(f"- Prices: lean, earlier phases included, everything as in section 1. Every layout holds the same shelves and supports input; the difference between two layouts is much surer than the total.\n- Beer times: finished layout study, **{STOP[0]} s stops at each lift**, simulated with single orders. The runs with 30 s stops are not finished.\n- Beers that never wait: not held behind a long train. Full laps: through the wellness room, in Phase 3 freight / passenger train.\n- Phase 3: the long trains rest in turn.\n")
def tr(x):
    t = x['time']; ow = x['lean'].get('own'); b = lambda v: r10(v) + (f' to {r10(v + ow)}' if ow else '')
    return [x['name'], b(x['lean']['total'][1]), b(x['lean']['to_spend'][1]), sg(x['lean']['diff']) + (f" to {sg(x['lean']['diff'] + ow)}" if ow else '') if x['lean']['diff'] or 'As drawn' not in x['name'] else 'drawn', *((f"{t['mean']:.2f} min", f"{int(t['free'] + .5)} %", lp(t)) if t else ('not simulated', '', '')), x['note']]
Hd = ['Layout or places', 'Total, lean', 'Still to spend', 'Against drawn', 'Average beer', 'Never wait', 'Full laps per hour', 'Note']; MAIN = {2: ['c', 'n', 'bc', 'bn', 'b', 'bcn'], 3: ['b', 'd', 'n', 'bd', 'bcd', 'bdn', 'bcdn']}
S_ = {(x['phase'], x['what']): x for x in SEC}; ps = lambda p, w: S_[p, w]
def cost(p, w):                                       # one sentence part for one piece; says so when nothing is measurable
    x = S_[p, w]; own = f" to ${x['own']:.0f}" if x['own'] else ''
    return f"approximately ${x['per_second']:.0f}{own} ({x['seconds']:.0f} s faster)" if x['per_second'] else 'no measurable gain'
A1 = S_[1, 'Passing track at A']
SAY = {1: f"What one second costs: passing track at A {cost(1, 'Passing track at A')}; ${A1['spend'] / A1['seconds']:.0f} of it is new money, because part of it is already paid.",
       2: f"What one second costs: passing track at A {cost(2, 'Passing track at A')}; then the long cut-off {cost(2, 'Long cut-off, without the siding at C')} or the short leg {cost(2, 'Short leg beside the wellness room, without the siding at C')}, both of which take the long train out of the wellness room. Siding at C: {cost(2, 'Siding at C')}.",
       3: f"What one second costs: south office siding {cost(3, 'South office siding')}. Siding at C: {cost(3, 'Siding at C')}. Short legs and New track proposal: " + ('no measurable gain.' if not any(S_[3, w]['per_second'] for w in ('Short leg at the offices', 'Short leg beside the wellness room', 'Whole New track proposal')) else 'see price-of-a-second.csv.')}
for p in PH:
    W(f'### Phase {p}\n\n**{SAY[p]}**\n'); T(Hd, [tr(x) for x in PR if x['phase'] == p and (x['kind'] == 'track' or x['un'] in MAIN[p])], 1, 1)
W('- Phase 1: the freight train now runs against the beer train (decided after this study). The options were not simulated that way; all trains run the same way round here.\n- The prices hold the parts for shorter stops; the times here do not yet count them.')
W('- All 66 sets of places: `layouts.csv`. Places serve different people, so a faster place is not a faster beer for the same person.\n- D is fast only because a loaded can already waits there.\n- C needs approximately 2.9 m (9 ft 6 in) between its turnouts for unloading, 1.2 m (4 ft) is drawn.\n- The study over all places and directions gives, for Phase 3: passing track at A 79 s, north office siding 90 s, south office siding 34 s for the average beer.\n- **The cheapest seconds are at the lift, not in the track:** one light beam, approximately $9, shortens the loading stop from 34 s to 20 s. Calculated, not simulated; the second safety check is still to be done.\n')
W('## 4. Each piece and place by itself, price to buy\n'); T(['Piece or place', 'As drawn', 'Today', 'Lean', 'Lean, low to high'], [[x['name'], 'yes' if x['drawn'] else 'no', r10(x['today'][1]), r10(x['lean'][1]), rng(x['lean'])] for x in PC], 2)
W('## 5. Choices of the owners, in no column\n'); CHO = list(csv.DictReader(io.open(D + 'inputs/choices.csv', encoding='utf-8-sig')))
for c in CHO:
    if c['choice'].startswith('Unloading place D'): c.update(zip(('low', 'middle', 'high'), next(x['lean'] for x in PC if x['option'] == 'unload_D_out')))      # with its wired latch, as in this book
T(['Choice', 'Low', 'Middle', 'High', 'Effect or risk'], [[c['choice'], *(r10(float(c[k])) for k in ('low', 'middle', 'high')), c['effect or risk']] for c in CHO], 1, 1)
W('## 6. Files\n\n- `cost-book.csv`: every line in both columns, with reason, requirement, what falls away, who may change it, risk.\n- `totals.csv`, `lean-changes.csv`, `places-and-pieces.csv`, `layout-prices.csv`: prices only.\n- `beer-times.csv`: times only, written by `take_times.py`.\n- `layouts.csv`, `price-of-a-second.csv`: both joined.\n- `check_book.py`: adds everything up again.')
io.open(D + 'cost-book.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(o) + '\n')
if __name__ == '__main__':
    for k, t in TOT.items(): print(k, [round(v) for v in t['total']], round(t['acquired']), 'known', round(t['known']), 'est without shelves', round(t['estimate_rest']), 'shelves', round(t['shelves'][1]))
    for x in SV: print(x['id'], [round(v) for v in x['save']], round(x['all']), x['sure'])
    for x in PR:
        if x['kind'] == 'track' or x['un'] in ('n', 'b', 'c', 'd', 'bc'): print(x['phase'], x['name'], round(x['lean']['total'][1]), round(x['lean'].get('own', 0)), round(x['lean']['to_spend'][1]), round(x['lean']['diff']), round(x['today']['diff']), x['time'] and (x['time']['mean'], x['time']['free'], lp(x['time'])))
    for x in SEC: print(x)
    for x in PC: print(x['name'], [round(v) for v in x['today']], [round(v) for v in x['lean']])
