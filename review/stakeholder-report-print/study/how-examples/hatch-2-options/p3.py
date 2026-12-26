from kit import *
def make():
    G, Rr, N = (lambda x: f'<span class="gn"><b>{x}</b></span>'), (lambda x: f'<span class="rd">{x}</span>'), (lambda x='not simulated': f'<span style="color:#6c6d6f">{x}</span>')
    H = [('1', 'inside, current plan'), ('2a', 'outside, R 900'), ('2b', 'outside, R 700'), ('2c', 'outside, R 559'), ('3', 'inside, two parallel'), ('4a', 'curve from inside, 12°'), ('4b', 'curve from inside, 24°'), ('5a', 'slanted, 10°'), ('5b', 'slanted, 20°'), ('6', 'inside, as on the map')]
    np = N('not placed')
    R = [ 'Opening, mm',
     ['Rough width needed', '370 (411 *)', '179', '179', '179', '244', '193', '220', '200', '225', '271 (298 *)'],
     ['<b>Rough width, nominal</b>', '<b>450</b> (18 in)', G('200')+' (8 in)', G('200')+' (8 in)', G('200')+' (8 in)', '<b>250</b> (10 in)', G('200')+' (8 in)', '<b>225</b> (9 in)', '<b>200</b> (8 in) ‡', '<b>225</b> (9 in) ‡', '<b>300</b> (12 in)'],
     ['Finished, needed, room / far face', '250 / 326', '134 / 135', '134 / 135', '134 / 135', '195 / 200', '137 / 138', '139 / 142', '135 / 135', '138 / 138', '181 / 227'],
     'Parked panel with drive, mm from the kitchen track',
     ['Needed east (there: 438 to 457)', Rr('520'), '405', '405', '405', Rr('465'), '405', '395', '415', '445', '450'],
     ['Needed to glass (there: 457 to 476)', Rr('620'), '405', '405', '405', Rr('525'), '405', '445', '395', '395', Rr('495')],
     ['Fits', Rr('no'), G('both sides'), G('both sides'), G('both sides'), Rr('no'), 'both sides', 'both sides', 'both sides', 'glass side', 'uncertain'],
     'Track',
     ['Lounge track moves out', '0', '0.55 m (22 in)', '0.39 m (16 in)', '0.28 m (11 in)', '0.38 m (15 in)', '0.55 m (22 in)', '0.35 m (14 in)', np, np, '0'],
     ['Smallest radius, mm', '900 or more', '900', Rr('700'), Rr('559'), '900', '900', '900', np, np, Rr('793')],
     ['Truck of an 85 ft car turns by', '6.6°', '6.6°', '8.5°', '10.7°', '6.6°', '6.6°', '6.6°', np, np, '7.5°'],
     ['From B to the turnout', '1.27 m (50 in)', '1.91 m (75 in)', '1.91 m (75 in)', '1.91 m (75 in)', '1.21 m (48 in)', '1.91 m (75 in)', '1.92 m (76 in)', np, np, '1.44 m (57 in)'],
     ['<b>Beers per train clear of it</b>', '<b>5</b>', G('6'), G('6'), G('6'), '<b>5</b>', G('6'), G('6'), np, np, G('6')],
     ['More track, Phase 1 / Phase 2, m', '0 / 0', '1.15 / 0.66', '0.91 / 0.36', '0.75 / 0.17', '0.76 / 0.91', '1.10 / 0.62', '0.67 / 0.15', np, np, '0.12 / −0.05'],
     'Beer delivery time, mean; below it the change against option 1 in the same runs, with range, in seconds',
     ['Phase 1, one beer', '146 s', '150 s<br>+4 ± 3', '154 s †<br>+9 ± 4', '154 s †<br>+8 ± 4', '146 s †<br>+1 ± 3', N(), '148 s †<br>+3 ± 3', N(), N(), '149 s<br>+3 ± 2'],
     ['Phase 1, four at once', '444 s', '462 s<br>+18 ± 4', '466 s †<br>+17 ± 8', '462 s †<br>+13 ± 8', '452 s †<br>+4 ± 6', N(), '456 s †<br>+8 ± 8', N(), N(), '450 s<br>+6 ± 4'],
     ['Phase 2, one beer', '158 s', '164 s<br>+6 ± 3', '164 s †<br>+7 ± 3', '164 s †<br>+6 ± 3', '162 s †<br>+5 ± 3', N(), '166 s †<br>+8 ± 3', N(), N(), '161 s<br>+2 ± 1'],
     ['Phase 2, four at once', '354 s', '369 s<br>+15 ± 8', '374 s †<br>+17 ± 12', '371 s †<br>+14 ± 12', '366 s †<br>+10 ± 11', N(), '365 s †<br>+8 ± 16', N(), N(), '357 s<br>+3 ± 2'],
     'What still fits',
     ['Phases 1 to 3, lounge triangle', 'yes', 'yes', 'yes', 'yes', 'yes', 'yes', 'yes', N('not checked'), N('not checked'), 'yes'],
     ['Short link for turning trains', 'as drawn', 'moves with it'] + [N('not checked')]*7 + ['as drawn'],
     ['Creston and Nelson sidings', 'both', 'one as drawn', 'one as drawn', 'one as drawn', 'both', N('not checked'), N('not checked'), N('not checked'), N('not checked'), 'both'],
     ['New track (kitchen shortcut)', 'as drawn', 'redraw', 'redraw', 'redraw', 'redraw', 'redraw', 'redraw', N('not checked'), N('not checked'), 'as drawn']]
    t = table(['Option'] + [f'<span style="color:#2f3034;font-size:14px">{a}</span><br>{b}' for a, b in H], R, (186,) + (76, 78, 78, 78, 77, 78, 78, 77, 77, 77))
    t = '<style>.h2t td,.h2t th{font-size:12px;line-height:13.2px;padding:1.4px 5px 1.4px 0!important}.h2t td.k{font-weight:400}.h2t td:nth-child(3),.h2t th:nth-child(3){background:#eef7f0}.h2t tr.g td{padding-top:2.5px!important;background:none!important}</style><div class="h2t">' + t + '</div><div style="display:flex;gap:26px;margin-top:7px;font-size:12px;line-height:14px"><div style="flex:1">' + ul(['<b>Why it takes longer:</b> A to B stays 3.11 m; only the way back is longer. With 2a the whole loop is 15.40 m, with 1 it is 14.25 m.', '<b>24 beers at once,</b> 2a against 6: the last beer comes 0.6 to 2.4 min later, after 31 to 82 min.', '<b>Phase 3:</b> 2a against 6, no change seen; others not simulated.']) + '</div><div style="flex:1">' + ul(['<b>Truck angle:</b> 104 mm (half the truck distance) on the radius. The makers allow 460 mm (18 in); 0.91 m is advised for 85 ft cars.', '<b>Six-car beer trains, Phase 2:</b> with 1, 2a and 6 all trains blocked each other in 1 of 78, 3 of 80 and 1 of 80 runs: a gap in the traffic rules, not in the track plan.']) + '</div></div>'
    return page('What does each option need, and what does it cost in time?', '2a has the narrow opening, the wide curve and room for six beers. It costs 4 to 18 s of beer delivery time (3 to 4 %).', t,
        '* Turnout laid 50 mm further into the room. † 320 beers (one at a time) or 272 (four at once) per case; the others 520 or 816. Simulated, 30 s per lift stop, both directions, same orders and starts; range: twice the standard error of the paired difference. Second kitchen siding: only after a redraw. <b>Panel rule:</b> half the finished opening + 75 overlap + panel (finished + 40) + 20 jamb + 60 drive; for options 4 to 6 applied here to the finished width, rounded up. ‡ No spare; crossing on the line of the kitchen track. Room read from plans, ± 50 mm.')
