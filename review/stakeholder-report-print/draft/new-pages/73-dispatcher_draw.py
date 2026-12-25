"""Redraws 73-dispatcher.html. Numbers: change only the VALUES block at the top of 73-dispatcher.html, then run
python -I 73-dispatcher_draw.py
PATHS: one simulated case, the same start on both pages of the map (base.html before, index.html after, folder map-95), run again on the final page on 2026-12-25:
all four trains stand; BEER-01 at loading A, BEER-02 on the bypass at A, FREIGHT-01 in the arrival block S1, all three clockwise;
PASS-01 in siding NM, counter-clockwise; one beer to D, no loaded train waiting there. Fronts of the trains: [min after the order, m along the loop from the wye].
No red signal passed in either run. BEER-02 is not drawn.
Siding 1 = SM and SS (south, at D by the offices), siding 2 = NM and NS (north, by the workstations). A favourable case, chosen to show the principle."""
import io, json, os, re
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '73-dispatcher.html')
START, END = '<!-- ===== VALUES', '===== END OF VALUES ===== -->'
old = io.open(F, encoding='utf-8').read(); head = old[old.index(START):old.index(END) + len(END)]; V = json.loads(head[head.index('{'):head.rindex('}') + 1])
PATHS = json.loads("""{"before":{"delivered":16.71,"b1":[[[0.01,10.11],[12.04,10.22],[12.18,10.83],[12.42,12.4],[13.16,19.26],[13.44,21.12],[14.25,28.63],[14.9,32.9],[15.1,34.74],[15.41,36.89],[15.78,40.28],[15.88,40.8],[15.95,40.93],[16.7,40.93]]],"fr":[[[0.01,27.67],[0.45,28.16],[0.86,29.38],[2.45,36.26],[4.26,43.69],[5.62,49.55],[6.53,54.28],[6.7,54.84],[6.87,55.03],[15.48,55.03],[15.82,55.35],[16.16,56.17],[16.5,57.53],[16.7,58.6]]],"pa":[[[0.01,49.17],[0.45,48.68],[0.86,47.45],[1.2,45.86],[2.62,38.38],[2.79,37.71],[3.0,37.4],[4.26,37.31],[4.6,36.79],[4.94,35.73],[7.83,23.29],[8.4,20.26],[9.87,13.96],[10.44,11.1],[11.06,8.79],[13.06,0.14]],[[13.1,60.03],[13.61,57.82],[14.08,55.3],[15.48,49.54],[16.7,44.29]]]},"after":{"delivered":5.76,"b1":[[[0.01,10.11],[1.06,10.17],[1.2,10.58],[1.47,12.36],[2.25,19.52],[2.56,21.68],[3.3,28.59],[3.92,32.63],[4.15,34.7],[4.43,36.56],[4.83,40.24],[4.9,40.65],[5.0,40.93],[5.75,40.93]]],"fr":[[[0.01,27.67],[0.28,27.85],[0.52,28.27],[0.79,29.06],[1.03,30.04],[1.37,31.88],[2.11,36.71],[2.79,40.91],[2.96,41.93],[3.13,42.65],[3.37,43.05],[5.75,43.05]]],"pa":[[[0.01,49.17],[5.75,49.17]]]}}""")
INK, GR, LG, BL, FR, PA, OR, RD = '#2f3034', '#6c6d6f', '#d9dade', '#0000dd', '#a85a00', '#8E24AA', '#B45309', '#e01f2d'
o = []; add = o.append
def n(x): return ('%.1f' % x).rstrip('0').rstrip('.')
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')
def rich(s): return ''.join('<tspan font-weight="600">%s</tspan>' % esc(p) if i % 2 else esc(p) for i, p in enumerate(s.split('**')))
def t(x, y, s, size=13, fill=INK, w=400, a='start', extra=''): add(f'<text x="{n(x)}" y="{n(y)}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}"{extra}>{rich(s)}</text>')
def halo(x, y, s, fill, a='start', w=600): t(x, y, s, 13, fill, w, a, ' stroke="#fff" stroke-width="3.5" stroke-linejoin="round" paint-order="stroke"')
def rect(x, y, w, h, fill='#fff', st='none', sw=1, rx=0, ex=''): add(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{rx}" fill="{fill}" stroke="{st}" stroke-width="{sw}"{ex}/>')
def path(d, st, sw=1, ex=''): add(f'<path d="{d}" fill="none" stroke="{st}" stroke-width="{sw}"{ex}/>')
def num(x, y, k, fill=BL): add(f'<circle cx="{n(x)}" cy="{n(y)}" r="9" fill="{fill}" stroke="#fff" stroke-width="1.5"/>'); t(x, y + 4.6, str(k), 13, '#fff', 600, 'middle')
def bullets(x, y, rows, dy=17, gap=2.5):
    for r in rows:
        add(f'<circle cx="{n(x + 3)}" cy="{n(y - 4.4)}" r="2.6" fill="{BL}"/>')
        for l in r.split('|'): t(x + 11, y, l); y += dy
        y += gap
    return y
f1 = lambda v: '%.1f' % v
one, four = V['one_order'], V['four_at_once']

t(0, 24, 'DISPATCHER: ALL TRAINS PLANNED AHEAD', 26, GR)
rect(.5, 34.5, 999, 21, '#fdf3e7', OR, 1, 3)
add(f'<text x="10" y="49.8" font-size="14" fill="{INK}"><tspan font-weight="600" fill="{OR}">Status:</tspan> simulated on the map page, not constructed. The control program holds an earlier version, as a dry run. Times exclude exact stopping and right-of-way rules.</text>')

# ---- time and distance diagram
t(0, 79, 'The Same Order, Before and After', 16, INK, 600)
t(256, 79, 'One simulated case, same start, A to D, no loaded train waiting at D.', 13, GR)
X0, K, Y0, Y1, M0, M1 = 98, 25.2, 105, 321, 4.2, 58.2
XB = X0 + 17.0 * K; XC = XB + 20; XE = XC + 6.6 * K
fy = lambda m: Y1 - (m - M0) / (M1 - M0) * (Y1 - Y0)
B1, A1 = f1(PATHS['before']['delivered']), f1(PATHS['after']['delivered'])
t(X0, 98, f'**Before:** each train decides one move at a time', 13); t(XC, 98, '**After:** planned ahead', 13)
add(f'<defs><clipPath id="c73a"><rect x="{n(X0)}" y="{Y0}" width="{n(XB - X0)}" height="{Y1 - Y0}"/></clipPath><clipPath id="c73b"><rect x="{n(XC)}" y="{Y0}" width="{n(XE - XC)}" height="{Y1 - Y0}"/></clipPath><marker id="m73" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{GR}"/></marker></defs>')
for key, xa, xb, cl in (('before', X0, XB, 'c73a'), ('after', XC, XE, 'c73b')):
    fx = lambda m: xa + m * K
    rect(xa, Y0, xb - xa, Y1 - Y0, '#fff')
    for a, b in ((8.97, 10.74), (36.52, 44.05), (48.18, 56.02)): rect(xa, fy(b), xb - xa, fy(a) - fy(b), '#e9ebf1')
    for m in range(0, 18, 5):
        if fx(m) <= xb: path(f'M{n(fx(m))} {Y0}V{Y1 + 4}', LG); t(fx(m), Y1 + 16, str(m), 13, GR, a='middle')
    rect(xa, Y0, xb - xa, Y1 - Y0, 'none', GR, 1)
    add(f'<g clip-path="url(#{cl})">')
    for tr, col, sw, ds in (('pa', PA, 2.4, ' stroke-dasharray="9 4"'), ('fr', FR, 2.4, ' stroke-dasharray="3 3"'), ('b1', BL, 3.6, '')):
        for s in PATHS[key][tr]: path('M' + 'L'.join(f'{n(fx(x))} {n(fy(y))}' for x, y in s), col, sw, ' stroke-linejoin="round"' + ds)
    add('</g>')
    x, y = PATHS[key]['b1'][0][-1]; add(f'<circle cx="{n(fx(PATHS[key]["delivered"]))}" cy="{n(fy(y))}" r="5" fill="{BL}" stroke="#fff" stroke-width="1.5"/>')
t(X0 + 7.5 * K, Y1 + 16, 'min from order', 13, GR, a='middle'); t(XC + 2.5 * K, Y1 + 16, 'min', 13, GR, a='middle')
for m, l1, l2 in ((52.1, 'Siding 2', 'workstations'), (40.3, 'Siding 1', '**D** unloading'), (9.85, '**A** loading', '')):
    if l2: t(X0 - 8, fy(m) - 2, l1, 13, INK, 600, 'end'); t(X0 - 8, fy(m) + 13, l2, 13, INK, 400, 'end')
    else: t(X0 - 8, fy(m) + 4.5, l1, 13, INK, 400, 'end')
yb = fy(19.5); path(f'M{X0 - 14} {n(fy(13.5))}V{n(fy(33.5))}', GR, 1.2, ' marker-end="url(#m73)"'); t(X0 - 20, fy(25) - 2, 'distance', 13, GR, a='end'); t(X0 - 20, fy(25) + 13, 'along loop', 13, GR, a='end')
fx = lambda m: X0 + m * K; gx = lambda m: XC + m * K
wait = PATHS['before']['b1'][0][1][0] - .85
halo(fx(1.05), fy(9.9) - 9, f'BEER-01, loaded, stands {round(wait)} min', BL)
halo(fx(8.1), fy(24.4), 'PASS-01', PA); halo(fx(13.45), fy(29.5), 'BEER-01', BL, 'end'); halo(fx(8.2), fy(55) + 14, 'FREIGHT-01 stands', FR)
halo(fx(15.35), fy(40.93) + 4.5, f'delivered {B1} min', BL, 'end')
halo(gx(3.0), fy(45.2), 'FREIGHT-01', FR); halo(gx(1.5), fy(51.2), 'PASS-01 stands', PA)
halo(gx(3.35), fy(23.5), 'BEER-01', BL); halo(gx(3.35), fy(23.5) + 15, 'does not stop', BL, w=400); halo(gx(6.5), fy(36.6), f'{A1} min', BL, 'end')
num(fx(8.6), fy(10.1), 1); num(fx(9.0), fy(18.0), 2, PA); num(gx(1.75), fy(34.3), 3, FR); num(gx(.95), fy(49.17), 4, PA); num(gx(2.62), fy(22.3), 5)
t(0, 354, '**Flat line:** train stands. **Shaded:** two tracks, trains can pass. **Before / after:** map page without / with the dispatcher.', 13, GR)
t(0, 370, 'Loop approx. 60 m (200 ft); a line that leaves at the bottom returns at the top. Case chosen to show the principle; BEER-02 not drawn.', 13, GR)
for k, c, x, y, s, u in ((1, BL, 0, 389, 'Beer loaded, held at A', ''), (2, PA, 0, 409, 'PASS-01 goes first, head on', ''), (3, FR, 206, 389, 'FREIGHT-01 runs on into siding 1', ''), (4, PA, 206, 409, 'PASS-01 rests in siding 2', ''), (5, BL, 452, 389, 'BEER-01 runs through to D, on', 'the other track of siding 1')):
    num(x + 9, y, k, c); t(x + 23, y + 4.6, s)
    if u: t(x + 23, y + 22, u)

# ---- bar chart
CX = 716
CX = max(CX, XE + 18)
t(CX, 79, 'Time per Beer, Phase 3, in Minutes', 16, INK, 600)
rect(CX, 89, 12, 11, '#b9bbc1', GR); t(CX + 17, 99, 'before'); rect(CX + 66, 89, 12, 11, BL); t(CX + 83, 99, 'after'); t(1000, 99, 'typical: median', 13, GR, a='end')
S = (1000 - 38 - CX) / max(four['before'][2], four['after'][2]); y = 114
B2, D2 = V['typical_to_B'], V['typical_to_D']
for name, p in (('**One order to B,** typical', B2), ('**One order to D,** typical', D2), ('**One order,** worst', (one['before'][2], one['after'][2])), ('**Four at once,** typical', (four['before'][0], four['after'][0])), ('**Four at once,** worst', (four['before'][2], four['after'][2]))):
    t(CX, y, name); y += 4
    for v, fill, st, w in ((p[0], '#b9bbc1', GR, 400), (p[1], BL, BL, 600)):
        L = v * S; rect(CX, y, L, 8.5, fill, st, .8); t(CX + L + 5, y + 9, f1(v), 13, BL if w == 600 else INK, w); y += 10.5
    y += 14.5
y = 311; c1, c2 = 938, 1000
t(c1, y, 'before', 13, GR, a='end'); t(c2, y, 'after', 13, BL, 600, 'end')
p0 = lambda v: '%.0f %%' % v
for a, b, c in (('One order, median of B and D', f1(one['before'][0]), f1(one['after'][0])), ('One order, 90 % under', f1(one['before'][1]), f1(one['after'][1])),
                ('**No wait** for long train, one order', p0(V['no_wait_one'][0]), p0(V['no_wait_one'][1])), ('**No wait** for long train, four', p0(V['no_wait_four'][0]), p0(V['no_wait_four'][1])),
                ('**Laps per hour,** freight, one order', f1(V['laps_freight'][0]), f1(V['laps_freight'][1])), ('**Laps per hour,** passenger', f1(V['laps_passenger'][0]), f1(V['laps_passenger'][1]))):
    path(f'M{n(CX)} {n(y + 4)}H1000', LG); y += 15.6; t(CX, y, a); t(c1, y, b, a='end'); t(c2, y, c, 13, BL, 600, 'end')
path(f'M{n(CX)} {n(y + 4)}H1000', LG)
t(CX, y + 17, f"Beers: one order {V['beers_one'][0]} / {V['beers_one'][1]}, four {V['beers_four'][0]} / {V['beers_four'][1]}", 13, GR)

# ---- order of control
Y = 432
t(0, Y + 7, 'Order of Control on the Real Layout', 16, INK, 600); t(286, Y + 7, 'Step 2 can refuse: the train then holds and a new plan is made. Emergency stop and hand control come before any plan.', 13, GR)
W, G, H, y = 214, 48, 56, Y + 15
for i, (h, a, b, c) in enumerate((('Traffic Planner', 'plans all trains ahead', 'earlier version, dry run', BL), ('Right of Way', 'may this train go now?', 'written, rule changes proposed', GR), ('Command Gate', 'checks, then releases', 'written, dry run', GR), ('Command Station', 'power and commands to the track', 'existing unit', GR))):
    x = i * (W + G); rect(x + 1, y, W - 2 + (0), H, '#f6f6f9', c, 2, 4)
    num(x + 16, y + 15, i + 1, c); t(x + 31, y + 19.5, h, 14, INK, 600); t(x + 11, y + 35.5, a); t(x + 11, y + 50, b, 13, OR)
    if i < 3:
        q = x + W + 2; path(f'M{q} {y + 27}H{q + G - 5}', GR, 1.8, ' marker-end="url(#m73)"' + (' stroke-dasharray="5 4"' if i else ''))
        t(q + G / 2 - 2, y + 17, ('asks', 'not', 'dry')[i], 13, GR if not i else OR, a='middle'); 
        t(q + G / 2 - 2, y + 43, ('', 'linked', 'run')[i], 13, OR, a='middle')

# ---- boxes
Y = 514; BW = 242; BG = (1000 - 4 * BW) / 3
nc, lw = V['no_can'], V['longest_wait_s']; got = lambda v: 'reached' if v >= V['goal_percent'] else 'not reached'
for i, (h, c, rows) in enumerate((
    ('How Beer Goes First', GR, ('**Best train per order,** and a wider|search while an order is open', '**Either way out:** a beer train leaves a|lift locomotive first or car first', '**Long trains take turns:** one laps,|one rests in a siding', '**No new lap** while an order is open,|unless one blocks or stood 25 min')),
    ('Goal and Price', OR, (f"**Goal:** {V['goal_percent']} % of beers without a wait|of 3 s or more for a long train", f"**One order: {got(V['no_wait_one'][1])}** in simulation,|{V['no_wait_one'][1]} %, longest wait {lw['one']} s", f"**Four at once: {got(V['no_wait_four'][1])},**|{V['no_wait_four'][1]} %, longest wait {lw['four']} s", f"**Price:** {f1(V['laps_freight'][1])} and {f1(V['laps_passenger'][1])} laps per hour;|{f1(V['laps_earlier'][0])} and {f1(V['laps_earlier'][1])} with the earlier version", f"**Long trains** may stand up to {V['longest_stand_long_train_min']} min")),
    ('Decisions Required', BL, (f"**Loaded train at D:** {f1(V['typical_to_D'][1])} min to D; if|not, {f1(nc['typical_to_D'])} min, approx. {nc['no_wait']} % no wait", f"**Its can warms** by approx. {V['warm_can'].split(' in ')[0]}|in {V['warm_can'].split(' in ')[1]} (estimate); its return to|the fridge is not designed", '**Car first with a can:** only after each|locomotive passes a reversing test', f"**Laps or beer:** approx. {V['full_laps'][0]} laps per hour|gives {V['full_laps'][1]} % no wait, below the goal")),
    ('Needed Before Real Use', BL, (f"**Automatic stop** at each block end;|without it, {V['unsafe_runs']} runs were unsafe|at {V['unsafe_speed_error_percent']} % speed error", '**Detector in every block;** infrared|beam, position report at turnouts', '**Measured** lengths and speeds', f"**Not in the times:** exact stopping,|{V['stop_extra_s']} s per lift stop; right-of-way|rules, {V['rules_extra_min']} min (barrier arms: none)")))):
    x = i * (BW + BG); rect(x + 1, Y, BW - 2, 199, '#f6f6f9', c, 2, 4); t(x + 11, Y + 20, h, 15, INK, 600); bullets(x + 11, Y + 40, rows, 16.4, 3)
body = '\n'.join(o)
io.open(F, 'w', encoding='utf-8', newline='\n').write(head + '\n<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="D-DIN,Bahnschrift,\'Segoe UI\',sans-serif" fill="#2f3034"><title>DISPATCHER: ALL TRAINS PLANNED AHEAD</title>\n<rect width="1000" height="715" fill="#fff"/>\n' + body + '\n</svg></section>\n')
print('written', F)
