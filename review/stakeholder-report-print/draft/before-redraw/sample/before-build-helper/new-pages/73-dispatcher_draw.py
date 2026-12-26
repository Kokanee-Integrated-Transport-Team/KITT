"""Draws the five dispatcher pages: new-pages/73-dispatcher.html and its copy chapters/72d-dispatcher.html.
CHANGE NUMBERS ONLY IN V, then run: python -I 73-dispatcher_draw.py
Sources: map-95/result.md, "Independent check" (before = map page without the dispatcher, after = final version; Phase 3, all 16 mixes of directions, 45 s per stop, 109/502 and 128/512 beers).
typical_30: decision of 2026-12-25 on 30 s stops, 128 beers. unsafe, rules: map-dispatch/control-program.md. To be renewed from out-2026-12-24/optimization.
P1 = Phase 1, both trains the same way against trains against each other: map-p1-opposing/notes.md, final table, and check/r2.jsonl (tab.py); 30 s stops, 512 beers per case, layout map version 42. Status of the train planner: approved on 2026-12-25, waiting to be merged."""
P1 = dict(free=((60, 47), (72, 80)), wait=((63, 68), (49, 36)), typ=((1.8, 3.0), (1.7, 1.7)), laps=((17, 19), (17, 17)), beers=512, stop=30, many_min=45)
V = dict(
    to_B=(6.8, 2.1), to_D=(14.8, 0.8), four=(22.6, 5.0),      # minutes per beer, typical (median): without, with dispatcher
    one=(11.4, 1.5),                                          # one order, both places together
    worst_one=(28.7, 4.9), worst_four=(56.3, 16.1),
    stop_s=45, typical_30=1.1, new_stop=30,                                # stop at a lift in these runs; typical time of one order with 30 s
    no_wait_one=98, no_wait_four=85, goal=95,                 # beers of 100 that never wait 3 s or more for a long train
    laps=((3.3, 3.1), (2.4, 2.3)),                            # laps per hour, freight and passenger: without, with
    to_D_no_can=5.5, warm='3 °C (5 °F) in 20 min', full_laps=(4, 93),
    unsafe=('7 of 8', 30), rules_min='1 to 2', stop_extra='12 to 15', ahead_min=10)
import io, os, shutil, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'redraw'))
from lib import *
S = 'Dispatcher'
def train(x, y, n, l, c, loco): return ''.join(R(x + i * (l + 3), y - 6, l, 12, c, r=2) for i in range(n)) + R(x + n * (l + 3), y - 6, l + 2, 12, loco, r=4)
def beer(x, y): return train(x, y, 1, 15, '#7d7dec', BLUE)
arrow = lambda x, y, c=BLUE: f'<path d="M{x} {y-6}L{x+11} {y}L{x} {y+6}z" fill="{c}"/>'
w, gap = 176, 20; X = lambda i: i * (w + gap)
pic = [R(68, 22, 40, 66, '#fff', INK, 2.5, 7) + P('M68 36H108M68 74H108', INK, 2) + T(88, 61, 'beer', 16, 1, BLUE, 'middle'),
       P('M0 60H176', '#b4b6bb', 3) + beer(4, 60) + ''.join(R(x, 54, 35, 12, '#fff', BLUE, 1.6, 4, 'stroke-dasharray="4 3"') for x in (62, 112)) + P('M12 34H146', BLUE, 1.6) + arrow(146, 34),
       P('M0 74H176M18 74L42 42H134L158 74', '#b4b6bb', 3) + train(46, 42, 4, 13, '#85878c', INK) + beer(52, 74) + P('M94 74H112', BLUE, 3) + arrow(112, 74),
       f'<circle cx="88" cy="56" r="33" fill="none" stroke="{BLUE}" stroke-width="3"/>' + P('M72 57L84 69L106 43', BLUE, 5),
       P('M88 23A33 33 0 1 1 57 45', BLUE, 3) + f'<path d="M51 51L55 35L66 46z" fill="{BLUE}"/>']
txt = [('An order arrives', 'The dispatcher picks the beer train that can deliver soonest.'), ('It looks ahead', f'It calculates how all trains will move in the next {V["ahead_min"]} minutes, approximately.'),
       ('It clears the way', 'Long trains enter a siding before the beer train comes.'), ('It checks the plan', 'No two trains may block each other. The safety rules can still refuse.'), ('It plans again', 'After every delay or refusal, and with every new order.')]
