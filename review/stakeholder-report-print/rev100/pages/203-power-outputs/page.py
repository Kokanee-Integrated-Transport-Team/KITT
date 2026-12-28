import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

RED, BLK = '#c8102e', '#2f3034'
s = S(960, 242)
g, R = 5, 74            # half gauge and leg radius, drawing units

def rail(d, c, w=2.6, dash=''): s.p(d, c, w, dash=dash)
def cut(x, y):          # cut across both rails of a vertical track
    for dy in (-2.2, 2.2): s.l(x - 11, y + dy, x + 11, y + dy, INK, 1.4)
def wye(px, state):
    y0 = 34; x1 = px + 48; x2 = x1 + 2 * R; xm = x1 + R; yj = y0 + R; yc = yj + 10; yb = 196
    # main line: red north rail, black south rail
    rail(f'M{px} {y0 - g}H{px + 300}', RED); rail(f'M{px} {y0 + g}H{px + 300}', BLK)
    lined = 'A' if state == 1 else 'B'
    fa, fb = (1, .28) if lined == 'A' else (.28, 1)
    # leg A from the west turnout, leg B from the east turnout
    s.add(f'<g opacity="{fa}">'); rail(f'M{x1} {y0 - g}A{R + g} {R + g} 0 0 1 {xm + g} {yj}L{xm + g} {yc}', RED); rail(f'M{x1} {y0 + g}A{R - g} {R - g} 0 0 1 {xm - g} {yj}L{xm - g} {yc}', BLK); s.add('</g>')
    s.add(f'<g opacity="{fb}">'); rail(f'M{x2} {y0 - g}A{R + g} {R + g} 0 0 0 {xm - g} {yj}L{xm - g} {yc}', RED); rail(f'M{x2} {y0 + g}A{R - g} {R - g} 0 0 0 {xm + g} {yj}L{xm + g} {yc}', BLK); s.add('</g>')
    # the tail: reversing section, polarity per state
    e, w_ = (RED, BLK) if state in (1, 2) else (BLK, RED)
    s.r(xm - 22, yc + 3, 44, yb - yc + 2, BLF, BL, 1.2, 3, '4 3')
    rail(f'M{xm + g} {yc + 4}V{yb}', e); rail(f'M{xm - g} {yc + 4}V{yb}', w_)
    cut(xm, yc + 1.5)
    s.t(x1 - 6, y0 + 22, 'leg A', 12, GR, 400, 'end'); s.t(x2 + 6, y0 + 22, 'leg B', 12, GR, 400, 'start')
    s.t(xm + 26, yb - 4, 'tail: own output', 12, BL, 600, 'start'); s.t(xm + 26, yb + 10, 'that reverses', 12, BL, 400, 'start')
    # train on the tail
    ty = 132 if state != 3 else 100
    s.r(xm - 7, ty, 14, 52, '#fff', INK, 1.6, 3)
    if state == 1: s.ar(xm + 16, yj - 30, xm + 16, yj + 4, INK, 1.6); s.t(px + 2, y0 + 44, 'enters by leg A', 12, INK, 600, 'start')
    if state == 2:
        s.c(xm + g, yc + 1.5, 9, 'none', RD, 2); s.l(xm + 13, yc + 6, xm + 40, yc + 30, RD, 1.2); s.t(xm + 43, yc + 32, 'wheel bridges the cut:', 12, RD, 600, 'start'); s.t(xm + 43, yc + 46, 'red meets black', 12, RD, 400, 'start')
        s.t(px + 2, y0 + 44, 'stopped inside;', 12, INK, 600, 'start'); s.t(px + 2, y0 + 58, 'points lined to leg B', 12, INK, 400, 'start')
    if state == 3: s.ar(xm - 16, yj + 4, xm - 16, yj - 30, INK, 1.6); s.t(px + 2, y0 + 44, 'leaves by leg B,', 12, INK, 600, 'start'); s.t(px + 2, y0 + 58, 'direction of', 12, INK, 400, 'start'); s.t(px + 2, y0 + 72, 'travel changed', 12, INK, 400, 'start')
for i, (st_, hd) in enumerate(((1, '1  Tail matches leg A'), (2, '2  Short at the cut, under 5 ms'), (3, '3  Tail reversed: matches leg B'))):
    px = 4 + i * 326; s.t(px, 14, hd, 13, INK, 600, 'start'); wye(px, st_)
