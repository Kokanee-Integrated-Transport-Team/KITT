from kit import *
P = N['plate']; RO = N['roll_over']; CX, CZ = N['can_at_roll']
def pinion_plan(s, cx, cy, k):
    """one pinion between two racks, seen from above: wall side left"""
    r = 10.5*k; s.r(cx-105, cy-r-15, 160, 15, '#f1cf9f', INK, 1.1); s.r(cx-55, cy+r, 128, 15, '#b9d0ec', INK, 1.1)
    for x in range(-54, 54, 9): s.p(f'M{cx+x} {cy-r}l2 5h3l2 -5', INK, .9, '#f1cf9f'); s.p(f'M{cx+x+4} {cy+r}l2 -5h3l2 5', INK, .9, '#b9d0ec')
    s.c(cx, cy, r-1, DK, INK); s.c(cx, cy, 4, STEEL, INK)
    for y in (cy-r-15-11, cy+r+15+11): s.c(cx, y, 10.5, STEEL, INK); s.c(cx, y, 3.5, '#fff', INK)
def page1a():
    s = S(960, 352); m = M(s, 392, 318, 2.5)
    m.shelf(-74, 134, 5); m.stands(); m.drive(RO); m.car(); m.free()
    m.can(0, 47.1, 'none', AMD, '7 5'); m.plates(0, '4 3'); m.plates(RO); m.can(CX, CZ)
    X, Z = m.X, m.Z
    s.p('M' + 'L'.join(f'{X(x):.1f} {Z(z):.1f}' for t, x, z in N['path']), AMD, 1.8); s.c(X(0), Z(47.1), 3, GR, GR); s.c(X(CX), Z(CZ), 3, GR, GR)
    s.t(X(-3), Z(68), 'can, 0.39 kg', 13, INK, 600, 'middle', 0); s.t(X(-3), Z(62), '66.2 mm across', 12.5, INK, 400, 'middle', 0)
    s.ar(X(-44), Z(9), X(-26), Z(9), BL, 2.2); s.ar(X(56), Z(9), X(38), Z(9), BL, 2.2); s.t(X(-41), Z(1), '29.5', 12.5, BL, 600, 'middle', 0); s.t(X(50), Z(1), '29.5', 12.5, BL, 600, 'middle', 0)
    s.t(X(76), Z(61), 'motor', 12.5, '#fff', 600, 'middle', 0); s.t(X(76), Z(55), '0.59 Nm', 12, '#fff', 400, 'middle', 0)
    s.dim(X(138), Z(0), X(138), Z(96), '', c=GR); s.t(X(139.5), Z(70), '96', 12.5); s.l(X(128), Z(96), X(140), Z(96), LG, 1); s.l(X(20), Z(0), X(140), Z(0), GR, .9, '4 3'); s.t(X(100), Z(2), 'top of rail, 0', 12, GR)
    # left notes
    L = 0
    s.tt(L, 12, ['Two steel rods over the track', '8 mm, 96 above the rail; two', 'carriages run on them in ball', 'bushings, one for each plate'], 12.5); s.lead(158, 24, X(-70), Z(97))
    s.tt(L, 92, ['Two steel pins per plate', '8 x 90 mm, beyond the ends of', 'the can: they push the plate'], 12.5); s.lead(158, 104, X(-52+RO), Z(80))
    s.tt(L, 160, ['Wall plate', 'edge 21.6 above the rail, falls', '7.2° toward the wall'], 12.5, hc='#a5671a'); s.lead(158, 172, X(-19), Z(20))
    s.tt(L, 226, ['Landing, fixed, +18', 'the plate slides on it, the can', 'rolls over it into the cart'], 12.5); s.lead(158, 238, X(-50), Z(15))
    s.tt(L, 292, ['Space kept free for trains', '45 x 80 mm; open plates stay', '3.0 mm outside it'], 12.5, hc=RD); s.lead(162, 292, X(-22.5), Z(6), RD)
    # right notes and inset
    R = 772
    s.tt(R, 12, ['One pinion, two racks', 'seen from above'], 12.5)
    pinion_plan(s, 888, 88, 1.5); s.ar(790, 57, 823, 57, BL, 2); s.ar(954, 119, 922, 119, BL, 2)
    s.t(772, 86, 'wall plate', 12, INK); s.t(772, 123, 'room plate', 12, INK)
    s.tt(R, 168, ['The pinion drives the racks in', 'opposite directions, so both', 'plates always move alike;', 'a bearing behind each rack', 'keeps the teeth in mesh'], 12.5, head=0)
    s.tt(R, 262, ['Room plate', 'edge 24.6 above the rail: 3 mm', 'higher, so the can can only', 'roll toward the wall'], 12.5, hc='#2f6db3'); s.lead(R-6, 268, X(27), Z(28))
    t = table(['', 'What happens', 'How it works, with the sum', 'Ends after', 'Proof'], [
        ('1', 'Approach', 'Motor turns the pinion, 66 mm of travel per turn. 8.5 mm at 20 mm/s, motor current set for 12 N at most: a hand or a derailed car stops it', '0.43 s', 'both switches “plate in” by 10 mm'),
        ('2', 'Lift', 'Both edges meet the can at 11.0 mm and wedge it up by 7.6 mm. Needs 5.5 to 10.8 N (friction 0.1 to 0.5). Set for 48 N at stall, half of it counted: 2.2 to 4.3 times the need', '1.36 s', 'none on the way'),
        ('3', 'Can rolls', 'At 27.2 mm the can’s centre passes the wall edge; the gap is then 14 mm. The room edge carries nothing any more, the can rolls to the wall', '1.36 s', 'can seen in the cart, within 3 s'),
        ('4', 'Plates stop', 'At 29.5 mm by step count, 48.5 steps per mm; steel collars on the rods stop them at 31.0 at the latest', '1.48 s', 'none yet; a switch is to be added'),
        ('5', 'Plates open', 'Motor off, a spring pushes both plates back: at every can, and whenever power fails', '3 s allowed', 'one switch per plate, “open”')], (14, 92, None, 72, 196))
    n1 = ul(['<b>Why over the track:</b> nothing may be under the shelf; guides beside the track need 67 mm, the wall side has 55 mm.', '<b>Why a rack and not a screw:</b> with the motor off, 3.7 N at a plate pushes it back. With a screw, friction decides how hard it pushes, so the current could not limit it.'])
    n2 = ul(['<b class="rd">To be settled:</b> the spring is required but not in the model yet. Its size and what it takes from the motor: see What Happens Without Power?', '<b class="rd">To be settled:</b> 3.0 mm outside the space for trains is less than the 5 mm the interlock asks for.'])
    body = s.html() + sty(t, margin_top='4px') + f'<div class="row" style="margin-top:6px;gap:26px"><div style="flex:1">{n1}</div><div style="flex:1">{n2}</div></div>'
    return pageA('How Do Two Plates Take the Can off the Car?', 'They close below the can from both sides, lift it like a wedge and let it roll over the lower edge toward the wall. One motor moves both.', body,
        'Section across the track, to scale, mm. Drawn at the moment the can rolls; dashed: plates open, can on the car. 3D model, 64 of 64 checks passed; not constructed. Forces calculated.')

