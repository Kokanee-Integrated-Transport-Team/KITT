# pair 1: from the route and the sensors to the aspect
from kit import *
def rail(s, d, c='#7d8088', w=5): s.p(d, c, w)
def a():
    s = D(960, 248); y, ys = 92, 140
    s.r(388, y - 14, 140, 28, '#eef0f4', 'none', 0, 3); rail(s, f'M0 {y}H960'); rail(s, f'M400 {y}C450 {y} 470 {ys} 530 {ys}H960')
    for x in (300, 610, 900): s.l(x, y - 9, x, y + 9, '#fff', 3)
    s.l(610, ys - 9, 610, ys + 9, '#fff', 3)
    # signals
    mast(s, 340, 8, ['g', 'r'], pole=0); s.l(340, 84, 340, 90, GR, 1); s.t(324, 22, 'Entry signal', 13, INK, 600, 'end'); s.t(324, 37, 'reads: go, main track', 12, INK, 400, 'end'); s.t(324, 51, '(Clear, rule 405)', 12, GR, 400, 'end')
    mast(s, 868, 12, ['g'], pole=2, plate=1); s.t(852, 26, 'next signal', 13, INK, 600, 'end'); s.t(852, 41, 'shows go as well', 12, INK, 400, 'end')
    s.ar(150, y - 14, 214, y - 14, INK, 1.8); s.t(144, y - 10, 'train', 12.5, INK, 400, 'end')
    # numbered proofs
    P = [(560, 122, 5), (452, 78, 2), (412, 78, 3), (560, 78, 3), (560, 164, 3), (740, 78, 4), (200, 106, 5), (892, 52, 6)]
    for x in (404, 548): s.l(x, y - 12, x, y + 12, RD, 1.6, '3 2')
    s.l(548, ys - 12, 548, ys + 12, RD, 1.6, '3 2')
    s.n(444, 74, 2); s.lead(444, 83, 436, 96, INK); s.n(404, 70, 3); s.n(566, 74, 3); s.n(566, 126, 3); s.n(736, 74, 4); s.n(200, 112, 5); s.n(892, 26, 6)
    s.t(750, 78, 'block ahead: clear', 12.5); s.t(214, 116, 'rails live', 12.5); s.t(700, ys - 9, 'siding', 12, GR); s.t(700, y + 19, 'main track', 12, GR)
    # chain
    yb = 168; h = 58; X = [(0, 150, ['Huts', 'switches, beams,', 'detectors, rails']), (206, 172, ['Main computer', 'turns reports into proofs', 'that expire by themselves']), (434, 178, ['Command station', 'locks the route, chooses the', 'aspect, repeats it every 0.5 s']), (668, 176, ['Hut at the signal', 'checks with its own sensors,', 'can only lower it to Stop']), (892, 68, ['Lights', 'exactly one', 'per head'])]
    for x, w, l in X: s.box(x, yb, w - (1 if x > 800 else 0), h, l, '#fff' if x in (206, 434) else BG)
    for x1, x2, t in ((150, 206, 'data'), (378, 434, 'USB'), (612, 668, 'rails'), (844, 892, '5 V')): s.ar(x1 + 2, yb + 22, x2 - 2, yb + 22, BL, 1.6); s.t((x1 + x2)/2, yb + 15, t, 12, BL, 400, 'middle')
    s.n(452, yb + 15, 1)
    s.p(f'M756 {yb+h}V{yb+h+10}H292V{yb+h+3}', GR, 1.3, dash='5 3', ex='marker-end="url(#m6c6d6f)"'); s.l(292, yb+h+4, 292, yb+h+3, GR); s.t(524, yb + h + 14, 'report: what the signal really shows', 12, GR, 400, 'middle'); s.ar(292, yb+h+8, 292, yb+h+1, GR, 1.3)
    R = [('405', 'Clear', 'gr', 'g', '', 'goes on at normal speed', 'straight; next signal shows go'), ('411', 'Clear to Stop', 'yr', 'y', '', 'goes on, ready to stop at the next signal', 'straight; next signal at Stop, dark or unknown'),
         ('409', 'Clear to Slow', 'yy', '', '', 'goes on, slow at the next signal', 'straight; next signal leads into a siding'), ('431', 'Slow to Clear', 'rg', '', 'g', 'slow until its last car has left the turnout', 'curved; next signal shows go'),
         ('435', 'Slow to Stop', 'rY', '', 'Y', 'slow, ready to stop at the next signal', 'curved; next signal at Stop, dark, unknown or slow'), ('438', 'Take or Leave Siding', 'rR', '', 'R', 'creeps to or from a lift', 'beer train only; siding clear, barrier arm proven up'),
         ('439', 'Stop', 'rr', 'r', 'r', 'stops before the signal', 'any proof missing or too old')]
    ic = lambda l, plate=0: icon([c.lower() for c in l], next((i for i, c in enumerate(l) if c.isupper()), -1), plate) if l else '<span style="color:#6c6d6f">never shown</span>'
    T = '<table class="as"><colgroup><col style="width:92px">' + '<col style="width:124px">'*7 + '</colgroup><tr><th>Aspect, rule</th>' + ''.join(f'<th>{n}, {r}</th>' for r, n, *_ in R) + '</tr>'
    T += '<tr><td class="k">Entry signal<br><span class="gy">6 lights</span></td>' + ''.join(f'<td>{ic(x[2])}</td>' for x in R) + '</tr><tr><td class="k">Main signal<br><span class="gy">3 lights, A plate: never pass at red</span></td>' + ''.join(f'<td>{ic(x[3], 1)}</td>' for x in R) + '</tr><tr><td class="k">Siding signal<br><span class="gy">3 lights, low</span></td>' + ''.join(f'<td>{ic(x[4])}</td>' for x in R) + '</tr>'
    T += '<tr><td class="k">The train</td>' + ''.join(f'<td>{x[5]}</td>' for x in R) + '</tr><tr><td class="k">Chosen when</td>' + ''.join(f'<td>{x[6]}</td>' for x in R) + '</tr></table>'
    B_ = '<div class="c2 mt"><div>' + ul(['<b>Why two places check:</b> the command station knows the whole route, the hut sees its own turnout at once. Neither can show go alone.']) + '</div><div>' + ul(['<b>Words:</b> aspect, what the lights of one signal say together. Head, a group of three lights. Block, a stretch of track for one train at a time.']) + '</div></div>'
    return page('How Does a Signal Choose Its Lights?', 'It shows Stop until every proof 1 to 6 is there and fresh. The aspect then follows from two facts: route straight or curved, and what the next signal shows.', s.html() + T + B_,
        pair('<b>Proofs:</b> 1 route locked for this train; 2 points in position; 3 light beams clear (red); 4 detector reads clear; 5 rails live; 6 next signal. Aspects: Canadian Rail Operating Rules of January 28, 2025. Rays: flashing, 1 s on, 1 s off (proposed). Plan not to scale. Decision table written and tested as a program; the programs in command station and hut are not written.'))
