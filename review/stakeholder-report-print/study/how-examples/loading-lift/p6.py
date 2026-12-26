"""Page 6: how a welded contact is found. Times: lift-and-hatch-design.md section 12 A2, A3, A5; first wrong reading: check/early_departure_result.txt."""
from kit import *
def chart(title, sub, rows, ticks, xm, reads, note):
    s = S(306, 178); x0 = 104; sc = 196/xm; T = lambda v: x0 + sc*v
    s.t(0, 13, title, 13.5, INK, 600); s.t(0, 29, sub, 12, GR)
    for v1, v2 in reads: s.r(T(v1), 36, T(v2) - T(v1), len(rows)*19 + 2, '#e3f3e7')
    for v, l in ticks: s.l(T(v), 36, T(v), 40 + len(rows)*19, LG, 1); s.t(T(v), 53 + len(rows)*19, l, 12, GR, 400, 'middle')
    for i, (n, seg, c) in enumerate(rows):
        y = 38 + i*19; s.t(0, y + 11, n, 12.5); s.l(x0 - 6, y + 14, 306, y + 14, LG, .8)
        for v1, v2 in seg: s.r(T(v1), y + 1, min(306, T(v2)) - T(v1), 13, c, 'none', 0, 1)
    s.t(0, 70 + len(rows)*19, note, 12, GN); return s.html()
