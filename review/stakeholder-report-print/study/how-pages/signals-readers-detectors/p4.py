# pair 4: reading a tag under a moving train
from kit import *
def a():
    s = D(960, 322); q = 5.7; cx, y0 = 218, 206; X = lambda u: cx + u*q; Y = lambda z: y0 - z*q
    s.t(0, 14, 'Across the track, to scale', 13.5, INK, 600)
    s.r(X(-33), Y(0), 66*q, 15*q, '#efe9dc', GR, 1); s.r(X(-24.5), Y(0), 49*q, 7*q, '#fff', GR, 1)
    s.r(X(-23.45), Y(-.3), 46.9*q, 6.5*q, '#dfe3e8', INK, 1.1, 2); s.r(X(-21.35), Y(-1.8), 42.7*q, 4*q, '#3f7d58', INK, 1); s.r(X(-20), Y(-2.2), 40*q, 3, AM, 'none', 0)
    s.r(X(-24), Y(5), 48*q, 5*q, '#d9c9a8', GR, 1); s.r(X(-15), Y(7), 30*q, 2*q, '#8d7a5c', 'none', 0)
    for u in (-9, 7.5): s.r(X(u), Y(9.54), 1.5*q, 2.54*q, INK, 'none', 0)
    s.r(X(-18), Y(27), 36*q, 7*q, '#e4e5e9', INK, 1.2, 2); s.t(X(0), Y(22.6), 'floor of a car', 12.5, INK, 400, 'middle', 0); s.r(X(-12.5), Y(20.2), 25*q, .45*q, BL, BL, 1)
    for w in (9, 16, 23): s.p(f'M{X(-w)} {Y(-1)}C{X(-w-3)} {Y(13)} {X(-w*.6)} {Y(17+w*.12)} {X(0)} {Y(17+w*.12)}S{X(w+3)} {Y(13)} {X(w)} {Y(-1)}', AMD, 1, dash='3 3')
    s.dim(X(-29), Y(-2), X(-29), Y(19.8), '', None, None); s.tt(X(-31), Y(12), ['19 to', '25 mm'], 12.5, a='end'); s.l(X(-31), Y(19.8), X(-12), Y(19.8), GR, .7)
    for (u, z), ty, h, d in (((12, 20), 78, 'Tag, 25 mm (1 in)', 'sticker with coil and chip, no battery'), ((8.2, 8.6), 122, 'Rails, ties, cork: 9.5 mm', 'they carry no part of the reader'), ((21, -2.0), 166, 'Loop antenna', 'copper track round the edge of the board'), ((14, -4), 210, 'Reader board, 43 x 40 x 4 mm', 'chip PN532, 13.56 MHz'), ((23, -5.6), 254, 'Cover, 47 x 45 x 6.5 mm', 'plastic, no metal or carbon')): s.lead(414, ty - 4, X(u), Y(z)); s.tt(420, ty, [h, d], 12.5)
    s.t(X(-31), Y(-12.5), 'shelf, with a pocket 7 mm deep', 12, GR, 400, 'start', 0)
    # along the track
    x0, k, yt = 634, 3.0, 184; s.t(650, 14, 'Along the track, at top speed', 13.5, INK, 600); s.r(650, yt, 309, 5, INK, 'none', 0); s.r(650, yt + 5, 309, 10, '#d9c9a8', 'none', 0); s.r(650, yt + 15, 309, 30, '#efe9dc', 'none', 0)
    c = 805; s.r(c - 20*k, yt + 17, 40*k, 14, '#3f7d58', INK, 1, 1); s.p(f'M{c-17.5*k} {yt+17}L{c-17.5*k} {yt-26}H{c+17.5*k}V{yt+17}', AMD, 1.2, '#fbeecb', '4 3'); s.r(650, yt, 309, 5, INK, 'none', 0)
    for i, xx in enumerate((c - 17.5*k, c + 17.5*k)): s.r(xx - 13, yt - 26, 26, 4, BL if i else '#9b9cf0', 'none', 0)
    s.r(c - 17.5*k - 60, yt - 62, 112, 34, '#eceded', GR, 1.1, 3, '4 3'); s.r(c + 17.5*k - 60, yt - 62, 112, 34, '#e4e5e9', INK, 1.3, 3)
    s.ar(c - 34, yt - 84, c + 40, yt - 84, INK, 1.8); s.t(c, yt - 92, '154 mm/s (30 mph at 1:87)', 12.5, INK, 400, 'middle')
    s.dim(c - 17.5*k, yt + 58, c + 17.5*k, yt + 58, '35 mm', None, yt + 54); s.t(c, yt + 76, 'reading zone, an assumption: to be measured', 12, INK, 400, 'middle'); s.t(c, yt + 98, '35 mm / 154 mm/s = 0.23 s to read the tag', 13.5, INK, 600, 'middle')
    T = table(['', 'What happens', 'How it works', 'Time', 'If this step fails'], [
        ('1', '<b>Field on</b>', 'The reader drives its loop with 13.56 MHz: a magnetic field that changes 13.56 million times a second. Readers of one hut take turns', 'always, in turn', 'Two fields closer than 150 mm (6 in) disturb each other'),
        ('2', '<b>Tag wakes</b>', 'The field induces a voltage in the coil of the tag, as in a transformer. That is the only supply of its chip', 'not known yet', 'Metal right behind the tag weakens the field: keep a distance, or a tag with a ferrite back'),
        ('3', '<b>Tag answers</b>', 'The chip switches a load on its coil on and off. The reader feels each step as a small change of its own field and reads bits from it', 'not known yet', 'Next attempt, as long as the tag is in the zone'),
        ('4', '<b>Number checked</b>', 'A fixed number of 4 or 7 bytes with a check sum, made with the tag and never written to. A wrong sum is thrown away', 'included above', 'No read; the next attempt follows'),
        ('5', '<b>Handed to the hut</b>', 'Request, acknowledgement and answer: 36 to 39 bytes on the reader cable', '3.4 ms', 'Hut reports the reader as faulty')], (16, 110, None, 90, 262))
    B_ = '<div class="c2 mt"><div>' + ul(['<b>Why below the track:</b> cars differ in side and roof, but every car has a floor. The distance stays within 19 to 25 mm (3/4 to 1 in), for a locomotive 13 to 17 mm.']) + '</div><div>' + ul(['<b>Margin:</b> the maker states 50 to 70 mm (2 to 2 3/4 in) in free air. With two rails above and metal in the car it is less; how much, only the bench test can tell.']) + '</div></div>'
    return page('How Is a Tag Read While the Train Passes?', 'A loop under the track feeds the tag through a magnetic field and listens to how the tag loads that field. At top speed there is 0.23 s for it.', s.html() + T + B_,
        pair('Distances are the sum of the layers (cork 5, tie 2, rail 2.54, cover 1.5 to 3, tag 8 to 12 mm above the rail), not measured. 15 readers and 50 tags are on order; nothing is installed or tested.'))
