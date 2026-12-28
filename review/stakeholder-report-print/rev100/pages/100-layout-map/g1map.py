"""Shared plan geometry for the G1 layout pages (100, 102, 105, 108, 109, 110). Read only from the layout map and the layout study.
Track: layout-map/index.html line 202 (P), phase sets line 206. Proposed pieces: study/layout-study/variants.py line 22 (GEO: TB, TS legs, S2).
Map units: x east, y south, 36.1 units per metre (turning design lines 57 to 60)."""
import os, re, io, math
H = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(H, '..', '..', '..', '..', '..'))
src = io.open(os.path.join(R, 'layout-map', 'index.html'), encoding='utf-8').read(); i0 = src.index('const P={N1:')
P = dict(re.findall(r"(\w+):'(M[^']+)'", src[i0:src.index('};', i0)]))
KIT = set('N1 L1 L3 E1 E2 CM CR NW NL S1 WLOW WC WB WJ WTOP'.split()); OFF = set('ARRS SM SS UT NM NS NB NA WYE'.split())
ph = lambda k: 3 if k in OFF else 2 if k in KIT else 1
# proposed pieces, exactly as variants.py writes them
ADD = {'TB': 'M852 296 A39.4 39.4 0 0 1 891.4 335.4',                     # hatch 2 triangle leg (turn-back leg TB)
       'TSL': 'M568 446 V500',                                              # south triangle: leg on the line of the wye stem (TS)
       'ARA': 'M592 469.8 A24 24 0 0 0 568 493.8 V500',                    # south triangle: arrival curve redrawn
       'WLOWT': 'M592 469.8 A24 24 0 0 1 568 446',                         # south triangle: west corner redrawn
       'ARRST': 'M568 500 A35.75 35.75 0 0 1 496.5 500 V414.8 Q496.5 386.2 468 386.2 H452',  # arrival bend redrawn
       'S1T': P['S1'].replace('H586', 'H592'),
       'S2': 'M891.4 440 V458.6 A20.2 20.2 0 0 1 871.2 478.8 H616 C603 478.8 599 469.8 586 469.8'}  # kitchen south second track
ROOM = ['M478 554.5H74.5V120H907.2V495.1H601V484M601 455V348.8', 'M74.5 554.5V405H478V554.5', 'M800.1 120V277.3H907.2']
U = 36.1
COL = {1: '#1a9fd8', 2: '#0000dd', 3: '#f08519'}

def subpaths(d, step=.5):
    """absolute M L H V Q C A paths sampled to polylines (list of subpaths)"""
    tok = re.findall(r'[MLHVQCA]|-?[\d.]+', d); i = 0; c = ''; x = y = 0.0; out = []; cur = []
    def num():
        nonlocal i; v = float(tok[i]); i += 1; return v
    while i < len(tok):
        if tok[i] in 'MLHVQCA': c = tok[i]; i += 1
        if c == 'M':
            x, y = num(), num(); cur = [(x, y)]; out.append(cur); c = 'L'; continue
        if c in 'LHV':
            if c == 'L': nx, ny = num(), num()
            elif c == 'H': nx, ny = num(), y
            else: nx, ny = x, num()
            n = max(1, int(math.dist((x, y), (nx, ny))/step))
            cur += [(x + (nx - x)*k/n, y + (ny - y)*k/n) for k in range(1, n + 1)]; x, y = nx, ny
        elif c in 'QC':
            k = 2 if c == 'Q' else 3; pt = [(x, y)] + [(num(), num()) for _ in range(k)]
            for m in range(1, 121):
                t = m/120; w = pt
                while len(w) > 1: w = [((1 - t)*a[0] + t*b[0], (1 - t)*a[1] + t*b[1]) for a, b in zip(w, w[1:])]
                cur.append(w[0])
            x, y = pt[-1]
        elif c == 'A':
            r = num(); num(); num(); fa = num(); fs = num(); x2, y2 = num(), num()
            dx, dy = (x - x2)/2, (y - y2)/2; lam = (dx*dx + dy*dy)/(r*r)
            if lam > 1: r *= math.sqrt(lam)
            co = math.sqrt(max(0, (r*r*r*r - r*r*dy*dy - r*r*dx*dx)/(r*r*dy*dy + r*r*dx*dx))) * (-1 if fa == fs else 1)
            cx, cy = co*dy + (x + x2)/2, -co*dx + (y + y2)/2
            t1 = math.atan2(y - cy, x - cx); dt = math.atan2(y2 - cy, x2 - cx) - t1
            if fs == 0 and dt > 0: dt -= 2*math.pi
            if fs == 1 and dt < 0: dt += 2*math.pi
            n = max(8, int(abs(dt)*r/step))
            cur += [(cx + r*math.cos(t1 + dt*m/n), cy + r*math.sin(t1 + dt*m/n)) for m in range(1, n + 1)]; x, y = x2, y2
    return out

def metres(d): return sum(sum(math.dist(a, b) for a, b in zip(s, s[1:])) for s in subpaths(d))/U

class View:
    """map units to drawing px: px = o + (map - m0)*sc"""
    def __init__(s, ox, oy, sc, x0, y0): s.ox, s.oy, s.sc, s.x0, s.y0 = ox, oy, sc, x0, y0
    def X(s, x): return s.ox + (x - s.x0)*s.sc
    def Y(s, y): return s.oy + (y - s.y0)*s.sc
    def poly(s, pp): return 'M' + 'L'.join(f'{s.X(x):.1f} {s.Y(y):.1f}' for x, y in pp)
    def d(s, path): return ''.join(s.poly(q) for q in subpaths(path))
    def rails(s, path, half=1.6):
        """two rails of one track: offset polylines in px, left and right of the direction the path is written"""
        L, Rr = [], []
        for q in subpaths(path):
            q = [(s.X(x), s.Y(y)) for x, y in q]; a, b = [], []
            for j, (x, y) in enumerate(q):
                p0, p1 = q[max(0, j - 1)], q[min(len(q) - 1, j + 1)]; dx, dy = p1[0] - p0[0], p1[1] - p0[1]; n = math.hypot(dx, dy) or 1
                nx, ny = -dy/n*half, dx/n*half; a.append((x + nx, y + ny)); b.append((x - nx, y - ny))
            L.append('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in a)); Rr.append('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in b))
        return ''.join(L), ''.join(Rr)

def at(path, frac):
    """point and unit direction at a fraction of a path's length (map units)"""
    q = [p for s in subpaths(path) for p in s]; tot = sum(math.dist(a, b) for a, b in zip(q, q[1:])); goal = tot*frac; acc = 0
    for a, b in zip(q, q[1:]):
        d = math.dist(a, b)
        if acc + d >= goal and d:
            t = (goal - acc)/d; return (a[0] + (b[0] - a[0])*t, a[1] + (b[1] - a[1])*t), ((b[0] - a[0])/d, (b[1] - a[1])/d)
        acc += d
    return q[-1], (1, 0)

def arrow(s, v, path, frac, col, size=6):
    """filled arrow head along a path at a fraction of its length"""
    (x, y), (ux, uy) = at(path, frac); X, Y = v.X(x), v.Y(y); nx, ny = -uy, ux
    pts = [(X + ux*size, Y + uy*size), (X - ux*size*.6 + nx*size*.7, Y - uy*size*.6 + ny*size*.7), (X - ux*size*.6 - nx*size*.7, Y - uy*size*.6 - ny*size*.7)]
    s.add('<path d="M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in pts) + f'z" fill="{col}"/>')
