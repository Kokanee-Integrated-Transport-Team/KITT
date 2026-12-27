"""Small software renderer (numpy only): z-buffer rasteriser, smooth normals, shadow map,
depth based contact shading, one transparent layer, supersampling. Units mm."""
import math
import numpy as np
from scipy import ndimage

# ---------------------------------------------------------------- meshes
class Mesh:
    def __init__(self, V, F, N=None, color=(0.8, 0.8, 0.8), spec=0.15, shin=30.0, alpha=1.0, tag=0, C=None):
        self.V = np.asarray(V, np.float64).reshape(-1, 3)
        self.F = np.asarray(F, np.int64).reshape(-1, 3)
        m = len(self.F)
        if N is None:
            a, b, c = self.V[self.F[:, 0]], self.V[self.F[:, 1]], self.V[self.F[:, 2]]
            n = np.cross(b - a, c - a)
            n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
            N = np.repeat(n[:, None, :], 3, axis=1)
        self.N = np.asarray(N, np.float64)
        self.C = np.tile(np.asarray(color, np.float64), (m, 1)) if C is None else np.asarray(C, np.float64)
        self.spec = np.full(m, spec); self.shin = np.full(m, shin)
        self.alpha = np.full(m, alpha); self.tag = np.full(m, tag, np.int32)

    def moved(self, d):
        self.V = self.V + np.asarray(d, float); return self

    def rotated(self, axis, ang, origin=(0, 0, 0)):
        Rm = rot(axis, ang); o = np.asarray(origin, float)
        self.V = (self.V - o) @ Rm.T + o
        self.N = self.N @ Rm.T
        return self

    def scaled(self, s, origin=(0, 0, 0)):
        o = np.asarray(origin, float); s = np.asarray(s, float)
        self.V = (self.V - o) * s + o
        n = self.N / s
        self.N = n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-12)
        return self


def rot(axis, ang):
    c, s = math.cos(ang), math.sin(ang)
    if axis == 'x': return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == 'y': return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


MATS = {}
def mat(name, color, spec=0.15, shin=30.0, alpha=1.0, tag=0):
    MATS[name] = dict(color=color, spec=spec, shin=shin, alpha=alpha, tag=tag)

def _m(material):
    return MATS[material] if isinstance(material, str) else material


def box(x0, x1, y0, y1, z0, z1, material):
    V = np.array([[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0], [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]], float)
    F = [[0, 1, 2], [0, 2, 3], [4, 6, 5], [4, 7, 6], [0, 5, 1], [0, 4, 5], [1, 6, 2], [1, 5, 6], [2, 7, 3], [2, 6, 7], [3, 4, 0], [3, 7, 4]]
    return Mesh(V, F, **_m(material))


def cyl(p0, p1, r0, material, r1=None, n=28, caps=True):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    r1 = r0 if r1 is None else r1
    ax = p1 - p0; L = np.linalg.norm(ax); ax = ax / L
    t = np.array([1.0, 0, 0]) if abs(ax[0]) < 0.9 else np.array([0, 1.0, 0])
    u = np.cross(ax, t); u /= np.linalg.norm(u); w = np.cross(ax, u)
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    d = np.cos(a)[:, None] * u + np.sin(a)[:, None] * w
    V = np.vstack([p0 + r0 * d, p1 + r1 * d, [p0], [p1]])
    sl = (r0 - r1) / L
    nn = d + sl * ax; nn /= np.linalg.norm(nn, axis=1, keepdims=True)
    F = []; N = []
    for i in range(n):
        j = (i + 1) % n
        F.append([i, j, n + j]); N.append([nn[i], nn[j], nn[j]])
        F.append([i, n + j, n + i]); N.append([nn[i], nn[j], nn[i]])
    if caps:
        for i in range(n):
            j = (i + 1) % n
            if r0 > 0: F.append([2 * n, j, i]); N.append([-ax, -ax, -ax])
            if r1 > 0: F.append([2 * n + 1, n + i, n + j]); N.append([ax, ax, ax])
    return Mesh(V, F, np.array(N), **_m(material))


