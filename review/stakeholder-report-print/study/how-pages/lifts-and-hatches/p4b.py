from kit import *
def make():
    s = S(); t = s.t
    t(0, 62, 'Contacts during one can', 13.5, INK, 600)
    x0, k = 170, 17.2; X = lambda v: x0 + v*k; y0 = 92; dy = 21
    for v in range(0, 29, 4): s.l(X(v), 74, X(v), y0 + 7.6*dy, LG, 1); t(X(v), 72, f'{v}' + (' s' if v == 28 else ''), 12, GR, 400, 'middle')
    rows = [('Track at B, voltage', [(0, .6, GN), (27.5, 28.4, GN)]), ('Track off, both relays at rest', [(.75, 27, BL)]), ('Car in place, CS', [(1.7, 26.2, BL)]), ('Wall lift top and empty, 1 and 2', [(0, 12, BL)]),
            ('Release point REL', [(9.7, 20.3, BL)]), ('Both plates open, K-C1, K-C2', [(0, 2.1, BL), (22, 28.4, BL)]), ('Motor supply, K-P', [(0, 20.3, AM), (22, 28.4, AM)])]
    for i, (n, B) in enumerate(rows):
        y = y0 + i*dy; t(0, y + 4, n, 12.2)
        s.l(X(0), y + 6, X(28.4), y + 6, LG, 1)
        for a, b, c in B: s.r(X(a), y - 6, (b - a)*k, 12, c, 'none')
    for v, a in ((2, 1), (10, 2), (20, 3), (26, 4)): s.l(X(v), y0 - 8, X(v), y0 + 6.6*dy, INK, 1, '3 3')
    y = y0 + 7*dy + 16
    for a, b, q in ((0, 2, 'prove'), (2, 10, 'plates close and lift'), (10, 20, 'can rolls, arrival proven'), (20, 26, 'spring opens'), (26, 28.4, 'ends')): t(X((a + b)/2), y, q, 12, GR, 400, 'middle')
    # circuits right
    ox = 690; t(ox, 62, 'The proofs come from two sides', 13.5, INK, 600)
    def nm(x, y, a, b=''): t(x, y - 14, a, 12.2, INK, 600, 'middle'); t(x, y + 17, b, 12, GR, 400, 'middle')
    for i, (y, a, b, c) in enumerate(((100, 'top, switch A', 'lever: empty', 'K-E1'), (146, 'beam: empty', 'top, switch B', 'K-E2'))):
        s.row(y, ox, 944, [('ct', ox + 50), ('ct', ox + 136), ('coil', ox + 218)]); s.zero(944, y); nm(ox + 50, y, a); nm(ox + 136, y, b); t(ox + 218, y - 15, c, 12.2, INK, 600, 'middle')
    t(ox, 170, 'supply: 24 V of the wall lift; own wire each', 12, GR)
    for y, a, c in ((204, 'left plate open', 'K-C1'), (250, 'right plate open', 'K-C2')):
        s.row(y, ox, 944, [('ct', ox + 50), ('coil', ox + 218)]); s.zero(944, y); nm(ox + 50, y, a); t(ox + 218, y - 15, c, 12.2, INK, 600, 'middle')
    t(ox, 274, 'supply: 24 V of the unloader; own wire each', 12, GR)
    A = '<h2>Is the way of the train clear in time if the plates start by mistake?</h2>' + table(['Part of the sum', 'Left', 'Right'], [
        ['Free beside the space for trains, plates open (design files)', '8.6 mm', '11.9 mm'],
        ['Travel until the “open” switch lets go, limit', '2.0 mm', '2.0 mm'],
        ['Run-on: 0.1 s for relays and motor, at 30 mm/s', '3.0 mm', '3.0 mm'],
        ['<b>Left over</b>; the design asks for 5 mm before the start', '<b>3.6 mm</b>', '<b>6.9 mm</b>']], (356, 60, 54))
    B = '<h2>Contacts and relays</h2>' + table(['Relay', 'Type, coil', 'Its contacts lead to'], [
        ['K-C1, K-C2', 'G7SA-3A1B, 24 V, 15 mA', 'clear lines 1, 2; permission of the unloader; permission of the wall lift; rest: report “plate open”'],
        ['K-E1, K-E2', 'G7SA-2A2B, 24 V, 15 mA', 'way 2; rest contacts prove at the zone controller that they let go'],
        ['K-P, K-RUN', 'G7SA-2A2B, 3A1B', 'motor supply 24 V, 1.0 A; watch each other, see the loading lift'],
        ['Couplers', 'light, 4 mA each', 'zone controller sees track off, car in place, REL as received here']], (84, 146, 240))
    F = '<h2>Failure analysis</h2>' + table(['Fault', 'What happens', 'Found'], [
        ['One “plate open” switch stuck', 'the other relay cuts the track and way 1', 'clear lines 1 and 2 differ'],
        ['Both wires to “empty” touch', 'one proof is left', 'one of the two is dropped on purpose with every can'],
        ['REL stuck closed', '<i>plates could close without car and lift proof</i>', 'lit while the plates are open: no order given'],
        ['REL wire broken', 'permission ends as the can lands; spring opens', 'never lit in the visit'],
        ['Spring broken', 'plate stays in the way: rails stay dead', 'not open after 3 s'],
        ['Can jammed', 'no arrival from lever and beam: train held', 'at once'],
        ['Can fallen on the track', '<i>not seen for certain; car empty, but no arrival: train held</i>', 'catch tray to be designed'],
        ['24 V lost', 'spring opens; relays drop, rails dead until RELEASE', 'board silent']], (136, 206, 128))
    b = ul(['<b>Open: the release point.</b> The can tips at 27.2 mm, the plates end at 29.5 mm. The switch REL must close inside these 2.3 mm or before. Test first without it: if the can always rolls on when way 2 opens as it lands, REL is left out and the lock becomes simpler.', '<b>Test:</b> start the plates from “open” at full speed, each side alone, and measure what is left. Then 1,000 full cycles with a can and the time of every return.'])
    return page('How does the unloader at B stay clear of the train? In detail', 'Every proof needs two contacts from two parts. The motor loses its supply before a plate reaches the space for trains.', s,
        [box(0, 278, 470, A), box(0, 394, 470, B), box(0, 552, 470, b), box(490, 290, 470, F)],
        'Times are allowances, drawn from the car standing at its mark; none measured. Space for trains: 45 x 80 mm, to be measured. 30 mm/s: allowance; the present bench program closes at 20 mm/s. Springs, magnets in the plates (slip at 12 N, estimate) and switches are not selected. On paper, not tested.')
