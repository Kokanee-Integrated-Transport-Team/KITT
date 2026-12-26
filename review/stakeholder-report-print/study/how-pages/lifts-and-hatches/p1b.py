from kit import *
def make():
    s = S(); t = s.t
    def nm(x, y, a, b='', c=INK):
        t(x, y - 15, a, 12.2, c, 600, 'middle'); 
        if b: t(x, y + 19, b, 12, GR, 400, 'middle')
    t(0, 62, 'Clear lines at A, all contacts, drawn without power', 13.5, INK, 600)
    X0 = 52; y1, y2 = 104, 200
    t(0, y1 + 4, '12 V'); s.fuse(X0 + 6, y1); t(X0 + 6, y1 - 15, '0.25 A', 12, GR, 400, 'middle'); s.l(30, y1, X0 - 4, y1, BL, 1.5); s.dot(X0 + 28, y1); s.l(X0 + 16, y1, X0 + 28, y1, BL, 1.5); s.p(f'M{X0+28} {y1}V{y2}', BL, 1.5)
    X = dict(T=118, SR=184, SW=272, ARM=384, TMR=478, RT=566, KH=654, CO=742)
    for i, y in ((1, y1), (2, y2)):
        els = [('ct', X['T'], dict(on=0)), ('ct', X['SR'], dict(on=0)), ('ct', X['SW'], dict(on=i == 2)), ('ct', X['ARM'], dict(on=0)), ('ct', X['TMR'], dict(on=1))]
        if i == 2: els.append(('ct', X['RT'], dict(on=0)))
        els += [('ct', X['KH'], dict(on=0)), ('coil', X['CO'])]
        s.row(y, X0 + 28, 800, els); s.zero(800, y)
        nm(X['T'], y, f'T{i}', 'test'); nm(X['SR'], y, f'SR-{i+2}', 'stop'); nm(X['ARM'], y, f'arm {i} up', 'over 75°'); nm(X['TMR'], y, 'timer', 'opens at 47 s'); nm(X['KH'], y, 'K-H', f'pole {i}'); t(X['CO'], y - 17, f'K-R{i}', 12.2, INK, 600, 'middle')
        # diode and zener across the coil
        s.p(f'M{X["CO"]-22} {y}V{y+27}H{X["CO"]+24}V{y}', BL, 1.2); s.dio(X['CO'] - 9, y + 27); s.dio(X['CO'] + 11, y + 27); s.dot(X['CO'] - 22, y); s.dot(X['CO'] + 24, y); t(X['CO'], y + 46, 'diode, 15 V zener', 12, GR, 400, 'middle')
        # read-back taps
        for xx, nme, pin in ((328, f'S{i}', ('D28', 'D30')[i-1]), (431, f'U{i}', ('D41', 'D42')[i-1])):
            s.dot(xx, y); s.ar(xx, y + 2, xx, y + 40, BL, 1.2); t(xx - 4, y + 33, nme, 12, BL, 600, 'end'); t(xx, y + 53, 'pin ' + pin, 12, GR, 400, 'middle')
    s.p(f'M{X["SW"]-28} {y1}V{y1+30}H{X["SW"]-14.4}M{X["SW"]+14.4} {y1+30}H{X["SW"]+28}V{y1}', BL, 1.5); s.ct(X['SW'], y1 + 30, 0); s.dot(X['SW'] - 28, y1); s.dot(X['SW'] + 28, y1)
    t(X['SW'], y1 - 15, 'bottom', 12.2, INK, 600, 'middle'); t(X['SW'], y1 + 48, 'waiting', 12.2, INK, 600, 'middle'); nm(X['SW'], y2, 'lower stop', 'not pressed'); nm(X['RT'], y2, 'points', 'set and locked')
    s.tt(824, 82, ['At the unloader B', 'same lines, with', 'relay K-C1 (left plate) in', 'place of bottom, waiting;', 'relay K-C2 (right plate) in', 'place of lower stop;', 'no timer, no points.', 'Proposed at B: one', 'guard relay beside', 'each coil, 30 mA.'], 12.2)
    A = '<h2>The six contacts of each rail relay</h2>' + table(['G7SA-3A3B', 'K-R1 and K-R2, always in series', 'Carries'], [
        ['Working 1, 2', 'both rails of the section, one contact per rail', '15 V, trip 2 or 3 A; limit 6 A at 30 V DC'],
        ['Working 3', 'yellow lamps of the signal: “proceed” only with the track on', '5 V, under 20 mA'],
        ['Rest 1', '“track off” to the lift; first contact of its permission', '24 V, 46 mA'],
        ['Rest 2', 'report to the zone controller, each relay by its own wire', '5 V, 0.5 mA; pins D31, D4'],
        ['Rest 3', 'supply of the barrier arms: they move only over dead track', '12 V, 2 servos']], (82, 246, 142))
    B = '<h2>When the hold relay K-H switches</h2>' + table(['', 'Condition'], [
        ['Closes', 'only on the order RELEASE, sent after speed 0, and only if S1, S2, U1, U2 are lit, both rail relays are at rest, no fault stands; at A also: beam “opening” clear, timer at zero'],
        ['Opens in 20 ms, stays open', 'on the order HOLD; S or U dark; a rail relay lets go without an order; at A beam “opening” dark for 50 ms; no track voltage for 250 ms; any fault; every start'],
        ['Unchanged', 'by RESET. A stop, a power cut or a plate that springs open again therefore never starts a waiting train. The cut is by wire; “stays off” is software: a second latch by wire is recommended']], (78, 392))
    C = '<h2>Calculation</h2>' + table(['Quantity', 'Sum', 'Limit'], [
        ['Current at A', 'K-R1, K-R2 2 x 41.7 + timer 30 + arm relay 30 = 144 mA', 'fuse 250 mA'],
        ['Current at B', '2 x 41.7 + arm relay 30 + guard relays 2 x 30 = 174 mA', 'fuse 250 mA'],
        ['Read-back', '12 V x 10 / (22 + 10) kΩ = 3.75 V, 0.38 mA', 'on: 3.0 V (0.6 x 5 V)'],
        ['Cut of a coil', '12 + 15 + 0.7 = 27.7 V across T1 for a few ms', 'photorelay 40 V'],
        ['Track dead', 'K-H 20 ms, K-R 10 ms, with zener 50 ms at most: 70 ms', 'checked after 250 ms']], (82, 258, 130))
    E = '<h2>Failure analysis of the track side</h2>' + table(['Fault', 'Effect', 'Found'], [
        ['K-R1, K-R2 or K-H welded', 'other relay cuts; rest 1 open, lift dead', 'at every HOLD'],
        ['A clear switch stuck closed', 'other line still cuts', 'S not dark in the visit'],
        ['Lines 1 and 2 touch', 'one switch would feed both relays', 'T1, T2 one by one'],
        ['Both switches displaced', '<i>K-H alone keeps the track off</i>', 'step count, 2 mm notice, 4 mm fault'],
        ['Zone controller frozen or off', 'its 5 V relay drops: K-H opens, car-in-place opens', '250 ms'],
        ['“Track off” wires shorted', 'lift could start; its first 10 mm cut the track', 'lit while track on']], (150, 200, 120))
    return page('How are lift and train kept apart? In detail', 'Two lines of contacts feed two relays. Every contact in them must be closed for the track to be on; every one is read back.', s,
        [box(0, 270, 470, A), box(490, 270, 470, B), box(0, 437, 470, C), box(490, 437, 470, E)],
        'SR-3, SR-4: contacts of the safety relay of the stop button, not selected. T1, T2: photorelays TLP241A (40 V, 2 A). K-H: Omron G2R-2, 5 V. S and U: taps through 22 kΩ, 10 kΩ. Relay values: Omron sheet J120. Pull-in from 9.0 V (75 %). The timer opens between 44.5 and 49.5 s; its new gate is not drawn yet. On paper, nothing measured.')