b = svg(120, ''.join(f'<g transform="translate({X(i)} 0)">{p}</g>' for i, p in enumerate(pic)))
b += ''.join(f'<div style="position:absolute;left:{X(i)}px;top:142px;width:{w}px"><div style="font-size:34px;line-height:1;color:{BLUE};font-weight:600">{i+1}</div><div style="font-size:19px;font-weight:600;margin:10px 0 6px">{h}</div>{t}</div>' for i, (h, t) in enumerate(txt))
a = page(S, 'How does it work?', 'It is a program that plans all trains together, so that the track is clear before the beer needs it.', f'<div style="position:relative;margin-top:36px">{b}</div>',
    ('Siding: a second track beside the main track, where one train waits while another passes.', 'The two long trains (freight and passenger) take turns: one runs a lap while the other rests in a siding.', 'Simulated for Phase 3. Not used on real track yet.'))
k = 24; o = T(300, 18, 'Without dispatcher', 17, 1, GR) + T(470, 18, 'With dispatcher', 17, 1, BLUE) + T(300, 42, 'Minutes from the order until the can is delivered, typical', 16, 0, GR)
for i, (n, s, (p, q)) in enumerate((('One order', 'to the wellness room', V['to_B']), ('One order', 'to the offices', V['to_D']), ('Four orders at once', 'to both places', V['four']))):
    y = 62 + i * 82; o += T(282, y + 23, n, 18, 1, INK, 'end') + T(282, y + 45, s, 17, 0, INK, 'end') + R(300, y, p * k, 27, '#b4b8c4') + R(300, y + 29, q * k, 27, BLUE) + T(309 + p * k, y + 20, f'{p}', 18) + T(309 + q * k, y + 49, f'{q}', 18, 1, BLUE)
L = V['laps']
a += page(S, 'How much faster is the beer?', f'A typical beer reaches the wellness room in {V["to_B"][1]} min instead of {V["to_B"][0]}, and the offices in {V["to_D"][1]} instead of {V["to_D"][0]}.', svg(310, o) +
    f'<ul style="margin-top:22px"><li><b>Longest time:</b> {V["worst_one"][1]} min for a single beer, {V["worst_four"][1]} min for four ordered at once.</li>'
    f'<li><b>Never held up by a long train:</b> {V["no_wait_one"]} of 100 single beers (goal: {V["goal"]}), but only {V["no_wait_four"]} of 100 if four are ordered at once.</li>'
    f'<li><b>Real times will be longer:</b> stopping exactly at a lift adds {V["stop_extra"]} s per stop, and today&rsquo;s right-of-way rules add {V["rules_min"]} min per beer or more.</li></ul>',
    (f'Simulated, Phase 3, {V["stop_s"]} s per stop at a lift, a loaded train waiting at the offices. To be repeated with the {V["new_stop"]} s now assumed.',
     f'The price: each long train runs approximately {L[1][0]} laps per hour, not {L[0][0]}. Right-of-way rules: see Decisions Required.'))
# Phase 1, trains against each other
o = P('M40 60H300A34 34 0 0 1 334 94V256A34 34 0 0 1 300 290H74A34 34 0 0 1 40 256V94A34 34 0 0 1 74 60', '#b4b6bb', 4) + P('M110 60L134 98H226L250 60', '#b4b6bb', 4)
o = o.replace('M40 60H300', 'M74 60H300')
o += P('M264 60H300A34 34 0 0 1 334 94V200', BLUE, 7) + train(140, 60, 1, 24, '#7d7dec', BLUE) + '<g transform="translate(360 0) scale(-1 1)">' + train(136, 98, 4, 14, '#85878c', INK) + '</g>'
o += R(168, 14, 24, 24, '#fff', INK, 1.6, 3) + T(180, 32, 'A', 17, 1, INK, 'middle') + R(352, 168, 24, 24, '#fff', INK, 1.6, 3) + T(364, 186, 'B', 17, 1, INK, 'middle') + f'<circle cx="334" cy="180" r="6" fill="{BLUE}"/>'
o += T(180, 128, 'freight train passes', 17, 0, GR, 'middle') + T(180, 176, 'Blue: for one train', 17, 1, BLUE, 'middle') + T(180, 198, 'at a time', 17, 1, BLUE, 'middle')
o += P('M122 312H212', GR, 2.4) + f'<path d="M224 312l-13 -6v12z" fill="{GR}"/>' + T(166, 338, 'freight train: lap after lap', 17, 0, GR, 'middle')
o += P('M300 104V150', BLUE, 2.4) + f'<path d="M300 162l-6 -13h12zM300 92l-6 13h12z" fill="{BLUE}"/>'
two = lambda q, u='': f'{q[0]} and {q[1]}{u}'
b = f'<div style="display:flex;gap:34px;margin-top:22px"><div style="width:390px">{svg(350, o, 390)}</div><div style="width:536px">' + table(['', 'Same way round', 'Against each other'], [
    ('Beers of 100 that never wait for the freight train', two(P1['free'][0]), '<b>' + two(P1['free'][1]) + '</b>'), ('Longest wait', two(P1['wait'][0], ' s'), '<b>' + two(P1['wait'][1], ' s') + '</b>'),
    ('Beer delivery time, typical', two(P1['typ'][0], ' min'), '<b>' + two(P1['typ'][1], ' min') + '</b>'), ('Laps of the freight train, per hour', two(P1['laps'][0]), '<b>' + two(P1['laps'][1]) + '</b>')], [230, 146, 160]) + '</div></div>'
