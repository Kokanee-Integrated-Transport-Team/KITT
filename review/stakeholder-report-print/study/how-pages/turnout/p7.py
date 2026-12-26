from kit import *
def a():
    s = D(960, 318); y = 150
    s.box(0, y - 32, 92, 64, ['12 V supply', '40 W, 3.34 A', 'for two huts'], '#fff', INK); s.wi((92, y), (112, y)); s.fuse(123, y, '2 A', BL); s.wi((134, y), (252, y), w=2.6); s.t(194, y - 10, '0.82 mm² (18 AWG)', 12, INK, 400, 'middle'); s.t(194, y + 18, 'up to 17 m (56 ft)', 12, GR, 400, 'middle')
    s.wi((112, y), (102, y)); s.dot(102, y); s.wi((102, y), (102, y + 58)); s.t(102, y + 74, 'second hut, own fuse', 12, GR, 400, 'middle')
    s.r(262, 4, 690, 296, '#fbfbfd', GR, 1.2, 4, '6 4'); s.t(272, 296, 'turnout hut', 12.5, GR)
    s.dio(268, y, INK); s.wi((252, y), (262, y), w=2.6); s.wi((274, y), (300, y), w=2.6); s.t(270, y - 14, '3 A', 12, INK, 400, 'middle'); s.wi((300, 52), (300, 252), w=2.6)
    for yy, t in ((52, 'no. 1'), (150, 'no. 2'), (252, 'no. 3')): s.wi((300, yy), (320, yy), w=2.6); s.box(320, yy - 24, 84, 48, [f'5 V, {t}', '1.5 A'], LB, BL)
    def load(yy, x0, f, n, i, c=BL):
        s.wi((x0, yy), (640, yy), c=c)
        if f: s.fuse(606, yy, f, c)
        s.box(640, yy - 11, 206, 22, [n], '#fff', c, 12.5, 0); s.t(944, yy + 4.5, i, 12.5, INK, 400, 'end')
    s.wi((404, 52), (440, 52)); s.wi((440, 26), (440, 78))
    load(26, 440, '', 'controller, network, track inputs', '0.35 A'); load(52, 440, '0.25 A', 'light beams', '0.04 A'); load(78, 440, '0.5 A', 'train detectors, block light 1', '0.05 A')
    s.wi((404, 150), (424, 150), w=2.6); s.no(438, 150, 1); s.t(438, 134, 'K-KA', 12.5, INK, 600, 'middle'); s.t(438, 172, 'keep-alive', 12, GR, 400, 'middle'); s.wi((450, 150), (484, 150), w=2.6); s.wi((484, 122), (484, 206), w=2.2)
    s.wi((484, 122), (520, 122)); s.no(534, 122, 1); s.t(534, 108, 'K-SV', 12.5, INK, 600, 'middle'); load(122, 546, '1.1 A', 'servo, only during a move', '1.00 A'); load(150, 484, '0.5 A', 'position switches, frog relays', '0.26 A'); load(178, 484, '0.25 A', 'signals, block lights 2 to 4, P', '0.10 A'); s.wi((484, 206), (640, 206), c=GR); s.box(640, 195, 206, 22, ['street lamps: not chosen yet'], '#fff', GR, 12.5, 0); s.t(944, 210, 'not known', 12.5, RD, 400, 'end')
    load(252, 404, '0.75 A', 'three tag readers', '0.54 A')
    s.t(944, 14 + 262, 'highest currents at 5 V', 12, GR, 400, 'end')
    T = table(['From the turnout to the hut', 'Conductors', 'Voltage', 'What runs through them', 'If a conductor breaks'], [
        ('Servo', '3, lead of the servo', '5 V', 'supply only during a move; pulse that sets the angle; return', 'servo does not move or stops; position not proven'),
        ('Two position switches', '4 x 0.20 mm² (24 AWG)', '5 V', 'supply; A: main; B: siding; X: proven. Also the coil current of the frog relays', 'not proven, frog dead'),
        ('Frog and both rails', '3 x 0.82 mm² (18 AWG)', '15 V track', 'inner rail, outer rail, feed to the frog', 'frog dead on one or both routes'),
        ('Three light beams', '8 x 0.20 mm² (24 AWG)', '5 V', 'supply, return, three senders, three receivers', 'beam reads blocked: no move'),
        ('Track signal', '2 x 0.33 mm² (22 AWG), twisted', '15 V track', 'orders for this turnout, 14 mA; a second pair checks the next track supply', 'no orders: signals red, no move')], (150, 176, 70, None, 236))
    body = s.html() + T + '<div class="c2 mt"><div>' + ul(['<b>Why each cable has its own fuse:</b> the 5 V supplies limit only at 2.5 A or more, too much for thin conductors. The fuses reset themselves after cooling.', ]) + '</div><div>' + ul(['<b>Why 15 V and 5 V never meet:</b> track signals cross by light; the frog wires end at the relay contacts, 5 mm away from every 5 V wire.']) + '</div></div>'
    return page('How Is a Hut Powered and Wired?', 'One 12 V feed becomes three separate 5 V supplies, so that a blocked servo or a faulty reader cannot stop the controller.', body, pair('K-KA: keep-alive relay, opens if the program stops. K-SV: servo relay. Currents: data sheets and allowances (servo 1.00 A, controller 0.10 A), not measured. Supply: MEAN WELL GST40A12, in the control enclosure; its place is open. Designed on paper.'))