def b():
    T1 = table(['', 'Needed for any aspect but Stop', 'Proof', 'Too old after'], [
        ('1', 'Route asked for', 'command station', ''), ('2', 'Every turnout of the route in position', 'both position switches agree', '2.5 s'), ('3', 'Every turnout of the route free', 'three light beams clear', '2.5 s'), ('4', 'Turnouts locked for this route', 'reservation in the command station; the hut refuses any other order', '2.5 s'),
        ('5', 'Every block up to the next signal clear', 'detector reads clear and has passed its self-test', '2.0 s'), ('6', 'Rails live', 'valid data packets, not only voltage', '1.0 s'), ('7', 'Track reserved for this train and direction', 'includes the turnout behind the next signal', '2.5 s'), ('8', 'No opposing signal off Stop', 'command station', '2.5 s'),
        ('9', 'Next signal known', 'the stricter of order and report', '2.5 s'), ('10', 'At a lift siding: beer train expected', 'only for rule 438', '2.5 s'), ('11', 'At a barrier arm: arm up, rails behind it live', 'controller of the lift place', '2.5 s')], (16, 212, None, 74))
    M = '<table class="mx"><tr><th>Next signal shows</th><th>Route straight: normal speed</th><th>Route curved: slow</th></tr><tr><td class="k">405, 409, 411</td><td>405 Clear</td><td>431 Slow to Clear</td></tr><tr><td class="k">431, 435</td><td>409 Clear to Slow; main signal 411</td><td>435 Slow to Stop *</td></tr><tr><td class="k">438, 439, dark, unknown, too old, none</td><td>411 Clear to Stop</td><td>435 Slow to Stop</td></tr></table>'
    H = table(['The hut lowers the order to Stop when', 'Limit'], [('no fresh order', '1.25 s'), ('no valid data packet from the rails', '0.25 s'), ('points moving, unknown or not fitting the speed of the order', 'every program pass, under 5 ms'), ('a beam blocked before the signal cleared', 'every program pass'), ('code unknown, or 438 at a signal without a lift siding', 'at once')], (None, 118))
    s = D(960, 184); x0, pps = 200, 330; X = lambda t: x0 + t*pps; H1 = 23
    s.t(0, 12, 'How long can a signal still show go after the proof is lost?', 13.5, INK, 600)
    for i in range(0, 15, 2): s.l(X(i/10), 22, X(i/10), 166, LG, .9); s.t(X(i/10), 180, f'{i/10:.1f}' + (' s' if i == 14 else ''), 12, GR, 400, 'middle')
    rows = [('Points leave their position', .005, 'red', 'hut, own switches'), ('Route taken back', .037, 'red', 'one order, four copies on the rails'), ('Program in the hut stops', .104, 'dark', 'timer 0.099 s, relay 0.005 s'), ('Rails dead', .25, 'red', 'no valid packet'), ('Signal behind learns of it', .737, 'yellow', 'report 0.1 + computer 0.1 + next repeat 0.5 + packet 0.037 s: 0.11 m of travel'), ('Orders stop arriving', 1.25, 'red', 'one repeat may get lost, two in a row give Stop')]
    for i, (n, t, e, w) in enumerate(rows):
        y = 32 + i*H1; s.t(0, y + 4, n, 12.5, INK, 600); s.r(X(0), y - 5, max(2.5, t*pps), 10, '#19b85c'); s.c(X(t) + 7, y, 5.5, {'red': '#e0182d', 'dark': '#5b5d62', 'yellow': '#f0b400'}[e], '#fff', 1); s.t(X(t) + 18, y + 4, f'**{t:.2f} s**' + (' dark' if e == 'dark' else '') + ', ' + w, 12.5) if t < 1.2 else s.t(X(t) + 18, y + 4, f'**{t:.2f} s**, {w}', 12.5)
    body = f'<div class="row" style="gap:26px"><div style="width:520px"><h2>Eleven conditions, all needed at the same time</h2>{T1}</div><div style="flex:1"><h2>Choice of the aspect</h2>{M}<div class="mt"></div><h2>Second opinion in the hut</h2>{H}</div></div><div class="mt"></div>' + s.html()
    body += '<div class="c2 mt"><div>' + ul(['<b>Order on the rails:</b> one data packet of 4 bytes with the signal address and a code: 0 Stop, 1 to 29 the aspects. One packet takes at most 9.2 ms, four copies 37 ms.', '<b>Repeats:</b> only signals that show go are repeated, twice a second. Two at once use 15 % of the time on the rails; 12 signals would use 88 %.', '<b>A reading from the future</b> (more than 0.5 s ahead) counts as a clock fault: Stop.']) + '</div><div>' + ul(['<b>A train breaks the beam at its own signal:</b> the hut keeps the aspect, or each train would stop itself. The points stay locked.', '<b>Not covered:</b> the hut knows straight from slow, but not 405 from 411. A wrong code there would pass; every signal and route must be tested with the real program.', '<b>If the main computer stops,</b> its proofs expire and every signal goes to Stop.']) + '</div></div>'
    return page('How Does a Signal Choose Its Lights? In Detail', 'Eleven conditions are joined with AND in the command station, five more in the hut. A missing, old or contradictory reading always counts as not proven.', body,
        '* Rule 434 Slow to Slow needs three heads; the stricter 435 is shown. Ages: limits of the decision program. 1.25, 0.25 and 0.5 s: test track design. Times calculated, not measured; packet times from the bit lengths of the DCC standard. The decision program has 131 tests, but is written for signals with three heads and must be adapted to the lights shown here.')
