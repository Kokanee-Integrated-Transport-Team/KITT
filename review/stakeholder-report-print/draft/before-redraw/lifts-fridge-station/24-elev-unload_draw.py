# Draws 24-elev-unload.html (unloader and wall lift at B). Sizes in mm from the terminal's design files (draft pull request 282, hardware/bdt1:
# make_train_lifter_p3.py, wl2_model.py, handoff_check, container_cart_concept). X = from the wall, Z = above the track rail top, H = above the floor (rail at 2400).
import io, os, re
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.abspath(os.path.join(D, '..', '..', '..'))
INK, MUTE, BLUE, RED, GRN, BEER = '#2f3034', '#6c6d6f', '#0000dd', '#e01f2d', '#1a7f37', '#f6b73c'
o = []
def T(x, y, s, z=14, w=400, c=INK, a='start'): o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}">{s}</text>')
def path(d, f='none', st=INK, sw=1.4, e=''): o.append(f'<path d="{d}" fill="{f}" stroke="{st}" stroke-width="{sw}"{e}/>')
def rc(x, y, w, h, f='#fff', st=INK, sw=1.2, e=''): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" stroke="{st}" stroke-width="{sw}"{e}/>')
def num(x, y, n, r=12): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{BLUE}" stroke="#fff" stroke-width="1.5"/>'); T(x, y + 5.3, n, 15.5, 700, '#fff', 'middle')
def dot(x, y, r=7): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{RED}"/>')
S = 1.13; X0 = 34; YT = 196.5; YB = 548      # YT: rail top on the page; YB: page height of H = 905
px = lambda x: X0 + x * S
zt = lambda z: YT - z * S
zb = lambda h: YB - (h - 905) * S
def box(x0, x1, z0, z1, Y=zt, **k): rc(px(x0), Y(z1), (x1 - x0) * S, abs(z1 - z0) * S, **k)
def poly(pts, Y=zt, **k): path('M' + 'L'.join(f'{px(x):.1f} {Y(z):.1f}' for x, z in pts) + 'Z', **k)
def can(x, z, Y=zt, ghost=False):
    r = 33 * S
    if ghost: o.append(f'<circle cx="{px(x):.1f}" cy="{Y(z):.1f}" r="{r:.1f}" fill="{BEER}" fill-opacity=".16" stroke="#b9770a" stroke-width="1.4" stroke-dasharray="5 4"/>')
    else:
        o.append(f'<circle cx="{px(x):.1f}" cy="{Y(z):.1f}" r="{r:.1f}" fill="{BEER}" stroke="#9a6206" stroke-width="1.6"/><circle cx="{px(x):.1f}" cy="{Y(z):.1f}" r="{r - 6:.1f}" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="2"/>')
o.append('<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="D-DIN,Bahnschrift,\'Segoe UI\',sans-serif"><title>UNLOADER AND WALL LIFT AT B (ELEV-UNLOAD-01)</title><defs>')
for i, c in (('b', BLUE), ('g', MUTE)): o.append(f'<marker id="{i}24" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.6" markerHeight="4.6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>')
o.append('</defs><rect width="1000" height="715" fill="#fff"/>')
AB, AG = ' marker-end="url(#b24)"', ' marker-end="url(#g24)"'
T(0, 24, 'UNLOADER AND WALL LIFT AT B (ELEV-UNLOAD-01)', 26, 400, MUTE)
T(0, 48, 'The unloader takes the can off the train; the wall lift lowers it to the recipient. Proposed design, not constructed or tested.', 15)
# ---- wall and rail (C-beam), broken in the middle
BR0, BR1 = zt(-66), zb(1149)
ytop, ybot = 66, YB + 2
rc(px(0) - 12, ytop, 12, ybot - ytop, '#e6e3da', 'none')
rc(px(0), zt(73), 40 * S, zb(973) - zt(73), '#c4c8ce'); path(f'M{px(30):.1f} {zt(92):.1f}V{zb(985):.1f}', st='#7c828b', sw=5)
box(0, 46, 73, 82, f='#9aa1ab')
box(0, 54, 909, 973, Y=zb, f='#5f646c')
# ---- shelf, track, stands
box(135, 345, -24, -4, f='#ead3a8', st='#a58a57'); box(175, 211, -4, -1, f='#6b5a4a', st='none')
for x in (184.5, 201.5): box(x - 1.2, x + 1.2, -1, 0, f='#444', st='none')
box(135.4, 168.5, -4, 18, f='#d9dce1', st='#8b9099'); box(231, 255, -4, 18, f='#d9dce1', st='#8b9099')
# tower, motor, rod, carriages, pins
box(262, 327, -4, 79, f='#eef0f3', st='#aab0b9'); box(243, 327, 79, 84, f='#d9dce1', st='#8b9099')
box(249, 289, 39, 79, f='#5f646c')
box(119, 133, 60, 110, f='#e3e6ea', st='#aab0b9')
box(121, 321, 92, 100, f='#aeb4bd', st='#6f7680')
box(133, 178, 93, 113, f='#b9c4f5', st='#3a48c9'); box(225, 293, 98, 118, f='#b9c4f5', st='#3a48c9')
for x in (141, 245): box(x - 4, x + 4, 18.5, 108, f='#8f96a3', st='#5f6670', sw=.9)
# flat car
box(175, 211, 9.7, 13, f='#4d5560', st='none')
for x in (185, 201): o.append(f'<circle cx="{px(x):.1f}" cy="{zt(4.8):.1f}" r="{4.8*S:.1f}" fill="#4d5560"/>')
for x in (176, 208): box(x, x + 2, 13, 17, f='#4d5560', st='none')
can(193, 47)
# plates at rest (open)
poly([(161.9, 18), (161.9, 21.6), (138, 19), (138, 18)], f=BLUE, st=BLUE, sw=2.5)
poly([(227.4, 18), (227.4, 24.6), (243, 24.6), (243, 30), (245, 32), (253, 32), (253, 18)], f=BLUE, st=BLUE, sw=1)
# ---- cart, drawn at the top and at the bottom
def cart(Y, dz):
    box(40.4, 46.4, -12 + dz, 65 + dz, Y, f='#7f8896', st='#4f5661'); box(46.4, 55.1, -20 + dz, 63 + dz, Y, f='#9fb0c8', st='#4f5661')
    poly([(55.1, 63 + dz), (58.5, 63 + dz), (58.5, 11.4 + dz), (112, 13 + dz), (112, 15.5 + dz), (132, 15 + dz), (132, 6 + dz), (55.1, 6 + dz)], Y, f='#fff', st=BLUE, sw=2)
