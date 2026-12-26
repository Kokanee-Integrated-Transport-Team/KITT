from kit import *
def circuit(s, live=1):
    G, N = GN, '#9b9ca0'
    # contacts, left: points at main -> main switch pressed (A live), siding switch at rest (A to X)
    s.t(0, 14, 'Position switches, 5 V', 13.5, BL, 600)
    s.ter(20, 112, BL); s.t(20, 100, '5 V', 12.5, BL, 600, 'middle'); s.fuse(52, 112, '0.5 A', BL); s.wi((23, 112), (41, 112)); s.wi((63, 112), (96, 112))
    s.co(98, 112, 1, INK, 34, 24); s.t(112, 166, 'main switch', 12.5, INK, 600, 'middle'); s.t(112, 180, 'pressed', 12, GR, 400, 'middle')
    s.t(140, 80, 'pressed', 12, GR, 400, 'middle'); s.t(146, 152, 'at rest', 12, GR, 400, 'middle')
    s.co(300, 112, 1, INK, -34, 24); s.t(292, 166, 'siding switch', 12.5, INK, 600, 'middle'); s.t(292, 180, 'released', 12, GR, 400, 'middle'); s.t(262, 80, 'at rest', 12, GR, 400, 'middle'); s.t(258, 152, 'pressed', 12, GR, 400, 'middle')
    s.wi((135, 88), (263, 88), c=BL, w=2.4); s.t(199, 82, 'A: main', 12.5, BL, 600, 'middle'); s.wi((135, 136), (263, 136), c=N); s.t(199, 130, 'B: siding', 12.5, GR, 600, 'middle')
    s.wi((303, 112), (470, 112), c=BL, w=2.4); s.t(330, 104, 'X: proven', 12.5, BL, 600)
    # three taps to the controller
    for x, y, p, nm in ((180, 88, 'D30', 1), (218, 136, 'D31', 0)): pass
    # load on X
    s.wi((395, 112), (395, 150)); s.res(395, 165, '', INK, 30, vert=1); s.gnd(395, 180, INK, ''); s.t(384, 160, '100 ohm', 12, INK, 400, 'end'); s.t(384, 174, '50 mA', 12, GR, 400, 'end'); s.dot(395, 112)
    # coils
    s.dot(470, 112); s.wi((470, 40), (470, 188), w=2.4)
    s.wi((470, 40), (500, 40)); s.coil(526, 40, 'K-FE', 1); s.wi((552, 40), (585, 40)); s.tr(596, 40); s.t(596, 16, 'D8: program allows', 12, BL, 600, 'middle'); s.wi((607, 40), (630, 40), c=INK); s.gnd(630, 40, INK, '')
    s.wi((470, 188), (500, 188)); s.coil(526, 188, 'K-RT', 0); s.wi((552, 188), (585, 188), c=N); s.tr(596, 188); s.wi((607, 188), (630, 188), c=N); s.gnd(630, 188, INK, '')
    s.wi((199, 136), (199, 226), (596, 226), (596, 198), c=N); s.dot(199, 136, N); s.t(350, 221, 'wire B switches the rail relay, no program involved', 12, GR, 400, 'middle')
    s.t(526, 66, 'feed relay', 12.5, INK, 600, 'middle'); s.t(526, 214, 'rail relay', 12.5, INK, 600, 'middle')
    # track side
    s.l(676, 4, 676, 234, LG, 1); s.t(684, 14, 'Track supply, 15 V', 13.5, GN, 600)
    s.wi((684, 60), (752, 60), c=G, w=2.6); s.t(684, 50, 'inner rail', 12.5, GN, 600); s.wi((684, 150), (752, 150), c=N, w=2.2); s.t(684, 140, 'outer rail', 12.5, GR, 600)
    s.wi((752, 60), (752, 92), (770, 92), c=G, w=2.6); s.wi((752, 150), (752, 118), (770, 118), c=N, w=2.2)
    s.co(804, 105, 1, INK, -34, 13); s.t(788, 80, 'K-RT', 12.5, INK, 600, 'middle'); s.t(772, 136, 'at rest: inner', 12, GR); s.wi((807, 105), (836, 105), c=G, w=2.6); s.no(850, 105, 1); s.t(850, 92, 'K-FE', 12.5, INK, 600, 'middle'); s.wi((865, 105), (890, 105), c=G, w=2.6)
    s.p('M890 93l44 12l-44 12z', GN, 2, '#e3f3e7'); s.t(916, 86, 'frog', 12.5, GN, 600, 'middle')