def ellipsoid(c, rx, ry, rz, material, n=20, m=12):
    th = np.linspace(0, np.pi, m + 1); ph = np.linspace(0, 2 * np.pi, n, endpoint=False)
    V = []; Nv = []
    for t in th:
        for p in ph:
            d = np.array([math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)])
            V.append([c[0] + rx * d[0], c[1] + ry * d[1], c[2] + rz * d[2]])
            nn = d / np.array([rx, ry, rz]); Nv.append(nn / np.linalg.norm(nn))
    V = np.array(V); Nv = np.array(Nv); F = []; N = []
    for i in range(m):
        for j in range(n):
            a = i * n + j; b = i * n + (j + 1) % n; c2 = (i + 1) * n + j; d2 = (i + 1) * n + (j + 1) % n
            F.append([a, c2, d2]); N.append([Nv[a], Nv[c2], Nv[d2]])
            F.append([a, d2, b]); N.append([Nv[a], Nv[d2], Nv[b]])
    return Mesh(V, F, np.array(N), **_m(material))


def _ear(poly):
    """triangulate a simple polygon (list of 2D points); returns index triples"""
    P = np.asarray(poly, float); n = len(P)
    area = 0.5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1])
    idx = list(range(n)) if area > 0 else list(range(n - 1, -1, -1))
    tris = []
    def cr(a, b, c): return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    guard = 0
    while len(idx) > 3 and guard < 10000:
        guard += 1
        k = len(idx); done = False
        for q in range(k):
            i0, i1, i2 = idx[(q - 1) % k], idx[q], idx[(q + 1) % k]
            a, b, c = P[i0], P[i1], P[i2]
            if cr(a, b, c) <= 1e-12: continue
            ok = True
            for o in idx:
                if o in (i0, i1, i2): continue
                p = P[o]
                if cr(a, b, p) >= -1e-12 and cr(b, c, p) >= -1e-12 and cr(c, a, p) >= -1e-12:
                    ok = False; break
            if ok:
                tris.append([i0, i1, i2]); idx.pop(q); done = True; break
        if not done:
            idx.pop(0)
    if len(idx) == 3: tris.append(idx)
    return tris


def prism(poly, a0, a1, material, plane='xz'):
    """extrude a 2D polygon. plane 'xz': extruded along y; 'xy': along z; 'yz': along x."""
    P = np.asarray(poly, float); n = len(P)
    def pt(p, a):
        if plane == 'xz': return [p[0], a, p[1]]
        if plane == 'xy': return [p[0], p[1], a]
        return [a, p[0], p[1]]
    V = np.array([pt(p, a0) for p in P] + [pt(p, a1) for p in P])
    F = []
    for t in _ear(P):
        F.append(t); F.append([n + t[0], n + t[2], n + t[1]])
    for i in range(n):
        j = (i + 1) % n
        F.append([i, j, n + j]); F.append([i, n + j, n + i])
    return Mesh(V, F, **_m(material))


def taper_prism(poly, ya, yb, material):
    """polygon in (x,z); ya(x), yb(x) give the two y faces (tapered wall)"""
    P = np.asarray(poly, float); n = len(P)
    V = np.array([[p[0], ya(p[0]), p[1]] for p in P] + [[p[0], yb(p[0]), p[1]] for p in P])
    F = []
    for t in _ear(P):
        F.append(t); F.append([n + t[0], n + t[2], n + t[1]])
    for i in range(n):
        j = (i + 1) % n
        F.append([i, j, n + j]); F.append([i, n + j, n + i])
    return Mesh(V, F, **_m(material))


def grid(origin, e1, e2, n1, n2, material):
    o = np.asarray(origin, float); e1 = np.asarray(e1, float); e2 = np.asarray(e2, float)
    V = []; F = []
    for i in range(n1 + 1):
        for j in range(n2 + 1):
            V.append(o + e1 * i / n1 + e2 * j / n2)
    for i in range(n1):
        for j in range(n2):
            a = i * (n2 + 1) + j; b = a + 1; c = a + n2 + 1; d = c + 1
            F.append([a, c, d]); F.append([a, d, b])
    return Mesh(np.array(V), F, **_m(material))


