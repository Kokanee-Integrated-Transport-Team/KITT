"""check_cost_book.py: works the cost book out again from the raw files, with its own arithmetic (nothing imported from build_cost_book.py).
Reads the csv files, quantities.json and unit_prices.json and compares."""
import csv, io, json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
R = lambda f: list(csv.DictReader(io.open(D + f, encoding='utf-8-sig')))
J = lambda f: json.load(io.open(D + f, encoding='utf-8'))
N = lambda x: float(x or 0)
B, Q, U = J('cost-book.json'), J('quantities.json'), J('unit_prices.json'); bad = 0
def eq(what, a, b, tol=1.0):
    global bad; ok = abs(a - b) <= tol; bad += not ok; print('ok   ' if ok else 'WRONG', f'{what}: {a:,.2f} against {b:,.2f}')
L = [r for r in R('cost-book.csv') if r['in the total'] == 'yes']
for p in '123':
    P = [r for r in L if r['phase'] == p]; a = B['phases_as_drawn'][p]['added']
    eq(f'Phase {p}, to spend = number x unit price', sum(N(r['left to buy']) * N(r['unit price middle']) for r in P), a['to_spend'][1], 2)
    eq(f'Phase {p}, acquired', sum(N(r['acquired money (CAD)']) for r in P), a['acquired'])
    eq(f'Phase {p}, known price', sum(N(r['left to buy middle (CAD)']) for r in P if r['class of the unit price'] == 'KNOWN PRICE'), a['known'])
# from the raw quantities: all parts at list prices, then the list value of the acquired ones taken off, then the changes made only in the cost book
PQ, I = U['price_for_quantity'], {i['id']: i['mid'] for i in U['items']}; base = lambda v: v['base'] if isinstance(v, dict) else v
own = {1: 6*3 + 36 + 4*25 - 4*1.95 + 2*45 + (200-28)*26.0/200, 2: 6*3 - 60*26.0/200, 3: 4*3 + 36 + 45 + 45 - 64*26.0/200 + 13*(I['viacar_est']-I['viacar']) + 11*(I['supHW']-I['supH'])}
for p in (1, 2, 3):
    gross = sum(base(q[f'phase_{p}']) * PQ[k]['mid'] for k, q in Q['quantities'].items() if not PQ[k]['optional']) + own[p]
    if p == 3: gross += base(Q['quantities']['cable_12v']['phase_3']) * (I['w16'] - I['w18'])
    have = 0
    for r in L:
        if r['phase'] == str(p) and (N(r['acquired quantity']) or r['class'].startswith('IN HAND')):
            n = N(r['acquired quantity']) or N(r['quantity']); have += n * N(r['unit price middle']) if r['component'].find('decoders, with') < 0 and r['component'].find('Steel wire') < 0 else 0
    eq(f'Phase {p}, to spend from the raw files', gross - have, B['phases_as_drawn'][str(p)]['added']['to_spend'][1], 12)
S = R('cost-book-sidings.csv')
for s in B['sidings'].values():
    P = [r for r in S if r['siding'] == s['siding'] and r['in the price'] == 'yes']; v = sum(N(r['quantity']) * N(r['unit price middle']) for r in P)
    eq(s['siding'], v, s['price'][1]); eq(s['siding'] + ', known and estimate', sum(N(r['known price part']) + N(r['estimate part']) for r in P), s['price'][1])
O = R('cost-book-options.csv')
for x in B['pieces']: eq('Piece: ' + x['piece'], sum(N(r['quantity']) * N(r['unit price middle']) for r in O if r['piece'] == x['piece'] and r['in the price'] == 'yes'), x['price'][1])
one = {x['option']: x['price'][1] for x in B['pieces']}; IN = {x['option'] for x in B['pieces'] if x['in_layout_as_drawn']}
for p, lay in B['layouts'].items():
    for x in lay:
        if x['options'] and p == '3': eq(f"Phase {p}: {x['layout']}", sum(one[o] * (-1 if o.startswith('no_') else 1) for o in x['options']), x['difference_to_spend'][1], 15)
print('all right' if not bad else f'{bad} wrong')