def a():
    s = D(960, 240); circuit(s)
    s.n(400, 92, 2); s.n(660, 40, 1); s.n(660, 62, 4); s.n(660, 188, 3); s.tt(0, 36, ['Two change-over switches in a chain:', 'X has 5 V only if exactly one is pressed'], 12.5, head=0)
    tr = table(['Where the points are', 'Main switch', 'Siding switch', 'A', 'B', 'X', 'Rail relay K-RT', 'Feed relay K-FE', 'Frog gets'], [
        ('At main', 'pressed', 'released', '<span class="bl">5 V</span>', '0', '<span class="bl">5 V</span>', 'at rest', 'may close', '<span class="gn"><b>inner rail</b></span>'), ('At the siding', 'released', 'pressed', '0', '<span class="bl">5 V</span>', '<span class="bl">5 V</span>', 'pulled in', 'may close', '<span class="gn"><b>outer rail</b></span>'),
        ('On the way', 'released', 'released', '0', '<span class="bl">5 V</span>', '0', 'at rest', 'no coil supply', 'nothing'), ('Both pressed: a fault', 'pressed', 'pressed', '<span class="bl">5 V</span>', '0', '0', 'at rest', 'no coil supply', 'nothing'), ('Hut stopped, or 5 V lost', 'any', 'any', '0', '0', '0', 'at rest', 'open', 'nothing')], (170, 84, 90, 44, 44, 44, 112, 122, None))
    st = table(['', 'In a move', 'How it works'], [('1', '<b>Feed relay opens first</b>', 'The program takes D8 away. Only this relay makes and breaks the current of the frog; it is rated for it'), ('2', '<b>Points travel</b>', 'The old switch lets go: X falls to 0 V. Both coils are without supply, whatever the program does'), ('3', '<b>New end reached</b>', 'X has 5 V again. Wire B sets the rail relay for the siding, or leaves it at rest for main; no current flows through it yet'), ('4', '<b>Feed relay closes</b>', 'After a short wait D8 gives its yes. The frog now has the polarity of the rail it belongs to')], (16, 150, None))
    body = s.html() + tr + f'<div class="c2" style="margin-top:9px"><div style="flex:1.35 1 0">{st}</div><div><h2>Why the frog needs this</h2>' + ul(['<b>One piece, two routes:</b> on the main route the frog carries on the inner rail, on the siding route the outer rail. Fed from the wrong one, a wheel joins both rails: a short circuit, and every train on that supply stops.', '<b>Why not leave it dead:</b> a short locomotive could lose contact and stall on it.', '<b>Why switches and not the program choose the rail:</b> the true position decides, even if the program is wrong. The program can only say no.', '<b>Why 100 ohm at X:</b> 50 mA through the contacts keep them clean and pull X to 0 V when no switch closes it.']) + '</div></div>'
    return page('How Does the Frog Get the Right Rail?', 'The two position switches choose the rail by wire. The program may only allow the feed or refuse it.', body,
        pair('Drawn with the points set for the main track and the frog live. Blue and green: has voltage now; grey: dead. Frog: the metal piece where the rails cross. Relay: a switch worked by a coil. Inner and outer rail: to be checked with a meter at each turnout before the relays are connected. Designed on paper.'))
