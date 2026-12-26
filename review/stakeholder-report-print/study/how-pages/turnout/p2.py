from kit import *
def section(s, ox, y):   # looking along the track at the tie bar, enlarged. y = top of the board
    s.r(0, y, 560, 16, '#efe3c8', '#a98a55', 1); 
    for x in range(ox - 95, ox + 96, 190): pass
    s.r(ox - 78, y - 9, 156, 9, '#e9e7e2', '#b9b6ac', .8)                        # tie
    for q in (-46, 46): s.p(f'M{ox+q-7} {y-9}h14v-3h-5v-15h4v-5h-12v5h4v15h-5z', INK, 1, '#7d8088')   # stock rails
    bx = 5
    s.r(ox - 112 + bx, y - 17, 236, 6, '#55585f', INK, 1, 1)                      # tie bar, shifted to the right
    for q in (-46 + 13 + 7, 46 - 14): s.p(f'M{ox+q-4+bx-5} {y-18}h9v-13h-6z', INK, 1, INK)   # the two points
def a():
    s = D(960, 318); y = 196; ox = 330; section(s, ox, y)
    # servo lying on the board, arm up, link with loop
    s.r(66, y - 46, 86, 46, LG, INK, 1.4, 3); s.r(54, y - 5, 110, 5, '#f7f3e6', '#a98a55', .8); s.c(132, y - 30, 11, '#fff', INK, 1.4); s.l(132, y - 30, 150, y - 66, INK, 5); s.c(150, y - 66, 2.4, '#fff', INK, 1)
    s.p(f'M150 {y-66}h18c16 0 18 -22 4 -22s-14 22 4 22h8l34 {52}', '#7a5b00', 2.2)
    # switches at both ends of the tie bar
    s.r(476, y - 40, 60, 32, LB, BL, 1.5, 2); s.l(476, y - 34, 460, y - 14, BL, 2.4); s.r(476, y - 8, 60, 8, LG, GR, 1); s.t(506, y - 20, 'main', 12.5, BL, 600, 'middle', 0)
    s.r(186, y - 40 + 48, 0, 0, '#fff', 'none')
    # callouts
    s.n(9, 15, 1); s.tt(24, 19, ['Servo Adeept AD002', '0.20 Nm at 4.8 V, 60° in 0.11 s (maker);', 'glued to the board, power only in a move'], 12.5); s.lead(80, 52, 90, y - 40)
    s.n(262, 15, 2); s.tt(277, 19, ['Steel link with a loop, 0.5 to 0.8 mm wire', 'moves the tie bar; the loop bends when the', 'points already touch, so the push stays small'], 12.5, hc='#7a5b00'); s.lead(259, 24, 174, y - 88)
    s.n(9, 247, 3); s.tt(24, 251, ['Tie bar with the two points', 'one point lies against its rail, the other', 'stands open; travel not known, to be measured'], 12.5); s.lead(200, 242, ox - 90, y - 13)
    s.n(300, 247, 5); s.tt(315, 251, ['Main switch, pressed by the tie bar', 'the siding switch does the same at the other', 'end of the travel; it is drawn at the right'], 12.5, hc=BL); s.lead(420, 241, 470, y - 22)
    s.t(ox, y + 13, 'plywood', 12, '#8a6a34', 400, 'middle', 0); s.t(ox - 46, y - 40, 'rail', 12, GR, 400, 'middle'); s.t(ox + 46, y - 40, 'rail', 12, GR, 400, 'middle')
    # three positions
    s.l(590, 6, 590, 308, LG, 1); s.t(612, 19, 'Three positions, and what the switches say', 13.5, INK, 600)
    for i, (n, sh, m, d, r, c) in enumerate((('Set for main', 16, 1, 0, 'main, proven', GN), ('On the way', 0, 0, 0, 'not proven', RD), ('Set for the siding', -16, 0, 1, 'siding, proven', GN))):
        yy = 72 + i*82; s.t(612, yy - 14, n, 12.5, INK, 600)
        s.r(700 + sh, yy + 10, 92, 7, '#55585f', INK, 1, 1)
        for q, on, nm in ((820, m, 'main'), (640, d, 'siding')): s.r(q - 6, yy + 1, 40, 25, BL if on else '#fff', BL, 1.5, 2); s.t(q + 14, yy + 18, nm, 12, '#fff' if on else BL, 600, 'middle', 0)
        x1, y1, x2, y2 = 746, yy - 26, 746 + sh*1.3, yy + 9; L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1)/L, (y2 - y1)/L
        s.p('M' + 'L'.join(f'{x1+ux*L*q/9+(0 if q in (0, 1, 8, 9) else (5 if q%2 else -5))*uy:.1f} {y1+uy*L*q/9-(0 if q in (0, 1, 8, 9) else (5 if q%2 else -5))*ux:.1f}' for q in range(10)), '#7a5b00', 1.8); s.c(x1, y1, 3, INK, INK, 0)
        s.t(866, yy + 10, r.split(',')[0], 12.5, c, 600); len(r.split(',')) > 1 and s.t(866, yy + 24, 'proven', 12.5, c, 600)
    s.n(612 + 9, 294, 4); s.tt(636, 290, ['The spring of the turnout is shortest in the middle,', 'so it pushes the tie bar to one of the two ends.'], 12.5, head=0)
    T = table(['', 'Part', 'How it acts', 'Known value', 'Still to be measured'], [
        ('1', '<b>Servo</b>', 'A pulse on its signal wire sets the angle; its own electronics hold it there while the supply is on. With the supply off it pushes nothing, but its gears still resist', '20 N at the end of a 10 mm arm: far more than needed', 'current when blocked; twitch when the supply comes on'),
        ('2', '<b>Link</b>', 'Weakest member on purpose: the servo travels a little too far, the loop takes up the rest. A stiff wire would pass 20 N into a plastic tie bar', 'wire 0.5 to 0.8 mm', 'loop size, and force it passes on'),
        ('3', '<b>Tie bar, points</b>', 'Joins both points, so they move together; one closes, the other opens', 'installed', 'travel at the bar'),
        ('4', '<b>Spring</b>', 'Snaps over the middle and holds the points when nothing else does: no standing current, no heat, and a power cut changes nothing', 'part of the turnout', 'force; it must also press the switch'),
        ('5', '<b>Two switches</b>', 'Snap-action switches with three terminals, pressed by the tie bar itself. They prove the points, not the servo', '16 in hand, marked 5 A, 250 V', 'maker, force, travel, contact resistance')], (16, 92, None, 182, 210))
    body = s.html() + T + '<div class="c2 mt"><div>' + ul(['<b>Path of the force in a move:</b> servo, arm, loop, tie bar, both points, rail.', '<b>Path of the force at rest:</b> spring, tie bar, switch. Servo and link carry nothing.']) + '</div><div>' + ul(['<b>To be settled:</b> the spring alone must press the switch. If the switch pushes back harder than the spring, the points come off their rail. The bench test decides, before any bracket is made.']) + '</div></div>'
    return page('How Do Servo, Link and Spring Hold the Points?', 'The servo works for approximately 1 s per move through a link that gives way; the rest of the time a spring in the turnout holds the points against a switch.', body,
        pair('Section at the tie bar and position sketches, not to scale. In the section the points are set for the main track. The servo lies on top of the board, as on the test track; the switches and their brackets are designed on paper, the brackets not drawn yet. Force at the arm: 0.196 Nm / 0.010 m.'))
