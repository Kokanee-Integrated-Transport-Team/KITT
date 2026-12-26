from kit import *
from train import *
def beam(s, x, y, on, r=3.4): s.c(x, y, r, '#fff' if on else BL, BL, 1.6)
def s2a():
    s = S(960, 340); k = .93; X = lambda m: 470 + m*k; y0 = 128
    s.l(X(0), 8, X(0), y0 + 40, INK, 1, '7 3 2 3'); s.t(X(0), 12, 'mark', 13, INK, 600, 'middle')
    rail(s, 14, 946, y0, RD, 3.5)
    car(s, X, k, y0, 0, load=1); loco(s, X, k, y0, 233)
    for a in (-450, 450): arm_end(s, X, k, y0, a, up=0)
    for b, on in ((-120.5, 1), (-104.5, 0), (104.5, 0), (120.5, 0)): s.l(X(b), y0 - 10*k, X(b), y0 + 34, BL, .9); beam(s, X(b), y0 - 10*k, on)
    s.t(X(-112.5), y0 + 48, 'b1  b2', 13, BL, 600, 'middle'); s.t(X(112.5), y0 + 48, 'b3  b4', 13, BL, 600, 'middle')
    for a, t, q in ((-450, 'start', 16), (450, 'end', -16)): beam(s, X(a) + (12 if a < 0 else -12), y0 - 10*k, 1); s.t(X(a) + q + (6 if a < 0 else -6), y0 - 8*k + 2, 'arm beam, clear' if a < 0 else '', 12.5, BL, 600, t); s.t(X(a) - (6 if a < 0 else -6), y0 - 28, 'arm', 12.5, RD, 600, 'start' if a < 0 else 'end')
    s.lead(300, 64, X(-3), y0 - 65*k, BL); beam(s, X(0), y0 - 65*k, 0); s.tt(296, 48, ['Can beam (B only), 65 mm', 'dark = can on the car; no', 'locomotive reaches so high'], 12.5, a='end', hc=BL)
    s.lead(660, 34, X(4), y0 - 40*k, BL); beam(s, X(0), y0 - 40*k, 0); s.tt(664, 26, ['Beam “can on train” (A only), 30 to 50 mm', 'clear before loading, dark after it'], 12.5, hc=BL)
    s.r(X(0) - 17, y0 + 6, 34, 9, '#dfe1fb', BL, 1.3); s.lead(X(-60), y0 + 40, X(-14), y0 + 12, BL); s.t(X(-64), y0 + 48, '', 12.5); s.t(X(0), y0 + 62, 'tag reader under the track, reads within 30 mm', 12.5, BL, 600, 'middle')
    s.r(X(-9), y0 - 7*k, 18*k, 3.4, BL); s.r(X(224), y0 - 7*k, 18*k, 3.4, BL)
    s.tt(14, y0 + 48, ['b1 to b4: 10 mm above the rail,', 'height of couplers and car floor'], 12.5, hc=BL); s.tt(946, y0 + 48, ['A tag sits under the centre', 'of each vehicle'], 12.5, a='end', hc=BL)
    # four cases
    yy = 272; K = .30; s.l(0, 212, 960, 212, LG, 1); s.t(0, 230, 'Four ways to arrive end in only two pictures', 13.5, INK, 600)
    for i, (d, lead_, pic, t1, t2) in enumerate((('r', 'loco', '0111', 'from side 1, locomotive in front', 'b1 clears: stop'), ('l', 'car', '0111', 'from side 2, car in front', 'b2 goes dark: stop'), ('l', 'loco', '1110', 'from side 2, locomotive in front', 'b4 clears: stop'), ('r', 'car', '1110', 'from side 1, car in front', 'b3 goes dark: stop'))):
        x0 = 120 + i*240; f = 1 if pic == '0111' else -1; XX = lambda m, x0=x0: x0 - f*28 + m*K
        rail(s, x0 - 112, x0 + 104, yy, RD, 2); car(s, XX, K, yy, 0, load=1); loco(s, XX, K, yy, f*233, face=f)
        s.ar(*((x0 - 112, yy - 12, x0 - 84, yy - 12) if d == 'r' else (x0 + 110, yy - 12, x0 + 82, yy - 12)), c=INK, sw=2)
        for j, b in enumerate((-120.5, -104.5, 104.5, 120.5)):
            beam(s, XX(b) + (j - 1.5)*3.2 , yy + 13, pic[j] == '0', 4)
        s.t(XX(0) + f*64, yy + 17, 'picture ' + pic, 12.5, BL, 600, 'middle') if 0 else s.t(x0 + 104, yy + 17, pic, 13, BL, 600, 'end')
        s.t(x0, yy + 36, t1, 12.5, INK, 600, 'middle'); s.t(x0, yy + 51, t2, 12.5, INK, 400, 'middle')
    t = table(['', 'Must be true', 'How it is proven', 'What it rules out'], [
        ('1', 'The car stands at its mark', 'One end pair reads clear and dark, the other pair dark and dark, unchanged for 0.5 s', 'car short or past by more than about 11 mm: picture 0011 or 1111'),
        ('2', 'It is the ordered car', 'The car tag is read now, and the car length in its record fits the beams', 'a locomotive alone or a car of another length, which give the same picture'),
        ('3', 'The locomotive is coupled', 'The pair at the joint is dark: the couplers reach through both beams', 'open coupler: picture 0110'),
        ('4', 'The whole train is inside', 'Both arm beams are clear, and the near one cleared only after the first car beam went dark', 'a train standing under an arm; a locomotive without its car'),
        ('5', 'The can is where it should be', 'At A nothing stands in “can on train”; at B the can beam is dark', 'a second can on a loaded car; unloading an empty car'),
        ('6', 'The track is really off', 'Both rail relays at rest and no track voltage behind them, for another 0.5 s', 'a train that starts while the lift moves'),
        ('7', 'The beams themselves work', 'Each beam changed in the right order during the arrival, and every scan has a dark slot', 'a stuck receiver; a cut wire that looks like a car')], (20, 178, 400, None))
    return page('How Does the Control Know That the Right Car Stands Right?', 'Beams say where something stands, tags say what it is. Only when both agree and the track is off does the lift get “car in place”.', s.html() + '<div style="height:3px"></div>' + t + f'<div style="margin-top:6px">{ul(["<b>What “car in place” does:</b> a contact closes in the supply of the relay that permits the lift to move. If the tag, the picture or the dead track is lost, the contact opens again and the lift stops."])}</div>',
        DET + '<span class="bl">Blue ring: beam clear. Blue dot: beam dark.</span> <span class="rd">Red rail: track off.</span> Drawn as at B, with the can on the car. 0 = clear, 1 = dark. Lengths to scale, heights estimated. Side 1, side 2: the two ends of a lift; neither is preferred. To be tested first: whether the beams see the narrow coupler heads.')
