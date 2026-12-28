"""Print beds of the unloader bench set: the designer's STL files placed at the positions of the designer's layout check
(bench_check.json, three plates of 256 x 256 mm), drawn with a small flat-shaded renderer (Pillow). Writes bed-1.png to bed-3.png
and parts.json (part, plate, bounding box in print pose). Run: python -I bed.py [check]"""
import io, json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))

def stl(name):
    b = io.open(os.path.join(D, 'stl', name + '.stl'), 'rb').read()
    n = int.from_bytes(b[80:84], 'little')
    a = np.frombuffer(b, dtype=np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('x', '<u2')]), count=n, offset=84)
    return a['v'].astype(float)

L = json.load(io.open(os.path.join(D, 'bench_check.json'), encoding='utf-8'))['layout']
# wall lift v2: one plate in the designer's file; positions not given, so arranged here in a row, 12 mm apart, sizes from the STL files
WL = [('top_mount', 'Top end mount, with the catch nose', 'Top face (bearing side) down', 54.2, 98.7, 39.0),
      ('bottom_mount', 'Bottom end mount with motor mount', 'Motor face down', 52.0, 98.7, 95.8),
      ('motor_cover', 'Motor cover', 'Floor down', 54.4, 90.4, 63.0)]
x0 = 40.0; parts = []
for k, nm, pr, a, b, c in WL:
    parts.append(dict(part=k, name=nm, printed=pr, x=[x0, x0 + a], y=[128 - b / 2, 128 + b / 2], high=c)); x0 += a + 12
L.append(dict(plate='4 Wall lift v2, grey ASA', parts=parts))

def placed(p):
    """mesh moved so that its footprint fills the layout box; turned 90 degrees about z when the layout says so or when
    the footprint only fits that way; the high value is checked against the mesh height"""
    v = stl(p['part']); lo, hi = v.reshape(-1, 3).min(0), v.reshape(-1, 3).max(0); ext = hi - lo
    bx, by = p['x'][1] - p['x'][0], p['y'][1] - p['y'][0]
    e0 = abs(ext[0] - bx) + abs(ext[1] - by); e1 = abs(ext[1] - bx) + abs(ext[0] - by)
    w = v - lo
    if e1 < e0:                                   # turned 90 degrees about z on the bed (rotation, not a mirror)
        w = np.stack([w[..., 1], ext[0] - w[..., 0], w[..., 2]], -1); perm = (1, 0, 2)
    else: perm = (0, 1, 2)
    err = min(e0, e1) + abs(ext[2] - p['high'])
    w[..., 0] += p['x'][0]; w[..., 1] += p['y'][0]
    return w, err, perm, ext

def render(tris, cols, fn, W=1400, H=1120, az=-30.0, el=50.0, scale=3.75, labels=()):
    a, e = np.radians(az), np.radians(el)
    Rz = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
    d = np.array([0, np.cos(e), -np.sin(e)]); u = np.array([0, np.sin(e), np.cos(e)])
    def P2(pts):
        q = (pts - [128, 128, 0]) @ Rz.T
        return np.stack([W / 2 + q[..., 0] * scale, H * .62 - (q @ u) * scale], -1), q @ d
    view = -(Rz.T @ d)                             # towards the viewer, model space
    img = Image.new('RGB', (W, H), (247, 247, 249)); dr = ImageDraw.Draw(img)
    # bed and grid (10 mm)
    bed = np.array([[0, 0, 0], [256, 0, 0], [256, 256, 0], [0, 256, 0]], float)
    sb, _ = P2(bed); dr.polygon([tuple(x) for x in sb], fill=(232, 233, 237), outline=(190, 191, 197))
    for g in range(0, 257, 10):
        for a1, b1 in (([g, 0, 0], [g, 256, 0]), ([0, g, 0], [256, g, 0])):
            s2, _ = P2(np.array([a1, b1], float)); dr.line([tuple(s2[0]), tuple(s2[1])], fill=(214, 215, 220), width=1)
    light = np.array([-.35, -.55, .76]); light /= np.linalg.norm(light)
    T = np.concatenate(tris); C = np.concatenate(cols)
    n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); nn = np.linalg.norm(n, axis=1); ok = nn > 1e-9
    T, C, n = T[ok], C[ok], n[ok] / nn[ok][:, None]
    s2, dep = P2(T)
    front = (n @ view) > -1e-6
    T, C, n, s2, dep = T[front], C[front], n[front], s2[front], dep[front]
    order = np.argsort(-dep.mean(1))
    sh = np.clip(.30 + .75 * np.clip(n @ light, 0, 1), 0, 1)
    for i in order:
        c = tuple(int(x) for x in C[i] * sh[i]); dr.polygon([tuple(p) for p in s2[i]], fill=c, outline=c)
    for (x, y, z, t) in labels:
        q, _ = P2(np.array([[x, y, z]], float)); X, Y = q[0]
        r = 58; dr.ellipse([X - r, Y - r, X + r, Y + r], fill=(0, 0, 221), outline=(255, 255, 255), width=8)
        f = ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf', 76)
        dr.text((X, Y + 1), t, fill=(255, 255, 255), font=f, anchor='mm')
    img = img.resize((W // 2, H // 2), Image.LANCZOS); img.save(fn)

if __name__ == '__main__':
    out = []; num = {}
    GREY, BLUE = np.array([200, 202, 208]) / 255 * 255, np.array([120, 124, 200])
    for k, pl in enumerate(L):
        tris, cols, labs = [], [], []
        for p in pl['parts']:
            w, err, perm, ext = placed(p)
            key = p['part']; num.setdefault(key, len(num) + 1)
            tris.append(w); cols.append(np.tile(np.array([186, 188, 196]) if key not in ('pinion_p2',) else np.array([150, 154, 214]), (len(w), 1)))
            hi = w.reshape(-1, 3).max(0); lo = w.reshape(-1, 3).min(0)
            if not any(l[3] == str(num[key]) for l in labs): labs.append(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, hi[2] + 4, str(num[key])))
            out.append(dict(plate=k + 1, part=key, name=p['name'], n=num[key], x=round(p['x'][1] - p['x'][0], 1), y=round(p['y'][1] - p['y'][0], 1), z=p['high'],
                            fit_err=round(float(err), 2), mesh=[round(float(e), 1) for e in ext], printed=p['printed']))
        if 'check' not in sys.argv: render(tris, cols, os.path.join(D, f'bed-{k + 1}.png'), labels=labs)
    io.open(os.path.join(D, 'parts.json'), 'w', encoding='utf-8').write(json.dumps(out, indent=1))
    for o in out: print(o['plate'], o['n'], o['part'], o['x'], o['y'], o['z'], 'err', o['fit_err'], 'mesh', o['mesh'])