b += '<ul style="margin-top:14px"><li><b>They pass only at A.</b> From there to B and back, the track belongs to one train at a time.</li><li><b>Needed on the real layout:</b> one train is turned by hand first, and the beer locomotive passes a reversing test.</li><li><b>20 orders at once:</b> the freight train stands until nearly all are delivered, up to ' + str(P1['many_min']) + ' min in the simulation.</li></ul>'
a += page(S, 'Can the trains run against each other in Phase 1?', 'Yes. The freight train runs laps without resting, while BEER-01 goes from A to B and backs up.', b,
    (f'Simulated on the layout as drawn: {P1["beers"]} beers per value, {P1["stop"]} s per stop, single orders. First value: BEER-01 clockwise; second: the other way.',
     'Not included: exact stopping, right-of-way rules, and the longer lift cycle when the train already stands at A (approximately 44 to 57 s, calculated).'))
B = [('Dispatcher', ['plans all trains', 'ahead'], ['approved, being added', 'to the main program'], BLUE), ('Right-of-way rules', ['may this train', 'go now?'], ['written, changes', 'proposed'], RED), ('Command check', ['is this command', 'allowed?'], ['written'], RED), ('Command station', ['powers the rails,', 'drives the trains'], ['replacement not', 'installed'], GR)]
o = ''
for i, (h, t, s, c) in enumerate(B):
    x = i * 254; o += R(x, 20, 198, 118, '#fff', c, 2.2, 6) + T(x + 99, 54, h, 19, 1, INK, 'middle') + ''.join(T(x + 99, 84 + 22 * j, l, 17, 0, INK, 'middle') for j, l in enumerate(t)) + ''.join(T(x + 99, 194 + 22 * j, l, 17, 0, GR, 'middle') for j, l in enumerate(s))
    if i < 3: o += P(f'M{x+204} 79H{x+238}', GR, 2.5) + arrow(x + 238, 79, GR)
o += T(0, 169, 'Today', 16, 1, GR) + P('M0 176H960', LINE, 1) + T(353, 8, 'can refuse', 17, 1, RED, 'middle') + T(607, 8, 'can refuse', 17, 1, RED, 'middle')
a += page(S, 'Who has the last word?', 'The safety rules, not the dispatcher. If they refuse, the train waits and a new plan is made.', '<div style="margin-top:22px">' + svg(225, o) + '</div><ul style="margin-top:34px"><li><b>Always first:</b> the emergency stop, then an operator who drives by hand.</li><li><b>Unknown means occupied:</b> no train is sent into track that is not proven clear.</li><li><b>A detector reports something that no train explains:</b> all trains stop.</li></ul>',
    ('Dispatcher: in the main program it is called the train planner. It is approved as a dry run only.', 'Dry run: a program prints its decisions and sends nothing to a train. Today the four parts are not connected.'))
a += page(S, 'What is needed before real use?', 'Three things must be fitted or measured, first on the test table.', table(['Needed', 'Why'], [
    ('An automatic stop at the end of every track section', f'Without it, {V["unsafe"][0]} simulated runs became unsafe when the trains ran {V["unsafe"][1]} % faster or slower than planned'),
    ('A train detector in every section, and a light beam and position switches at every turnout', 'The dispatcher must know where each train is and how each turnout stands'),
    ('The length and the real speed of every train', 'The plan is calculated from them')], [420, 540]),
    ('For the owners: the right-of-way rules, a loaded train that waits at the offices, the beer car ahead of its locomotive, and the number of laps.', 'See Decisions Required. Simulated only; nothing has been tried on real track.'))
io.open(os.path.join(D, '73-dispatcher.html'), 'w', encoding='utf-8', newline='\n').write(a); shutil.copy2(os.path.join(D, '73-dispatcher.html'), os.path.join(D, '..', 'chapters', '72d-dispatcher.html')); print('5 pages')