cart(zt, 0); can(95, 44.2, ghost=True)
path(f'M{px(184):.1f} {zt(56):.1f}C{px(160):.1f} {zt(64):.1f} {px(140):.1f} {zt(56):.1f} {px(104):.1f} {zt(46):.1f}', st=BLUE, sw=3.4, e=AB)
# ---- bottom end
DZ = 1050
cart(zb, DZ)
dash = ' stroke-dasharray="5 3"'
# pegs through the cart floor, and the tray: concept
box(74, 104, 996, 1007, zb, f='#fff', st=GRN, sw=1.6, e=dash); box(86.5, 91.5, 1007, 1073, zb, f=GRN, st=GRN, sw=1); o.append(f'<circle cx="{px(89):.1f}" cy="{zb(1073):.1f}" r="4.8" fill="{GRN}"/>')
poly([(135, 1060), (170, 1058.6), (190, 1058.6), (203, 1072), (214, 1072), (214, 1050), (135, 1050)], zb, f='#e5f3e8', st=GRN, sw=1.8, e=dash)
box(214, 218, 1053, 1070, zb, f=GRN, st='none')
can(95, 1094.2, zb, True); can(173, 1092, zb)
path(f'M{px(97):.1f} {zb(1100):.1f}C{px(115):.1f} {zb(1112):.1f} {px(140):.1f} {zb(1108):.1f} {px(160):.1f} {zb(1097):.1f}', st=BLUE, sw=3.4, e=AB)
# break lines across the rail
ym = (BR0 + BR1) / 2 + 4
for y in (ym - 6, ym + 6): pass
path(f'M{px(0)-16:.1f} {ym-7:.1f}L{px(20)-6:.1f} {ym-7:.1f}l6 -8l8 16l6 -8H{px(40)+8:.1f}V{ym+7:.1f}H{px(20)+14:.1f}l-6 8l-8 -16l-6 8H{px(0)-16:.1f}Z', f='#fff', st='none')
for y in (ym - 7, ym + 7): path(f'M{px(0)-16:.1f} {y:.1f}L{px(20)-6:.1f} {y:.1f}l6 -8l8 16l6 -8H{px(40)+8:.1f}', st=MUTE, sw=1.2)
# travel arrow
path(f'M{px(95):.1f} {zt(-17):.1f}V{zb(1135):.1f}', st=BLUE, sw=4, e=AB); 
num(px(95) + 22, ym - 2, 5)
T(px(95) + 42, ym - 5, 'lowers 1.35 m (4 ft 5 in),', 15, 600); T(px(95) + 42, ym + 13, 'part of the rail not shown', 14, 400, MUTE)
# plate arrows
path(f'M{px(140):.1f} {zt(6):.1f}H{px(158):.1f}', st=BLUE, sw=3, e=AB); path(f'M{px(253):.1f} {zt(6):.1f}H{px(235):.1f}', st=BLUE, sw=3, e=AB)
num(px(193), zt(47), 1); num(px(243), zt(44), 2); num(px(125), zt(75), 3); num(px(219), zt(-14), 4, 12)
num(px(76), zb(1035), 6); num(px(173), zb(1092), 7)
# ---- labels
LX = 440
def lab(y, a, b, tx, ty, c=INK):
    path(f'M{LX-5} {y-5}L{tx:.1f} {ty:.1f}', st=MUTE, sw=1); o.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="2.6" fill="{MUTE}"/>'); T(LX, y, a, 15, 600, c)
    if b: T(LX, y + 17, b, 14, 400, MUTE)