def b():
    s = D(960, 236)
    def bars(x, w, title, unit, mx, data, lim, limt, ln=1):
        s.t(x, 14, title, 13.5, INK, 600); L = 196; sc = (w - L - 44)/mx
        for i, (n, v, c) in enumerate(data):
            y = 42 + i*30; s.t(x, y + 9, n, 12.5); s.r(x + L, y - 3, v*sc, 16, c); s.t(x + L + (max(v, lim) if v < lim else v)*sc + 6, y + 9, f'{v:.1f} {unit}' if v >= 1 and unit == 'mm' else f'{v:g} {unit}', 12.5, INK, 600)
        X = x + L + lim*sc; s.l(X, 28, X, 42 + len(data)*30 - 12, RD, 1.4, '5 3'); s.t(X, 42 + len(data)*30 + 3, limt, 12, RD, 400, 'middle' if ln else 'start')
    C = '#9b9ca0'
    bars(0, 460, 'How hard does the switch push back?', 'N', 1.6, [('Lever type, 5 A', .49, C), ('Plunger type, 5 A', 1.47, C), ('Low-force type, pressed half way', .16, BL)], .31, 'spring: 0.31 N, one user report, not measured')
    bars(500, 460, 'By how much can the points open unseen?', 'mm', 1.15, [('Lever type, 5 A', 1.0, C), ('Plunger type, 5 A', .12, C), ('Low-force type, pressed half way', .4, BL)], .5, 'limit 0.5 mm: a shim this thick must be seen')
    s.t(0, 172, 'How far must the arm turn?', 13.5, INK, 600); s.t(0, 190, 'Arm 10 mm (sum only, size not chosen).', 12.5); s.t(0, 205, 'Angle = 2 x arcsin(travel / 20 mm)', 12.5)
    for i, t in enumerate((2, 3, 4, 5)):
        x = 268 + i*50; an = 2*math.degrees(math.asin(t/20)); s.t(x, 172, f'{t} mm', 12.5, GR, 400, 'middle'); s.t(x, 190, f'{an:.0f}°', 13.5, INK, 600, 'middle'); s.t(x, 205, f'{an/60*.11:.2f} s', 12.5, GR, 400, 'middle')
    s.tt(500, 172, ['The servo could do this in 0.02 to 0.05 s (0.11 s per 60°, maker). The program', 'stretches it to 1 s: small impact at the rail, time to stop when a beam', 'breaks, less current. The pulse is made by a timer in the controller.'], 12.5, head=0)
    s.t(462, 205, '', 12)
    sw = table(['Switch at the tie bar', 'Force, at most', 'Travel to let go', 'Contact, least current', 'Result'], [
        ('Lever, silver contact, 5 A (class of the 16 in hand)', '0.49 N', '0.8 to 1.0 mm', '160 mA at 5 V', '<i>may lift the points off; does not see a 0.5 mm gap</i>'), ('Plunger, silver contact, 5 A', '1.47 N', '0.10 to 0.12 mm', '160 mA at 5 V', '<i>force far too high</i>'),
        ('Low-force lever, gold contact, 0.1 A', '0.08 N; 0.16 N at half lever', '0.8 mm; 0.4 mm at half lever', '1 mA at 5 V', 'passes both, but cannot carry the 0.26 A of the frog relays: circuit to change')], (252, 130, 150, 128, None))
    el = table(['Servo supply', 'Value', 'Source'], [('Voltage', '5 V, own relay and fuse', 'range not published'), ('Current, moving', '0.25 A', 'data of a similar servo'), ('Current, blocked', '1.00 A', 'allowance, not published'), ('Highest that fits the 5 V supply', '1.00 A', '1.5 - 0.24 - 0.21 - 0.05 A for lights, frog relays, contacts'), ('Resettable fuse', '1.10 A at 23 °C, <i>0.91 A at 40 °C</i>', 'data sheet; trips at 2.2 A'), ('Lead', '0.26 m; 0.5 m more at most', '1 m of 0.13 mm² (26 AWG) loses 0.27 V at 1 A')], (160, 142, None))
    te = table(['Bench test', 'Must show'], [('One turnout, lifted', 'travel, spring force, release point of a switch in hand'), ('Link unhooked from the servo', 'the spring alone holds the point against the switch, at both ends'), ('0.5 mm shim between point and rail', 'switch reads open'), ('Each contact at 0.25 A', '0.2 ohm or less (50 mV)'), ('Servo at 5.0 V, blocked', '1.00 A or less, else a 2 A supply'), ('Servo switched on, pulse present', 'no twitch that carries the points over the middle')], (186, None))
    body = s.html() + sw + f'<div class="c2 mt"><div>{el}</div><div>{te}</div></div><div class="mt">' + ul(['<b>If the link comes off:</b> the points stay, the old switch stays pressed, the new one never closes. After 2 s the servo is off and the position does not match the order: no train.', '<b>If the glue lets go:</b> the same. The switches do not depend on the servo standing still.']) + '</div>'
    return page('How Do Servo, Link and Spring Hold the Points? In Detail', 'The servo has far more force than needed. The weak side is the other one: a light spring against a switch that pushes back.', body, 'Switch values: Omron SS series data sheet, as reference for the class; the switches in hand are not identified. Pressed half way along its lever, a switch needs twice the force and shows half the travel. Servo: listing of the maker, no data sheet found. All tests open.')
