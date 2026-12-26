from kit import *
def make():
    s = S(); t = s.t
    k = .392; cx = 480
    def strip(y, nm, cut, arm, rows, guard=0):
        X = lambda v: cx + v*k
        t(0, y - 58, nm, 13.5, INK, 600)
        s.r(0, y, 960, 3, GN); s.r(X(-cut), y - 1, 2*cut*k, 5, '#fff', RD, 1.4)
        for a in (-1, 1):
            s.l(X(a*cut), y - 12, X(a*cut), y + 12, INK, 1.6)
            s.l(X(a*arm), y + 3, X(a*arm), y - 34, INK, 2); s.r(X(a*arm) - 5, y - 30, 10, 26, 'url(#hr)', RD, .8)
            if guard: s.c(X(a*guard), y - 9, 4.2, '#fff', RD, 1.5); s.c(X(a*guard), y - 9, 1.4, RD, RD, 0)
        return X
    def loco(x, y, L, f=LG, w=1.1): s.r(x, y - 21, L*k, 19, f, INK, w, 2); [s.c(x + L*k*q, y - 2.5, 2.6, INK, INK, 0) for q in (.14, .26, .74, .86)]
    def car(x, y, L, can=1):
        s.r(x, y - 8, L*k, 3.5, LG, INK, 1); [s.c(x + L*k*q, y - 2.5, 2.2, INK, INK, 0) for q in (.12, .22, .78, .88)]
        if can: s.r(x + L*k/2 - 24, y - 33, 48, 25, AM, AMD, 1.1, 3)
    # A
    y = 136; X = strip(y, 'Loading lift at A: 2.0 m of track off, 1.0 m on each side', 1000, 450, None)
    s.r(X(-95), y - 46, 190*k, 52, '#fff', GR, 1.2, 0, '4 3'); t(cx, y - 51, 'way of the lift, 190 mm', 12.2, INK, 400, 'middle')
    nose = -490; loco(X(nose - 241), y, 241); car(X(nose - 241 - 225), y, 225, 0)
    s.lead(X(nose - 190) + 0, y - 40, X(nose - 190), y - 4, RD); t(X(nose - 190) - 6, y - 43, 'last wheel that takes current', 12.2, RD, 400, 'middle')
    s.dim(X(-1000), y + 24, X(0), y + 24, '1000', None, y + 20); s.dim(X(0), y + 24, X(450), y + 24, '450', None, y + 20); s.dim(X(450), y + 24, X(1000), y + 24, '550: track off ahead of the arm', None, y + 20)
    for q in (-1000, 0, 450, 1000): s.l(X(q), y + 6, X(q), y + 30, GR, .8)
    t(X(-1000) - 8, y + 24, 'cut in both rails', 12.2, INK, 400, 'end'); t(X(455) + 8, y - 24, 'barrier arm', 12.2); t(X(1000) + 8, y - 10, 'track on', 12.2, GN, 600); t(3, y - 10, 'track on', 12.2, GN, 600)
    # B
    y = 262; X = strip(y, 'Unloader at B: 2.2 m of track off, 1.1 m on each side', 1100, 480, None, 900)
    s.r(X(-122), y - 46, 244*k, 52, '#fff', GR, 1.2, 0, '4 3'); t(cx, y - 51, 'way of the unloader, 245 mm', 12.2, INK, 400, 'middle')
    s.dim(X(-900), y + 24, X(0), y + 24, '900', None, y + 20); s.dim(X(0), y + 24, X(480), y + 24, '480', None, y + 20); s.dim(X(480), y + 24, X(1100), y + 24, '620: track off ahead of the arm', None, y + 20)
    for q in (-900, 0, 480, 1100): s.l(X(q), y + 6, X(q), y + 30, GR, .8)
    s.lead(X(-900), y - 34, X(-900), y - 13, RD); t(X(-900) - 5, y - 39, 'guard beam (proposed): cuts all track', 12.2, RD, 400, 'middle')
    loco(X(-835), y, 241, '#fff'); car(X(-835 - 226), y, 225, 0) if 0 else None
    T = table(['Train on its way in', 'Last wheel behind the front', 'Runs on', 'Reserve', 'Track off needed', 'A, before the arm: 550 mm', 'B, before the arm: 620 mm'], [
        ['Beer train, locomotive in front', '190', '50', '100', '<b>340 mm</b> (13 in)', 'stops 310 mm before it', 'stops 380 mm before it'],
        ['Beer train, car in front', '450, whole train', '50', '100', '<b>600 mm</b> (24 in)', 'stops 50 mm before it, half of the reserve', 'stops 120 mm before it'],
        ['Freight, both locomotives in front', '410', '50', '100', '<b>560 mm</b> (22 in)', 'does not run here', 'stops 160 mm before it'],
        ['Freight, cars in front', '1840, 6 cars', '50', '100', '<i>1990 mm</i> (78 in)', '<i>not stopped</i>', '<i>not stopped by dead track; guard beam</i>']], (176, 118, 62, 62, 122, 200, 220))
    b1 = ul(['<b>How dead track stops a train:</b> a locomotive takes its current from the rails through its wheels. The motor stops once the <b>last</b> of these wheels has passed the cut; until then it bridges the cut. The worm gear then locks the wheels.', '<b>Cars push on:</b> a car has no motor to switch off. With the cars in front, the locomotive goes dead only after the whole train has passed the cut.'])
    b2 = ul(['<b>Speed:</b> 103 mm/s (4 in/s) near a lift, kept by software. At 154 mm/s, 4 % of the simulated beer trains with the car in front reach the lift at A.', '<b>Locomotives with stored power</b> (a capacitor that bridges dirty rails for 3 s) run 310 mm instead of 50 mm. They stay barred until their run-on is measured. <b>The dead track must be level:</b> on 1 in 100 a loose car does not stop by itself.'])
    return page('How does dead track stop a train before the lift?', 'By length: the motor of a locomotive has to die, and the train come to rest, before its front reaches the barrier arm.', s,
        [box(0, 306, 960, T), box(0, 473, 466, b1), box(496, 473, 464, b2)],
        'To scale, mm from the centre of the lift; red outline: track off, green: track on. Both sides are equal, trains run either way. Lengths of trains and run-on are estimates of the design; nothing is measured. 2.0 and 2.2 m, guard beams: recommended, see Decisions Required. Whether 2.0 and 2.2 m fit between the walls: 5.6 m needed, 5.9 m read from the plan.', 1)
