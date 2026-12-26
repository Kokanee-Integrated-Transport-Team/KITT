"""Draws 11-loading.html, three pages on the stops at the lifts.   Run: python -I 11-loading_draw.py
Seconds: lift-design/waiting-with-can.md sections 10 (A) and 11 (B). Delivery times: signal-parts/build_loading.py (map-95, one order at a time,
45 s + 45 s against 20 s + 26 s; 40 to 251 orders per bar). The 30 s of the simulations: decision of 2026-12-25."""
import os, runpy
K = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_kit.py')); Page, write = K['Page'], K['write']
INK, GR, LG, BL, RD, GN = (K[k] for k in ('INK', 'GR', 'LG', 'BL', 'RD', 'GN')); MID = '#a9aebd'
def dot(p, y, s): p.c(5, y - 6, 4, BL, BL, 0); p.t(20, y, s, 18)

# ---- page 1
p = Page('HOW LONG DOES A TRAIN STAND AT A LIFT?', ['Approximately 20 s for loading and 28 s for unloading, as decided.', 'With reserve: 23 s and 30 s. The simulations assume 30 s for each.'],
         ['Seconds are calculated or assumed, not measured. Simulations with 45 s per stop, elsewhere in this report, follow the first design.', 'Not included: slowing down to stop exactly at a lift, 12 to 15 s per stop (estimate).'])
x0, k = 330, 10.5
def row(y, h, sub, v, c, tc, extra=''):
    p.t(0, y + 18, h, 19, INK, 600); p.t(0, y + 40, sub, 17, GR); p.r(x0, y, v*k, 42, c); p.t(x0 + (v if v != 28 else 30)*k + 12, y + 29, f'{v} s', 24, tc, 600)
    if extra: p.t(x0 + v*k + 70, y + 28, extra, 17, GR)
p.t(0, 142, 'Loading at A', 20, BL, 600)
row(158, 'First design', 'lift starts at the bottom', 47, MID, INK); row(222, 'Can waits below the track', 'cart back at the bottom first', 34, MID, INK); row(286, 'Train also leaves sooner', 'decided', 20, BL, BL)
p.t(0, 398, 'Unloading at B', 20, BL, 600)
row(414, 'First design', 'until the can is taken', 45, MID, INK, 'or longer'); row(478, 'Train leaves sooner', 'decided', 28, BL, BL)
p.p(f'M{x0+30*k} 140V540', RD, 2.2, dash='8 5'); p.t(x0 + 30*k, 564, '30 s, assumed in the simulations', 18, RD, 600, 'middle'); p.p(f'M{x0} 150V528', GR, 1.5)
P1 = p

# ---- page 2
p = Page('WHAT MAKES THE STOPS SHORTER?', ['The slow travel of the lifts takes place before the train arrives or after it has left.'],
         ['All three are designed on paper, not constructed or tested.', 'Change 2 passed a second safety check on paper, with conditions (see Loading Lift at A).'])
X = (0, 520, 700); p.t(44, 140, 'Change', 18, GR, 600); p.t(X[1], 140, 'Train stands', 18, GR, 600); p.t(X[2], 140, 'Status', 18, GR, 600)
R = [('The can waits just below the track', ['The lift has already done most of its travel', 'when the train arrives.'], '47 s', '34 s', 'Decided', GN, ['needs a brake and', 'a waiting switch']),
     ('The train leaves A sooner', ['The empty cart goes down only to the waiting', 'place, not to the bottom.'], '34 s', '20 s', 'Decided', GN, ['needs one more light beam:', 'no can left in the opening']),
     ('The train leaves B sooner', ['It leaves once the unloader is clear. The wall lift', 'lowers the can after that.'], '45 s', '28 s', 'Decided', GN, ['needs the wall lift at the', 'top and empty in time'])]
y = 200
for i, (h, sub, a, b, st, c, need) in enumerate(R):
    p.p(f'M0 {y-40}H1000', LG, 1.5); p.num(15, y - 7, i + 1); p.lab(44, y, h, sub, z=20)
    p.t(X[1], y + 14, f'{a}', 22, GR); p.arrow(f'M{X[1]+48} {y+7}h22', 4); p.t(X[1] + 84, y + 14, b, 26, BL, 600)
    p.lab(X[2], y, st, need, c, z=20); y += 134
p.p(f'M0 {y-40}H1000', LG, 1.5)
P2 = p

# ---- page 3
p = Page('HOW MUCH SOONER DOES THE BEER ARRIVE?', ['Up to 0.4 minutes (24 s) per beer, with all three changes of the page before.'],
         ['Simulated, one order at a time, typical value of 40 to 251 orders per bar. Unloading is now calculated at 28 s, not 26 s.', 'If the beer train already stands at A when the order comes, loading takes longer than counted here.'])
p.t(0, 112, 'Minutes from the order until the can is ready to take', 18, GR)
p.r(0, 136, 20, 20, MID); p.t(30, 152, 'first design, 45 s per stop', 18); p.r(320, 136, 20, 20, BL); p.t(350, 152, 'with all changes, 20 s to load and 26 s to unload', 18)
x0, k = 330, 96
for i, (h, sub, a, b) in enumerate((('Phase 1', 'to the wellness room', 2.5, 2.1), ('Phase 2', 'to the wellness room', 2.6, 2.2), ('Phase 3', 'to the wellness room', 2.1, 1.9), ('Phase 3', 'to the offices, loaded train waits there', .8, .8), ('Phase 3', 'to the offices, no train waits there', 5.5, 5.2))):
    y = 190 + i*76; p.t(0, y + 20, h, 19, INK, 600); p.t(0, y + 42, sub, 17, GR)
    for j, (v, c, tc) in enumerate(((a, MID, GR), (b, BL, BL))): p.r(x0, y + j*25, v*k, 23, c); p.t(x0 + v*k + 10, y + j*25 + 18, f'{v:.1f}', 19, tc, 600)
dot(p, 612, '**To be simulated again** with 30 s per stop, the present assumption. The result will lie between the two bars.')
write('11-loading.html', [P1, P2, p])