def b():
    s = D(960, 226)
    s.t(0, 14, 'Voltage left for a relay coil, points at the siding, both coils on (0.262 A)', 13.5, INK, 600)
    st = [('5 V supply, lowest', 4.75, 0, 'allowance'), ('Fuse, 1.2 ohm', 4.75, .31, '0.262 x 1.2'), ('Two contacts', 4.44, .10, '2 x 0.2 ohm'), ('Lead, 0.6 m', 4.34, .01, '0.084 ohm/m'), ('Transistor', 4.33, .05, '0.5 ohm, 0.106 A'), ('At the coil', 4.28, 0, '86 % of 5 V')]
    Y = lambda v: 32 + (5.0 - v)*82
    for v in (5.0, 4.5, 4.0, 3.5): s.l(34, Y(v), 556, Y(v), LG, 1); s.t(0, Y(v) + 4, f'{v:.1f} V', 12, GR)
    s.l(34, Y(4.0), 556, Y(4.0), BL, 1.4, '5 3'); s.t(130, Y(4.0) + 14, 'test limit: 4.0 V or more at the coil', 12, BL); s.l(34, Y(3.5), 556, Y(3.5), RD, 1.4, '5 3'); s.t(330, Y(3.5) - 5, 'a cold relay pulls in at 3.5 V (data sheet)', 12, RD, 400, 'end')
    for i, (n, v, d, e) in enumerate(st):
        x = 40 + i*87
        if d: s.r(x, Y(v), 78, max(2.5, d*82), RD if i < 5 else BL); s.t(x + 39, Y(v - d) + 15, f'-{d:.2f}', 12.5, RD, 600, 'middle')
        else: s.r(x, Y(v), 78, Y(3.2) - Y(v), LB, BL, 1.2); s.t(x + 39, Y(v) - 5, f'{v:.2f} V', 12.5, INK, 600, 'middle')
        s.t(x + 39, 197, n, 12, INK, 600, 'middle'); s.t(x + 39, 211, e, 12, GR, 400, 'middle')
    s.t(590, 14, 'Current through the position switches', 13.5, INK, 600)
    for i, (n, v, e) in enumerate((('Frog off, points proven', .050, '100 ohm only'), ('Main, frog live', .156, '+ feed relay 0.106'), ('Siding, frog live', .262, '+ both relays 0.212'))):
        y = 42 + i*34; s.t(590, y, n, 12.5); s.r(590, y + 5, v*760, 10, BL); s.t(596 + v*760, y + 15, f'{v:.3f} A', 12.5, INK, 600); s.t(960, y, e, 12, GR, 400, 'end')
    s.l(590 + .16*760, 30, 590 + .16*760, 132, GR, 1, '3 3'); s.t(590, 150, 'Dashed: 0.16 A, the least current a silver 5 A contact', 12, GR); s.t(590, 164, 'needs to stay clean (Omron reference). A controller input', 12, GR); s.t(590, 178, 'alone would pass 0.00025 A: the contact could film over', 12, GR); s.t(590, 192, 'and read open.', 12, GR)
    pa = table(['Part', 'Type', 'Rating and wiring'], [('Rail relay K-RT', 'Omron G2R-1-E DC5', 'one change-over, 16 A; pins 2, 7 inner rail; 4, 5 outer rail; 3, 6 common; coil 1, 8: 47 ohm, 0.106 A'), ('Feed relay K-FE', 'the same', 'work contact pins 4, 5 from K-RT; common 3, 6 to the frog'), ('Transistors', 'to select', '0.5 ohm or less at 4.5 V. A 2N7000 (5.3 ohm) would leave only 3.35 V'), ('Diode at each coil', '1N4148', 'takes the 0.106 A when the coil is cut; slows the release'), ('Track wires', '0.82 mm² (18 AWG)', 'three, under 0.3 m, soldered to the relay pins; short circuit: 6 to 10 A pulses until the supply trips'), ('Sensing', 'D30, D31, D28', 'A, B and X, each through 10 kohm; A and B also 10 kohm to 0 V')], (98, 112, None))
    fa = table(['Fault', 'What the hut reads', 'Result'], [('Any one wire broken', 'not proven, at one or both ends', 'frog dead or no train'), ('Any two wires touching', 'both ends live, not proven, or no effect', 'program refuses; it must test A <b>and</b> B'), ('Switch stays released', 'not proven', 'no train'), ('<i>Switch stays pressed</i>', '<i>proven, though the points stand halfway</i>', 'check at every move: the old end must go off, the new one not come too soon'), ('Rail relay does not pull in', 'proven', 'frog on the wrong rail: a wheel shorts it, the supply trips, trains stop'), ('Feed relay welded', 'proven', 'frog live in travel; rail relay switches under load')], (136, 150, None))
    body = s.html() + f'<div class="c2 mt"><div>{pa}</div><div>{fa}</div></div><div class="c2 mt"><div>' + ul(['<b>Margin when warm:</b> the coil resistance rises 0.4 % per °C. 60 °C warmer, the relay needs approximately 4.3 V to pull in: no reserve against 4.28 V. The bench test uses a hot relay at the lowest supply.', '<b>Rest contact:</b> its short-circuit rating is not stated in the sheet read.']) + '</div><div>' + ul(['<b>All 66 cases</b> of one broken wire, two touching wires or one stuck switch, at three positions, were calculated: only the two stuck switches read “proven” wrongly.', '<b>Tests:</b> all five rows of the table on the page before, each wire opened, A joined to B; then 50 moves with 2.7 A through the relays.']) + '</div></div>'
    return page('How Does the Frog Get the Right Rail? In Detail', 'The relay coils draw their current through the position switches. That proves the contacts, but leaves little voltage to spare.', body, 'Voltages and currents calculated from data sheets; contact resistance 0.2 ohm and fuse 1.2 ohm are the limits set for the bench test. K-RT: chooses the rail. K-FE: feeds the frog. Relays have no socket for this type: soldered, or the plug-in version with 10 A. Designed on paper, no part bought except the switches.')
