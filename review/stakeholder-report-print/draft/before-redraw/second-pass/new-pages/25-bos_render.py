# python 25-bos_render.py ../fig/bos-exploded.png 128 40 15 10   (needs numpy and Pillow)
# Exploded picture of the order station from the project's own printed part files (feature/bos-1) and render_assembly.py positions.
import zipfile, re, sys
import numpy as np
from PIL import Image
base = 'C:/Users/Matthew/Ron/KITT-review-189/hardware/bos1/housing/'
def mesh(f, obj):
    z = zipfile.ZipFile(base + f)
    for n in z.namelist():
        if n.startswith('3D/Objects/'):
            for m in re.finditer(r'<object id="(\d+)"[^>]*>(.*?)</object>', z.read(n).decode(), re.S):
                if int(m[1]) == obj:
                    v = np.array(re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', m[2]), float)
                    t = np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', m[2]), int)
                    return v[t]
T = []                                     # (triangles n,3,3 ; colour ; emissive)
def add(t, c, e=0.0): T.append((np.asarray(t, float), np.array(c, float), e))
def turn(t, z0): t = t.copy(); t[..., 0] *= -1; t[..., 2] *= -1; t[..., 2] += z0; return t     # printed face down -> facing forward
def mv(t, x=0, y=0, z=0): return t + np.array([x, y, z], float)
def block(x0, x1, y0, y1, z0, z1):
    c = np.array([[x, y, z] for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], float)
    q = [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    return np.array([[c[a], c[b], c[d]] for (a,b,d2,d) in q for (a,b,d) in ((a,b,d2),(a,d2,d))])
def extr(poly, z0, z1, hole=None):         # convex outline, or ring when hole is given (same number of points)
    p = np.array(poly, float); n = len(p); o = []
    P = lambda q, z: [q[0], q[1], z]
    for i in range(n):
        a, b = p[i], p[(i + 1) % n]
        o += [[P(a,z0),P(b,z0),P(b,z1)],[P(a,z0),P(b,z1),P(a,z1)]]
        if hole is None:
            c = p.mean(0); o += [[P(c,z1),P(a,z1),P(b,z1)],[P(c,z0),P(b,z0),P(a,z0)]]
        else:
            h = hole; c, d = h[i], h[(i + 1) % n]
            for z in (z0, z1): o += [[P(a,z),P(b,z),P(d,z)],[P(a,z),P(d,z),P(c,z)]]
            o += [[P(d,z0),P(c,z0),P(c,z1)],[P(d,z0),P(c,z1),P(d,z1)]]
    return np.array(o)
def circ(r, x=0, y=0, n=96, s=1): a = np.arange(n) * 2 * np.pi / n; return np.c_[x + r * np.cos(a), y + r * np.sin(a)]
def rr(w, h, r, x=0, y=0, n=12):
    o = []
    for sx, sy, a0 in ((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        a = np.radians(a0 + np.linspace(0, 90, n)); o.append(np.c_[x + sx*(w/2-r) + r*np.cos(a), y + sy*(h/2-r) + r*np.sin(a)])
    return np.vstack(o)
def tube(pts, r, n=16):
    pts = np.array(pts, float); rings = []
    for i, p in enumerate(pts):
        d = pts[min(i+1,len(pts)-1)] - pts[max(i-1,0)]; d /= np.linalg.norm(d)
        u = np.cross(d, [1,0,0.01]); u /= np.linalg.norm(u); w = np.cross(d, u); a = np.arange(n)*2*np.pi/n
        rings.append(p + r*(np.cos(a)[:,None]*u + np.sin(a)[:,None]*w))
    o = []
    for A, B in zip(rings, rings[1:]):
        for k in range(n): o += [[A[k],A[(k+1)%n],B[(k+1)%n]],[A[k],B[(k+1)%n],B[k]]]
    return np.array(o)
WHITE, BLUE, GREY = (.95,.95,.96), (.0,.0,.80), (.80,.81,.84)
RY = -4.0
Z = dict(card=float(sys.argv[2]) if len(sys.argv) > 2 else 62, plate=0, win=-62, ring=-122, reader=-182, board=-250, box=-318, wall=-392)
# card 85.6 x 54 x 0.8, tilted a little by the hand
card = extr(rr(85.6, 54, 3.2), -.6, .6); a = np.radians(-10); R = np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
add(mv(card @ R.T, -8, RY-4, Z['card']), (.70,.74,.82))
# front plate, logo, nameplate
add(turn(mv(mesh('bambu/_src_plate1.3mf', 1), z=6.2), Z['plate']), WHITE); 
# the line of words above the name plate is left out (spelling not confirmed by the host): its letters are dropped and their recess is covered with the plate colour
t = mesh('bambu/_src_plate1.3mf', 2); add(turn(mv(t[t[:, :, 1].mean(1) > 0], z=6.2), Z['plate']), BLUE)
zc_ = Z['plate'] + .04; add([[(-41, -47.5, zc_), (41, -47.5, zc_), (41, -39.4, zc_)], [(-41, -47.5, zc_), (41, -39.4, zc_), (-41, -39.4, zc_)]], WHITE)
add(turn(mv(mesh('bambu/_src_plate1.3mf', 3), y=57, z=0) * 1, Z['plate'])*0 + 0, WHITE) if False else None
for o, c in ((3, BLUE), (4, WHITE)):
    t = mesh('bambu/_src_plate1.3mf', o); add(mv(turn(mv(t, z=.8 if o == 3 else .8), Z['plate'] + .6), y=-57), c)
# window (rev 3 insert, blue, and white diffuser)
add(turn(mv(mesh('rev3/bambu/_src_BOS-1_PRINT_THIS.3mf', 1), y=RY, z=6.15), Z['win']), (.10,.16,.80))
add(turn(mv(mesh('rev3/bambu/_src_BOS-1_PRINT_THIS.3mf', 4), y=RY, z=4.6), Z['win']), (.97,.97,.99))
# LED ring 72 / 58 mm, 24 lamps
add(extr(circ(36, 0, RY), Z['ring'], Z['ring'] + 1.6, circ(29, 0, RY)), (.13,.14,.17))
for k in range(24):
    a = np.radians(k * 15 + 7.5); R = np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
    add(mv(block(-2.5,2.5,-2.5,2.5,1.6,3.2) @ R.T, 32.3*np.cos(a), RY + 32.3*np.sin(a), Z['ring']), (.85,.87,.92))
    add(mv(extr(circ(2.0, n=24), 3.2, 3.5) @ R.T, 32.3*np.cos(a), RY + 32.3*np.sin(a), Z['ring']), (.20,.36,1.), 1)
# reader board 42.7 x 40.4, antenna loops round the edge
zr = Z['reader']; add(mv(extr(rr(42.7, 40.4, 1.5), 0, 1.6), y=RY, z=zr), (.78,.12,.14))
for i in range(4):
    w, h = 40.2 - 2.6*i, 37.9 - 2.6*i; add(mv(extr(rr(w, h, 2), 1.6, 1.8, rr(w-1.0, h-1.0, 1.5)), y=RY, z=zr), (.95,.72,.55))
add(mv(block(-4.5,4.5,-4.5,4.5,1.6,2.8), y=RY, z=zr), (.15,.15,.18))
# hand-built board 40 x 40, positions from render_assembly.py
zb = Z['board']; hx = lambda c: -10 + 3.49 + 2.54*c; hy = lambda r: 66.5 - (5.87 + 2.54*r)
add(block(-10,30,26.5,66.5,zb,zb+1.6), (.16,.50,.30)); t = zb + 1.6
for c in (4, 10): add(block(hx(c)-1.27,hx(c)+1.27,hy(8)-1.27,hy(0)+1.27,t,t+8.5), (.15,.15,.18))
zx = (hx(4)+hx(10))/2; zt = t + 11
add(block(zx-9,zx+9,hy(8)-2,hy(0)+2.6,zt,zt+1), (.12,.20,.50)); add(block(zx-3.5,zx+3.5,hy(6),hy(2)+1,zt+1,zt+1.8), (.12,.12,.14)); add(block(zx-4.5,zx+4.5,hy(0)-3.5,hy(0)+3.6,zt+1,zt+4.2), (.80,.81,.84))
for r in range(9):
    for c in (4, 10): add(block(hx(c)-.7,hx(c)+.7,hy(r)-.7,hy(r)+.7,zt+1,zt+1.35), (.92,.78,.35))
def rod(x0,x1,y,z,r): return tube([[x0,y,z],[x1,y,z]], r)
add(rod(hx(8)+1.5,hx(11)-1.5,hy(11),t+1.4,1.35), (.16,.16,.18)); add(rod(hx(5)+1,hx(8)-1,hy(9),t+1.3,1.25), (.85,.70,.50)); add(rod(hx(0)+1.5,hx(3)-1.5,hy(0),t+1.4,1.35), (.16,.16,.18))
# back box, 40 mm deep, no standoffs
add(mv(mesh('rev2/bambu/_src_BOS-1_rev2_back_box.3mf', 1), z=Z['box'] + 20 - 40), GREY)
zq = Z['box'] - 40
def smooth(P, n=10):
    P = np.array(P, float); o = []
    for i in range(1, len(P)-1):
        a, b, c = (P[i-1]+P[i])/2 if i > 1 else P[0], P[i], (P[i]+P[i+1])/2 if i < len(P)-2 else P[-1]
        for u in np.linspace(0, 1, n, endpoint=False): o.append((1-u)**2*a + 2*u*(1-u)*b + u*u*c)
    return np.array(o + [P[-1]])
add(tube(smooth([(8,28,zb+4),(4,14,zb-6),(5,6,zb-40),(5,4,zq+6),(5,4,zq-64),(5,-20,zq-76),(5,-96,zq-76)]), 2.3), (.10,.30,.95))
add(tube(smooth([(-7,40,zb+4),(-14,16,zb-4),(-7,4,zb-40),(-7,-2,zq+6),(-7,-4,zq-66),(-7,-24,zq-76),(-7,-96,zq-76)]), 2.3), (.25,.26,.30))
# render
A, E = np.radians(float(sys.argv[3]) if len(sys.argv) > 3 else 40), np.radians(float(sys.argv[4]) if len(sys.argv) > 4 else 15); SC = float(sys.argv[5]) if len(sys.argv) > 5 else 8.0
rt = np.array([np.cos(A), 0, -np.sin(A)]); f = np.array([np.sin(A)*np.cos(E), np.sin(E), np.cos(A)*np.cos(E)]); up = np.cross(f, rt)
M = np.stack([rt, up, f])
allp = np.vstack([t.reshape(-1, 3) for t, _, _ in T]) @ M.T; lo, hi = allp.min(0) - 3, allp.max(0) + 3
W, H = int((hi[0]-lo[0])*SC), int((hi[1]-lo[1])*SC); zb_ = np.full((H, W), -1e9); col = np.ones((H, W, 3)); nid = np.zeros((H, W, 3)); pid = np.zeros((H, W), int)
L1 = np.array([.25, .75, .62]); L1 /= np.linalg.norm(L1); L2 = np.array([.8, .1, .3]); L2 /= np.linalg.norm(L2)
for i, (t, c, e) in enumerate(T, 1):
    n = np.cross(t[:,1]-t[:,0], t[:,2]-t[:,0]); ln = np.linalg.norm(n, axis=1); k = ln > 1e-9; t, n = t[k], n[k] / ln[k][:,None]
    s = n @ f; n[s < 0] *= -1                                     # both sides drawn
    p = t @ M.T; X = (p[...,0]-lo[0])*SC; Y = (hi[1]-p[...,1])*SC; Zp = p[...,2]
    sh = np.clip(.60 + .40*np.clip(n@L1,0,1) + .16*np.clip(n@L2,0,1), 0, 1.04) if e == 0 else np.ones(len(t))
    for q in range(len(t)):
        x, y, z = X[q], Y[q], Zp[q]; x0, x1 = max(int(x.min()),0), min(int(x.max())+1,W-1); y0, y1 = max(int(y.min()),0), min(int(y.max())+1,H-1)
        if x1 < x0 or y1 < y0: continue
        d = (y[1]-y[2])*(x[0]-x[2]) + (x[2]-x[1])*(y[0]-y[2])
        if abs(d) < 1e-9: continue
        gx, gy = np.meshgrid(np.arange(x0,x1+1)+.5, np.arange(y0,y1+1)+.5)
        a = ((y[1]-y[2])*(gx-x[2]) + (x[2]-x[1])*(gy-y[2]))/d; b = ((y[2]-y[0])*(gx-x[2]) + (x[0]-x[2])*(gy-y[2]))/d; g = 1-a-b
        ins = (a >= -1e-6) & (b >= -1e-6) & (g >= -1e-6)
        if not ins.any(): continue
        zz = a*z[0]+b*z[1]+g*z[2]; S = np.s_[y0:y1+1, x0:x1+1]; w = ins & (zz > zb_[S] + 1e-4)
        zb_[S][w] = zz[w]; col[S][w] = np.clip(c*sh[q],0,1); nid[S][w] = n[q]; pid[S][w] = i
# edge lines where depth, direction or part changes
ed = np.zeros((H, W)); 
for ax in (0, 1):
    dz = np.abs(np.diff(zb_, axis=ax)) > 1.0; dn = (np.diff(nid, axis=ax)**2).sum(2) > .35; e_ = (dz | dn)
    s1 = [slice(None)]*2; s2 = [slice(None)]*2; s1[ax] = slice(0,-1); s2[ax] = slice(1,None); ed[tuple(s1)] = np.maximum(ed[tuple(s1)], e_); ed[tuple(s2)] = np.maximum(ed[tuple(s2)], e_)
col = col*(1 - .55*ed[...,None]) + np.array([.22,.23,.27])*.55*ed[...,None]; bg = (pid == 0) & (ed == 0)
rgba = np.dstack([col, 1.0 - bg]); im = Image.fromarray((np.clip(rgba[...,:3],0,1)*255).astype('uint8'), 'RGB')
im = im.resize((W//2, H//2), Image.LANCZOS); im.save(sys.argv[1]); print(im.size, 'mm frame', lo, hi, 'px/mm', SC/2)
# screen position of named points, as a fraction of the picture
for name, q in dict(card=(-4,27,Z['card']), plate=(0,70,0), cardbot=(-8,RY-4-27,Z['card']), window=(0,RY+39.8,Z['win']), ring=(0,RY+36,Z['ring']), reader=(0,RY+20.2,zr), board=(10,66.5,zb), box=(0,70,Z['box']), boxback=(0,0,Z['box']-40), axis0=(0,RY,Z['card']), axis1=(0,RY,Z['box']-40), sig=(5,-96,zq-76), pwr=(-7,-96,zq-76), boxbot=(0,-70,Z['box']), platebot=(0,-70,0), plateR=(45,-60,0), readerbot=(0,RY-20.2,zr), ringbot=(0,RY-36,Z['ring']), boardbot=(10,26.5,zb)).items():
    v = M @ np.array(q, float); print(name, round((v[0]-lo[0])/(hi[0]-lo[0]),4), round((hi[1]-v[1])/(hi[1]-lo[1]),4))
