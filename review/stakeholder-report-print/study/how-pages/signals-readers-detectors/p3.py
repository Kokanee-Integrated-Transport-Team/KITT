# pair 3: the mast, its parts, its place
from kit import *
K = 2.0
def el(s, x, y0, n, expo, plate=0, lit=()):
    """front view of one mast, shelf line at y0, scale K px/mm"""
    f = lambda z: y0 - z*K; H = 26.8 if n == 1 else 51.9; zb = 17 + expo
    s.r(x - 8*K, f(2), 16*K, 2*K, LG, INK, 1); s.r(x - 8*K, f(17), 16*K, 15*K, '#eceded', INK, 1.2, 2); s.r(x - 2*K, f(zb), 4*K, expo*K, '#b9bbc0', INK, 1); s.r(x - 4.3*K, f(zb + H), 8.6*K, H*K, '#2b2c30', INK, 1, 2)
    for h in range(n):
        for i, c in enumerate('ryg'): s.c(x, f(zb + 5.5 + h*25.1 + 6.7*(i + .5)), 2.5*K, LAMP[c] if (h, c) in lit else '#5b5d62', 'none', 0)
    if plate: s.r(x - 4.3*K, f(zb - 4), 8.6*K, 8.6*K, '#fff', INK, 1); s.t(x, f(zb - 10.4), 'A', 13, INK, 600, 'middle', 0)
    return f, zb + H
def a():
    s = D(960, 306); y0 = 282; s.r(0, y0, 470, 12, 'url(#ha)', GR, 1); s.t(476, y0 + 11, 'shelf', 12, GR)
    for x, n, e, p, l, t in ((92, 2, 45, 0, ((0, 'r'), (1, 'g')), ('Entry signal', 'two routes ahead')), (252, 1, 45, 1, ((0, 'g'),), ('Main signal', 'one route, never pass at red')), (412, 1, 15, 0, ((0, 'r'),), ('Siding signal', 'one route, always slow'))):
        f, top = el(s, x, y0, n, e, p, l); s.tt(x, 14, list(t), 12.5, a='middle', hc=INK)
        s.l(x - 5*K, f(top), x - 50, f(top), GR, .8); s.dim(x - 46, y0, x - 46, f(top), f'{top:.0f} mm', x - 50, (y0 + f(top))/2 + 4, 'end')
    f = lambda z: y0 - z*K; s.dim(92 + 40, f(17), 92 + 40, f(62), '45', 92 + 46, f(38), 'start'); s.dim(412 + 40, f(17), 412 + 40, f(32), '15', 412 + 46, f(23), 'start'); s.dim(92 + 40, f(0), 92 + 40, f(17), '17', 92 + 46, f(6), 'start')
    # section of the foot, enlarged 4 px/mm
    q = 4; bx, by = 640, 262; g = lambda u, z: (bx + u*q, by - z*q)
    s.t(560, 14, 'Foot, cut open (twice as large)', 13.5, INK, 600)
    R = lambda u, z, w, h, **k: s.r(*g(u, z + h), w*q, h*q, **k)
    R(-24, -8, 48, 8, f='#efe9dc', st=GR); R(-7, -8, 14, 8, f='#fff', st=GR); R(-19, 0, 38, 2, f=LG, st=INK); R(-1.6, 0, 3.2, 2, f='#fff', st='none')
    for w in (-15, 15): R(w - 1.6, -6, 3.2, 9.4, f='#c5c7cc', st=GR)
    s.p(f'M{g(-11,2)[0]} {g(-11,2)[1]}V{g(-11,17)[1]}H{g(11,17)[0]}V{g(11,2)[1]}H{g(9.8,2)[0]}V{g(9.8,12)[1]}H{g(-9.8,12)[0]}V{g(-9.8,2)[1]}Z', INK, 1.3, '#eceded'); R(-1.5, 12, 3, 5, f='#fff', st='none')
    R(-2, 13, 4, 32, f='#b9bbc0', st=INK); R(-1.3, 12, 2.6, 33, f='#fff', st=GR); R(-9.2, 6, 18.4, 1.2, f='#3f7d58', st=INK)
    for i in range(6): R(-7.4 + i*2.5, 7.2, 1.7, 2.3, f='#d9b98c', st=GR)
    s.p(f'M{g(0,45)[0]} {g(0,45)[1]}V{g(0,11.5)[1]}Q{g(0,10)[0]} {g(0,10)[1]} {g(4,9.8)[0]} {g(4,9.8)[1]}', BL, 2.4); s.p(f'M{g(-8.6,6)[0]} {g(-8.6,6)[1]}Q{g(-8.6,3.6)[0]} {g(-8.6,3.6)[1]} {g(-3,3.6)[0]} {g(-3,3.6)[1]}Q{g(0,3.6)[0]} {g(0,3.6)[1]} {g(0,1)[0]} {g(0,1)[1]}V{g(0,-10)[1]}', BL, 4); R(-1.8, 3.0, 3.6, 1.4, f=INK, st='none')
    L = [(g(1.3, 38), 34, 'Tube, 4 mm outside, 2.6 inside', '7 conductors of 0.05 mm² (30 AWG)'), (g(6.6, 8.6), 80, 'Board with 6 resistors', '470 ohm each; all joints made at a bench'), (g(1.8, 3.6), 126, 'Cable tie', 'wider than the 2 mm slot: takes the pull'), (g(15, 2.6), 172, 'Two screws M3', 'into the shelf; no glue'), (g(5, -4), 218, 'Hole in the shelf, 14 mm (9/16 in)', 'ribbon cable, 12.7 mm wide, to the hut')]
    for (px, py), ty, h, d in L: s.lead(736, ty + 6, px, py); s.tt(742, ty + 4, [h, d], 12.5)
    T = table(['Part of one signal', 'Size', 'How it works', 'Entry', 'Main', 'Siding'], [
        ('Head housing, printed', '8.6 x 7.0 mm; 52 or 27 mm high', 'Each LED sits with its rim behind a 2.5 mm face; a hood of 5.4 mm keeps stray light off its neighbours', '1, two heads', '1', '1'), ('Rear cover, printed', '1.2 mm', 'Closes a space of 4.5 mm behind the LEDs, where their legs are joined', '1', '1', '1'), ('LED, 5 mm, not selected', '5.0 mm, rim 5.8 mm', 'Green on top, then yellow, red. Only lights the signal can use are fitted', '6', '3', '3'),
        ('Tube', '4.0 / 2.6 mm', 'Plastic, no brass: a metal tube could carry 0 V to a green light', '45 mm seen', '45 mm seen', '15 mm seen'), ('Foot with base, printed', '22 x 16 x 15 mm on 38 x 16 x 2 mm', 'Foot lifts off the base; the resistors lie on the rim of the base', '1', '1', '1'), ('A plate, printed', '8.6 x 8.6 mm', 'Red with an A plate means never pass. Without the plate one single red head would mean stop, then go on', '', '1', '')], (150, 190, None, 78, 66, 66))
    B_ = '<div class="c2 mt"><div>' + ul(['<b>Place:</b> nearest edge 32 mm (1 1/4 in) from the track centre on straight track, more in curves. A train stops before the signal.', '<b>Side:</b> to the right of its track as seen from the train, where there is room. The siding signal stands to the left: between two tracks 61 mm apart it does not fit.']) + '</div><div>' + ul(['<b>Count:</b> three signals per turnout, 48 for 16 turnouts at most. Two turnouts that meet share four, none between them.', '<b>Exchange:</b> two screws and one plug. A spare is made at the bench, so a fault costs minutes, not a repair beside the ceiling.']) + '</div></div>'
    return page('How Is a Signal Constructed, and Where Do Its Wires Run?', 'A plastic tube on a foot with resistors. The conductors run inside, down through the shelf, and end at a plug in the hut: nothing is soldered at the shelf.', s.html() + T + B_,
        pair('Elevations to scale. Sizes from the 3D model, for a common 5 mm LED: one LED is to be measured first. Clearance: NMRA recommended practice RP-7.3. Nothing is printed or fitted yet.'))