class Scene:
    def __init__(self): self.meshes = []
    def add(self, *ms):
        for m in ms:
            if isinstance(m, (list, tuple)): self.add(*m)
            elif m is not None: self.meshes.append(m)
        return self
    def pack(self):
        Vs = []; Ns = []; Cs = []; sp = []; sh = []; al = []; tg = []; ob = []
        for k, m in enumerate(self.meshes):
            Vs.append(m.V[m.F]); Ns.append(m.N); Cs.append(m.C); sp.append(m.spec); sh.append(m.shin)
            al.append(m.alpha); tg.append(m.tag); ob.append(np.full(len(m.F), k, np.int32))
        return dict(T=np.concatenate(Vs), N=np.concatenate(Ns), C=np.concatenate(Cs), spec=np.concatenate(sp),
                    shin=np.concatenate(sh), alpha=np.concatenate(al), tag=np.concatenate(tg), obj=np.concatenate(ob))


# ---------------------------------------------------------------- camera
class Camera:
    def __init__(self, eye, target, fov=35.0, W=800, H=600, up=(0, 0, 1)):
        self.eye = np.asarray(eye, float); self.W = W; self.H = H
        f = np.asarray(target, float) - self.eye; f /= np.linalg.norm(f)
        r = np.cross(f, np.asarray(up, float)); r /= np.linalg.norm(r)
        u = np.cross(r, f)
        self.f, self.r, self.u = f, r, u
        self.foc = 0.5 * H / math.tan(math.radians(fov) / 2)

    def project(self, P, ss=1):
        P = np.asarray(P, float).reshape(-1, 3) - self.eye
        d = P @ self.f
        dd = np.where(np.abs(d) < 1e-6, 1e-6, d)
        x = self.W / 2 + self.foc * (P @ self.r) / dd
        y = self.H / 2 - self.foc * (P @ self.u) / dd
        return np.stack([x * ss, y * ss], 1), d


def clip_near(S, cam, near):
    """clip triangles against the camera near plane; returns a new packed scene"""
    T = S['T']; d = (T - cam.eye) @ cam.f
    inside = d > near
    cnt = inside.sum(1)
    keep = cnt == 3
    part = np.nonzero((cnt > 0) & (cnt < 3))[0]
    if len(part) == 0 and keep.all(): return S
    nT = []; nN = []; src = []
    for i in part.tolist():
        P = T[i]; Nn = S['N'][i]; dd = d[i]
        poly = []
        for a in range(3):
            b = (a + 1) % 3
            if dd[a] > near: poly.append((P[a], Nn[a]))
            if (dd[a] > near) != (dd[b] > near):
                u = (near + 1e-3 - dd[a]) / (dd[b] - dd[a])
                poly.append((P[a] + u * (P[b] - P[a]), Nn[a] + u * (Nn[b] - Nn[a])))
        for k in range(1, len(poly) - 1):
            nT.append([poly[0][0], poly[k][0], poly[k + 1][0]]); nN.append([poly[0][1], poly[k][1], poly[k + 1][1]]); src.append(i)
    out = {}
    src = np.array(src, int)
    for key, val in S.items():
        if key == 'T': out[key] = np.concatenate([val[keep], np.array(nT, float).reshape(-1, 3, 3)])
        elif key == 'N': out[key] = np.concatenate([val[keep], np.array(nN, float).reshape(-1, 3, 3)])
        else: out[key] = np.concatenate([val[keep], val[src]])
    return out