s.t(4, 236, 'Rail colour = polarity: red and black are the two poles of the output. Faded leg = points not lined. The main line between the turnouts never changes.', 12, GR, 400, 'start')

rules = ul(['<b>Cut both rails at both ends</b> of the reversing section, opposite each other, about 1 mm, filled so it cannot close. Nothing is fed across a cut in use; cuts made early (W-G1 to W-G3, Phase 1 without the triangle) are bridged with a wire link until used.',
            '<b>Section longer than any train:</b> a train across both cuts at once needs two polarities. The first wye leg drawn, about 1.7 m, is shorter than the freight train with 6 cars, 1.84 m; the turning design reverses whole lengths of line instead: the Windermere loop, 11.4 m (37 ft), and the Port Line, 30.2 m (99 ft).',
            '<b>The output reverses itself:</b> an output in MAIN_AUTO reverses at the first overcurrent check. It must do so within 5 ms, or the neighbouring output trips first and every train on it stops. Maturity of MAIN_AUTO on this board and its flip time: bench test outstanding.',
            '<b>Frogs</b> take power from the output that feeds their turnout. <b>Each detector</b> watches track of one output only: the wye needs at least one more.'])
where = ul(['<b>Where the cuts go is not a decision.</b> Rails are cut where the final layout needs them for a working system; positions follow the final track plan.',
            '<b>Test oval:</b> 8 cuts between CS-MAIN and A1, A2 (see Test Table). No reversing section.',
            '<b>Phase rule:</b> red = inner rail, black = outer rail, every block. A swapped pair shorts at each cut.'])
feed = S(960, 62); feed.t(2, 14, 'One block, fed and watched (test oval, designed)', 12.5, INK, 600)
chain(feed, 22, 40, [(0, 120, ['Output plug', 'J101, 16 AWG']), (136, 104, ['Strip', 'TS-MAIN']), (256, 132, ['Bus arm', '1.31 mm2 (16 AWG)']), (404, 140, ['Feeder', '0.52 mm2 (20 AWG)']),
                     (560, 116, ['BD20', 'red leg through']), (692, 60, ['Rail']), (768, 192, ['Tap to the hut: 32 mA fuse,', '2 x 510 ohm, proves it live'], BL)])
cond = table(['Conductor or limit', 'Value', 'Why it is set so'], [
    ('Bus, test oval', '1.31 mm2 (16 AWG)', 'largest size the board plug takes (16 to 28 AWG)'),
    ('Bus, full size (draft)', '2.08 mm2 (14 AWG), 16 AWG tail under 300 mm', 'drop limit 1 V at the trip current: 20 m at 3 A gives 1.00 V'),
    ('Feeders', '0.52 mm2 (20 AWG), under 300 mm', '20 AWG accepted at the board trip (owner decision); cable rating to be read when bought'),
    ('Short-circuit loop, CS-MAIN', '2.50 ohm or less', 'a short must still reach the driver trip (15 V / 6 A); rail resistance not known'),
    ('Relay contacts to a lift spot', '8 in series, 0.1 ohm each (Omron limit)', '2.4 V lost at 3 A, 1.6 V at 2 A: breaks the 1 V rule; trip 2.0 A advised')], (180, 270, None))
body = (s.html() + f'<div class="row" style="margin-top:4px;gap:22px"><div style="flex:1.7">{rules}</div><div style="flex:1">{where}</div></div>'
        + feed.html().replace('<svg ', '<svg style="margin-top:2px" ', 1) + f'<div style="margin-top:4px">{cond}</div>')
foot = ('Wye drawn to show the principle; the wye and triangle themselves: Reversing Sections: Wye Polarity. MAIN_AUTO, 5 ms, section lengths, frog and detector rules: turning design (proposed, 25 December). 1.7 m and 1.84 m: estimates in the host decisions. '
        'Test oval feed: system definition revision 4 (draft); not built. Sources: fact sheet A (H-64 to H-67, P-04, P-09, P-28, F-26); host marks of 27 December (rail cuts).')
finish(__file__, land('Track Outputs, Rail Cuts and the Polarity Change', body, foot=foot))
