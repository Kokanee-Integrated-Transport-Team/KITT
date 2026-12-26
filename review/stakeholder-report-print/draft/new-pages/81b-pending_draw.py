"""Draws the pages whose result is still awaited: new-pages/81b-pending.html and its copy in chapters. python -I 81b-pending_draw.py
One look: the amber band "Result pending" with what is awaited, then an empty chart or table of what will be shown.
WHEN A RESULT IS THERE: fill the page from its result.md and take the band off (no call of band()).
Awaited files, all in out-2026-12-24: optimization/result.md (pages 1, 2, 5, 7), beer-rush/result.md (3, 4), dispatcher-training/result.md (6), map-next/result.md (1, 7).
Sources of the few numbers: limit of 30 s per stop = optimization/README.md (loadS, unloadS); three ways of running = the same file; two cars fit in the siding at A = beer-rush/notes.md, FITS;
24 cans = page The Fridge; 5.0 min = 73-dispatcher_draw.py, V['four']; 56 settings, 64 sealed cases, index = dispatcher-training/settings.md, notes.md, score.mjs;
40,905 runs = lines of layout-study/results.jsonl; 2,100 runs = map-95/result.md, Safety and faults; 32 runs = map-p1-opposing/check/r2.jsonl."""
import os, runpy
K = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_kit.py')); Page = K['Page']; INK, GR, LG, BG, BL, GN = (K[k] for k in ('INK', 'GR', 'LG', 'BG', 'BL', 'GN'))
AM, AMF = '#c98a00', '#fff4d9'
def band(p, *wait):
    p.r(0, 84, 1000, 34 + 24*len(wait), AMF, AM, 1.8, 6); p.t(18, 120 if len(wait) == 1 else 132, 'RESULT PENDING', 21, '#8a5c00', 600)
    for i, w in enumerate(wait): p.t(232, 119 + 24*i, ('**Awaited:** ' if i == 0 else '') + w, 18)
def pend(p, x, y, a='middle', z=18): p.t(x, y, 'pending', z, '#8a5c00', 600, a)
def bul(p, x, y, items, dy=30):
    for t in items: p.c(x + 4, y - 6, 4, INK, INK, 0); p.t(x + 20, y, t, 18); y += dy
def grid(p, y, cols, heads, rows, h=66):
    """cols: x of each column (first = left edge); rows: (head, line, line ..., cells); cells None = pending"""
    for x, t in zip(cols, heads): p.t(x, y, t, 17, GR, 400, 'start' if x == cols[0] or x == cols[1] and len(heads) > 3 else 'middle')
    y += 14
    for head, sub, cells in rows:
        p.p(f'M0 {y}H1000', LG, 1.4); p.t(0, y + 40, head, 20, INK, 600)
        for i, s in enumerate(sub): p.t(cols[1], y + (40 if len(sub) == 1 else 30) + 23*i, s, 18)
        for x, c in zip(cols[2:], cells): pend(p, x, y + 40) if c is None else p.t(x, y + 40, c, 18, a='middle')
        y += h
    p.p(f'M0 {y}H1000', LG, 1.4); return y
def p1():
    p = Page('WHICH LAYOUT IS BEST FOR EACH PHASE?', ['Not known yet. The layouts are being compared by price and beer delivery time.'],
             ['No layout is chosen. "As drawn" in this report means the layout map, version 42 of December 25, 2026.'])
    band(p, 'the simulation of all layouts, now running, and the prices of the track supports,', 'the hatches and the machines from their designers.')
    for i, (a, b) in enumerate((('Phase 1', 'Windermere Line'), ('Phase 2', 'Nelson Line'), ('Phase 3', 'BC Rail Port Line'))):
        x = i*350; p.t(x, 212, a, 21, INK, 600); p.t(x + 78, 212, b, 18, GR); p.t(x, 246, 'Beer delivery time', 17, GR)
        p.r(x, 258, 290, 210, BG); p.p(f'M{x} 258V468H{x+290}', INK, 2); p.t(x + 290, 490, 'Price', 17, GR, 400, 'end'); pend(p, x + 145, 370, z=20)
    bul(p, 0, 540, ('**One point for each layout.** The closer to the lower left corner, the better.', '**Beer delivery time:** from the order until the can is delivered, simulated with 30 s per stop at a lift.',
                    '**Price:** only amounts with a source. Parts without a price are listed and left out of the total.'), 34)
    return p