def page1b():
    s = S(960, 296)
    # chart: force at the pinion over the travel
    x0, y0, kx, ky = 40, 226, 12.4, 3.35; X = lambda t: x0 + t*kx; Y = lambda f: y0 - f*ky
    s.t(0, 12, 'Force at the pinion over the travel of the plates', 13.5, INK, 600)
    for f in (0, 10, 20, 30, 40, 50): s.l(X(0), Y(f), X(31), Y(f), LG, 1); s.t(X(0)-6, Y(f)+4, str(f), 12, GR, 400, 'end')
    s.t(x0-34, Y(56)-6, 'N', 12, GR)
    s.p(f'M{X(0)} {Y(12)}H{X(8.5)}V{Y(48)}H{X(29.5)}', BL, 2.2); s.l(X(8.5), Y(24), X(29.5), Y(24), BL, 1.4, '6 4')
    s.t(X(.3), Y(12)-6, '12 N, approach', 12.5, BL, 600); s.t(X(9.3), Y(48)-6, '48 N, motor stalls (set by its current: 1.7 A)', 12.5, BL, 600); s.t(X(9.3), Y(24)-6, '24 N, half of it: counted as usable', 12.5, BL)
    for mu, c in (('0.5', RD), ('0.3', AMD), ('0.1', GN)):
        v = N['force'][mu]; s.p(f'M{X(0)} {Y(.22):.1f}H{X(11)}' + ''.join(f'L{X(t):.1f} {Y(f):.1f}' for t, f in v), c, 2)
    s.t(X(12.1), Y(10.8)-3, 'friction 0.5: 10.8 N', 12, RD); s.t(X(23.4), Y(10.8)-3, '0.3: 7.5 N', 12, AMD); s.t(X(11.4), Y(1.1), '0.1: 5.5 N', 12, GN)
    for t, l1, l2, dy in ((1, 'switch', '“open” lets go', 0), (8.5, '“plate in”', '', 0), (11, 'edges', 'touch can', 1), (27.2, 'can', 'rolls', 0), (29.5, 'stop', '', 1), (31, 'collar', '', 0)):
        s.l(X(t), Y(0), X(t), Y(0)+6, INK, 1.2); s.t(X(t)+(6 if t == 31 else -4 if t == 29.5 else 0), Y(0)+18, f'{t:g}', 12.5, INK, 600, 'middle')
    for x, l in ((1, '“open” lets go'), (8.1, '“in”'), (13.2, 'edges touch'), (24.3, 'can rolls'), (32.6, 'stop, collar')): s.t(X(x), Y(0)+32, l, 12, GR, 400, 'start' if x == 1 else 'end' if x > 30 else 'middle')
    s.t(0, 276, 'Margin = 24 N / need: **4.3, 3.2, 2.2.** With friction 0.5 on the landing as well: 11.6 N, **2.1.**', 12.5)
    s.t(0, 292, 'The need is highest when the edges touch, where the edges press at 39° and 46° from vertical.', 12.5)
    # plan
    s.t(472, 12, 'The drive from above', 13.5, INK, 600); k = 1.02; cx, cy = 580, 145; P_ = lambda x, y: (cx + x*k, cy - y*k)
    def b(x0, x1, y0, y1, f, st=INK, sw=1.1, dash='', op=1):
        a, c = P_(x0, y1); s.add(f'<rect x="{a:.1f}" y="{c:.1f}" width="{(x1-x0)*k:.1f}" height="{(y1-y0)*k:.1f}" fill="{f}" stroke="{st}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    b(-18, 18, -118, 118, '#e6e7ea', GR, .9)
    b(-33.1, 33.1, -61.5, 61.5, AM, AMD, 1.4)
    for a in (1, -1): b(-72, 128, a*98-4, a*98+4, STEEL)
    b(-60, -32, -108, 108, ORA); b(32, 60, -108, 108, BLU); b(-32, 85, 9, 19.5, '#f1cf9f'); b(60, 117, -19.5, -9, '#b9d0ec')
    s.c(*P_(76, 0), 10.5, DK, INK); s.c(*P_(76, 27.6), 8, STEEL, INK); s.c(*P_(76, -27.6), 8, STEEL, INK)
    for x in (-52, 52):
        for a in (1, -1): s.c(*P_(x, a*80), 4.4, DK, INK)
    for a in (1, -1): b(16, 24, a*98-8, a*98+8, DK)
    s.t(*P_(0, -4), 'can', 13, INK, 600, 'middle', 0); s.t(*P_(0, -18), '123', 12.5, INK, 400, 'middle', 0)
    T = 736
    for y, l, p in ((26, ['Rods, 196 apart', 'span 164 between tower and posts'], (122, 98)), (62, ['Collar on each rod: end stop', 'both carriages meet it at 31.0'], (20, 98)), (98, ['Pins, 160 apart, 22 mm free', 'between carriage and plate'], (52, 80)), (134, ['Bearing 625 behind each rack', 'takes 20.5 N that would push', 'the rack out of the teeth'], (76, 27.6)), (184, ['Pinion: 14 teeth, module 1.5', 'steel collar on the motor shaft'], (76, 0)), (220, ['Rack of the room plate', ''], (110, -14)), (242, ['Rack of the wall plate', 'passes through a tunnel in the', 'room carriage'], (24, 12))):
        s.tt(T, y, [z for z in l if z], 12.5); q = P_(*p); s.lead(T-5, y-4, *q)
    s.dim(*P_(-82, -80), *P_(-82, 80), ''); s.t(P_(-85, 0)[0]-22, P_(0, 0)[1]+4, '160', 12.5)
    mot = table(['Drive', 'Sum or source'], [('Motor', 'NEMA 17, 2.0 A, 0.59 Nm (drawing; label not checked)'), ('Full stall', '0.59 Nm / 10.5 mm = 56.2 N'), ('Current', '48 N: 85 % = 1.7 A; 12 N: 21 % = 0.43 A'), ('Steps', '200 x 16 / 66.0 mm = 48.5 per mm; 970 per second'), ('Give', '0.0087 mm per N: rods 0.0024, bushings 0.0024, teeth 0.0020, beam 0.0011, pins and rack 0.0009'), ('Lag', '0.03 mm at 3.8 N per plate; 0.49 at full stall'), ('Weakest', 'plastic tooth: 13.4 of 45 MPa at full stall, 3.4 times')], (54, None))
    tol = table(['May be off', 'Allowed', 'Effect in the model'], [('Car, across', '3.0 mm', 'one edge touches first; a screw 0.5 mm over the car’s side holds it down: wheel lifts 0.31, flange 0.64 (estimate)'), ('Car, along', '6 mm', 'can end clears the cheeks by 0.85 mm'), ('Can turned', '3°', 'edges turn it straight'), ('Heights, open position', '±0.3 mm', '81 cases: rolls at least 1.29 mm before the stop'), ('Can higher', '3.5 mm', 'racks are 4.5 mm above the lifted can'), ('Tall can, 157', 'refused', 'meets the cheeks at 5.75 mm, still at 12 N')], (84, 52, None))
    par = table(['Part', 'Qty', 'Type'], [('Rod', '2', '8 x 200 mm, hardened'), ('Ball bushing', '4', 'LM8LUU, 8 x 15 x 45'), ('Pin', '4', '8 x 90 mm, two set screws at each end'), ('Bearing', '2', '625ZZ, 5 x 16 x 5'), ('Lever switch', '6', 'open 2 per plate, in 1 per plate'), ('Beam', '1', 'across the car, 55 above the rail'), ('Printed parts', '11', 'PLA, 870 g, 18 h 41 min')], (74, 24, None), (1,))
    body = s.html() + f'<div class="row" style="margin-top:4px;gap:18px"><div style="width:316px">{mot}</div><div style="width:336px">{tol}</div><div style="flex:1">{par}</div></div>' + sty(ul(['<b>Test before use:</b> scale at a blocked plate reads 12 N, then 48 N, at the two currents; the edge moves less than 0.5 mm at full stall; 20 cycles with full, empty, wet and dented cans; 500 cycles without a loose screw.', '<b>Weak point:</b> the board can write the current but not read it back. If the order for 12 N is lost, the approach pushes with 48 N. Only the scale test, and later the magnet links, cover this.']), margin_top='6px')
    return pageB('How Do Two Plates Take the Can off the Car?', 'The force comes from the shape of the can, the limit from the motor current. The plates share one path of force, so they give alike.', body,
        'Chart recalculated for this page from the geometry of the model; friction, stiffness and motor values are estimates until the bench test. Plan to scale, plates open. Beam read only with plates open or closed.')
