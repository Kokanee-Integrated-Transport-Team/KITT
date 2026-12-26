from kit import *
REL, FR = '#8f97f2', '#9ccfa9'
def a():
    s = D(960, 336); k = 2.42; ox, oy = 0, 268; P = lambda x, z: (ox + x*k, oy - z*k)
    def b(x, z, x2, z2, f, st=INK, sw=1.1, rx=1): a_, b_ = P(x, z2); s.r(a_, b_, (x2 - x)*k, (z2 - z)*k, f, st, sw, rx)
    s.t(0, 14, 'Long side, front wall removed', 13.5, INK, 600)
    b(0, 0, 236, 97, '#f7f5ef', INK, 1.6, 2); b(4, 6, 232, 7.6, '#1f7a4d', 'none', 0); b(122, 38, 232, 39.6, '#1f7a4d', 'none', 0); b(122, 64, 232, 65.6, '#1f7a4d', 'none', 0)
    def tag(x, z, z2, w, n, f=LG, lab=None): b(x, z, x + w, z2, f); q = P(x + w/2, (z + z2)/2); s.n(q[0], q[1], n) if n else None
    b(6, 37, 114, 91, '#dfe3f7', INK, 1.2); q = P(60, 64); s.n(q[0] - 78, q[1], 1); s.tt(q[0] - 60, q[1] - 2, ['Controller, Arduino Mega 2560,', 'with its plug board, on edge'], 12.5)
    for x, n, f in ((8, 5, FR), (42, 5, FR), (78, 4, REL), (112, 2, REL)): tag(x, 7.6, 33.1, 29, n, f)
    for i in range(3): tag(152 + i*16, 7.6, 24.1, 10.4, 8 if i == 1 else 0, '#c9cbd2')
    for i in range(6): b(202 + i*4.8, 7.6, 205 + i*4.8, 15, '#f6d27a', INK, .9)
    q = P(217, 22); s.n(q[0], q[1], 9)
    for x, w, n in ((128, 22, 7), (156, 22, 0), (184, 22, 0), (210, 11, 8)): tag(x, 40, 46.4, w, 0, '#4b4e57')
    q = P(150, 54); s.n(q[0], q[1], 6); q = P(216, 54); s.n(q[0], q[1], 7)
    for x, w in ((128, 20), (154, 11), (172, 22), (200, 26)): tag(x, 66, 72.4 if x < 200 else 74, w, 0, '#4b4e57' if x < 200 else '#b9a7d6')
    q = P(138, 82); s.n(q[0], q[1], 2); q = P(159, 82); s.n(q[0], q[1], 3); q = P(183, 82); s.n(q[0], q[1], 10); q = P(213, 82); s.n(q[0], q[1], 11)
    for x, w in ((8, 18), (30, 13), (46, 13), (64, 11), (78, 9), (90, 11), (104, 28), (136, 11), (150, 11), (164, 11), (178, 9), (189, 9), (200, 10), (214, 16)): b(x, -9, x + w, 0, '#fff', INK, .9)
    q = P(118, -9); s.n(q[0], q[1] + 14, 12); s.t(q[0] + 14, q[1] + 18, 'plugs below the floor, in a slot of the shelf; 16 are needed, front row shown', 12.5)
    a1 = P(0, 0); a2 = P(236, 0); s.l(a1[0], oy + 44, a1[0], oy + 58, GR, .9); s.dim(a1[0], oy + 52, a2[0], oy + 52, '236, nominal 250 (10 in)', ty=oy + 66)
    # end view beside the track
    s.l(596, 4, 596, 330, LG, 1); s.t(616, 14, 'End view: hut beside a single track', 13.5, INK, 600); k2 = 2.2; tx = 672; Q = lambda y, z: (tx + y*k2, 250 - z*k2)
    s.r(616, 250, 344, 12, '#efe3c8', '#a98a55', 1); x, y = Q(-15, 1.8); s.r(x, y, 30*k2, 4, '#e9e7e2', GR, .6)
    for g in (-8.25, 8.25): x, y = Q(g - 1, 5); s.r(x, y, 2*k2, 3.2*k2, '#7d8088', INK, .7)
    x, y = Q(-22.5, 80); s.r(x, y, 45*k2, 78*k2, 'none', RD, 1.3, dash='5 4'); s.t(tx, y - 6, 'space for trains', 12, RD, 400, 'middle')
    x, y = Q(37, 92); s.r(x, y, 48*k2, 92*k2, '#f7f5ef', INK, 1.5); x, y = Q(36, 97); s.r(x, y, 50*k2, 5*k2, GR, INK, 1); s.tt(Q(61, 60)[0], Q(0, 56)[1], ['Turnout', 'hut'], 12.5, a='middle')
    for yy in (0, 37, 61, 85): x = Q(yy, 0)[0]; s.l(x, 262, x, 316 if yy in (0, 61) else 292, GR, .8)
    s.dim(Q(0, 0)[0], 284, Q(37, 0)[0], 284, '37'); s.dim(Q(37, 0)[0], 284, Q(85, 0)[0], 284, '48'); s.dim(Q(0, 0)[0], 310, Q(61, 0)[0], 310, '61 (2.4 in), as a second track'); x, y = Q(92, 97); s.dim(x, y, x, 250, '97', x + 7, (y + 250)/2, 'start')
    T = lambda r: table(['', 'Part', 'Job'], r, (18, 170, None))
    L = T([('1', '<b>Controller</b>, Mega 2560', 'checks, commands and reports; 58 of 68 pins in use'), ('2', '<b>Keep-alive</b>, timer and relay', 'cut all outputs if the program is silent for 0.1 s'), ('3', '<b>Voltage monitor</b>', 'does the same below 4.55 V'), ('4', '<b>Servo relay</b>', 'power to the servo only during a move'), ('5', '<b>Two frog relays</b>', 'one chooses the rail, one feeds the frog; 16 A'), ('6', '<b>Light drivers</b>, 3 chips', 'signals and block lights; the third for street lamps')])
    R = T([('7', '<b>Track signal inputs</b>', 'two light couplers: orders from the own track supply; is the next one on?'), ('8', '<b>Three 5 V supplies</b>', 'controller; servo, lights and frog; tag readers'), ('9', '<b>Six resettable fuses</b>', 'one for each kind of 5 V cable that leaves the hut'), ('10', '<b>Network chips</b>', 'reports to the main computer; isolated from the cable'), ('11', '<b>Clock</b>', 'street lamps only, no safety job'), ('12', '<b>Plugs</b>', 'all cables leave downwards; a hut can be exchanged as a whole')])
    body = s.html() + f'<div class="c2" style="margin-top:2px"><div>{L}</div><div>{R}</div></div><div class="c2 mt"><div>' + ul(['<b>One hut for each turnout:</b> the leads to servo, switches, frog and beams stay under 0.3 m (12 in), and a dead hut stops one turnout only.']) + '</div><div>' + ul(['<b>Why three supplies:</b> a blocked servo pulls its own 5 V down. The controller must go on, to cut the servo and report.']) + '</div></div>'
    return page('What Is in a Turnout Hut?', 'One controller, the relays and drivers for one turnout, and four parts that stop everything if the controller fails.', body, pair('To scale, mm, from a computer model; not constructed, the fit is to be verified on site. Relays: green for the frog, blue for keep-alive and servo. Styled as a railway building; the width of 48 mm lets it stand where a second track would lie.'))
