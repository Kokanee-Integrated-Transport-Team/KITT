"""python -I nums.py <folder of hardware/bdt1>: recalculates what the pages show; writes nums.json."""
import math, json, sys, os
D = os.path.dirname(os.path.abspath(__file__)); G = 9.81; O = {}
R, RE, CZ, W = 33.1, 1.5, 47.1, .39*G; RC = R + RE; BOT, BETA, LP, FE, DE, TT = 18., math.radians(7.2), 23.5, .8, 3., 11.
sb, cb = math.sin(BETA), math.cos(BETA); ZW = BOT + FE - RE/cb + (LP-RE)*sb/cb
XW0 = -(math.sqrt(RC**2-(CZ-ZW)**2)+TT); XR0 = math.sqrt(RC**2-(CZ-ZW-DE)**2)+TT
O['plate'] = dict(XW0=XW0, XR0=XR0, ZW=ZW, W=W)
def C(t):
    a, b = (XW0+t, ZW), (XR0-t, ZW+DE); vx, vz = b[0]-a[0], b[1]-a[1]; c = math.hypot(vx, vz); h = math.sqrt(max(RC**2-c*c/4, 0))
    return ((a[0]+b[0])/2-h*vz/c, (a[1]+b[1])/2+h*vx/c), a, b
def stat(t, mu, ms):
    c, a, b = C(t); c2 = C(t+.01)[0]; vc = ((c2[0]-c[0])/.01, (c2[1]-c[1])/.01)
    nw = ((c[0]-a[0])/RC, (c[1]-a[1])/RC); nr = ((c[0]-b[0])/RC, (c[1]-b[1])/RC); tw = (-nw[1], nw[0]); tr = (-nr[1], nr[0])
    gw = (vc[0]-1)*tw[0]+vc[1]*tw[1]; gr = (vc[0]+1)*tr[0]+vc[1]*tr[1]; best = None
    def solve(p, q):
        d = p[0]*q[1]-q[0]*p[1]; return (-q[0]*W)/d, (p[0]*W)/d
    for st in 'wr':
        if st == 'w':
            k = -math.copysign(1, gr-gw); Nw, Nr = solve(nw, (nr[0]+k*mu*(tr[0]-tw[0]), nr[1]+k*mu*(tr[1]-tw[1]))); ok = Nr <= Nw+1e-9
            Fw = (Nw*nw[0]-k*mu*Nr*tw[0], Nw*nw[1]-k*mu*Nr*tw[1]); Fr = (Nr*nr[0]+k*mu*Nr*tr[0], Nr*nr[1]+k*mu*Nr*tr[1])
        else:
            k = -math.copysign(1, gw-gr); Nw, Nr = solve((nw[0]+k*mu*(tw[0]-tr[0]), nw[1]+k*mu*(tw[1]-tr[1])), nr); ok = Nw <= Nr+1e-9
            Fw = (Nw*nw[0]+k*mu*Nw*tw[0], Nw*nw[1]+k*mu*Nw*tw[1]); Fr = (Nr*nr[0]-k*mu*Nw*tr[0], Nr*nr[1]-k*mu*Nw*tr[1])
        row = (Fw[0], -Fr[0], Fw[1], Fr[1])
        if ok or best is None: best = row
        if ok: break
    return best
f = lambda t: C(t)[0][0]-C(t)[1][0]; lo, hi = 11, 31
for _ in range(60):
    m = (lo+hi)/2
    if f(m) > 0: lo = m
    else: hi = m
O['roll_over'] = hi; O['can_at_roll'] = C(hi)[0]; O['path'] = [(t, *C(t)[0]) for t in [11, 14, 17, 20, 23, 26, 27.2]]
mov = .59*G  # carriages on ball bushings, plates rest on lands: load share from the README: 0.22 N sliding with no can
F = {}
for mu in (.1, .3, .5):
    F[mu] = [(11.01+i*.5, None) for i in range(33) if 11.01+i*.5 < 27.2]
    F[mu] = [(t, (lambda s: s[0]+s[1]+.3*(s[2]+s[3])+.22)(stat(t, mu, .3))) for t, _ in F[mu]]
O['force'] = {str(k): v for k, v in F.items()}; O['peak'] = {str(k): max(x[1] for x in v) for k, v in F.items()}
# motor and pinion
O['stall'] = dict(full=.59/.0105, set48_A=2*48/(.59/.0105), set12_A=2*12/(.59/.0105)); O['steps_mm'] = 3200/(math.pi*21)
# lead screw
def scr(lead, mu, m):
    lam = math.atan(lead/(math.pi*7)); phi = math.atan(mu/math.cos(math.radians(15))); w = m*G; r = 3.5
    return dict(lead_ang=math.degrees(lam), fr_ang=math.degrees(phi), up=w*r*math.tan(lam+phi), back=max(0, w*r*math.tan(lam-phi)))