def _raster(P2, IZ, W, H, want_bary=True):
    zb = np.zeros((H, W), np.float32)
    fid = np.full((H, W), -1, np.int32)
    B0 = np.zeros((H, W), np.float32) if want_bary else None
    B1 = np.zeros((H, W), np.float32) if want_bary else None
    mn = np.floor(P2.min(1)).astype(int); mx = np.ceil(P2.max(1)).astype(int)
    x0s = np.maximum(mn[:, 0], 0); x1s = np.minimum(mx[:, 0], W - 1)
    y0s = np.maximum(mn[:, 1], 0); y1s = np.minimum(mx[:, 1], H - 1)
    area = (P2[:, 1, 0] - P2[:, 0, 0]) * (P2[:, 2, 1] - P2[:, 0, 1]) - (P2[:, 1, 1] - P2[:, 0, 1]) * (P2[:, 2, 0] - P2[:, 0, 0])
    keep = np.nonzero((x0s <= x1s) & (y0s <= y1s) & (np.abs(area) > 1e-9))[0]
    PL = P2.tolist(); IL = IZ.tolist(); AL = area.tolist()
    X0 = x0s.tolist(); X1 = x1s.tolist(); Y0 = y0s.tolist(); Y1 = y1s.tolist()
    xs_all = np.arange(W, dtype=np.float32) + 0.5
    ys_all = (np.arange(H, dtype=np.float32) + 0.5)[:, None]
    np.seterr(divide='ignore', invalid='ignore')
    for i in keep.tolist():
        (ax, ay), (bx, by), (cx, cy) = PL[i]
        x0 = X0[i]; x1 = X1[i] + 1; y0 = Y0[i]; y1 = Y1[i] + 1
        xs = xs_all[x0:x1]; ys = ys_all[y0:y1]
        ia = 1.0 / AL[i]
        w0 = ((bx - xs) * (cy - ys) - (by - ys) * (cx - xs)) * ia
        w1 = ((cx - xs) * (ay - ys) - (cy - ys) * (ax - xs)) * ia
        w2 = 1.0 - w0 - w1
        m = (w0 >= 0) & (w1 >= 0) & (w2 >= 0)
        if not m.any(): continue
        i0, i1, i2 = IL[i]
        iz = w0 * i0 + w1 * i1 + w2 * i2
        sub = zb[y0:y1, x0:x1]
        m &= iz > sub
        if not m.any(): continue
        sub[m] = iz[m]
        fid[y0:y1, x0:x1][m] = i
        if want_bary:
            B0[y0:y1, x0:x1][m] = (w0 * i0 / iz)[m]
            B1[y0:y1, x0:x1][m] = (w1 * i1 / iz)[m]
    return zb, fid, B0, B1


