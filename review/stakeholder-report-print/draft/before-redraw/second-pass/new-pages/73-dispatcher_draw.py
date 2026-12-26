"""Draws the four dispatcher pages: new-pages/73-dispatcher.html and its copy chapters/72d-dispatcher.html.
CHANGE NUMBERS ONLY IN V, then run: python -I 73-dispatcher_draw.py
Sources: map-95/result.md, "Independent check" (before = map page without the dispatcher, after = final version; Phase 3, all 16 mixes of directions, 45 s per stop, 109/502 and 128/512 beers).
typical_30: decision of 2026-12-25 on 30 s stops, 128 beers. unsafe, rules: map-dispatch/control-program.md. To be renewed from out-2026-12-24/optimization."""
V = dict(
    to_B=(6.8, 2.1), to_D=(14.8, 0.8), four=(22.6, 5.0),      # minutes per beer, typical (median): without, with dispatcher
    one=(11.4, 1.5),                                          # one order, both places together
    worst_one=(28.7, 4.9), worst_four=(56.3, 16.1),
    stop_s=45, typical_30=1.1,                                # stop at a lift in these runs; typical time of one order with 30 s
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
a = page(S, 'How does it work?', 'It plans all trains together, so that the track is clear before the beer needs it.', f'<div style="position:relative;margin-top:36px">{b}</div>',
    ('Siding: a second track beside the main track, where one train waits while another passes.', 'The two long trains take turns: one runs a lap while the other rests in a siding.', 'Simulated for Phase 3. Not used on real track yet.'))
k = 24; o = T(300, 18, 'Without dispatcher', 17, 1, GR) + T(470, 18, 'With dispatcher', 17, 1, BLUE) + T(300, 42, 'Minutes from the order until the can is delivered, typical', 16, 0, GR)
for i, (n, s, (p, q)) in enumerate((('One order', 'to the wellness room', V['to_B']), ('One order', 'to the offices', V['to_D']), ('Four orders at once', 'to both places', V['four']))):
    y = 62 + i * 82; o += T(282, y + 23, n, 18, 1, INK, 'end') + T(282, y + 45, s, 17, 0, INK, 'end') + R(300, y, p * k, 27, '#b4b8c4') + R(300, y + 29, q * k, 27, BLUE) + T(309 + p * k, y + 20, f'{p}', 18) + T(309 + q * k, y + 49, f'{q}', 18, 1, BLUE)
L = V['laps']
a += page(S, 'How much faster is the beer?', f'One order typically takes {V["one"][1]} min in place of {V["one"][0]}, over both places.', svg(310, o) +
    f'<ul style="margin-top:22px"><li><b>Longest time:</b> {V["worst_one"][1]} min in place of {V["worst_one"][0]} for one order, {V["worst_four"][1]} in place of {V["worst_four"][0]} for four at once.</li>'
    f'<li><b>Waiting for a long train:</b> {V["no_wait_one"]} of 100 single beers never do; the goal is {V["goal"]}. With four orders at once it is {V["no_wait_four"]}, so the goal is not reached.</li>'
    f'<li><b>The price:</b> each long train runs approximately {L[1][0]} laps per hour, not {L[0][0]}.</li></ul>',
    (f'Simulated, Phase 3, {V["stop_s"]} s per stop at a lift, a loaded train waiting at the offices. With the 30 s now assumed, one order typically takes {V["typical_30"]} min.',
     f'Not included: stopping exactly at the lift, {V["stop_extra"]} s per stop, and today&rsquo;s right-of-way rules, {V["rules_min"]} min per beer.'))
B = [('Dispatcher', ['plans all trains', 'ahead'], ['written, earlier', 'version'], BLUE), ('Right-of-way rules', ['may this train', 'go now?'], ['written, changes', 'proposed'], RED), ('Command check', ['is this command', 'allowed?'], ['written'], RED), ('Command station', ['powers the rails,', 'drives the trains'], ['replacement not', 'installed'], GR)]
o = ''
for i, (h, t, s, c) in enumerate(B):
    x = i * 254; o += R(x, 20, 198, 118, '#fff', c, 2.2, 6) + T(x + 99, 54, h, 19, 1, INK, 'middle') + ''.join(T(x + 99, 84 + 22 * j, l, 17, 0, INK, 'middle') for j, l in enumerate(t)) + ''.join(T(x + 99, 194 + 22 * j, l, 17, 0, GR, 'middle') for j, l in enumerate(s))
    if i < 3: o += P(f'M{x+204} 79H{x+238}', GR, 2.5) + arrow(x + 238, 79, GR)
o += T(0, 169, 'Today', 16, 1, GR) + P('M0 176H960', LINE, 1) + T(353, 8, 'can refuse', 17, 1, RED, 'middle') + T(607, 8, 'can refuse', 17, 1, RED, 'middle')
a += page(S, 'Who has the last word?', 'The safety rules, not the dispatcher. If they refuse, the train waits and a new plan is made.', '<div style="margin-top:22px">' + svg(225, o) + '</div><ul style="margin-top:34px"><li><b>Before any plan:</b> the emergency stop, and an operator who drives by hand.</li><li><b>Unknown means occupied:</b> no train is sent into track that is not proven clear.</li><li><b>Unexplained detection:</b> all trains stop.</li></ul>',
    ('Today the four parts are not connected. The programs run as a dry run: they print their decisions and send nothing to a train.',))
a += page(S, 'What is needed before real use?', 'Three things must be fitted or measured, and the owners have four decisions to make.', table(['To be fitted or measured', 'Why'], [
    ('Automatic stop at the end of every track section', f'Without it, {V["unsafe"][0]} simulated runs became unsafe at a speed error of {V["unsafe"][1]} %'),
    ('Detector in every section; light beam and position report at every turnout', 'The dispatcher must know where each train is and how each turnout stands'),
    ('Train lengths and speeds', 'The plan is calculated from them')], [390, 570]) + '<div style="height:20px"></div>' + table(['To be decided by the owners', 'Effect'], [
    ('May a loaded train wait at the offices?', f'{V["to_D"][1]} min to the offices, not {V["to_D_no_can"]}. The can warms by approximately {V["warm"]} (estimate); its way back to the fridge is not designed'),
    ('May the beer car run ahead of its locomotive, with a can?', 'Trains can leave either way. Each locomotive must first pass a reversing test'),
    ('More laps for the long trains?', f'Approximately {V["full_laps"][0]} per hour, but only {V["full_laps"][1]} of 100 single beers then never wait: below the goal of {V["goal"]}'),
    ('Change the right-of-way rules?', f'Today they cost a beer {V["rules_min"]} min')], [390, 570]), ('Simulated. Nothing has been tried on real track.',)).replace('.rq td{padding:11px 22px 11px 0', '.rq td{padding:8px 22px 8px 0')
io.open(os.path.join(D, '73-dispatcher.html'), 'w', encoding='utf-8', newline='\n').write(a); shutil.copy2(os.path.join(D, '73-dispatcher.html'), os.path.join(D, '..', 'chapters', '72d-dispatcher.html')); print('4 pages')