O['screw'] = {f'{l}_{mu}': scr(l, mu, .729) for l in (2, 4, 8, 10) for mu in (.1, .15, .2)}
w = math.pi**2/1.4**2*math.sqrt(193e9/7900)*.0055/4; O['whip_rpm'] = w*30/math.pi
O['no_friction_torque_mNm'] = .729*G*8/(2*math.pi); O['brake_margin'] = 500/O['no_friction_torque_mNm']; O['motor_hold_05A'] = 590*.5/2
v, a, v0 = 30, 40, 2; tr = (v-v0)/a; sr = (v*v-v0*v0)/2/a; O['ramp'] = (tr, sr); O['t_down'] = 2*tr+(1350-2*sr)/v
v2 = 8; s2 = (v*v-v2*v2)/2/a; O['t_up'] = tr+(v-v2)/a+(1330-sr-s2)/v+20/v2+3/v2+3/v2
# spring
sp = 8.; O['spring'] = dict(margin_03=24/(O['peak']['0.3']+sp), margin_worst=24/(11.63+8.2), left_worst=sp-4.7-1.02, left_nom=sp-3.3+.56, link_carriage_03=12/(3.81+4), link_carriage_05=12/(5.98+4), link_rack=(12/3.81, 12/5.98))
for k, Fo in (('worst', sp-4.7-1.02), ('nominal', sp-3.3+.56), ('best', sp-2.0+2.36)):
    acc = Fo/(.59+.049); O['spring'][k] = dict(F=Fo, t=math.sqrt(2*.0295/acc), v=math.sqrt(2*acc*.0295), E=Fo*.0295)
O['fall'] = {str(h): dict(E=.39*G*h, v=math.sqrt(2*G*h)) for h in (.15, 1.0, 2.3)}
O['pads'] = dict(E_down=.5*.39*.03**2)
# pegs at the bottom: cart frame, x from the hanger face, z above the seat
def pegs(cx, cz):
    out = []; zt = .51
    while zt <= 15.21:
        zp = zt-4; best = None  # can centre: on the floor (rolling up 2 deg) until it meets the corner, then about the corner
        dx = lambda x, z: math.hypot(x-34.1, z-zp)-37.1
        lo, hi = 40.1, 40.1+3
        fz = lambda x: (x-40.1)*math.tan(math.radians(2))+33.12
        xl = next(x/1000 for x in range(40100, 45000) if math.hypot(x/1000-cx, fz(x/1000)-cz) <= 33.1)
        if dx(xl, fz(xl)) >= 0:
            x = next((q/1000 for q in range(40100, int(xl*1000)+1) if dx(q/1000, fz(q/1000)) >= 0), xl); c = (x, fz(x))
        else:
            a0 = math.atan2(xl-cx, fz(xl)-cz); a = a0
            while a < 0 and dx(cx+33.1*math.sin(a), cz+33.1*math.cos(a)) < 0: a += .0005
            c = (cx+33.1*math.sin(a), cz+33.1*math.cos(a))
        out.append((round(zt-.51, 2), *c)); zt += .05
    f = max(W*(out[i+4][2]-out[i][2])/.2 for i in range(len(out)-4)); tip = next((p[0] for p in out if p[1] >= cx-.02), None)
    return dict(path=out[::4], force=f, tip=tip)
O['pegs_closed'] = pegs(58, 4.45); O['pegs_open'] = pegs(56, 3.055)
if len(sys.argv) > 1:
    src = open(os.path.join(sys.argv[1], 'handoff_check', 'hc_sim.py'), encoding='utf-8').read(); ns = {'__name__': 'x'}; exec(compile(src, 'hc_sim', 'exec'), ns)
    r, P = ns['run'](); O['roll'] = r; O['roll_path'] = [p for i, p in enumerate(P) if i % 20 == 0 or (i % 3 == 0 and p[0] < .5)]; O['roll_t'] = {n: next(p[0] for p in P if p[1] <= x) for n, x in (('plate rear', 193-5.4-22), ('landing end', 135.4), ('front edge of cart', 132.1), ('step', 55.1+56), ('pad', 95.25))}
json.dump(O, open(os.path.join(D, 'nums.json'), 'w'), indent=1); print(json.dumps({k: v for k, v in O.items() if k in ('pegs_open', 'pegs_closed', 'roll_t')}, indent=1)); print(O['roll_path'][::4] if 'roll_path' in O else '')