T(px(0) + 0, 64 + 0, '', 14)
lab(78, 'Unloader motor', 'one motor, both plates', px(278), zt(66))
lab(124, 'Two lifting plates', 'shown open', px(250), zt(28), BLUE)
lab(170, 'Red stop button', 'one here, one at the tray', px(329) + 5, zt(28)); dot(px(327) + 7, zt(28))
lab(216, 'Track rail', '2.3 m (7 ft 6 in) up, planned', px(203), zt(0) + 1)
T(px(48), 80, 'Wall lift cart', 15, 600, BLUE); T(px(48), 97, 'at the top', 14, 400, MUTE)
RX = 330
def lab2(y, a, b, tx, ty, c=INK):
    path(f'M{RX-5} {y-5}L{tx:.1f} {ty:.1f}', st=MUTE, sw=1); o.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="2.6" fill="{MUTE}"/>'); T(RX, y, a, 15, 600, c)
    if b: T(RX, y + 17, b, 14, 400, MUTE)
lab2(372, 'Fixed tray, concept only', 'pick-up approx. 1.05 m (3 ft 6 in) above the floor', px(209), zb(1068), GRN)
lab2(418, 'Light bar, concept only', 'red: cart moving, green: can ready', px(217), zb(1056), GRN)
lab2(464, 'Two fixed pegs, concept only', 'lift the can through holes in the cart floor', px(90), zb(1020), GRN)
lab2(510, 'Wall lift motor', 'turns a screw that moves the cart', px(48), zb(940))
# ---- steps
SX = 640
T(SX, 82, 'One Can in Seven Steps', 18, 600)
ST = [('Train stops', 'beer car in place; 30 s stop, assumed'), ('Plates close and lift the can', 'each moves in 30 mm (1.2 in)'), ('Can rolls into the cart', 'only if the cart is at the top and empty'),
      ('Plates open, train leaves', 'it does not wait for the recipient'), ('Cart goes down', 'approx. 45 s, calculated'), ('Pegs roll the can into the tray', 'over the last 15 mm (0.6 in) of travel'),
      ('Recipient takes the can', 'the empty cart has already left for the top')]
for i, (a, b) in enumerate(ST):
    y = 108 + i * 45; num(SX + 12, y + 3, i + 1); T(SX + 34, y, a, 17, 600); T(SX + 34, y + 19, b, 15, 400, MUTE)
# ---- places
T(SX, 446, 'Where They Stand', 17, 600)
for i, (a, b) in enumerate([('B, wellness room:', 'Phase 1, this page'), ('D, near the offices:', 'Phase 3 (ELEV-UNLOAD-02)'), ('C, and Nelson in the kitchen:', 'options only (-03, -04)'), ('D, C and Nelson:', 'no design yet')]):
    y = 470 + i * 22; o.append(f'<circle cx="{SX+4}" cy="{y-5}" r="3" fill="{BLUE}"/><text x="{SX+14}" y="{y}" font-size="15" fill="{INK}"><tspan font-weight="600">{a}</tspan> {b}</text>')
# ---- boxes
def bx(x, w, t, items, c=MUTE):
    rc(x, 571, w, 141, '#f6f6f9', c, 1.6, ' rx="4"'); T(x + 12, 591, t, 17, 600); y = 614
    for a, b in items:
        o.append(f'<circle cx="{x+16}" cy="{y-4.6}" r="2.7" fill="{BLUE}"/>'); L = b.split('|'); o.append(f'<text x="{x+25}" y="{y}" font-size="15" fill="{INK}"><tspan font-weight="600">{a}</tspan> {L[0]}</text>'); y += 20
        for s in L[1:]: T(x + 25, y, s, 15); y += 19
        y += 1.5
bx(1, 322, 'What Stops It (Proposed)', [('Red button:', 'both motors off, track at B off'), ('Beer car not in place:', 'plates stay open'), ('Cart not ready at the top:', 'plates stay open'), ('Tray full:', 'next can waits at the top'), ('Power lost:', 'spring opens plates, brake holds')])
bx(333, 322, 'Hand Protection (Proposed)', [('Plates:', 'magnetic links let go at|approx. 12 N (3 lbf), estimated'), ('Tray:', 'keeps hands off the moving cart'), ('Light beam:', 'a hand in it holds the cart')])
bx(665, 334, 'State Today and Still Open', [('3D model only,', 'control program not written'), ('To be added:', 'spring, brake, links, can catch'), ('Fit check:', '5 of 15 points failed, to be redone'), ('Rail:', 'model 2.4 m (7 ft 10 in), plan 2.3 m'), ('Track at B:', 'off while plates move? Undecided')], BLUE)
o.append('</svg></section>')
for p in ('24-elev-unload.html', '../chapters/24-elev-unload.html'): io.open(os.path.join(D, p), 'w', encoding='utf-8', newline='\n').write('\n'.join(o))
