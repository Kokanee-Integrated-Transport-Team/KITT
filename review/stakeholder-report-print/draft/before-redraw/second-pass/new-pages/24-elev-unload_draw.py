"""Draws 24-elev-unload.html, three pages on the unloader and wall lift at B.   Run: python -I 24-elev-unload_draw.py
Sizes in mm from the terminal's design files (draft pull request 282, hardware/bdt1: make_train_lifter_p3.py, wl2_model.py, handoff_check, container_cart_concept).
X = from the wall, Z = above the track rail top, H = above the floor (rail at 2400 in the model). Seconds: lift-design/waiting-with-can.md section 11."""
import os, runpy
K = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_kit.py')); Page, write = K['Page'], K['write']
INK, GR, LG, BG, BL, RD, GN, BEER = (K[k] for k in ('INK', 'GR', 'LG', 'BG', 'BL', 'RD', 'GN', 'BEER')); LGN = '#e5f3e8'

# ---- page 1: what it is
p = Page('UNLOADER AND WALL LIFT AT B (ELEV-UNLOAD-01)', ['The unloader takes the can off the train. The wall lift lowers it 1.35 m (4 ft 5 in) to the recipient.'],
         ['Proposed design, not constructed or tested. End view of the train; part of the wall rail is left out. Green, dashed: concept only.'])
S, X0, YT, YB = 1.13, 34, 236, 582
px = lambda x: X0 + x*S
zt = lambda z: YT - z*S
zb = lambda h: YB - (h - 905)*S
def box(x0, x1, z0, z1, Y=zt, f='#fff', st=INK, sw=1.2, dash=''): p.r(px(x0), Y(z1), (x1 - x0)*S, abs(z1 - z0)*S, f, st, sw, 0, dash)
def poly(pts, Y=zt, f='none', st=INK, sw=1.4, dash=''): p.p('M' + 'L'.join(f'{px(x):.1f} {Y(z):.1f}' for x, z in pts) + 'Z', st, sw, f, dash)
def can(x, z, Y=zt, ghost=False): p.c(px(x), Y(z), 33*S, '#fef4e2' if ghost else BEER, '#b9770a' if ghost else '#9a6206', 1.7, '6 5' if ghost else '')
b0, b1 = zt(-66), zb(1149); top, bot = 106, YB + 2
p.r(px(0) - 12, top, 12, bot - top, '#e6e3da'); p.r(px(0), zt(73), 40*S, zb(973) - zt(73), '#c4c8ce'); box(0, 46, 73, 82, f='#9aa1ab'); box(0, 54, 909, 973, zb, '#5f646c')
box(135, 345, -24, -4, f='#ead3a8', st='#a58a57'); box(175, 211, -4, -1, f='#6b5a4a', st='none')
box(135.4, 168.5, -4, 18, f='#d9dce1', st='#8b9099'); box(231, 255, -4, 18, f='#d9dce1', st='#8b9099')
box(262, 327, -4, 79, f='#eef0f3', st='#aab0b9'); box(243, 327, 79, 84, f='#d9dce1', st='#8b9099'); box(249, 289, 39, 79, f='#5f646c'); box(119, 133, 60, 110, f='#e3e6ea', st='#aab0b9')
box(121, 321, 92, 100, f='#aeb4bd', st='#6f7680')
for x0, x1, z0, z1 in ((133, 178, 93, 113), (225, 293, 98, 118)): box(x0, x1, z0, z1, f='#c9cdd6', st='#6f7680')
for x in (141, 245): box(x - 4, x + 4, 18.5, 108, f='#8f96a3', st='#5f6670', sw=.9)
box(175, 211, 9.7, 13, f='#4d5560', st='none')
for x in (185, 201): p.c(px(x), zt(4.8), 4.8*S, '#4d5560', 'none', 0)
for x in (176, 208): box(x, x + 2, 13, 17, f='#4d5560', st='none')
can(193, 47)
poly([(161.9, 18), (161.9, 21.6), (138, 19), (138, 18)], f=BL, st=BL, sw=2.5); poly([(227.4, 18), (227.4, 24.6), (243, 24.6), (243, 30), (245, 32), (253, 32), (253, 18)], f=BL, st=BL, sw=1)
def cart(Y, dz):
    box(40.4, 46.4, -12 + dz, 65 + dz, Y, f='#7f8896', st='#4f5661'); box(46.4, 55.1, -20 + dz, 63 + dz, Y, f='#9fb0c8', st='#4f5661')
    poly([(55.1, 63 + dz), (58.5, 63 + dz), (58.5, 11.4 + dz), (112, 13 + dz), (112, 15.5 + dz), (132, 15 + dz), (132, 6 + dz), (55.1, 6 + dz)], Y, f='#fff', st=BL, sw=2)