def b():
    s = D(960, 252); x0, y0, w, h = 44, 208, 420, 176
    s.t(0, 14, 'Voltage lost on the 12 V cable at 1.34 A', 13.5, INK, 600); X = lambda L: x0 + L/50*w; Y = lambda v: y0 - v/2.0*h
    for L in range(0, 51, 10): s.l(X(L), y0, X(L), y0 - h, LG, 1); s.t(X(L), y0 + 16, f'{L}' + (' m' if L == 50 else ''), 12, GR, 400, 'middle')
    for v in (0, .5, 1, 1.5, 2): s.l(x0, Y(v), x0 + w, Y(v), LG, 1); s.t(x0 - 8, Y(v) + 4, f'{v:.1f}', 12, GR, 400, 'end')
    s.l(x0, Y(.96), x0 + w, Y(.96), RD, 1.5, '5 3'); s.t(x0 + 6, Y(.96) - 6, 'limit 8 % of 12 V = 0.96 V', 12, RD)
    for r, L, c, n in ((.0210, 17, INK, '0.82 mm² (18 AWG): 17 m (56 ft)'), (.0132, 27, BL, '1.31 mm² (16 AWG): 27 m (89 ft)'), (.0083, 43, GR, '2.08 mm² (14 AWG): 43 m (141 ft)')):
        e = min(50, 2.0/(2*r*1.34)); s.l(X(0), Y(0), X(e), Y(2*r*1.34*e), c, 2); s.c(X(L), Y(2*r*1.34*L), 3.4, c, c, 0)
    for i, (c, n) in enumerate(((INK, '0.82 mm² (18 AWG): 17 m (56 ft)'), (BL, '1.31 mm² (16 AWG): 27 m (89 ft)'), (GR, '2.08 mm² (14 AWG): 43 m (141 ft)'))): s.l(262, 172 + i*0 - 0, 262, 172, c, .1); s.l(250, 164 + i*15, 268, 164 + i*15, c, 2.4); s.t(274, 168 + i*15, n, 12, INK)
    s.t(0, 246, 'Loss = 2 x length x resistance per metre x 1.34 A (0.021, 0.0132, 0.0083 ohm/m)', 12, GR)
    x = 500; s.t(x, 14, 'How the highest current of a hut adds up', 13.5, INK, 600); sc = 104
    for i, (n, parts, tot) in enumerate((('No. 1, controller', [(.10, '#9b9ca0'), (.15, BL), (.212, '#8f97f2'), (.148, LG)], .61), ('No. 2, servo and lights', [(1.0, BL), (.262, '#8f97f2'), (.24, '#f6d27a')], 1.502), ('No. 3, tag readers', [(.543, '#8f97f2')], .543))):
        yy = 34 + i*42; s.t(x, yy + 9, n, 12.5); xx = x + 140
        for v, c in parts: s.r(xx, yy - 4, v*sc*1.55, 18, c, '#fff', .8); xx += v*sc*1.55
        s.t(xx + 6, yy + 9, f'{tot:.2f} A', 12.5, INK, 600)
    s.l(x + 140 + 1.5*sc*1.55, 24, x + 140 + 1.5*sc*1.55, 146, RD, 1.4, '5 3'); s.t(x + 140 + 1.5*sc*1.55, 160, 'rated 1.5 A', 12, RD, 400, 'middle')
    s.t(x + 140, 64, 'controller 0.10, network 0.15, two relay coils 0.21, rest 0.15', 12, GR) if 0 else None
    s.tt(x, 182, ['(0.61 + 1.50 + 0.54) A x 5 V = 13.3 W; at 85 % efficiency 15.6 W;', 'plus 0.5 W in the input diode = 16.1 W = 1.34 A at 12 V.', 'Two huts: 2.68 A of 3.34 A (80 %). Fuse 2 A: loaded to 67 %.'], 12.5, head=0); s.t(x, 234, 'Normal running, no move: 0.98 A at 5 V, approximately 0.5 A at 12 V.', 12.5)
    fu = table(['Feed that leaves the hut', 'Holds', '40 °C', 'Trips', 'Load', 'Remark'], [('Servo', '1.10 A', '0.91', '2.2', '1.00 A', '<i>too small when warm if the servo draws 1 A</i>'), ('Tag readers', '0.75 A', '0.61', '1.5', '0.54 A', 'no reserve with three; 0.9 A type then'), ('Position switches', '0.50 A', '0.41', '1.0', '0.26 A', '1.17 ohm after a trip; 1.2 allowed'), ('Train detectors', '0.50 A', '0.41', '1.0', '0.05 A', '<i>0.05 mm² wire of light 1 behind it</i>'), ('Lights', '0.25 A', '0.20', '0.5', '0.10 A', '<i>0.5 A in the parts list: to be changed</i>'), ('Light beams', '0.25 A', '0.20', '0.5', '0.04 A', 'in order')], (118, 48, 40, 38, 46, None), (1, 2, 3, 4))
    op = table(['Still to be done', 'Reason'], [('10 to 22 µF, 25 V at each 5 V supply', 'the maker asks for it behind long cables; none is listed'), ('Current of the blocked servo', 'above 1.00 A supply no. 2 must be a 2 A type'), ('Which acts first in a short: the 2 A fuse or the 12 V supply', 'the supply shuts down from 3.5 A; both huts would then be dark'), ('Plug adapter of the 12 V supply, 3.34 A or more', 'rating of the plug is not published'), ('12 V output against earth', 'must float; measured before it is connected'), ('0.82 mm² wires of the frog', 'soldered to the relay, no track on the circuit board')], (222, None))
    body = s.html() + f'<div class="c2 mt"><div style="flex:1.12 1 0">{fu}</div><div>{op}</div></div><div class="c2 mt"><div>' + ul(['<b>Supply no. 2 is full:</b> 1.50 of 1.5 A with 15 mA per light. With 470 ohm resistors the lights draw 0.10 A in all, then it is 1.37 A. Street lamps are not in either sum.']) + '</div><div>' + ul(['<b>Earth and 0 V:</b> all parts of a hut share one 0 V. It is joined neither to earth nor to the rails nor to the 0 V of the other 12 V supplies.']) + '</div></div>'
    return page('How Is a Hut Powered and Wired? In Detail', 'Cable lengths, load sums and fuses. Supply no. 2 has no reserve until the servo is measured.', body, 'Fuse values: Bourns MF-R data sheet, amperes; 40 °C column: what the fuse still holds. Regulators: Murata OKI-78SR-5/1.5, limit at 2.5 to 5.0 A. Efficiency 85 % is assumed. The 8 % limit is a rule of the design. For all 16 huts: 8 supplies.')
