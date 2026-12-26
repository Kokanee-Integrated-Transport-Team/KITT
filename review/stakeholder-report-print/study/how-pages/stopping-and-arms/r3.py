import math
from kit import *
from train import DET, num
from circ import C, N
def r3a():
    s = C(960, 330)
    y = 34; s.head(y, 'Track at A', '15 V, both rails'); s.run(y, 118, [(600, 0, 'K-R1 working', ''), (720, 0, 'K-R2 working', '')], 860); s.t(868, y + 4, 'track off', 13, RD, 600)
    y = 92; s.head(y, 'Clear line 1', '12 V, 42 mA'); s.wire(118, y, 176, y, 1); s.p(f'M176 {y}V{y+44}H300', GN, 2.6); s.coil(324, y + 44, 1, 'K-ARM'); s.t(356, y + 48, 'servo power relay: drops with a stop at the lift', 12.5)
    s.run(y, 176, [(260, 0, 'cart clear', ''), (400, 0, 'arm 1 up', '', BL), (520, 1, 'track timer', 'A only'), (760, 0, 'hold relay K-H', '')], 866); s.sw(147, y, 1, 1, 'stop', ''); s.coil(890, y, 0, 'K-R1', 'rail relay 1')
    y = 172; s.head(y, 'Clear line 2', '12 V, 42 mA'); s.run(y, 118, [(147, 1, 'stop', ''), (260, 0, 'cart clear', ''), (400, 0, 'arm 2 up', '', BL), (520, 1, 'track timer', 'A only'), (640, 1, 'points set', 'A only'), (760, 0, 'hold relay K-H', '')], 866); s.coil(890, y, 0, 'K-R2', 'rail relay 2')
    s.l(0, 206, 960, 206, LG, 1)
    y = 236; s.head(y, 'Servo power', '12 V, then 5 V'); s.run(y, 118, [(200, 1, 'K-ARM', ''), (310, 1, 'K-R1 at rest', ''), (420, 1, 'K-R2 at rest', '')], 500); s.r(500, y - 11, 74, 22, '#e3f3e7', GN, 1.5, 2); s.t(537, y + 4.5, '12 to 5 V', 12.5, INK, 600, 'middle', 0); s.run(y, 574, [(660, 1, 'gate', 'program')], 740); s.r(740, y - 11, 60, 22, '#e3f3e7', GN, 1.5, 2); s.t(770, y + 4.5, 'servo', 12.5, INK, 600, 'middle', 0); s.t(810, y + 4, 'arm 1 moves', 12.5, GN, 600); s.t(365, y + 22, 'closed only while both rail relays have let go', 12, GR, 400, 'middle')
    # angle bar
    T = lambda a: 118 + a*8.2; yy = 290; s.t(0, yy + 5, 'Angle of the arm', 13, INK, 600)
    s.r(T(0), yy - 9, 85*8.2, 18, '#f3f4f7', GR, 1); s.r(T(0), yy - 9, 3*8.2, 18, BL); s.r(T(75), yy - 9, 10*8.2, 18, GN)
    s.t(T(3) + 6, yy + 5, '“down” closed below 3°', 12.5, BL, 600, halo=0); s.t(T(75) - 6, yy + 5, '“up” closed from 75°', 12.5, GN, 600, 'end', halo=0); s.t(T(39), yy + 5, 'neither: moving', 12.5, INK, 400, 'middle', halo=0)
    for a in (0, 30, 60, 75, 85): s.t(T(a), yy + 24, f'{a}°', 12.5, INK, 400, 'middle')
    s.tt(T(85) + 22, yy - 1, ['only here can the', 'track be on'], 12.5, GN, head=0)
    t = table(['Proof', 'How it is made', 'What it does', 'If it fails'], [
        ('Up', 'Cam on the hub presses a switch from 75° on; one switch per arm, one in each clear line, 12 V, 42 mA', '<b>Wired:</b> an arm knocked off “up” switches the track off at once', 'Stuck open: track stays off. Stuck closed: <span class="rd">only the program sees it,</span> each time that arm is below 75°'),
        ('Down', 'Second switch, closed below 3°, 5 V, read by zone controller and timer', 'Ends the stroke; both arms set the timer back', 'Not there after 14 s: fault, no more beer at this lift'),
        ('Blade is there', 'A tab on the blade covers the arm beam when the arm is down', 'Finds a broken blade. A train or hand in the beam stops an arm on its way down', 'Down, but the beam is clear: fault'),
        ('Not up in time', 'No “up” 8 s after the order', 'One more try by itself, then fault. The operator is called', 'By hand: lift the arm, push in the red pin. It holds “up”, trains run again')], (90, 300, 262, None))
    q = S(420, 104); X = lambda v: 40 + (v + 40)*3.75; Y = lambda c: 84 - c*1.2
    q.t(0, 12, 'Track timer at A, seconds counted', 13.5, INK, 600); q.l(X(-40), Y(0), X(58), Y(0), INK, 1); q.l(X(-40), Y(47), X(58), Y(47), RD, 1.4, '5 4'); q.t(X(58), Y(47) - 4, 'track off at 47', 12.5, RD, 600, 'end')
    q.p('M' + 'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a, b in ((-40, 0), (-35.7, 0), (.3, 36), (11.5, 36), (11.5, 0), (20.1, 0), (41, 21), (52, 21), (52, 0), (58, 0))), BL, 2.4)
    q.t(X(5.5), Y(36) + 14, '36', 12.5, BL, 600, 'middle'); q.t(X(46), Y(21) - 4, '21', 12.5, BL, 600, 'middle')
    for v in (-30, 0, 30): q.t(X(v), 99, str(v), 12.5, INK, 400, 'middle')
    q.t(X(13.5), Y(12), 'both down', 12, GR) if 0 else None
    b = f'''<div class="row" style="gap:20px;margin-top:8px"><div>{q.html()}</div><div style="flex:1"><h2>What the timer does</h2>{ul(['It counts while a rail relay has voltage. At 47 s it opens both lines, whatever the program wants.', 'Way in 36 s, way out 21 s: together 57 s, more than 47. So the arms must go down once in between: <b>only both arms down set it back to zero.</b>', 'After a run-out: an operator looks, then RESET A. B has no timer: its arms rest up.'])}</div></div>'''
    return page('How Is an Arm Proven Up or Down, and What Does the Timer Do?', 'Two switches on the hub report the ends of the stroke. “Up” lies in the wires that switch the track on; the servo has power only while the track is off.', s.html() + '<div style="height:2px"></div>' + t + b,
        DET + '<b>Drawn while the lift works and arm 1 rises.</b> <span class="gn">Green: has voltage now.</span> Grey: dead. “Cart clear”: switches of the lift, at B of the plates. Counting energized time instead of 60 s from the rise: recommended, see Decisions Required. Zone controller: small computer beside each lift. Designed on paper.')
def r3b():
    s = C(960, 218); s.t(0, 13, 'Track timer at A: no wire leads from the program into it', 13.5, INK, 600)
    def box(x, y, w, h, l, c=INK, f='#fff'): s.r(x, y, w, h, f, c, 1.4, 3); s.tt(x + w/2, y + h/2 + 4.5 - (len(l) - 1)*7, l, 12.5, a='middle', dy=14)
    box(0, 34, 128, 40, ['line 1 behind K-H', '12 V when track on']); box(0, 88, 128, 40, ['line 2 behind K-H', '12 V when track on'])
    for y in (54, 108): s.l(128, y, 188, y, BL, 1.4); s.p(f'M150 {y-6}L162 {y}L150 {y+6}zM162 {y-6}V{y+6}', BL, 1.3, '#fff')
    s.l(188, 54, 188, 108, BL, 1.4); s.ar(188, 81, 218, 81, BL); s.t(156, 40, 'diode', 12, GR, 400, 'middle')
    box(219, 60, 92, 42, ['clock gate', 'open while on']); s.ar(265, 34, 265, 59, BL); s.t(272, 40, 'clock 174 Hz', 12.5)
    s.ar(311, 81, 345, 81, BL); box(346, 54, 122, 54, ['counter 4060', '8,192 pulses', '= 47 s'], BL); s.ar(468, 81, 502, 81, BL); s.t(484, 74, '47 s', 12, GR, 400, 'middle')
    box(503, 60, 86, 42, ['latch', 'holds “off”']); s.ar(589, 81, 623, 81, BL); box(624, 60, 110, 42, ['K-TMR drops', 'both lines open'], RD); s.ar(734, 81, 768, 81, RD, 1.6); s.tt(774, 78, ['K-R1 and K-R2 let go,', 'track off'], 12.5, RD)
    box(219, 150, 140, 40, ['both arms down', 'and both lines dark']); s.p('M359 170H407V110', BL, 1.4, ex='marker-end="url(#m0000dd)"'); s.t(414, 134, 'back to zero', 12.5, BL, 600)
    box(476, 150, 140, 40, ['RESET A, by hand,', 'both arms down']); s.ar(546, 150, 546, 104, BL); s.t(553, 134, 'clears', 12.5, BL, 600)
    s.l(407, 54, 407, 34, GR, 1.2, '4 3'); s.p('M407 34H640', GR, 1.2, dash='4 3', ex='marker-end="url(#m6c6d6f)"'); s.t(646, 38, 'pulse every 1.47 s to the zone controller: it only listens', 12.5)
    s.tt(660, 142, ['Tolerance: 44.5 to 49.5 s, ±5.3 %, set with a trimmer;', 'pulse then 1.39 to 1.55 s. No pulse within 2 s of a', 'release, or a wrong rate: hold relay opens, fault.', 'The clock gate is not drawn as a circuit yet.'], 12.5, head=0)
    s.t(0, 176, 'Both lines are tried one by one', 12.5, GR); s.t(0, 190, 'at each release: both diodes seen', 12.5, GR)
    fl = table(['One part fails', 'Track', 'What follows'], [
        ('“Up” switch stuck closed, arm 1 down, arm 2 up', '<span class="rd">can go on by wire</span>', 'Program: “up” lit below 75° = fault, hold relay stays open. If missed, a train bends the lowered blade aside; the lift is still protected'),
        ('Cart or plate switch stuck closed', 'off', 'The other line cuts. Early rise refused: both must have been seen open'), ('Hold relay or one rail relay welded', 'off by the other', 'Seen at the next release: its rest contact does not close; servo gets no power'),
        ('“Down” stuck closed on one arm', 'goes off at 47 s', 'The other arm keeps the timer running; fault'), ('K-ARM welded', 'no effect', '<span class="rd">Found by test only.</span> A stop at the lift then no longer cuts servo power; the program gate still does'),
        ('Arm stays half way', 'off', 'Fault after 8 s (rise) or 14 s (lower); at B the loop stands until an operator comes'), ('Power cut or stop in mid-stroke', 'off', 'The arm stays where it is. RESET moves no arm; a new order is needed'), ('Hatch or track stop in mid-stroke', 'off', '<span class="rd">Servo stopped by program only,</span> within 250 ms (estimate)')], (252, 104, None))
    rl = table(['Relay', 'Type', 'Coil, 12 V', 'Contacts used'], [('K-R1, K-R2', 'G7SA-3A3B', '42 mA', '2 rails, yellow lamp; rest: servo, report, lift'), ('K-TMR', 'G7SA-2A2B', '30 mA', 'one in each clear line; rest: proof'), ('K-ARM', 'G7SA-2A2B', '30 mA', 'servo supply'), ('K-H', 'G2R-2', '5 V, 106 mA', 'one in each clear line')], (72, 82, 62, None))
    wr = table(['Cable, up to 1 m (3 ft)', 'Load', 'Size'], [('Servo, 3 cores', '5 V, 1 A stalled (allowance)', '0.33 mm² (22 AWG)'), ('“Up”, own cable', '12 V, 42 mA', '0.20 mm² (24 AWG)'), ('“Down”; arm beam', '5 V, 0.5 mA; under 0.1 A', '0.20 mm² (24 AWG)'), ('Lamps at the arm', '5 V, 3 mA each, 1 k', '0.13 mm² (26 AWG)'), ('K-ARM coil, 3 m', '12 V, 30 mA', '0.20 mm² (24 AWG)')], (120, None, 122))
    b = f'''{s.html()}<div style="margin-top:3px">{fl}</div>
<div class="row" style="gap:22px;margin-top:8px"><div style="width:448px">{rl}</div><div style="flex:1">{wr}</div></div>
<div class="row" style="gap:22px;margin-top:8px"><div style="width:448px">{ul(['<b>Load at A:</b> 2 x 42 + 2 x 30 = 144 mA on a 0.25 A fuse. Zone controller 0.75 A at 12 V, 1.7 A with both servos stalled (estimate); fuse 2 A.', '<b>Inputs and outputs:</b> A 65 of 65 used, none spare; B 64 of 65 with the guard beams.'])}</div><div style="flex:1">{ul(['<b>Checked in a program:</b> random orders in place of the control, 60 runs of 400 s for A and B and each of 11 cases, one fault at a time. The track was never on with the lift in the path. An arm below 75° with the track on: only with “up” stuck closed.'])}</div></div>'''
    return page('How Is an Arm Proven Up or Down, and What Does the Timer Do? In Detail', 'The timer is a counter of its own that adds up the seconds with the track on. One single fault is not covered by wire: an “up” switch stuck closed.', b,
        'G7SA: Omron, force-guided contacts, 6 A at 30 V DC, open within 10 ms (data sheet). Terminal numbers and coil polarity not read yet. 47 s: clock 8,192 / 47 = 174 Hz, pulse 256 / 174 Hz (calculated from the design for 55 s). Relay times and joined wires are not in the program check.')
