from kit import *
def make():
    s = S()
    def panel(x0, up):
        t = s.t; k = .5; ry = 124; cx = x0 + 190           # rail height, track centre; 0.5 px per mm
        t(x0, 66, 'The lift may move' if up else 'The train may move', 13.5, INK, 600)
        s.l(cx - 110, ry + 8, cx - 83, ry + 8, GR, 1.4); s.l(cx - 27, ry + 8, cx + 70, ry + 8, GR, 1.4)      # base
        for a in (-1, 1): s.r(cx + a*4.1 - 1, ry, 2, 6, RD if up else GN); 
        s.r(cx - 10, ry + 5, 20, 3, RD if up else GN)
        s.r(cx - 17, ry - 7, 34, 3.5, LG, INK, 1)                                                          # flat car
        for a in (-1, 1): s.r(cx + a*6 - 2, ry - 3.5, 4, 4, INK)
        for x in (-82.5, -27.5): s.l(cx + x, ry + (12 if x > -30 else -60), cx + x, 206, GR, 2)              # shaft walls
        fl = ry - 12 if up else ry + 75
        s.l(cx - 79, fl, cx - 32, fl, INK, 3); s.c(cx - 55, fl - 18.5, 16.5, AM, AMD, 1.4)
        s.l(cx - 55, fl + 2, cx - 55, 206, GR, 1)
        # cams and switches on the outer wall
        for y, nm, on in ((ry + 75, 'waiting switch', not up), (ry + 55, 'lower stop switch', not up)):
            s.c(cx - 92, y, 4, GN if on else '#fff', GN if on else GR, 1.4); t(cx - 101, y + 4, nm, 12.2, INK, 400, 'end')
        if not up: s.r(cx - 88, ry + 71, 5, 8, INK)
        else: s.r(cx - 88, ry + 20, 5, 38, INK)
        s.tt(cx + 44, 82, ['Track off', 'no locomotive can', 'drive in here'] if up else ['Track on', 'the way of the train', 'is empty'], 12.4, INK, hc=RD if up else GN)
        s.tt(cx + 44, 160, ['Cart at the car', 'can reaches the', 'way of the train'] if up else ['Cart waits', 'floor 150 mm (6 in)', 'below the rail'], 12.4)
        # circuits
        g, d = GN, GR; X = lambda v: x0 + v
        def lab(y, a, b): t(X(0), y - 2, a, 12.4, INK, 600); t(X(0), y + 11, b, 12, GR)
        def nm(x, y, a, c=INK): t(X(x), y + 17, a, 12, c, 400, 'middle')
        y = 229; lab(y, 'Track', '15 V'); on = not up; c = g if on else d
        s.row(y, X(52), X(250), [('ct', X(120), dict(on=on, c=g, then=c)), ('ct', X(200), dict(on=on, c=c))], g)
        nm(120, y, 'K-R1'); nm(200, y, 'K-R2'); s.r(X(250), y - 4, 120, 8, GN if on else '#fff', GN if on else RD, 1.4); t(X(380), y + 4, 'track on' if on else 'track off', 12.4, GN if on else RD, 600)
        for i, y in enumerate((267, 306)):
            lab(y, f'Clear line {i+1}', '12 V')
            sw = ('cart at its place', 'cart below stop')[i]
            s.row(y, X(72), X(372), [('ct', X(120), dict(on=on, c=g, then=c)), ('ct', X(200), dict(on=not up, c=c)), ('ct', X(280), dict(on=on, c=c, then=c)), ('coil', X(345), dict(on=on, c=c))], g)
            s.zero(X(372), y, c); nm(120, y, sw); nm(200, y, f'arm {i+1} up'); nm(280, y, 'K-H'); t(X(386), y + 4, f'K-R{i+1} ' + ('in' if on else 'released'), 12.4, GN if on else INK, 600)
        y = 345; lab(y, 'Lift', '24 V'); c = g if up else d
        s.row(y, X(52), X(372), [('ct', X(120), dict(on=up, c=g, then=c)), ('ct', X(200), dict(on=up, c=c)), ('ct', X(280), dict(on=up, c=c)), ('coil', X(345), dict(on=up, c=c))], g)
        s.zero(X(372), y, c); nm(120, y, 'K-R1 at rest'); nm(200, y, 'K-R2 at rest'); nm(280, y, 'car in place'); t(X(386), y - 3, 'motor on' if up else 'motor off', 12.4, GN if up else INK, 600); t(X(386), y + 11, 'brake open' if up else 'brake holds', 12, INK)
    panel(0, 0); panel(498, 1); s.l(480, 56, 480, 366, LG, 1)
    T = table(['Circuit', 'Loading lift at A', 'Unloader at B', 'Value', 'Wire cut or power lost'], [
        ['Clear line 1', 'Cart presses the bottom or the waiting switch; barrier arm 1 up', 'Left plate stands open, seen by its own relay; arm 1 up', '12 V, 42 mA', 'K-R1 opens both rails: track off'],
        ['Clear line 2', 'Cart does <b>not</b> press the lower stop switch; arm 2 up', 'Right plate stands open, second relay; arm 2 up', '12 V, 42 mA', 'K-R2 opens both rails: track off'],
        ['Track', 'Side track, 2.0 m: off at rest, on for a beer train only, 47 s at most', 'The only main track, 2.2 m: on at rest, off while a can is lifted', '15 V, trips at 2 or 3 A', 'Track off'],
        ['Track-off proof', 'Needed for every movement of the lift, up or down', 'Needed from the moment a plate leaves “open”', '24 V, 46 mA', 'No motor. A: brake holds. B: spring opens the plates'],
        ['Car in place', 'Needed from 110 mm below the rail upward', 'Needed until the can has rolled past the release point', 'closed by software', 'As above']], (92, 278, 280, 122, 188))
    b1 = ul(['<b>One relay does both jobs.</b> K-R1 and K-R2 feed the rails with their working contacts and unlock the lift with their rest contacts. A bar inside links them: rest contacts cannot close while a rail contact is still closed.', '<b>Why two in series:</b> if one welds, the other still cuts, and the lift stays without power until the weld is repaired.'])
    b2 = ul(['<b>Two different proofs of “clear”:</b> one switch must be pressed, the other must not. A lost cam cannot fake both.', '<b>What software may do:</b> the zone controller, a small computer at each lift, can take the track power away through K-H. It cannot give power against the switches of the lift. That the right car stands there is proven by software only.'])
    return page('How are lift and train kept apart?', 'The rails at the lift and the motor of the lift never have power together. The relays that switch one of them on lock the other.', s,
        [box(0, 374, 960, T), box(0, 556, 466, b1), box(496, 556, 464, b2)],
        'Contacts drawn as they stand; green: has voltage. Both pictures: loading lift at A, to scale. Arms at B, 2.0 and 2.2 m, track off at B: recommended, see Decisions Required. On paper.', 1)