def b():
    s = D(560, 226); X = lambda v: 54 + v*2.9; Y = lambda t: 190 - t*.24
    s.t(0, 13, 'Time above the reader against speed', 13.5, INK, 600)
    for t in (0, 200, 400, 600): s.l(54, Y(t), 54 + 160*2.9, Y(t), LG, .9); s.t(48, Y(t) + 4, str(t), 12, GR, 400, 'end')
    s.t(8, 36, 'ms', 12, GR)
    for m in (0, 10, 20, 30): v = m*5.1327; s.l(X(v), Y(0), X(v), Y(0) + 5, GR, 1); s.t(X(v), Y(0) + 18, f'{m} mph' if m else '0', 12, GR, 400, 'middle'); m and s.t(X(v), Y(0) + 32, f'{v:.0f} mm/s', 12, GR, 400, 'middle')
    pts = [(v, 35/v*1e3) for v in range(52, 156, 2)]; s.p('M' + 'L'.join(f'{X(v):.1f} {Y(t):.1f}' for v, t in pts), BL, 2.4)
    for m, t in ((10, 682), (20, 341), (30, 227)): v = m*5.1327; s.c(X(v), Y(t), 4, BL, '#fff', 1); s.t(X(v) + 9, Y(t) + 3, f'**{t} ms**', 12.5) if m < 30 else s.t(X(v), Y(t) - 12, f'**{t} ms**', 12.5, INK, 400, 'middle')
    s.t(X(76), 52, 'time = 35 mm / speed', 12.5, BL)
    A = table(['Readers that take turns in one hut', '10 mph', '20 mph', '30 mph'], [('1', '227 ms', '113 ms', '75 ms'), ('2, the most as planned', '136 ms', '68 ms', '<b>45 ms</b>'), ('3, the most a hut can take', '97 ms', '48 ms', '32 ms')], (196, 56, 56, None))
    A += '<p class="nt">Two complete attempts must fit in, wherever the turn stands when the tag arrives: attempt &le; time / (2 x readers + 1). <b>The attempt time is not known yet.</b> If it is above 45 ms, trains pass readers more slowly or the readers are spread over more huts.</p>'
    L = table(['Layer', 'Locomotive', 'Car'], [('cork, tie, rail (code 100)', '5 + 2 + 2.54 mm', '5 + 2 + 2.54 mm'), ('tag above the top of the rail', '2 to 4 mm', '8 to 12 mm'), ('cover and gap above the loop', '1.5 to 3 mm', '1.5 to 3 mm'), ('Tag to loop', '<b>13.0 to 16.5 mm</b>', '<b>19.0 to 24.5 mm</b>'), ('Part of the least stated range, 50 mm', '26 to 33 %', '38 to 49 %')], (206, 116, None))
    N_ = table(['Neighbour', 'Distance', 'Risk and answer'], [('another reader', '150 mm (6 in) or more', 'closer, the fields disturb each other; readers of one hut never work at the same time'), ('tag on the next track', '61 mm (2.4 in) sideways, 64 mm direct', '<span class="rd">inside the stated 50 to 70 mm: a foreign tag could be read.</span> Test with a tag on both tracks; remedy: reader off the middle, or less field'), ('metal below or beside', '3 mm or more from the loop', 'no screws, brackets or feeders in the pocket; cable leaves at a right angle to the loop')], (112, 160, None))
    Q = table(['', 'Bench test, before readers are fitted', 'Passed when'], [
        ('1', 'Tag at 25 mm above the loop, through cork, tie and rail, with cover', 'number read in 100 of 100 attempts'), ('2', 'The same with a steel car weight, then a die-cast locomotive frame, right above the tag', 'as 1; else spacer of measured thickness or ferrite-backed tag'), ('3', 'Tag on a car moved by hand along the track, reader on all the time', 'length of the reading zone recorded, ends to 1 mm'),
        ('4', 'Time of one attempt, with and without a tag, on a logic analyser', '45 ms or less, or a speed limit is set'), ('5', 'Tag on the next track, 61 mm away, at the height of a car', 'never read'), ('6', 'Train at 154 mm/s, 100 passes', 'no miss; the miss rate sets the three-miss rule')], (16, 520, None))
    body = f'<div class="row" style="gap:26px"><div style="width:530px">{s.html()}</div><div style="flex:1"><h2>Longest time one attempt may take</h2>{A}</div></div>' + f'<div class="row mt" style="gap:26px"><div style="width:440px"><h2>Distance, layer by layer</h2>{L}</div><div style="flex:1"><h2>What else is near</h2>{N_}</div></div><div class="mt"></div>{Q}'
    return page('How Is a Tag Read While the Train Passes? In Detail', 'The reading zone and the time of one attempt decide how fast a train may pass. Both must be measured; the table gives the limit they have to meet.', body,
        'mph: scale speeds, 1 mph = 5.13 mm/s at 1:87.1. Layers: estimates of the design, to be measured. 50 mm: guide of the Elechouse board; whether the boards on order are of that design is not known. 100 attempts and 100 passes: proposed. Tag type S50, ISO 14443 A.')