cart(zt, 0); can(95, 44.2, ghost=True)
p.arrow(f'M{px(184):.1f} {zt(56):.1f}C{px(160):.1f} {zt(66):.1f} {px(140):.1f} {zt(60):.1f} {px(108):.1f} {zt(48):.1f}', 4.5)
cart(zb, 1050); box(86.5, 91.5, 1007, 1073, zb, f=LGN, st=GN, sw=1.6, dash='5 3')
poly([(135, 1060), (170, 1058.6), (190, 1058.6), (203, 1072), (214, 1072), (214, 1050), (135, 1050)], zb, f=LGN, st=GN, sw=1.8, dash='5 3')
can(95, 1094.2, zb, True); can(173, 1092, zb); p.arrow(f'M{px(97):.1f} {zb(1100):.1f}C{px(115):.1f} {zb(1114):.1f} {px(135):.1f} {zb(1112):.1f} {px(155):.1f} {zb(1100):.1f}', 4.5)
ym = (b0 + b1)/2 + 4
p.p(f'M{px(0)-16:.1f} {ym-7:.1f}L{px(20)-6:.1f} {ym-7:.1f}l6 -8l8 16l6 -8H{px(40)+8:.1f}V{ym+7:.1f}H{px(20)+14:.1f}l-6 8l-8 -16l-6 8H{px(0)-16:.1f}Z', 'none', 0, '#fff')
for y in (ym - 7, ym + 7): p.p(f'M{px(0)-16:.1f} {y:.1f}L{px(20)-6:.1f} {y:.1f}l6 -8l8 16l6 -8H{px(40)+8:.1f}', GR, 1.2)
p.arrow(f'M{px(95):.1f} {zt(-18):.1f}V{zb(1137):.1f}', 6)
p.t(px(193), zt(47) + 6, 'can', 17, INK, 600, 'middle'); p.t(px(173), zb(1092) + 6, 'can', 17, INK, 600, 'middle')
p.t(px(240), zt(-14) + 6, 'track shelf', 17, INK, 400, 'middle'); p.t(px(62), zb(935), 'wall lift', 19, GR, 600); p.t(px(334), zt(40), 'unloader', 19, GR, 600)
def step(y, n, h, sub): p.num(572, y - 7, n, 17); p.lab(604, y, h, sub, z=20)
step(142, 1, 'Two plates lift the can', ['They close below the can and tip it', 'towards the wall.'])
step(262, 2, 'The can rolls onto the wall lift', ['Only if the lift is at the top and empty.', 'The plates open and the train leaves.'])
step(400, 3, 'The wall lift goes down', ['Approximately 45 s, calculated.'])
step(500, 4, 'The recipient takes the can', ['From a fixed tray, approximately', '1.05 m (3 ft 6 in) above the floor.'])
p.num(px(245), zt(48), 1); p.num(px(125), zt(84), 2); p.num(px(95) + 28, ym, 3); p.num(px(238), zb(1090), 4)
P1 = p

# ---- page 2: time
p = Page('HOW LONG DOES THE TRAIN STAND AT B?', ['Approximately 28 s. It leaves as soon as the unloader is clear, not when the can is taken.'],
         ['Seconds are assumed or calculated, not measured. The simulations assume 30 s.'])
x0, k = 130, 6.4; at = lambda s: x0 + s*k
for s in range(0, 121, 20): p.p(f'M{at(s)} 128V372', LG, 1.3); p.t(at(s), 394, f'{s} s' if s else '0', 17, GR, 400, 'middle')
def seg(y, a, b, c, txt, tc='#fff', st='none'):
    p.r(at(a), y, (b - a)*k - 2, 46, c, st, 1.5)
    if txt: p.t((at(a) + at(b))/2 - 1, y + 29, txt, 18, tc, 600, 'middle')
p.t(0, 170, 'Train', 20, INK, 600); p.t(0, 192, 'stands at B', 17, GR); seg(150, 0, 27.5, BL, '28 s')
p.arrow(f'M{at(28.2):.1f} 173h52', 4); p.t(at(28.2) + 74, 179, 'train leaves', 18, BL, 600)
p.t(0, 300, 'Wall lift', 20, INK, 600); p.t(0, 322, 'one can', 17, GR); y = 280
seg(y, 0, 27.5, '#fff', 'waits at the top', INK, GR); seg(y, 28.9, 73.9, '#7d8497', 'down, 45 s'); seg(y, 73.9, 78.9, BEER, ''); seg(y, 78.9, 123.9, '#7d8497', 'back up, 45 s')
p.lead(at(76.4), 258, at(76.4), 284); p.t(at(76.4), 250, 'can into the tray, 5 s', 17, INK, 400, 'middle', 1)
for y, h, l in ((452, '28 s in detail', '2 s car confirmed, 8 s plates lift the can, 10 s can rolls, 8 s plates open and checks'), (506, 'Condition', 'the wall lift is at the top and empty before the train arrives'), (560, 'Next can', 'the wall lift needs approximately 96 s; until it is ready, the next loaded train waits at A')):
    p.c(5, y - 6, 4, BL, BL, 0); p.t(20, y, f'**{h}:** {l}', 18)
P2 = p

# ---- page 3: what stops it, what is open
p = Page('WHAT STOPS THE UNLOADER, AND WHAT IS STILL OPEN?', ['As designed, without power the plates open and the wall lift holds the can. The parts do not all fit yet.'],
         ['On paper and as a 3D model only. No motor runs before the emergency stop is constructed and tested.', 'The same machine is planned at D, near the offices, in Phase 3 (ELEV-UNLOAD-02); not designed yet.'])
y = p.points(0, 118, 'Stopped by Switches and Wiring', [('Emergency stop at B', 'both motors and the track at B off'), ('Power failure', 'a spring opens the plates, a brake holds the wall lift'), ('Wall lift not at the top, or not empty', 'the plates stay open'), ('Hand below the wall lift', 'a light beam across the opening stops the lift'), ('Hand between the plates', 'magnets let go at approximately 12 N (3 lbf), estimated')], dy=60)
p.points(0, y + 14, 'Stopped by a Program Only', [('Wrong car, or car not in place', 'the plates stay open'), ('Tray still full', 'the next can waits at the top')], dy=60)
p.points(520, 118, 'Still Open', [('Fit: 5 of 15 checks failed', 'to be corrected and repeated'), ('Track off while the plates move?', 'owners to decide; recommended: yes'), ('Spring, brake and magnets', 'not selected; force on a hand to be tested'), ('Can that falls at the transfer', 'catch not designed'), ('Rail height', 'model 2.4 m (7 ft 10 in), plan 2.3 m (7 ft 6 in)'), ('Control program', 'not written')], RD, dy=68)
write('24-elev-unload.html', [P1, P2, p])