def page6():
    A = chart('A  Rails on: relays one by one', 'at every order RELEASE, train standing', [('T1 feeds line 1', [(0, .1), (.4, .65)], BL), ('rail relay 1 in', [(.01, .11), (.41, .65)], BL), ('T2 feeds line 2', [(.2, .3), (.4, .65)], BL), ('rail relay 2 in', [(.21, .31), (.41, .65)], BL), ('rails have 15 V', [(.41, .65)], GN)],
        ((0, '0'), (.1, '0.1'), (.2, '0.2'), (.3, '0.3'), (.4, '0.4'), (.5, '0.5 s')), .6, [(.05, .1), (.15, .2), (.25, .3), (.35, .4)], 'green bands: read back, one relay in, no voltage')
    B = chart('B  Before each order: pause', 'lift standing on its brake', [('pulses, board', [(-.05, 0), (.3, .85)], BL), ('K-RUN in', [(-.05, .1), (.32, .85)], BL), ('K-P in', [(-.05, .12), (.34, .85)], BL), ('motor supply', [(-.05, .12), (.34, .85)], GR), ('motor current', [(.64, .85)], GR)],
        ((0, '0'), (.1, '0.1'), (.3, '0.3'), (.7, '0.7 s')), .8, [(.17, .3)], 'read back: supply off, K-P at rest')
    C = chart('C  At the top: car contact off', 'cart at +24, can on the car', [('brake released', [(-.05, 0), (.9, 1.05)], BL), ('CS, car in place', [(-.05, .2), (.5, 1.05)], BL), ('K-P in', [(-.05, .22), (.52, 1.05)], BL), ('motor supply', [(-.05, .22), (.52, 1.05)], GR), ('motor current', [(-.05, .22), (.8, 1.05)], GR)],
        ((0, '0'), (.2, '0.2'), (.5, '0.5'), (.9, '0.9 s')), 1.0, [(.3, .5)], 'read back: supply off')
    # force-guided relay, three states
    s = S(470, 172)
    def relay(x, on, weld, h1, h2, c):
        s.t(x, 13, h1, 12.5, c, 600); s.t(x, 28, h2, 12, GR)
        sh = 9 if on or weld else 0; by = 62
        s.r(x + 6 + sh, by, 116, 9, '#dfe2ff', BL, 1.3, 2)                                     # guide bar
        for i, (fx, fixed, closed) in enumerate(((40, 58, on or weld), (92, 83, not (on or weld)))):
            tip = fx + sh; s.p(f'M{x+fx} 132L{x+tip} 44', INK, 2.4); s.r(x + fx - 7, 132, 14, 8, GR)
            cx = x + (tip + (3 if i == 0 else -3)); px = x + (50.5 if i == 0 else 90.5)
            s.r(px + (0 if i == 0 else -5) , 40, 5, 12, INK)
            s.l(px + (5 if i == 0 else -5), 46, px + (13 if i == 0 else -13), 46, INK, 1.6)
        if weld: s.c(x + 52, 46, 7, 'none', RD, 2)
        s.r(x + 100 + 0, 92, 34, 22, '#cfe9d6' if on else '#fff', GN if on else GR, 1.3, 2); s.t(x + 117, 107, 'coil', 12, GN if on else GR, 400, 'middle', 0)
        s.t(x + 40, 154, 'working', 12, RD if weld else INK, 400, 'middle'); s.t(x + 94, 154, 'rest', 12, INK, 400, 'middle')
        s.t(x + 40, 168, 'closed' if on or weld else 'open', 12, RD if weld else INK, 600, 'middle'); s.t(x + 94, 168, 'open' if on or weld else 'closed', 12, INK, 600, 'middle')
    relay(0, 1, 0, 'Coil on', 'bar pushed to the right', GN); relay(160, 0, 0, 'Coil off, healthy', 'both springs back', INK); relay(320, 0, 1, 'Coil off, one contact welded', 'bar cannot come back', RD)
    tb = table(['What is wrong', 'Found by', 'Reading that gives it away', 'Result', 'Kind'], [
        ('Rail relay 1 or 2 welded', 'every HOLD; A', 'its rest contact stays open; in A the rails have voltage with only the other relay in', 'lift without power, no RELEASE', 'by wire'),
        ('Clear lines 1 and 2 touch', 'A, step 1', 'both relays pull in although only T1 is on', 'K-H opens within 20 ms: rails off', 'program'),
        ('T1 or T2 shorted', 'A, steps 2 and 3', 'a relay stays in although it is ordered off', 'no RELEASE', 'program'),
        ('K-P (lift permission) welded', 'end of permission; B', '“K-P at rest” missing; without it K-RUN gets no feed', 'motor off, brake on in 50 ms*', 'by wire'),
        ('K-RUN (program alive) welded', 'B', 'motor supply stays on although the pulses have stopped', 'no order accepted', 'program'),
        ('CS (car in place) shorted', 'every visit, before and after', 'its opto is lit although CS is ordered off', 'fault, rails stay dead', 'program'),
        ('HOME A or both stop switches stuck', 'C', 'motor supply does not drop when CS goes off', 'cart down, then fault', 'program'),
        ('One stop switch stuck', 'way up', 'its opto does not go dark within 4 mm of the calculated height', 'fault', 'program'),
        ('Bottom or waiting switch stuck', 'way up', 'clear line 1 stays lit while the cart travels', 'no RELEASE', 'program')], (186, 156, None, 192, 52))
    body = f'''<div style="display:flex;gap:21px">{A}{B}{C}</div>
<div class="row" style="margin-top:4px;gap:26px"><div><h2>Why a welded relay cannot hide</h2>{s.html()}</div><div style="flex:1">{ul(['<b>One bar moves all contacts.</b> In a force-guided relay (Omron G7SA) the contact springs sit in the same bar. If a working contact is welded, the bar stays, and the rest contact stays open.',
 '<b>The rest contact is wired into the next circuit.</b> Rest contacts of both rail relays feed the lift; the rest contact of K-P feeds K-RUN. So the weld itself blocks the next movement.',
 '<b>Pulses held high or low count as stopped.</b> The pulse timer (74HC123) restarts only at a change of level. The line is left high in one pause and low in the next, to try both.',
 '<b class="rd">Not found by any of these:</b> one shorted diode of the two in the hold path of K-RUN. It does no harm alone; a person measures both every six months.'])}</div></div>
<div style="margin-top:5px">{tb}</div>'''
    return page('How Is a Welded Contact Found?', 'Each relay that protects is switched off and read back during normal loading, before the next movement depends on it. Three short tests do this.', body,
        '<b>Designed on paper, not tested.</b> “By wire”: blocks without a program; “program”: a board must read it. Relay delays drawn as 10 to 20 ms, pulse timer 0.1 s. * Allowance.')