def s2b():
    s = S(960, 250)
    s.t(0, 13, 'One light at a time: four beams on two receiver lines', 13.5, INK, 600)
    s.r(0, 28, 104, 150, BG, INK, 1.4, 4); s.t(52, 46, 'zone controller', 13, INK, 600, 'middle', 0); s.t(52, 60, '(Arduino Mega)', 12, GR, 400, 'middle', 0)
    for y, a in ((78, 'D25, D26'), (102, 'D10'), (138, 'D34'), (162, 'D35')): s.t(98, y + 4, a, 12.5, INK, 600, 'end', 0)
    s.r(168, 66, 84, 50, '#fff', INK, 1.4, 3); s.t(210, 88, 'decoder', 12.5, INK, 600, 'middle', 0); s.t(210, 103, '74HC238', 12, GR, 400, 'middle', 0)
    s.ar(104, 78, 167, 78, BL); s.t(136, 73, 'number', 12, BL, 400, 'middle'); s.ar(104, 102, 167, 102, BL); s.t(136, 97, '38 kHz', 12, BL, 400, 'middle')
    xs, xr = 330, 452
    for i, (n, l, r2) in enumerate((('b1', 1, 0), ('b2', 0, 1), ('b3', 1, 1), ('b4', 0, 0))):
        y = 44 + i*24; s.p(f'M252 {76+i*10}H{272+i*8}V{y}H312', BL, 1.1); s.r(312, y - 8, 50, 16, '#fff', INK, 1.1, 2); s.t(337, y + 4.5, n, 12.5, INK, 600, 'middle', 0)
        s.ar(366, y, 418, y, BL, 1.6); s.r(422, y - 8, 50, 16, '#dfe1fb', INK, 1.1, 2); s.t(447, y + 4.5, n, 12.5, INK, 400, 'middle', 0)
    s.p('M472 44H486V138H104', BL, 1.3); s.l(472, 116, 486, 116, BL, 1.3); s.c(486, 116, 2.4, BL, BL)
    s.p('M472 68H498V162H104', BL, 1.3); s.l(472, 92, 498, 92, BL, 1.3); s.c(498, 92, 2.4, BL, BL)
    s.t(190, 134, 'b1 or b4 dark', 12, BL, 400, 'middle'); s.t(190, 158, 'b2 or b3 dark', 12, BL, 400, 'middle'); s.t(337, 30, 'senders', 12.5, GR, 400, 'middle'); s.t(447, 30, 'receivers', 12.5, GR, 400, 'middle')
    s.tt(0, 196, ['Sender TSAL6200: 5 V through 180 ohm = 20 mA. Receiver TSSP4038: answers only to 38 kHz.', 'Each line has 22 k to 5 V, so a cut wire reads dark. b1 and b3 shine one way, b2 and b4 the', 'other, so light that strays into a neighbour arrives on the wrong line and is seen as a fault.'], 12.5, head=0)
    # scan
    x0, w = 548, 36.5; T = lambda ms: x0 + ms*w; s.t(x0 - 24, 13, 'One scan at A, 10 ms, car at its mark (picture 0111)', 13.5, INK, 600)
    for i, (n, on, a, b) in enumerate((('b1', 0, 0, 2), ('b2', 0, 2, 4), ('b3', 0, 4, 6), ('b4', 0, 6, 8))):
        y = 44 + i*22; s.t(x0 - 6, y + 4, n, 12.5, BL, 600, 'end'); s.l(T(0), y + 7, T(10), y + 7, LG, 1); s.r(T(a), y - 8, 2*w, 15, BL)
    s.t(T(9), 80, 'all dark', 12.5, INK, 400, 'middle')
    for i, (n, hi) in enumerate((('D34', (0, 2)), ('D35', None))):
        y = 146 + i*26; s.t(x0 - 6, y + 4, n, 12.5, INK, 600, 'end')
        s.p(f'M{T(0)} {y-8}' + (f'V{y+7}H{T(2)}V{y-8}' if hi else '') + f'H{T(10)}', INK, 1.6)
    s.t(T(1), 148, 'light', 12.5, INK, 600, 'middle'); s.t(T(6), 153, 'dark: b4 is blocked', 12.5, INK, 400, 'middle'); s.t(T(5), 179, 'dark: b2 and b3 are blocked', 12.5, INK, 400, 'middle')
    for m in (0, 2, 4, 6, 8, 10): s.l(T(m), 38, T(m), 188, LG, .8, '3 3'); s.t(T(m), 202, str(m), 12.5, INK, 400, 'middle')
    s.t(T(10) + 10, 202, 'ms', 12, GR); s.tt(x0 - 24, 221, ['In the dark slot both lines must read dark. Light there = stray light or a stuck', 'receiver: fault. Two equal scans count: 10 to 25 ms, 0.4 mm at 15 mm/s.'], 12.5, head=0)
    f = table(['What breaks', 'Reads as', 'What happens'], [
        ('Wire cut, sender dead, dirt, no 5&nbsp;V', 'dark', 'an outer beam never reads clear: no “car in place”'), ('Receiver stuck, stray light', 'light', 'found in the dark slot of every scan: fault'),
        ('Car in front: b2 dark by a fault or a hand', 'car arrived', 'train stops up to 30 mm short. Found by the proving move: b2 does not clear'), ('Locomotive in front: b2 dies, and the car overruns', 'in place', '<span class="rd">not found until the next departure;</span> needs two faults in one arrival, up to 30 mm past'),
        ('Post knocked by some mm', 'in place', '<span class="rd">not found by the beams:</span> monthly check with a gauge')], (170, 62, None))
    d = table(['Picture; train leaves', 'Right: first', 'Wrong: first'], [('0111, locomotive in front', 'b2 clears', 'b1 goes dark'), ('0111, car in front', 'b1 goes dark', 'b2 clears'), ('1110, locomotive in front', 'b3 clears', 'b4 goes dark'), ('1110, car in front', 'b4 goes dark', 'b3 clears')], (164, 94, None))
    b = s.html() + f'''<div class="row" style="margin-top:6px;gap:24px"><div style="width:520px"><h2>One broken part</h2>{f}</div><div style="flex:1"><h2>Departure: 1 to 14 mm of creep prove the direction</h2>{d}<div style="margin-top:4px">{ul(['Wrong beam first: track off, still 100 mm (4 in) before the arm. Joint opens: car lost, stop.'])}</div></div></div>
<div class="row" style="margin-top:7px;gap:24px"><div style="width:520px"><h2>The train already stands at the mark when the controller starts</h2>{ul(['The controller has not seen the beams change, so nothing is proven yet.', '<b>Picture 0111 or 1110 and the car tag:</b> creep out past the inner beam, back past the outer one, forward again, about 8 s (estimate). Then both beams have been seen light and dark.', '<b>Another picture with a locomotive:</b> no lift; the train leaves at creep and comes again. <b>No locomotive:</b> an operator looks.'])}</div>
<div style="flex:1"><h2>Bench tests before use</h2>{ul(['Each vehicle 20 times past a beam at 10 mm: one edge in, one out, no gap at the couplers, edge within 1 mm.', 'Sun, dust, shiny car, cut wires: right 1,000 times, every fault dark or “fault”.', 'Reversed direction, open coupler, turned train, locomotive alone, other car: refused, 0 accepted.'])}</div></div>'''
    return page('How Does the Control Know That the Right Car Stands Right? In Detail', 'Every beam is switched on alone for 2 ms and must also be seen dark. Broken parts read “dark”, and dark at the wrong place never releases the lift.', b,
        'Sender and receiver as at the turnout huts: data sheets read, chosen, not ordered. Decoder: data sheet not opened yet. At B a fifth beam sees the can, scan 12 ms. Dark: receiver sees no light, something stands in the beam. 30 mm: the distance at which the reader still sees the tag.')