def b():
    P = table(['Pins', 'Use', 'Level and safe state'], [
        ('D2, D50 to D53', 'network chip MCP2515', '5 V; 10 kohm holds it off at the start'), ('D3', 'orders from the own track supply', '1 kohm to 5 V; no signal: signals red'), ('A12', 'next track supply is on', 'as D3; checked every 0.1 s'),
        ('D6', 'servo relay', 'on = 5 V; 10 kohm to 0 V: off in a restart'), ('D7', 'pulse for the keep-alive timer', '10 kohm to 0 V <i>to be added</i>'), ('D8', 'permission for the frog', 'as D6'), ('D9', 'pulse for the servo', 'through 1 kohm; 0 V while D6 is off'),
        ('D10, D25 to D27', 'light beams: 38 kHz, senders 1 to 3', '10 kohm to 0 V <i>to be added</i>'), ('D34 to D36', 'light beams: receivers 1 to 3', '5 V = blocked; 10 kohm to 5 V <i>to be added</i>'),
        ('D28, D30, D31', 'position: proven, main, siding', '5 V = contact closed; broken wire reads 0'), ('D29', 'switched 5 V is present', '0 = refuse every move'), ('D22', 'servo supply, measured behind its relay', '<i>proposed</i>; finds a relay stuck on'),
        ('D11, D12', 'self-test of two train detectors', '330 ohm, 15 mA pulses'), ('D32, D33', 'train detectors 1 and 2', '0 V = train; 10 kohm to 5 V, 0.47 µF'), ('D14 to D19', 'three tag readers, serial', '115 200 bit/s; 4.7 kohm to 5 V'), ('D20, D21', 'clock', 'two-wire bus'),
        ('D37 to D48', 'signals, 12 lights', 'through driver chips; dark in a restart'), ('D49, A0, A1', 'block lights 2, 3, 4', 'as the signals'), ('A3 to A5', 'street lamps', '<i>pins to be agreed</i>'), ('A8 to A11, A13', 'number of the hut, 5 links', '5 links give 31 numbers; 4 are too few'),
        ('D4, D5, D13, D23, D24, A2, A6, A7, A14, A15', 'free', 'D13 stays unused: it drives a light on the board')], (124, 176, None))
    G = table(['Plug', 'Poles', 'Conductors', 'Carries'], [
        ('12 V', '2', '0.82 mm² (18 AWG)', '12 V, 1.34 A at most'), ('Frog', '3', '0.82 mm² (18 AWG)', '15 V; 6 to 10 A pulses in a short circuit'), ('Track signal, 2 plugs', '2', '0.33 mm² (22 AWG)', '15 V, 14 mA'), ('Servo', '3', 'lead of the servo', '5 V, 1.0 A; pulse'), ('Position switches', '4', '0.20 mm² (24 AWG)', '5 V, 0.26 A'),
        ('Light beams', '8', '0.20 mm² (24 AWG)', '5 V, 35 mA; <i>drawn with 6</i>'), ('Train detectors, 2 plugs', '4', '0.20 mm² (24 AWG)', '5 V, 40 mA'), ('Tag readers, 3 plugs', '4', '0.20 mm² (24 AWG), screened', '5 V, 0.18 A each; <i>no pole for the screen</i>'), ('Lights', '20', '0.08 mm² (28 AWG) ribbon', '5 V, 0.1 A'), ('Network, 2 sockets', '8', 'network cable', 'in and out, isolated'), ('Street lamps', 'open', 'not known', '<i>lamp type not chosen</i>')], (132, 38, 146, None))
    cnt = table(['Pins of 68', 'Count'], [('Test track design, one block', '54'), ('Without A2, with three street lamps', '56'), ('With the fifth number link', '57'), ('With the servo supply measured', '58'), ('With a second block', '60')], (240, None))
    fit = ul(['<b>Beside the track:</b> 61 - 24 = 37 mm from the track centre to the wall. 32 mm must stay free (NMRA, straight track): 5 mm to spare. Beside a curve 45 to 50 mm are needed: the hut must move out.', '<b>Slot:</b> drawn 10 mm (3/8 in) wide, too narrow to grip the plugs; 15 plugs drawn, 16 needed.', '<b>Boards:</b> one board of 100 x 160 mm does not fit; two smaller ones do. Relays: pins on a 2.5 mm grid, 1.3 mm holes; no socket exists for this type.', '<b>Heat</b> of the closed hut is not calculated yet. Losses of the 5 V supplies at full load: 15.6 - 13.3 = 2.3 W, at an assumed efficiency of 85 %.'])
    body = f'<div class="c2"><div style="flex:1.05 1 0">{P}</div><div>{G}<div class="c2 mt" style="gap:14px"><div>{cnt}</div></div><div class="mt">{fit}</div></div></div>'
    return page('What Is in a Turnout Hut? In Detail', 'Every controller pin with its safe state, every plug with its load, and what does not fit yet.', body, 'Pins D0 and D1 are kept for loading the program, on the bench only. Red: change from the check of 446 rows on paper (315 in order, 77 to change, 5 not possible as drawn, 49 not verified). None of it stops the principle. No hut is constructed; the program is not written.')
