from kit import *
import geo
def make():
    s = S(520, 350); k = .0835; X = lambda x: 4 + (5700 - x)*k; Y = lambda y: 2 + (y + 1900)*k; P = lambda p: 'M' + 'L'.join(f'{X(x):.1f} {Y(y):.1f}' for y, x in p)
    s.r(X(2510), Y(-1900), X(-457) - X(2510), Y(-59) - Y(-1900), '#eef2fb')
    for x, n in ((2250, 'beam 8'), (5290, 'beam 7')): s.r(X(x + 355), Y(-1900), 710*k, Y(2250) - Y(-1900), '#ecedf0', '#c5c7cc', .7); s.t(X(x), Y(2250) - 5, n, 12, GR, a='middle')
    s.r(X(2570), Y(-1900), 118*k, Y(59) - Y(-1900), '#5a5c61'); s.r(X(2570), Y(-59), X(1371) - X(2570), 118*k, '#fff', '#c5c7cc', .7); s.r(X(1371), Y(-24), X(457) - X(1371), 48*k, '#b9d6e8'); s.r(X(457), Y(-59), X(100) - X(457), 118*k, '#5a5c61'); s.r(X(-100), Y(-59), X(-457) - X(-100), 118*k, '#5a5c61'); s.r(X(-457), Y(-1900), 100*k, Y(2250) - Y(-1900), '#5a5c61')
    a1, b1 = geo.opt('1'); a2, b2 = geo.opt('2a')
    tri = lambda d: [(d + 0, 4609), (d, 2643)]
    qd = lambda x1, d: 'M' + 'L'.join(f'{X((1-t)**2*x1 + (1-(1-t)**2)*3626):.1f} {Y((1-t*t)*d + t*t*(d - 942)):.1f}' for t in [i/20 for i in range(21)])
    for p in (P(geo.cut(a1.p, -538, 1000, 5650)), qd(4609, 518), qd(2643, 518)): s.p(p, '#8d9097', 1.7, dash='4 3')
    s.p(P([(-424, 3626), (-1900, 3626)]), '#8d9097', 1.7)
    s.p(P([(100, 0), (2250, 0)]), GN, 2, dash='7 4')
    for p in (P([(-1900, 0), (100, 0)]), P(geo.cut(a2.p, 100, 1200, 5650)), qd(4609, 1071), qd(2643, 1071), P([(129, 3626), (-424, 3626)])): s.p(p, BL, 2.4)
    # train with six cars at B
    s.r(X(45), Y(-1900), 90*k, Y(-469) - Y(-1900), AM, AMD, 1); s.t(X(150), Y(-1790), '**B**', 14, INK, a='end'); s.l(X(130), Y(-1810), X(-130), Y(-1810), INK, 1.6)
    s.tt(X(2400), Y(-1480), ['six beer cars at B:', 'end 0.39 m before', 'the hatch panel'], 12.5, AMD, head=0); s.lead(X(1060), Y(-1330), X(50), Y(-700), AMD)
    # stop line, turnout, cuts, supports
    s.l(X(170), Y(-230), X(-170), Y(-230), RD, 3); s.t(X(1330), Y(-330), 'stop line', 12.5, RD, 600); s.l(X(700), Y(-300), X(190), Y(-235), RD, .9)
    s.c(X(0), Y(-538), 4, '#fff', '#8d9097', 1.6); s.c(X(0), Y(100), 4.5, '#fff', INK, 2)
    c3 = geo.K.leg(100, 900).at(1500 + 100 + 970)
    for y, x, vert in ((c3[0], c3[1], 0), (1070, 0, 1)):
        if vert: s.l(X(110), Y(y), X(-110), Y(y), RD, 2.6)
        else: s.l(X(x) - 5, Y(y) - 8, X(x) + 5, Y(y) + 8, RD, 2.6)
    s.t(X(c3[1]) - 2, Y(c3[0]) - 12, 'W3', 12.5, RD, 600, 'end'); s.t(X(-130), Y(1070) + 4, 'W4', 12.5, RD, 600)
    s.l(X(1900), Y(170), X(-457), Y(170), '#9aa79d', 2, '3 3'); s.l(X(1900), Y(470), X(-457), Y(470), GN, 3); s.t(X(1850), Y(470) + 13, 'R8', 12.5, GN, 600); s.ar(X(1500), Y(185), X(1500), Y(440), GN, 1.2)
    for x, n in ((2250, 'H2'), (5290, 'H3')):
        s.r(X(x + 250), Y(518 - 170), 500*k, 340*k, 'none', '#8d9097', 1.1, dash='3 3'); s.r(X(x + 250), Y(1071 - 170), 500*k, 340*k, 'none', GN, 2); s.t(X(x - 280), Y(1071) + 18, n, 12.5, GN, 600)
    # Creston
    cr = lambda y0: 'M' + f'{X(0):.1f} {Y(y0):.1f}C{X(0):.1f} {Y(y0+277):.1f} {X(565):.1f} {Y(y0+360):.1f} {X(565):.1f} {Y(y0+637):.1f}'
    s.add(f'<clipPath id="h2k"><rect x="0" y="0" width="520" height="{Y(2250):.1f}"/></clipPath><g clip-path="url(#h2k)">'); s.p(cr(1460), '#8d9097', 1.5, dash='4 3'); s.p(cr(1930), GN, 1.8, dash='7 4'); s.add('</g>')
    s.c(X(0), Y(1460), 3.6, '#fff', '#8d9097', 1.6); s.c(X(0), Y(1930), 4, '#fff', GN, 2); s.ar(X(-230), Y(1460), X(-230), Y(1915), GN, 1.2); s.tt(X(1720), Y(1640), ['Creston turnout,', 'optional: 0.47 m', 'further south'], 12, GN, head=0) 
    # leg shift
    s.ar(X(4900), Y(540), X(4900), Y(1055), INK, 1.2); s.t(X(4830), Y(850), '0.55 m', 12.5, INK, 600)
    s.t(X(3150), Y(-1700), '**Lounge**', 13) if 0 else s.t(X(4880), Y(-1700), '**Lounge**', 13); s.t(X(2400), Y(-1720), '**Wellness room**', 13)
    s.tt(X(4850), Y(-620), ['lounge', 'triangle'], 12.5, BL, head=0); s.t(X(4880), Y(1400) + 4, 'lounge track', 12.5, BL)
    s.p(f'M{X(5290)-26:.1f} {Y(1720):.1f}', BL)
    s.l(X(4830), Y(1900), X(3830), Y(1900), INK, 2.4); s.t(X(4330), Y(1900) - 5, '1 m (39 in)', 12, INK, a='middle')
    D = '<div style="border:1.6px solid #1a7f37;border-radius:4px;padding:7px 10px 5px"><h2 class="gn" style="font-size:14px">Decision required: where does the turnout at hatch 2 stand?</h2><div style="margin:1px 0 3px">Needed before the south wall is framed. To be taken by the owners, with item 7 of Decisions Required.</div><div style="margin-bottom:2px"><b class="gn">Recommended: 2a,</b> outside the wall, 900 mm (36 in) curve</div>' + ul(['<b>One track in the wall:</b> 200 mm (8 in) rough, as at hatch 1. The finished width of 140 mm leaves 25 mm for fingers.', '<b>Panel and drive fit</b> beside the opening: 33 to 52 mm spare to the east wall, 52 to 71 mm to the glass. With 1 they lack 63 to 82 mm and 144 to 163 mm.', '<b>Six beer cars</b> at B stand clear of turnout and hatch.', '<b>Wide curve:</b> close to the 0.91 m advised for 85 ft cars.']) + '<div style="margin:4px 0 2px"><b>Its price</b></div>' + ul(['4 to 6 s longer for one beer, 15 to 18 s for four at once.', '$24 to $38 more track, shelf and cable in Phase 1 than with 1, $14 to $22 after Phase 2. Hatch prices: not known yet.', 'The lounge track runs 1.07 m (42 in) from the wall centre, over the pool table area, 2.3 m (7 ft 6 in) above the floor.']) + '<div style="margin:4px 0 2px"><b>When another option is better</b></div>' + ul(['<b>2b or 2c,</b> if the lounge track has to stay nearer to the wall. Same opening, tighter curve; not faster.', '<b>1,</b> if beer delivery time decides. Then 450 mm (18 in), and the drive goes above the panel or the solid wall is widened.', '<b>4b</b> saves 0.20 m outside, for a wider opening and an S-bend.']) + '</div>'
    T = table(['', '1 and 6: turnout inside', '2a (2b, 2c): turnout outside', '3: two parallel tracks', '4a, 4b: curve from inside'], [
        ['Supports', 'As in the support draft.', 'Hangers H2 and H3 slide 0.55 m (0.39, 0.28) along beams 8 and 7. Cross rail R8 moves 0.3 m south: it would stand under the moving rails. Free span R8 to H2 then 2.20 m; the load check covers 2.65 m.', 'H2 and H3 slide 0.38 m. Spans not calculated.', 'H2 and H3 slide 0.55 m (4a) or 0.35 m (4b). Spans not calculated.'],
        ['Reversing section', 'Rail cuts W3 and W4 0.60 m from the wall centre. Section 11.4 m long.', 'Cuts stay 0.97 m from the turnout, so 1.07 m from the wall centre. Section approx. 12.4 m (2a). Same number of cuts and parts.', 'Not worked out.', 'Not worked out.'],
        ['Signals, stopping points', 'Trains wait before the turnout, in the room. The simulation keeps 0.28 m to it: with 1, four beer cars at B stay behind that line, with 6, five.', 'Trains wait before the hatch: 0.15 m clear of the panel, 0.23 m from the wall centre, 50 mm further north than on the map. Light curtain and cable sleeves must clear turnout and motor.', 'As 1, but the turnout is 1.21 m from B: three beer cars stay behind the line.', 'As 2a.'],
        ['Kitchen sidings', '2.00 m (1) or 1.83 m (6) to the Creston turnout: both sidings as drawn.', 'Only 1.36 m is left, too short for the signal between. The Creston turnout moves 0.47 m south; then Creston and Nelson together are 0.2 m too long, 0.43 m with the short link.', '2.06 m: both as drawn.', '1.37 or 1.40 m with the S-bend: not worked out.'],
        ['Lounge, Phase 3', 'Unchanged.', 'The triangle keeps its shape and moves with the track. Towards the wye an S-bend of 1.30 m; 3.24 m is there.', 'Moves 0.38 m, S-bend.', 'Moves 0.55 or 0.35 m, S-bend.']], (84, 196, 372, 146, 162))
    css = '<style>.h24 td,.h24 th{font-size:12px;line-height:13.4px;padding:2px 9px 2px 0!important}.h24 td:nth-child(3),.h24 th:nth-child(3){background:#eef7f0;padding-left:5px!important}</style>'
    return page('What does the choice at hatch 2 change elsewhere?', 'With the turnout outside, two hangers, a cross rail, two rail cuts, a stop line and one optional kitchen turnout move with it.',
        css + '<div class="row" style="gap:14px">' + s.html() + '<div style="width:426px">' + D + '</div></div><div class="h24" style="margin-top:4px">' + T + '</div>',
        'Drawing: 2a to scale, option 1 in grey; beams and supports from the schematic support plan. Reversing section: track whose supply is exchanged while a whole train is inside, so that it can turn; cuts in both rails end it. Costs: rates on record, $20.83 to $33.10 per metre.')