def p2():
    p = Page('SET ROUTES, RANDOM ROUTES OR DISPATCHER?', ['Not known yet. Three ways of running the trains are being simulated, for each phase.'],
             ['In all three ways, no train moves if the trains could then block each other for good.', 'In Phases 1 and 2 the simulated dispatcher is a simple rule: the freight train keeps out of the way of a beer.'])
    band(p, 'the simulation of the three ways in all three phases, now running.')
    y = grid(p, 190, [0, 190, 640, 790, 930], ['Way of running', 'What it means', 'Beer delivery time', 'Laps per hour', 'Kilometres'], [
        ('Set routes', ['Every train keeps its line and its direction.', 'Nothing is planned ahead.'], [None]*3),
        ('Random routes', ['A train without a task draws its way at every', 'turnout. A beer train with an order goes to its place.'], [None]*3),
        ('Dispatcher', ['A program plans all trains ahead.', 'The beer goes first.'], [None]*3)], 80)
    bul(p, 0, y + 46, ('**One such table for each phase.** The layout and the orders are the same for all three ways.', '**Laps:** full laps of the freight and passenger trains.', '**Kilometres at 1:87:** the distance on the layout times 87.'), 34)
    return p
def cars(p, x, y, n):
    w = 13; x -= (n*(w + 3) + 15)/2
    for i in range(n): p.r(x + i*(w + 3), y - 9, w, 11, '#7d7dec', rx=2)
    p.r(x + n*(w + 3), y - 9, 15, 11, BL, rx=3)
def p3():
    p = Page('IS A THIRD BEER TRAIN WORTH IT, AND HOW MANY BEERS PER TRAIN?', ['Not known yet. Trains with one to six beer cars are being simulated, one can on each car.'],
             ['Siding: a second track beside the main track, where one train waits while another passes.', 'Two cars: calculated from the lengths on the layout as drawn, not measured.'])
    band(p, 'the simulation of one to six beer cars per train, now running.')
    X = [330 + 122*i for i in range(6)]; p.t(0, 200, 'Beer cars per train', 17, GR)
    for i, x in enumerate(X): cars(p, x, 184, i + 1); p.t(x, 210, str(i + 1), 20, INK, 600, 'middle')
    y = 224
    for a, b in (('Phase 1', '1 beer train'), ('Phase 2', '2 beer trains'), ('Phase 3', '2 beer trains'), ('Phase 3', '3 beer trains')):
        p.p(f'M0 {y}H1000', LG, 1.4); p.t(0, y + 34, a, 20, INK, 600); p.t(92, y + 34, b, 18)
        for x in X: pend(p, x, y + 34, z=17)
        y += 54
    p.p(f'M0 {y}H1000', LG, 1.4)
    bul(p, 0, y + 44, ('**In each field:** beer delivery time of a single beer, and of the last beer of a large order.', '**Phase 1 has one beer train only.** This is given, not a result.',
                       '**The price counts too:** the siding at A holds two beer cars as drawn. A longer train needs a longer siding.', '**A third beer train** needs a locomotive, cars and a place to wait.'), 34)
    return p
def p4():
    p = Page('WHAT IF SOMEBODY ORDERS 24 BEERS AT ONCE?', ['Not known yet. How long the last beer takes is being simulated.'],
             ['Beer trains with capacity for carrying multiple beers are compared with trains that carry one can.'])
    band(p, 'the simulation of 24 orders at once, now running.')
    for i in range(24):
        x = 12 + i*41; p.r(x, 186, 24, 44, K['BEER'], '#9a6c00', 1.4, 4); p.p(f'M{x+3} 194h18', '#fff', 2)
    p.t(0, 262, '24 cans: one full fridge, as designed', 18, GR)
    p.p('M20 370H980', INK, 3); p.p('M968 362L984 370L968 378', INK, 3)
    for x, a, a2 in ((20, 'Order', ''), (260, 'First beer', 'delivered'), (560, 'Beer number 12', 'delivered'), (860, 'Last beer', 'delivered')):
        p.c(x, 370, 9, '#fff' if x > 20 else BL, BL, 3); an = 'start' if x == 20 else 'middle'; p.t(x - (10 if x == 20 else 0), 408, a, 19, INK, 600, an)
        if a2: p.t(x, 431, a2, 18, a='middle'); pend(p, x, 344, z=20)
    p.t(980, 408, 'time', 17, GR, 400, 'end')
    bul(p, 0, 500, ('**Shown for each phase,** with one beer train in Phase 1, two in Phase 2, and two or three in Phase 3.', '**Shown for one to six beers per train,** because the number of trips decides the time.',
                    '**Known so far:** four orders at once take 5.0 min, typical (simulated, Phase 3, 45 s per stop; see Dispatcher).', '**After the last can** the fridge is empty and must be refilled by hand.'), 36)
    return p
