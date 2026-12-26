"""check_book.py: adds the new cost book up again from its csv files and holds it against the old book and the checked list of the rest. Nothing is imported from the calculation."""
import collections, csv, io, os, sys
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__)) + '/'; O = D + '../../cost-book/'
R = lambda f: list(csv.DictReader(io.open(f, encoding='utf-8-sig'))); N = lambda x: float(x or 0); bad = 0
def eq(what, a, b, tol=1.0):
    global bad; ok = abs(a - b) <= tol; bad += not ok; print('ok   ' if ok else 'WRONG', f'{what}: {a:,.1f} against {b:,.1f}')
B = [r for r in R(D + 'cost-book.csv') if r['in the total'] == 'yes']; T = {(t['column'], t['phase']): t for t in R(D + 'totals.csv')}; old = [r for r in R(O + 'cost-book.csv') if r['in the total'] == 'yes']; rest = R(D + 'inputs/rest-lines.csv')
L = ('low', 'middle', 'high')
for p in '123':
    X = [r for r in B if r['phase'] == p]
    for c, n in (('today', 'design of today'), ('lean', 'lean')):
        for l in L: eq(f'Phase {p}, {n}, {l}: lines add up to the total', sum(N(r[f'{c}: to spend {l}']) + N(r[f'acquired {c} (CAD)']) for r in X), N(T[n, p][f'total {l}']), 2)
        eq(f'Phase {p}, {n}: known price + estimate = middle', sum(N(r[f'{c}: known price']) + N(r[f'{c}: estimate']) for r in X), sum(N(r[f'{c}: to spend middle']) for r in X))
    for l in L: eq(f'Phase {p}, old book as printed, {l}', N(T['old cost book', p][f'total {l}']), sum(N(r[f'left to buy {l} (CAD)']) + N(r['acquired money (CAD)']) for r in old if r['phase'] == p), 2 if l == 'middle' else 57)
    add = sum(N(r['today: to spend middle']) for r in X if r['changed against the old book'] and not r['changed against the old book'].startswith('Only the low'))
    eq(f'Phase {p}, today = old book + forgotten parts', N(T['design of today', p]['total middle']), N(T['old cost book', p]['total middle']) + add, 2)
    # against the checked list of everything but shelves and supports, group by group
    a, b = collections.Counter(), collections.Counter()
    for r in X:
        for l in L: a[r['group'], l] += N(r[f'lean: to spend {l}'])
    for r in rest:
        if r['phase'] == p:
            for l in L: b[r['group'].split(' (')[0], l] += N(r[f'simpler {l}'])
    for k in sorted(set(a) | set(b)):
        if abs(a[k] - b[k]) > 1.5: eq(f'Phase {p}, {k[0]}, {k[1]}: lean against the checked list', a[k], b[k], 1.5)
    eq(f'Phase {p}, lean middle against the checked list', sum(v for (g, l), v in a.items() if l == 'middle'), sum(v for (g, l), v in b.items() if l == 'middle'), 5)
S = R(D + 'lean-changes.csv'); eq('changes add up to today less lean', sum(N(r['saves in all']) for r in S), N(T['design of today', 'all']['total middle']) - N(T['lean', 'all']['total middle']), 3)
SH = [r for r in B if r['group'] == 'Shelves and supports']; eq('shelves and supports unchanged', sum(N(r['lean: to spend middle']) for r in SH), sum(N(r['left to buy middle (CAD)']) for r in old if r['group'] == 'Shelves and supports'))
Y = {(r['phase'], r['layout']): r for r in R(D + 'layout-prices.csv')}; PC = {r['piece or place']: r for r in R(D + 'places-and-pieces.csv')}; pc = lambda n: N(PC[n]['lean middle'])
eq('Phase 3, without C', N(Y['3', 'Without the siding at C']['lean against drawn']), -pc('Siding at C'), 2); eq('Phase 3, without C and south office', N(Y['3', 'Without C and without the south office siding']['lean against drawn']), -pc('Siding at C') - pc('South office siding'), 3)
eq('Phase 3, New track', N(Y['3', 'As drawn, with the whole New track proposal']['lean against drawn']), pc('Whole New track proposal, wider shelf'), 3); eq('Phase 3, unloading at B only', N(Y['3', 'Loading at A, unloading at B']['lean against drawn']), -pc('Unloading place D'), 3)
eq('Phase 2, Creston to Nelson as in the old book, today', N(Y['2', 'Loading at Creston, unloading at Nelson']['today total middle']), 36635 + 540 - 64, 4)
for r in R(O + 'cost-book-layouts.csv'):
    m = [y for y in Y.values() if y['phase'] == r['phase'] and y['kind'] == 'track' and y['layout'].split(',')[0] == r['layout'].split(',')[0] and y['layout'] == r['layout']]
    if m: eq(f"Phase {r['phase']}, {r['layout']}: change today = change in the old book", N(m[0]['today against drawn']), N(r['total middle']) - next(N(q['total middle']) for q in R(O + 'cost-book-layouts.csv') if q['phase'] == r['phase']), 2)
eq('every line has a requirement', sum(not r['requirement that causes the cost'] for r in B), 0, 0); eq('every changed line has a reason', sum(abs(N(r['difference lean against today, middle'])) > .01 and not r['reason for the difference'] for r in B), 0, 0)
print('all right' if not bad else f'{bad} wrong')
