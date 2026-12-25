# python -I 25-bos_draw.py : writes 25-bos.html here and in ../chapters. Picture: 25-bos_render.py (real part models of the order station).
import io, math, os
D = os.path.dirname(os.path.abspath(__file__)); INK, G, L, B, R, AM, GR = '#2f3034', '#6c6d6f', '#d9dade', '#0000dd', '#e01f2d', '#f5a300', '#12a04a'
o = []
def esc(s): return s.replace('&', '&amp;')
def t(x, y, s, z=14, c=INK, w=400, a='start'): o.append(f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" font-weight="{w}" text-anchor="{a}">{s if "<tspan" in s else esc(s)}</text>')
def b(s): return s.replace('[', '<tspan font-weight="600">').replace(']', '</tspan>')
def bl(x, y, lines, z=14, c=B, lh=18):
    o.append(f'<circle cx="{x+3}" cy="{y-4.7}" r="2.7" fill="{c}"/>')
    for i, s in enumerate(lines): t(x + 12, y + i*lh, b(s), z)
    return y + len(lines)*lh + (6 if z == 15 else 3)
def num(x, y, n, px=None, py=None):
    if px is not None: o.append(f'<path d="M{x} {y}L{px} {py}" stroke="{B}" stroke-width="1.5"/><circle cx="{px}" cy="{py}" r="2.8" fill="{B}"/>')
    o.append(f'<circle cx="{x}" cy="{y}" r="12" fill="{B}" stroke="#fff" stroke-width="1.5"/>'); t(x, y + 5, str(n), 15, '#fff', 600, 'middle')
def ring(cx, cy, r, c, on):
    for k in range(24):
        a = math.radians(k*15 - 90); v = on(k); o.append(f'<circle cx="{cx+r*math.cos(a):.1f}" cy="{cy+r*math.sin(a):.1f}" r="{r*.105:.1f}" fill="{c if v else "#e6e7ea"}"' + (f' opacity="{v:.2f}"' if v and v < 1 else '') + '/>')
spin = lambda k: max(0, 1 - (23 - k)/9) if k > 13 else 0
t(0, 24, 'BEER ORDER STATION (BOS-01): TAP A CARD, GET A BEER', 26, G)
t(0, 49, 'One station planned, in the wellness room; more can be added. Reader and lights work on the bench; the data link is untested.', 15)
# picture
X, Y, W, H = 0, 66, 640, 358.6; P = lambda u, v: (round(X + u*W, 1), round(Y + v*H, 1))
o.append(f'<image href="fig/bos-exploded.png" x="{X}" y="{Y}" width="{W}" height="{H}"/>')
def lab(n, x, y, u, v, title, *sub, end=False):
    num(x, y, n, *P(u, v)); k, a = (-18, 'end') if end else (18, 'start'); t(x + k, y + 5, title, 16, INK, 600, a)
    for i, s in enumerate(sub): t(x + k, y + 22 + i*16, s, 13.5, G, 400, a)
t(0, 76, 'Case from the print files, electronics simplified. Holder, liners, magnets not shown.', 13, G)
t(6, 278, 'Card', 16, INK, 600)
lab(1, 124, 106, .194, .345, 'Front plate', '90 × 140 mm', '(3 1/2 × 5 1/2 in)')
lab(2, 246, 106, .384, .452, 'Window', 'tap here')
lab(3, 304, 160, .4757, .415, '24 lights', 'the answer')
lab(4, 392, 372, .60, .585, 'Card reader', 'reads the ID number')
lab(5, 434, 100, .688, .20, 'Controller', 'circuit board', end=True)
lab(6, 546, 372, .815, .665, 'Back box', '40 mm (1 1/2 in)', 'deep')
t(637, 334, 'power, data', 13, G, 400, 'end')
# link chain
y = 446
t(0, y + 5, 'Data link', 16, INK, 600); t(0, y + 22, 'planned', 13.5, G)
bx = [(84, 104, 'Order station', ''), (264, 96, 'USB adapter', ''), (400, 88, 'Isolator', ''), (528, 112, 'Main computer', '')]
for (x0, w0, *_), (x1, *_r) in zip(bx, bx[1:]): o.append(f'<path d="M{x0+w0} {y}H{x1}" stroke="{B}" stroke-width="2.5" stroke-dasharray="6 4"/>')
for x0, w0, s, _ in bx: o.append(f'<rect x="{x0}" y="{y-14}" width="{w0}" height="28" rx="5" fill="#fff" stroke="{G}" stroke-width="1.5"/>'); t(x0 + w0/2, y + 5, s, 14, INK, 600, 'middle')
t(226, y - 8, 'cable', 13, G, 400, 'middle'); t(226, y + 18, '5 m (16 ft)', 13, G, 400, 'middle'); t(226, y + 33, 'at most', 13, G, 400, 'middle')
t(136, y + 30, 'own 5 V supply', 13, G, 400, 'middle'); t(312, y + 30, 'not selected', 13, G, 400, 'middle'); t(444, y + 30, 'passes data only', 13, G, 400, 'middle'); t(584, y + 30, 'accepts or refuses', 13, G, 400, 'middle')
# three steps
x = 672; t(x, 84, 'One Order in Three Steps', 18, INK, 600); t(999, 84, 'planned sequence', 13.5, G, 400, 'end')
def step(y, n, title): t(x, y + 6, f'<tspan fill="{B}">Step {n}</tspan>\u00a0\u00a0{title}', 17, INK, 600)
step(112, 1, 'Tap the card'); ring(x + 36, 160, 25, B, spin)
t(x + 78, 156, 'Blue light circles while the', 15); t(x + 78, 175, 'main computer is asked', 15)
step(216, 2, 'Read the lights')
for i, (c, on, h, s) in enumerate(((GR, lambda k: 1, 'Green', 'on its way'), (AM, spin, 'Amber', 'in the queue'), (R, lambda k: 1, 'Red, twice', 'refused'))):
    cx = x + 36 + i*112; ring(cx, 264, 25, c, on); t(cx, 309, h, 15, INK, 600, 'middle'); t(cx, 326, s, 14, INK, 400, 'middle')
step(358, 3, 'Take the can'); ring(x + 36, 406, 25, B, lambda k: .45)
t(x + 78, 393, 'The wall lift at B brings it down', 15); t(x + 78, 412, b('[TAKEN], typed at the main computer,'), 15); t(x + 78, 431, 'closes the order; lights blue again', 15)
bl(x, 463, ['[No screen, no buttons:] one tap, one order. More', 'cans are ordered at the operator screen'], 14)
# boxes
def box(x, w, head, c, items):
    o.append(f'<rect x="{x}" y="494" width="{w}" height="178" rx="6" fill="#f6f7f9" stroke="{c}" stroke-width="1.8"/>'); t(x + 14, 516, head, 17, INK, 600); y = 538
    for it in items: y = bl(x + 14, y, it[1:] if it[0] in (R, B, GR, AM) else it, 15, it[0] if it[0] in (R, B, GR, AM) else B)
    if head.startswith('What'): t(x + w - 12, 516, 'programmed, not proven', 13, G, 400, 'end')
    print(head, 'ends', y - 18)
box(1, 322, 'What Stops an Order', G, [
    ['[Card refused, or no answer in 4 s:]', 'two red flashes'],
    ['[Link lost:] slow red pulse, taps ignored'],
    ['[Reader fault:] steady dim red'],
    ['[No train starts from here:] an operator', 'starts every run']])
box(339, 322, 'State Today', G, [
    [GR, '[Works on the bench:] reader and lights', 'on a hand-assembled board'],
    [AM, '[Not tested:] data link, completed case'],
    [R, '[Not written:] program in the main', 'computer that receives a tap']])
box(677, 322, 'Still Open', B, [
    ['[Who may order:] list of cards and names'],
    ['[One tap, one can:] to be confirmed'],
    ['[Position:] beside the wall lift or apart'],
    ['[Data link:] USB, or the shared lift cable'],
    ['[Emergency stop:] required, not in the case']])
o.append(f'<rect x="1" y="682" width="998" height="28" rx="6" fill="#fff" stroke="{G}" stroke-width="1.5"/>')
t(15, 701, b('[Privacy:] the station reads only the ID number of the card and keeps no name. The number can be copied, so it must not serve as a door key.'), 15)
h = '<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="D-DIN,Bahnschrift,\'Segoe UI\',sans-serif" fill="#2f3034"><title>BEER ORDER STATION</title>\n<rect width="1000" height="715" fill="#fff"/>\n' + '\n'.join(o) + '\n</svg></section>\n'
for p in ('25-bos.html', os.path.join('..', 'chapters', '25-bos.html')): io.open(os.path.join(D, p), 'w', encoding='utf-8', newline='\n').write(h)