def b():
    s = D(960, 320); q = 2.2; y0 = 288; ox = 30; X = lambda u: ox + u*q; Y = lambda z: y0 - z*q
    s.t(0, 12, 'Section across the shelf, to scale: what does a car hide from a person standing in the room?', 13.5, INK, 600)
    s.r(X(0), y0, 250*q, 14, 'url(#ha)', GR, 1); s.t(X(4), y0 + 27, 'edge of the shelf, 2.3 m (7 ft 6 in) above the floor', 12, GR)
    c = 122; s.r(X(c - 18), Y(55), 36*q, 46*q, '#e4e5e9', INK, 1.3, 3)
    for u in (-8.25, 8.25): s.r(X(c + u) - 2, Y(9.5), 4, 2.5*q, INK, 'none', 0)
    s.r(X(c - 15), Y(7), 30*q, 2*q, '#c9b79c', 'none', 0); s.r(X(c - 21), Y(5), 42*q, 5*q, '#e6dcc8', 'none', 0); s.t(X(c), Y(30), 'car', 12.5, INK, 600, 'middle', 0); s.t(X(c), Y(24.5), '55 mm high', 12, INK, 400, 'middle', 0)
    m = c + 40
    s.r(X(m - 8), Y(17), 16*q, 17*q, '#eceded', INK, 1.2, 2); s.r(X(m - 2), Y(62), 4*q, 45*q, '#b9bbc0', INK, 1); s.r(X(m - 4.3), Y(113.9), 8.6*q, 51.9*q, '#2b2c30', INK, 1, 2)
    for z, k in ((70.8, 'r'), (77.5, 'y'), (84.2, 'g'), (96, 'r'), (102.7, 'y'), (109.3, 'g')): s.c(X(m), Y(z), 2.5*q, LAMP[k], 'none', 0)
    for sl, t, col in ((.3525, 'line of sight from 2 m (6 ft 7 in) away', BL), (.705, 'from 1 m (3 ft 3 in)', RD)):
        u0 = c - 18; ua = max(0, u0 - 55/sl) if sl > .5 else 0; za = 55 - (u0 - ua)*sl; ue = m + (30 if sl > .5 else 46); s.p(f'M{X(ua):.1f} {Y(za):.1f}L{X(ue):.1f} {Y(55 + (ue - u0)*sl):.1f}', col, 1.6, dash='7 4')
    s.t(X(8), Y(40), 'from 2 m (6 ft 7 in) away', 12.5, BL); s.t(X(56), Y(6), 'from 1 m', 12.5, RD)
    s.dim(X(c), Y(-0) - 4, X(m - 8), Y(0) - 4, '32', None, Y(0) - 8) ; s.dim(X(m) + 34, y0, X(m) + 34, Y(75.4), '75 hidden', X(m) + 39, Y(36), 'start', BL); s.dim(X(m) + 104, y0, X(m) + 104, Y(96), '96 hidden', X(m) + 109, Y(46), 'start', RD)
    s.tt(690, 46, ['Visible above a car, from 2 m and 1 m'], 13); 
    rows = [('Entry, upper head', '96 to 109 mm', 'yes', 'yes'), ('Entry, lower head', '71 to 84 mm', 'upper 2 lights', 'no'), ('Main signal', '71 to 84 mm', 'upper 2 lights', 'no'), ('Siding signal', '41 to 54 mm', 'no', 'no')]
    for i, (n, z, p1, p2) in enumerate([('Lights', 'height', '2 m', '1 m')] + rows):
        yy = 70 + i*20; w = 600 if i == 0 else 400; s.t(690, yy, n, 12.5, GR if not i else INK, w); s.t(800, yy, z, 12.5, GR if not i else INK, w); s.t(882, yy, p1.replace('upper 2 lights', 'part'), 12.5, GR if not i else INK, w); s.t(924, yy, p2, 12.5, GR if not i else INK, w); s.l(690, yy + 6, 960, yy + 6, LG if i else GR, 1)
    s.tt(690, 190, ['Remedy where a train stands in front:', 'signal on the room side of the track, or a tube', 'longer by 25 mm (main, entry) or 55 mm (siding).', 'The tube length is one number in the 3D model.', 'Hidden height = 55 mm + 58 mm x (2.355 m', '- 1.65 m) / distance; eye at 1.65 m (5 ft 5 in).'], 12.5)
    C = table(['Distance from the track centre', 'Nearest edge', 'Middle of the foot'], [('straight track', '32 mm (1 1/4 in)', '40 mm'), ('curve of 560 mm (22 in), inside', '45 mm (1 3/4 in)', '53 mm'), ('the same curve, outside', '50 mm (2 in)', '58 mm'), ('between two tracks 61 mm apart', '<span class="rd">does not fit</span>', '2 x 40 = 80 mm needed')], (206, 118, None))
    F = table(['Fit', 'Hole', 'Part', 'Play'], [('LED in the face', '5.25 mm', '5.0 mm', '0.25 mm'), ('tube in head and foot', '4.25 mm', '4.0 mm', '0.25 mm'), ('foot over the base', '', '', '0.2 mm each side'), ('ribbon in slot and hole', '14 mm', '12.7 mm', '1.3 mm'), ('7 conductors in the tube', '2.6 mm', '1.5 mm *', '1.1 mm')], (160, 74, 74, None))
    G = table(['', 'Assembly, at a bench', 'Check'], [('1', 'Press in the LEDs, short legs to one side; join the long legs with one bare wire', 'each LED at 5 mA'), ('2', 'Solder 1 plus and 3 or 6 light conductors, thread them down the tube', 'no conductor to its neighbour'), ('3', 'Solder them and the ribbon to the resistor board, in the fixed order of the conductors', '470 ohm per light, open between lights'), ('4', 'Tie the ribbon inside the foot, close foot and cover', 'pull with 10 N: joints do not move'), ('5', 'Plug into a tester with 5 V, light each colour in turn', 'right colour, one at a time, no other glows'), ('6', 'At the shelf: ribbon through the hole, two screws, plug into the hut', 'the hut shows each light once, by name')], (16, None, 290))
    body = s.html() + f'<div class="row" style="gap:26px"><div style="width:470px"><h2>Clearance to a passing train</h2>{C}</div><div style="flex:1"><h2>Fits in the 3D model</h2>{F}</div></div><div class="mt"></div>{G}'
    return page('How Is a Signal Constructed, and Where Do Its Wires Run? In Detail', 'The light informs people; the control system holds the trains. The place of a signal follows from the clearance and from the line of sight.', body,
        '* Bundle of 7 conductors with a typical insulated diameter of 0.5 mm. Sight lines calculated. 10 N and 5 mA: proposed test values. Shelf height as planned. Printed upright with a 5 mm brim. A light conductor can be repaired only at the bench: a spare signal is swapped in.')
