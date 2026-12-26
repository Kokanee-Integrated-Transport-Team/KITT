# page: the ten buttons by zone, the button itself, what stays energized
from kit import *
def make():
    s = S(); t, l = s.t, s.l
    k, ox, oy = .74, 226, 126
    p = lambda x, y: (4+(x-ox)*k, 56+(y-oy)*k)
    f = lambda *q: ' '.join(f'{v:.1f}' for a in q for v in p(*a))
    x, y = p(340, 126); s.r(x, y, 304*k, 436*k, '#fff', '#9a9ca1', 5)
    l(f'M{f((340, 185))}V{p(0, 219.3)[1]:.1f}M{f((582, 562))}H{p(616.3, 0)[0]:.1f}M{f((427.1, 562))}H{p(509, 0)[0]:.1f}', '#fff', 8)
    L = lambda c, *q: c + f(*q)
    l(L('M', (267.3, 202.2)) + L('L', (559.5, 202.2)) + L('Q', (599.1, 202.2), (599.1, 241.8)) + L('L', (599.1, 574.3)) + L('Q', (599.1, 613.9), (559.5, 613.9)) + L('L', (267.3, 613.9)) + L('Q', (227.7, 613.9), (227.7, 574.3)) + L('L', (227.7, 241.8)) + L('Q', (227.7, 202.2), (267.3, 202.2)), GN, 2)
    l(L('M', (356.8, 202.2)) + L('C', (380.5, 202.2), (375.2, 237.8), (401.6, 237.8)) + L('L', (493.5, 237.8)) + L('C', (519.9, 237.8), (514.6, 202.2), (538.4, 202.2)), GN, 2)
    def bx(x, y, w, h, tx):
        a, b = p(x, y); s.r(a, b, w*k, h*k, BG, GR, 1.2, 2); s.tt(a+w*k/2, b+h*k/2+4.5-(len(tx)-1)*7, tx, 12, INK, 400 if len(tx[0]) > 1 else 600, 'middle', 14, 0)
    bx(409.4, 138.9, 39.6, 34.3, ['A']); bx(464.9, 138.9, 79.2, 34.3, ['fridge']); bx(528.2, 358.1, 37, 37, ['B']); bx(351.4, 453.1, 121.4, 79.2, ['control', 'enclosure'])
    a, b = p(470, 312); t(a, b, 'Wellness room', 12.5, GR, 400, 'middle'); a, b = p(283, 400); t(a, b, 'Lounge', 12.5, GR, 400, 'middle'); a, b = p(468, 578); t(a, b-2, 'door', 12, GR, 400, 'middle')
    a, b = p(240, 600); t(a, b, 'track', 12, GN)
    def btn(x, y, n): a, b = p(x, y); s.c(a, b, 10, RD, '#fff', 1.6); t(a, b+4.4, str(n), 12.5, '#fff', 600, 'middle', 0)
    for q in ((390, 156, 1), (516, 345, 2), (583, 405, 3), (322, 190, 4), (630, 578, 5), (358, 526, 6), (358, 458, 7), (528, 545, 8), (440, 590, 9)): btn(*q)
    s.c(132, 431, 10, '#fff', RD, 1.8); t(132, 435.4, '10', 12, RD, 600, 'middle', 0); t(148, 435.4, 'beer order station, place not decided', 12, INK)
    # button section: panel, stem with two bridges, latch, closing spring
    def sec(x, head, pr):
        y = 462; d = 13 if pr else 0; cx = x+62
        t(cx, y-1, head, 12.5, INK, 600, 'middle')
        for sx in (-1, 1): s.r(cx+(12 if sx > 0 else -40), y+36, 28, 7, LG, INK, 1.1)
        s.a(f'<path d="M{cx-24} {y+22+d}q0 -15 24 -15q24 0 24 15z" fill="{RD}"/>'); l(f'M{cx} {y+22+d}V{y+106+d}', INK, 8); l(f'M{cx} {y+23+d}V{y+105+d}', '#fff', 5)
        for i in range(2):
            yb = y+62+i*30; m = yb+d
            for sx in (-1, 1): s.r(cx+sx*25-9, yb-8, 18, 6, GR, 'none', 0); l(f'M{cx+sx*34} {yb-5}h{sx*12}', BL, 1.8)
            s.r(cx-31, m+1, 62, 5, INK, 'none', 0)
            for sx in (-1, 1): s.c(cx+sx*25, m, 3, INK)
        n = 5; y1, y2 = y+106+d, y+130; h = (y2-y1)/n; l(f'M{cx} {y1}' + ''.join(f'L{cx+(8 if j % 2 else -8)} {y1+(j+.5)*h:.1f}' for j in range(n)) + f'L{cx} {y2}M{cx-14} {y2}H{cx+14}', GR, 1.4)
        if pr:
            for sx in (-1, 1): l(f'M{cx+sx*4} {y+50}l{sx*9} -4v8z', INK, 1, f=INK)
            l(f'M{cx} {y+2}V{y+16}', RD, 2, ex='marker-end="url(#arc8102e)"')
    sec(0, 'released', 0); sec(196, '', 1); t(258, 461, 'pressed, latched', 12.5, INK, 600, 'middle')
    for yy, a, x2, y2 in ((503, 'panel', 100, 502), (521, 'fixed contact', 98, 518), (541, 'bridge', 92, 526), (560, 'stem', 67, 545), (588, 'return spring', 71, 582)):
        t(124, yy+1, a, 12); l(f'M121 {yy-3}L{x2} {y2}', GR, 1)
    t(308, 486, 'hand', 12, RD); t(300, 512, 'latch', 12); l('M297 508L275 512', GR, 1); s.tt(306, 543, ['gap:', 'open'], 12, BL, 600)
    svg = s.svg(0, 46, 350, 560)
    T = table(['', 'Button and place', 'Contacts', 'What it opens, in this order', 'Power removed', 'Reset'], [
     ['1', '<b>Stop at A</b>, at fridge and loading lift', '4 x 0.05 A', 'safety relays of fridge and loading lift', '2 motors, 2 brake coils, track at A', 'A'],
     ['2, 3', '<b>Stop at B</b>, one at the unloader, one at the wall lift', '4 each, in series, 0.05 A', 'safety relays of unloader and wall lift', '2 motors, 1 brake coil, track at B: other trains on the loop wait', 'B'],
     ['4, 5', '<b>Hatch stop</b>, one at each wall opening', '2: plus and minus, 0.6 A', 'hatch supply, its safety relay, K4a and K4b, SR-T', 'holding magnet, all track', '1 or 2, then T'],
     ['6', '<b>Track stop</b>, control enclosure', '2 x 0.05 A', 'SR-T, then K-T1 and K-T2', '15 V of command station and booster: all track', 'T'],
     ['7 to 10', '<b>Master stop</b>: enclosure; inside and outside the door; order station', '2 each, in series, 0.05 A', 'SR-M, then four K-S relays and SR-T', '24 V of 4 machines and 2 hatches, all track', 'M, 1, 2, T, A, B']], (44, 146, 76, 134, 138, 62))
    T2 = table(['Stays energized', 'Voltage', 'Why'], [
     ['Fridge', '120 V', 'The compressor keeps the beer cold. No 120 V conductor passes through the stop circuit.'],
     ['Supplies in the control enclosure', '120 V; 15 and 24 V as far as the relays', 'The cut is at the outputs: after a cut on the 120 V side about 2 J would still have to drain, in 0.1 to 2 s.'],
     ['A machine after a stop at A or B', '24 V at its terminal block', 'Only motor and brake are cut on its card; the board stays awake and reports. A master stop removes this 24 V too.'],
     ['Stop loops', '24 V, 0.34 A', 'They must see every button and every reset. Losing this supply acts like a master stop.'],
     ['Zone and hatch controllers, turnout huts, signals', '12 V', 'They measure that the track is dead and report it. <i>A faulty turnout could still move.</i> See Decisions Required.'],
     ['Main computer, screen, alarm battery', 'own supply; 12 V', 'They show the reason and call the operator. They cannot reset.']], (154, 132, 314))
    return page('Which stop button acts in which zone, and what stays live?', 'Ten latching buttons with 26 rest contacts. Each cuts by contacts alone; the stop on the screen is not one of them.',
        svg + box(360, 50, 600, T) + box(360, 304, 600, T2) + box(360, 536, 600, '<b>Stop at B</b> uses the circuit of the next page: in every loop its two buttons lie in series. The unloader has no brake; its spring opens the plates.<br><b>Condition for the choice of the button:</b> contacts with direct opening action (IEC 60947-5-1, Annex K), latched only once they are open. Travel and force are not known yet.') + box(360, 607, 600, '<b>A stopped machine is not safe to touch.</b> <i>Unplug it first.</i> A stop does not free a trapped hand: the brake holds the lift where it is. Barrier arms stay where they are; after a track or hatch stop only software keeps them still.') +
        box(0, 599, 344, '<b>How it opens:</b> each contact is a bridge on the stem. The hand pushes it off its seats, even if it has welded; no spring is needed. The latch holds the stem until it is turned.'),
        'Rest contact: closed until pressed, so a cut wire acts like a press. Plan not to scale; place of the enclosure not decided. SR-M, SR-T: safety relays of master stop and track. K-S, K-T, K4: relays that cut machines, track supplies, hatch track. Track cut by stops 1 to 5: recommended, see Decisions Required. Designed on paper. Button type not selected yet.')