def render(scene, cam, ss=2, light=(0.55, -0.55, 0.75), fill=(0.6, 0.5, 0.3), shadow_box=None, shadow_res=2048,
           bg_top=(0.93, 0.94, 0.95), bg_bot=(0.80, 0.81, 0.83), outline=0.35, ao=0.35, ao_scale=30.0, ambient=0.42, key=0.72, fillk=0.18, glow=1.0):
    """returns float image H x W x 3 (0..1, gamma encoded)"""
    S0 = scene.pack() if isinstance(scene, Scene) else scene
    S = clip_near(S0, cam, 20.0)
    T = S['T']; W = cam.W * ss; H = cam.H * ss
    p2, d = cam.project(T.reshape(-1, 3), ss)
    p2 = p2.reshape(-1, 3, 2); d = d.reshape(-1, 3)
    near = 20.0
    vis = (d > near).all(1)
    opaque = S['alpha'] >= 0.999
    io = np.nonzero(vis & opaque)[0]
    zb, fid, B0, B1 = _raster(p2[io], 1.0 / d[io], W, H)
    hit = fid >= 0
    f = io[fid[hit]]
    b0 = B0[hit].astype(np.float64)[:, None]; b1 = B1[hit].astype(np.float64)[:, None]; b2 = 1 - b0 - b1
    N = b0 * S['N'][f, 0] + b1 * S['N'][f, 1] + b2 * S['N'][f, 2]
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
    P = b0 * T[f, 0] + b1 * T[f, 1] + b2 * T[f, 2]
    Vd = cam.eye - P; Vd /= np.linalg.norm(Vd, axis=1, keepdims=True)
    flip = np.sum(N * Vd, 1) < 0
    N[flip] *= -1
    Ld = np.asarray(light, float); Ld /= np.linalg.norm(Ld)
    Fd = np.asarray(fill, float); Fd /= np.linalg.norm(Fd)
    # ---- shadow map (orthographic along the key light)
    t = np.array([0, 0, 1.0]); lx = np.cross(t, Ld); lx /= np.linalg.norm(lx); ly = np.cross(Ld, lx)
    op0 = S0['alpha'] >= 0.999
    allv = S0['T'][op0].reshape(-1, 3)
    if shadow_box is not None:
        (bx0, bx1), (by0, by1), (bz0, bz1) = shadow_box
        cs = np.array([[x, y, z] for x in (bx0, bx1) for y in (by0, by1) for z in (bz0, bz1)], float)
    else:
        cs = allv
    u0, u1 = (cs @ lx).min(), (cs @ lx).max(); v0, v1 = (cs @ ly).min(), (cs @ ly).max()
    su = shadow_res / (u1 - u0); sv = shadow_res / (v1 - v0)
    To = S0['T'][op0]
    lp = np.stack([(To @ lx - u0) * su, (To @ ly - v0) * sv], -1)
    ldep = To @ Ld                      # larger = nearer the light
    dmin = ldep.min() - 10.0
    sm, sfid, _, _ = _raster(lp, (ldep - dmin), shadow_res, shadow_res, want_bary=False)
    pu = (P @ lx - u0) * su; pv = (P @ ly - v0) * sv; pd = P @ Ld - dmin
    ndl = np.clip(np.sum(N * Ld, 1), 0, 1)
    texel = 1.0 / min(su, sv)
    bias = 1.5 + texel * (1.0 + 2.5 * np.sqrt(1 - ndl ** 2) / np.maximum(ndl, 0.15))
    lit = np.zeros(len(P)); cnt = 0
    for ou in (-1.0, 0.0, 1.0):
        for ov in (-1.0, 0.0, 1.0):
            iu = np.clip((pu + ou).astype(int), 0, shadow_res - 1); iv = np.clip((pv + ov).astype(int), 0, shadow_res - 1)
            inside = (pu >= 0) & (pu < shadow_res) & (pv >= 0) & (pv < shadow_res)
            lit += np.where(inside, (pd + bias >= sm[iv, iu]), 1.0); cnt += 1
    lit /= cnt
    # ---- base colour with small procedural detail
    C = S['C'][f].copy(); tag = S['tag'][f]
    fl = tag == 1                       # floor boards
    if fl.any():
        yy = P[fl, 1]; xx = P[fl, 0]
        seam = (np.mod(yy, 140.0) < 3.0) | ((np.mod(xx + 400 * np.floor(yy / 140.0), 1100.0) < 3.0))
        tone = 0.94 + 0.06 * np.sin(np.floor(yy / 140.0) * 12.9898)
        C[fl] *= (tone * np.where(seam, 0.72, 1.0))[:, None]
    bk = tag == 3                       # brick: 7 high courses, 18 long, 1 mortar (added for the sensor housing concept)
    if bk.any():
        zz = P[bk, 2]; uu = P[bk, 0] + P[bk, 1]
        row = np.floor(zz / 7.0); u2 = uu + 9.0 * np.mod(row, 2)
        mortar = (np.mod(zz, 7.0) < 1.0) | (np.mod(u2, 18.0) < 1.0)
        tone = 0.90 + 0.18 * np.mod(np.sin(row * 12.9898 + np.floor(u2 / 18.0) * 78.233) * 43758.5453, 1.0)
        C[bk] = np.where(mortar[:, None], np.array([0.55, 0.52, 0.47]), C[bk] * tone[:, None])
    sg = tag == 4                       # roof: shingle lines every 6 of height
    if sg.any():
        C[sg] *= np.where(np.mod(P[sg, 2], 6.0) < 0.9, 0.70, 1.0)[:, None]
    # ---- lighting
    ndf = np.clip(np.sum(N * Fd, 1), 0, 1)
    hemi = 0.5 + 0.5 * N[:, 2]
    amb = ambient * (0.80 + 0.20 * hemi)
    Hh = Ld + Vd; Hh /= np.linalg.norm(Hh, axis=1, keepdims=True)
    spec = S['spec'][f] * np.power(np.clip(np.sum(N * Hh, 1), 0, 1), S['shin'][f]) * lit * (ndl > 0)
    inten = amb + key * ndl * lit + fillk * ndf
    col = C * inten[:, None] + spec[:, None]
    em = tag == 2                       # lit lamp: flat colour, no shading
    col[em] = C[em]
    emis = np.zeros((H, W, 3))
    if em.any():
        tmp = np.zeros((len(f), 3)); tmp[em] = C[em]; emis[hit] = tmp
    img = np.zeros((H, W, 3))
    g = np.linspace(0, 1, H)[:, None, None]
    img[:] = np.asarray(bg_top) * (1 - g) + np.asarray(bg_bot) * g
    img = img ** 2.2
    img[hit] = col
    # ---- contact shading from depth
    depth = np.where(hit, 1.0 / np.maximum(zb, 1e-9), 0).astype(np.float32)
    if ao > 0 and hit.any():
        far = depth[hit].max()
        dd = np.where(hit, depth, far)
        occ = np.zeros_like(dd)
        for sig, wgt in ((2.5 * ss, 0.6), (7 * ss, 0.4)):
            bl = ndimage.gaussian_filter(dd, sig)
            occ += wgt * np.clip((dd - bl) / ao_scale, 0, 1)
        img *= (1 - ao * np.clip(occ, 0, 1))[:, :, None]
    # ---- object outlines
    if outline > 0:
        ob = np.where(hit, S['obj'][io][np.maximum(fid, 0)], -1)
        e = np.zeros((H, W), bool)
        e[:, 1:] |= ob[:, 1:] != ob[:, :-1]; e[1:, :] |= ob[1:, :] != ob[:-1, :]
        dz = np.zeros((H, W), np.float32)
        dz[:, 1:] = np.abs(depth[:, 1:] - depth[:, :-1]); dz[1:, :] = np.maximum(dz[1:, :], np.abs(depth[1:, :] - depth[:-1, :]))
        e &= (dz > 0.0015 * np.maximum(depth, 1)) | (ob < 0) | (np.roll(ob, 1, 1) < 0) | (np.roll(ob, 1, 0) < 0)
        if ss > 1: e = ndimage.binary_dilation(e, iterations=max(1, ss // 2))
        img[e] *= (1 - outline)
    # ---- one transparent layer
    it = np.nonzero(vis & ~opaque)[0]
    if len(it):
        zt, ft, _, _ = _raster(p2[it], 1.0 / d[it], W, H, want_bary=False)
        mt = (ft >= 0) & (zt > zb)
        ff = it[ft[mt]]
        a = S['alpha'][ff][:, None]
        nn = S['N'][ff, 0]
        ndl_t = np.abs(nn @ Ld)
        tint = S['C'][ff] * (0.55 + 0.45 * ndl_t)[:, None]
        img[mt] = img[mt] * (1 - a) + tint * a
        # edge of the panels
        obt = np.where(ft >= 0, S['obj'][it][np.maximum(ft, 0)], -1); obt = np.where(mt, obt, -1)
        e = np.zeros((H, W), bool)
        e[:, 1:] |= obt[:, 1:] != obt[:, :-1]; e[1:, :] |= obt[1:, :] != obt[:-1, :]
        e &= ndimage.binary_dilation(mt)
        img[e] = img[e] * 0.75 + 0.25 * np.array([0.75, 0.85, 0.95])
    if glow > 0 and emis.any():         # small glow round lit lamps
        for sig, wgt in ((3.0 * ss, 0.45), (9.0 * ss, 0.35)):
            img += glow * wgt * np.stack([ndimage.gaussian_filter(emis[:, :, k], sig) for k in range(3)], -1)
    img = np.clip(img, 0, 1) ** (1 / 2.2)
    if ss > 1:
        img = img.reshape(cam.H, ss, cam.W, ss, 3).mean((1, 3))
    return img


def to_pil(img):
    from PIL import Image
    return Image.fromarray((np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8))