def p5():
    p = Page('ONE FRIDGE OR TWO?', ['Not known yet. One and two loading places are being compared by beer delivery time and price.'],
             ['Creston: an optional place in the kitchen, reached from Phase 2. See Layout and Phasing.'])
    band(p, 'the simulation of the loading places, now running, and the prices of the fridge and the', 'loading lift from their designer.')
    def ic(x, y, n):
        for i in range(n[0]): p.r(x + i*30, y, 22, 34, '#fff', INK, 2, 3); p.p(f'M{x+i*30} {y+12}h22', INK, 1.6)
        for i in range(n[1]): p.p(f'M{x+76+i*26} {y+34}V{y+2}m-7 9l7 -9l7 9', BL, 2.6)
    p.t(0, 206, 'Fridge and lift', 17, GR); p.t(170, 206, 'Where', 17, GR); p.t(470, 206, 'What is added', 17, GR); p.t(790, 206, 'Beer delivery time', 17, GR, 400, 'middle'); p.t(950, 206, 'Price', 17, GR, 400, 'middle'); y = 220
    for n, a, b, add in (((1, 1), 'At A', 'in the wellness room, as drawn', ['nothing']), ((1, 2), 'At A, two lifts', 'the second one on the bypass', ['a second loading lift']),
                         ((1, 1), 'At Creston', 'in the kitchen, in place of A', ['a siding in the kitchen']), ((2, 2), 'At A and at Creston', 'two loading places', ['a second fridge and lift,', 'a siding in the kitchen'])):
        p.p(f'M0 {y}H1000', LG, 1.4); ic(4, y + 21, n); p.t(170, y + 33, a, 20, INK, 600); p.t(170, y + 57, b, 18)
        for i, s in enumerate(add): p.t(470, y + (44 if len(add) == 1 else 33) + 24*i, s, 18)
        pend(p, 790, y + 44); pend(p, 950, y + 44); y += 76
    p.p(f'M0 {y}H1000', LG, 1.4)
    bul(p, 0, y + 44, ('**Two loading places** let two beer trains load at the same time.', '**One fridge** is refilled in one place and needs one 120 V receptacle.', '**Creston needs a siding** of its own, with two more turnouts and their controllers.'), 34)
    return p
def p6():
    p = Page('CAN THE DISPATCHER LEARN?', ['Not known yet. It is being tuned first, then trained, and compared with the dispatcher of today.'],
             ['Tuned: a program tries other values of the settings. Trained: a small model learns from many simulated deliveries.'])
    band(p, 'the results of tuning and training in the simulation, now running.')
    p.t(230, 190, 'Beer index: beer delivery time and waiting together, lower is better', 17, GR); x0 = 230; p.p('M230 206V440', INK, 2)
    for i, (a, b) in enumerate((('Today', 'settings chosen by hand'), ('Tuned', 'best settings found'), ('Trained', 'with a learned model'))):
        y = 220 + 74*i; p.t(212, y + 22, a, 20, INK, 600, 'end'); p.t(212, y + 45, b, 17, INK, 400, 'end')
        if i == 0: p.r(x0, y, 500, 50, BL); p.t(x0 + 516, y + 33, '100', 22, BL, 600); p.t(x0 + 566, y + 32, 'by definition', 17, GR)
        else: p.r(x0, y, 500, 50, '#fff', AM, 2, 0, '8 6'); pend(p, x0 + 250, y + 32, z=20)
    bul(p, 0, 500, ('**What may change:** 56 settings, such as how far ahead it plans and how long a train rests.', '**What never changes:** the safety rules. They are fixed and are not learned.',
                    '**Fair comparison:** the final test uses 64 random cases that stay sealed until the end.', '**Simulation only:** a real train is slower or faster than planned, so real tests must follow.'), 36)
    return p
def p7():
    p = Page('HOW MANY SIMULATIONS WERE RUN?', ['The total is not known yet, because four studies are still running.'], ['One run: one simulated operation of the layout, with its own orders, directions and starting positions.', 'Nothing has been tried on real track. Not in the table: the stops at the lifts, 40,000 short runs for each train and side.'])
    band(p, 'the end of the running studies. The total follows with them.')
    p.t(0, 178, 'Study', 17, GR); p.t(610, 178, 'Runs', 17, GR, 400, 'end'); p.t(660, 178, 'Stop at a lift', 17, GR); p.t(820, 178, 'Status', 17, GR); y = 190
    for a, b, c, s in (('Layout study: which track to build', '40,905', '45 s', 'finished'), ('Dispatcher, final tests', 'approx. 2,100', '45 s', 'finished'), ('Phase 1, trains against each other, final table', '32', '30 s', 'finished'),
                       ('Best layout, ways of running, loading places', None, '30 s', 'running'), ('Beers per train, 24 beers at once', None, '30 s', 'running'), ('Dispatcher that learns', None, '30 s', 'running'), ('Long trains around the wellness room', None, '30 s', 'running')):
        p.p(f'M0 {y}H1000', LG, 1.4); p.t(0, y + 33, a, 19, INK, 600)
        pend(p, 610, y + 33, 'end') if b is None else p.t(610, y + 33, b, 20, a='end')
        p.t(660, y + 33, c, 18); p.t(820, y + 33, s, 18, GN if s == 'finished' else '#8a5c00', 600); y += 52
    p.p(f'M0 {y}H1000', LG, 1.4)
    bul(p, 0, y + 40, ('**Runs differ in length:** from one order to several hours of orders. The number of beers will be shown too.',), 34)
    return p
K['write']('81b-pending.html', [f() for f in (p1, p2, p3, p4, p5, p6, p7)])
