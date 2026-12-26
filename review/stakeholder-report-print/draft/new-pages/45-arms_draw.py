"""Draws 45-arms.html: two picture pages (signal-parts/build_arms.py) and the timing page. Writes new-pages and chapters.
Times: arms-design/arms_timing.py and barrier-arms-design.md section 4. Results: arms-design/sim/result.md.   Run: python -I 45-arms_draw.py"""
import io, os
D = os.path.dirname(os.path.abspath(__file__))
# ---- results of the simulation: change here only
R = [('One order, stop 45 s', '256', '+4.2 s', '0.0 s'), ('One order, stop 30 s (now assumed)', '128', '+4.2 s', '0.0 s'), ('One order, stop 20 or 26 s', '128', '+3.2 s', '0.0 s'), ('Four orders at once', '256', '+18 s', '+0.7 s')]
INK, GR, LG, BL, OR, RD, GN, BX = '#2f3034', '#6c6d6f', '#d9dade', '#0000dd', '#B45309', '#d8121f', '#12863c', '#8f96a8'
o = []; add = o.append
n = lambda x: ('%.1f' % x).rstrip('0').rstrip('.')
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;')
rich = lambda s: ''.join('<tspan font-weight="600">%s</tspan>' % esc(p) if i % 2 else esc(p) for i, p in enumerate(s.split('**')))
def t(x, y, s, size=13, fill=INK, w=400, a='start'): add(f'<text x="{n(x)}" y="{n(y)}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}">{rich(s)}</text>')
def rect(x, y, w, h, fill='#fff', st='none', sw=1, rx=0): add(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{rx}" fill="{fill}" stroke="{st}" stroke-width="{sw}"/>')
def path(d, st, sw=1, ex=''): add(f'<path d="{d}" fill="none" stroke="{st}" stroke-width="{sw}"{ex}/>')
def bullets(x, y, rows, dy=16.4, gap=3):
    for r in rows:
        add(f'<circle cx="{n(x + 3)}" cy="{n(y - 4.4)}" r="2.6" fill="{BL}"/>')
        for l in r.split('|'): t(x + 11, y, l); y += dy
        y += gap
    return y
def box(x, y, w, h, head, rows, c=GR): rect(x + 1, y, w - 2, h, '#f6f6f9', c, 2, 4); t(x + 11, y + 20, head, 15, INK, 600); return bullets(x + 11, y + 40, rows)

t(0, 24, 'BARRIER ARMS: NO WAITING TIME FOR TRAINS', 26, GR)
rect(.5, 34.5, 999, 21, '#fdf3e7', OR, 1, 3)
add(f'<text x="10" y="49.8" font-size="14" fill="{INK}"><tspan font-weight="600" fill="{OR}">Status:</tspan> calculated and simulated, not tested. The timer at A changes an owners&#8217; rule: approval required.</text>')

def lane(y, x0, k, name, parts, H=17):
    if name: t(x0 - 8, y + 13, name, 13, INK, 400, 'end')
    for a, b, fill, txt, tc in parts:
        if fill == 'up':                                                  # arm movement: a wedge that shows the arm rising or lowering
            pass
        x, w = x0 + a * k, (b - a) * k
        if fill in ('rise', 'fall'):
            add(f'<path d="M{n(x)} {n(y + H)}L{n(x + (w if fill == "rise" else 0))} {n(y)}L{n(x + w)} {n(y if fill == "rise" else y + H)}V{n(y + H)}Z" fill="{RD}" fill-opacity=".45" stroke="{RD}" stroke-width="1"/>')
        else: rect(x, y, w, H, fill, INK if fill == '#fff' else 'none', 1)
        if txt: t(x + w / 2, y + 13, txt, 13, tc, 600, 'middle')
def arms(ev, end, down=True):
    """ev: list of (time, 'rise' or 'fall', length); arms up = red bar high, drawn as a filled band"""
    P, up, last = [], not down, 0
    for a, d, l in ev:
        if up: P.append((last, a, RD, 'up' if a - last > 7 else '', '#fff'))
        elif a - last > 9: P.append((last, a, 'none', 'down', RD))
        P.append((a, a + l, d, '', '')); last = a + l; up = d == 'rise'
    P.append((last, end, RD if up else 'none', ('up' if up else 'down') if end - last > 7 else '', '#fff' if up else RD)); return P

# ---- chart 1: loading at A
t(0, 80, 'Loading at A: 10 s Sooner', 16, INK, 600); t(196, 80, 'Seconds from the order to raise the arms. Lift stop 45 s, beer car pulled. Same from either side.', 13, GR)
X0, K, Y = 152, 6.45, 92; E = 131
def axis(y0, y1, x0, k, end, step):
    for s in range(0, end + 1, step): path(f'M{n(x0 + s * k)} {y0}V{y1 + 4}', LG); t(x0 + s * k, y1 + 17, str(s), 13, GR, 400, 'middle')
axis(Y, Y + 191, X0, K, 130, 10)
W = '#fff'
t(0, Y + 15, 'First timing', 14, GR, 600); y = Y + 3
lane(y, X0, K, 'train', [(16, 54.2, BL, 'arrives, slowed', '#fff'), (54.2, 107.7, '#c9caef', 'stands', INK), (107.7, 125, BL, 'departs', '#fff')])
lane(y + 21, X0, K, 'track energized', [(28.3, 54.5, GN, '', ''), (107.7, 128.3, GN, '', '')])
lane(y + 42, X0, K, 'lift in the path', [(56, 99.2, BX, 'lift works', '#fff')])
lane(y + 63, X0, K, 'arms', arms([(20.3, 'rise', 6.5), (57.5, 'fall', 10.5), (99.2, 'rise', 6.5)], E))
xa, xb = X0 + 99.2 * K, X0 + 107.7 * K; path(f'M{n(xa)} {y - 1}H{n(xb)}V{y + 81}H{n(xa)}Z', RD, 1.6, ' stroke-dasharray="4 3"'); t(xa - 5, y + 34, 'waits 8.5 s', 13, RD, 600, 'end')
y = Y + 100; path(f'M0 {y - 6}H1000', LG)
t(0, y + 12, 'New timing', 14, BL, 600); t(0, y + 28, '', 13)
lane(y, X0, K, 'train', [(16, 52.2, BL, 'arrives, not slowed', '#fff'), (52.2, 97.2, '#c9caef', 'stands', INK), (97.2, 114.5, BL, 'departs', '#fff')])
lane(y + 21, X0, K, 'track energized', [(16.5, 52.5, GN, '36 s', '#fff'), (97.2, 117.8, GN, '21 s', '#fff')])
lane(y + 42, X0, K, 'lift in the path', [(54, 97.2, BX, 'lift works', '#fff')])
lane(y + 63, X0, K, 'arms', arms([(0, 'rise', 6.5), (52.5, 'fall', 10.5), (88.2, 'rise', 6.5), (117.8, 'fall', 10.5)], E))
for k_, s, q in ((1, 3.2, -1), (2, 57.8, 1), (3, 91.4, 1)):
    x = X0 + s * K; add(f'<circle cx="{n(x)}" cy="{y + 53 if k_ == 1 else y + 53}" r="8.6" fill="{BL}" stroke="#fff" stroke-width="1.4"/>'); t(x, y + 57.6, str(k_), 13, '#fff', 600, 'middle')

# ---- chart 2: unloading
Y2 = 334
t(0, Y2, 'Unloading at B and D: 8.5 s Sooner', 16, INK, 600); t(0, Y2 + 17, 'Seconds from the stop, 45 s. Arms are up at rest, so no arriving or passing train waits.', 13, GR)
x0, k, y = 152, 5.2, Y2 + 28; axis(y, y + 87, x0, k, 60, 10)
t(0, y + 13, 'First timing', 14, GR, 600)
lane(y + 1, x0, k, 'train', [(0, 53.5, '#c9caef', 'stands', INK), (53.5, 63, BL, 'departs', '#fff')]); lane(y + 21, x0, k, 'arms', arms([(3.5, 'fall', 10.5), (45, 'rise', 6.5)], 63, False))
t(0, y + 58, 'New timing', 14, BL, 600)
lane(y + 46, x0, k, 'train', [(0, 45, '#c9caef', 'stands', INK), (45, 63, BL, 'departs', '#fff')]); lane(y + 66, x0, k, 'arms', arms([(.5, 'fall', 10.5), (36, 'rise', 6.5)], 63, False))

# ---- what is new
bx = 512
t(bx, Y2, 'What Was Moved', 16, INK, 600)
for i, (h, a) in enumerate((('Arms rise 20 s before the train needs a clear signal.', 'Time for a second attempt. The track stays dead until the train is due.'), ('Arms lower while the lift already works.', 'Their lamps flash during the last 3 s of the arrival.'), ('Arms rise 9 s before the lift is clear.', 'Only after both lift switches have opened since the train stopped.'))):
    yy = Y2 + 22 + i * 37; add(f'<circle cx="{bx + 9}" cy="{yy - 1}" r="9" fill="{BL}"/>'); t(bx + 9, yy + 3.6, str(i + 1), 13, '#fff', 600, 'middle'); t(bx + 25, yy + 3.6, h, 13.5, INK, 600); t(bx + 25, yy + 19, a)

# ---- result table
c = (1000, 926, 852); x1 = bx
# ---- boxes
YB, H = 477, 236
w1, w2, w3, g = 318, 330, 332, 10
box(0, YB, w1, H, 'Why It Is Safe', ('**Hardwired, as before:** track is energized only|with both arms up and the lift clear. An arm|switch stuck closed is found by program only', '**Early arm:** the track stays dead by two lift|switches and one relay', '**Train held** by dead track and a locked drive;|**lift held** by brake, unloader by spring', '**Lamps flash** until the track is energized', '**Track timer at A:** counts energized time only,|stops at 49.5 s at the latest (before: 50 s)'), GR)
x = w1 + g; rect(x + 1, YB, w2 - 2, H, '#f6f6f9', BL, 2, 4); t(x + 11, YB + 20, 'Added Time per Beer, Simulated', 15, INK, 600)
t(x + w2 - 70, YB + 40, 'first', 13, GR, a='end'); t(x + w2 - 12, YB + 40, 'new', 13, BL, 600, 'end'); yy = YB + 40
for a, b, f, q in R:
    path(f'M{x + 11} {yy + 5}H{x + w2 - 12}', LG); yy += 18; t(x + 11, yy, a); t(x + w2 - 70, yy, f, a='end'); t(x + w2 - 12, yy, q, 13, BL, 600, 'end')
path(f'M{x + 11} {yy + 5}H{x + w2 - 12}', LG)
bullets(x + 11, yy + 23, ('**Basis:** the same start with and without arms;|256, 128, 128 and 256 beers', '**One order:** every beer arrives in the same|second as without arms', '**Not caused by the arms, not in the times:**|exact stopping, 12 to 15 s per lift stop (est.)'))
x = w1 + w2 + 2 * g; box(x, YB, w3, H, 'What Remains', ('**Second beer train close behind at A:** up to|17 s, because the timer restarts only with|the arms down; 1 beer in 9 of four at once', '**Unplanned departure** of an empty train|from A: 7 to 17 s', '**Dispatcher supplies:** arrival forecast|(error 1.5 s at release), route set; long|trains barred from A', '**To be proven by test:** arm travel times,|timer circuit, signal delay under 3 s'), OR)
svg = '<svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="D-DIN,Bahnschrift,\'Segoe UI\',sans-serif" fill="#2f3034"><title>BARRIER ARMS: NO WAITING TIME FOR TRAINS</title>\n<rect width="1000" height="715" fill="#fff"/>\n' + '\n'.join(o) + '\n</svg>'
page = '<section class="wide" style="height:7.15in"><img src="fig/barrier-arms.png" alt="Barrier Arms at the Lifts"></section>\n<section class="wide" style="height:7.15in"><img src="fig/barrier-arms-2.png" alt="Barrier Arms at the Lifts: Layout and Safety Functions"></section>\n<section class="wide" style="height:7.15in">' + svg + '</section>\n'
for d in (D, os.path.join(D, '..', 'chapters')): io.open(os.path.join(d, '45-arms.html'), 'w', encoding='utf-8', newline='\n').write(page)
print('written')
