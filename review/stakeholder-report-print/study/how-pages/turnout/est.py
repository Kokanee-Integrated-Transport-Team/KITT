"""python -I est.py : estimates without a browser. Text widths from the metrics of Bahnschrift (close to D-DIN), overlaps in the drawings, heights of tables. shot.py check is the real test."""
import struct, re, io, os, sys, html
F = open(r'C:\Windows\Fonts\bahnschrift.ttf', 'rb').read(); T = {}
for i in range(struct.unpack('>H', F[4:6])[0]): t, _, o, l = struct.unpack('>4sLLL', F[12+16*i:28+16*i]); T[t.decode()] = (o, l)
upm = struct.unpack('>H', F[T['head'][0]+18:T['head'][0]+20])[0]; nh = struct.unpack('>H', F[T['hhea'][0]+34:T['hhea'][0]+36])[0]; hm = T['hmtx'][0]; adv = lambda g: struct.unpack('>H', F[hm+4*min(g, nh-1):hm+4*min(g, nh-1)+2])[0]
co = T['cmap'][0]; sub = [struct.unpack('>HHL', F[co+4+8*i:co+12+8*i]) for i in range(struct.unpack('>H', F[co+2:co+4])[0])]; cm = {}
for p, e, o in sub:
    b = co + o
    if struct.unpack('>H', F[b:b+2])[0] == 4 and not cm:
        n = struct.unpack('>H', F[b+6:b+8])[0]//2; g = lambda at: struct.unpack(f'>{n}H', F[at:at+2*n]); en, st, dl, ro = g(b+14), g(b+16+2*n), g(b+16+4*n), g(b+16+6*n)
        for i in range(n):
            for c in range(st[i], min(en[i], 0xfffe)+1):
                if ro[i]: q = b+16+6*n+2*i+ro[i]+2*(c-st[i]); gi = struct.unpack('>H', F[q:q+2])[0]; gi = (gi+dl[i]) & 0xffff if gi else 0
                else: gi = (c+dl[i]) & 0xffff
                cm[c] = gi
def W(t, z=12.5, b=0): return sum(adv(cm.get(ord(c), 3)) for c in t)/upm*z*(1.035 if b else 1)*float(os.environ.get('KW', '0.97'))
if __name__ == '__main__':
    h = io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'turnout.html'), encoding='utf-8').read()
    for n, sec in enumerate(re.findall('<section.*?</section>', h, re.S), 1):
        if len(sys.argv) > 1 and str(n) not in sys.argv[1:]: continue
        for sv in re.findall('<svg.*?</svg>', sec, re.S):
            w, hh = map(float, re.match(r'<svg width="([\d.]+)" height="([\d.]+)"', sv).groups()); B = []
            for a, t in re.findall(r'<text ([^>]*)>(.*?)</text>', sv):
                if 'rotate' in a: continue
                A = dict(re.findall(r'([\w-]+)="([^"]*)"', a)); p = html.unescape(re.sub('<[^>]+>', '', t)); z = float(A['font-size']); x, y = float(A['x']), float(A['y']); wd = W(p, z, A['font-weight'] == '600'); x -= {'start': 0, 'middle': wd/2, 'end': wd}[A['text-anchor']]
                B.append((x, y-z*.74, x+wd, y+z*.18, p))
                if x < -1 or x+wd > w+1 or y > hh+1 or y-z*.74 < -2: print(n, 'OUT', p, round(x), round(x+wd), round(y))
            for i, a in enumerate(B):
                for b in B[i+1:]:
                    ox, oy = min(a[2], b[2])-max(a[0], b[0]), min(a[3], b[3])-max(a[1], b[1])
                    if ox > 1.5 and oy > 2: print(n, 'ON', a[4], '|', b[4], round(ox), round(oy))
