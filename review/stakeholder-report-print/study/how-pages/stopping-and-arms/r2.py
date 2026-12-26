from kit import *
from train import DET, num
def bars(s, T, y, segs, h=17):
    for a, b, f, t, c in segs: s.r(T(a), y, T(b) - T(a), h, f, '#fff', .8); t and s.t((T(a) + T(b))/2, y + h - 4.5, t, 12.5, c, 600, 'middle', 0)
def armline(s, T, y, pts, h=30):
    Y = lambda u: y + h - u*h; s.p('M' + 'L'.join(f'{T(t):.1f} {Y(u):.1f}' for t, u in pts) + f'L{T(pts[-1][0]):.1f} {Y(0)}L{T(pts[0][0]):.1f} {Y(0)}Z', RD, 1.8, '#f7d9dd')
BLU, OFF = '#0000dd', '#c8102e'
def r2a():
    s = S(960, 276); T = lambda t: 98 + (t + 56)*7.7
    s.t(0, 13, 'Loading at A, seconds; 0 = beer car proven at its mark', 13.5, INK, 600)
    for t in range(-50, 56, 10): s.l(T(t), 22, T(t), 254, LG, .9); s.t(T(t), 269, str(t), 12.5, INK, 400, 'middle')
    s.l(T(0), 20, T(0), 254, INK, 1.2, '6 3')
    def lab(y, t): s.t(0, y, t, 12.5, INK, 600)
    lab(42, 'Train'); bars(s, T, 28, [(-56, -23.4, '#d9dade', 'on the main line, 154 mm/s', INK), (-23.4, 0, '#5b5d64', 'in the section, slowing', '#fff'), (0, 20.1, '#eceef3', 'stands', INK), (20.1, 37.4, '#5b5d64', 'leaves', '#fff'), (37.4, 55, '#d9dade', 'gone', INK)])
    lab(70, 'Signal'); bars(s, T, 56, [(-56, -33.5, OFF, 'red over red', '#fff'), (-33.5, -23.4, '#f0c419', 'proceed', INK), (-23.4, 55, OFF, 'red over red', '#fff')])
    lab(98, 'Track at A'); bars(s, T, 84, [(-56, -35.7, OFF, 'off', '#fff'), (-35.7, .3, GN, 'on, 36 s', '#fff'), (.3, 20.1, OFF, 'off', '#fff'), (20.1, 41, GN, 'on, 21 s', '#fff'), (41, 55, OFF, 'off', '#fff')])
    lab(136, 'Loading lift'); y = 112; Y = lambda u: y + 30 - 30*u; s.p('M' + 'L'.join(f'{T(t):.1f} {Y(u):.1f}' for t, u in ((-56, 0), (2.5, 0), (6, 1), (14.9, 1), (18.4, 0), (55, 0))), INK, 2); s.t(T(-55), Y(0) - 5, 'can waits 150 mm below the track', 12.5); s.t(T(10.4), Y(1) + 15, 'can rolls', 12.5, INK, 400, 'middle'); s.t(T(20), Y(0) - 5, 'cart back at the waiting place', 12.5)
    lab(177, 'Arms'); y = 157; armline(s, T, y, [(-56, 0), (-52.2, 0), (-45.2, 1), (.5, 1), (11.5, 0), (11.6, 0), (18.5, 1), (41, 1), (52, 0), (55, 0)], 32)
    s.t(T(-24), y + 21, 'up', 12.5, OFF, 600, 'middle', 0); s.t(T(30), y + 21, 'up', 12.5, OFF, 600, 'middle', 0)
    lab(219, 'Lamps'); bars(s, T, 205, [(-52.2, -35.7, '#f4a6ae', 'red flash', INK), (-3.5, .5, '#f4a6ae', '', INK), (.5, 20.1, BLU, 'blue: train held', '#fff'), (37.4, 52, '#f4a6ae', 'red flash', INK)])
    lab(232, ''); bars(s, T, 228, [(.5, 19, '#f6b73c', 'amber: hands out', INK)])
    for n, t, yy in ((1, -52.2, 178), (2, -36.2, 178), (3, 0, 178), (4, 11.5, 178), (5, 19.2, 178)): num(s, T(t) - (9 if n in (2, 4) else 0) + (9 if n in (3, 5) else 0), 165 if n in (1, 4) else 183, n)
    q = S(410, 180); Q = lambda t: 88 + (t + 4)*8.2; q.t(0, 13, 'Unloading at B, seconds; the arms rest up', 13.5, INK, 600)
    for t in (0, 10, 20, 30): q.l(Q(t), 22, Q(t), 158, LG, .9); q.t(Q(t), 173, str(t), 12.5, INK, 400, 'middle')
    def lb(y, t): q.t(0, y, t, 12.5, INK, 600)
    lb(41, 'Track at B'); bars(q, Q, 27, [(-4, .3, GN, 'on', '#fff'), (.3, 27.5, OFF, 'off, 27 s', '#fff'), (27.5, 35, GN, 'on', '#fff')])
    lb(68, 'Unloader'); bars(q, Q, 54, [(2, 10, '#eceef3', 'plates lift', INK), (10, 20, '#d9dade', 'can rolls', INK), (20, 26, '#eceef3', 'open', INK)])
    lb(104, 'Arms'); armline(q, Q, 82, [(-4, 1), (.5, 1), (11.5, 0), (17, 0), (24, 1), (35, 1)], 32); lb(133, 'Lamps'); bars(q, Q, 120, [(.5, 27.5, BLU, 'blue: train held', '#fff')], 16); bars(q, Q, 139, [(.5, 26, '#f6b73c', 'amber: hands out', INK)], 16)
    t = table(['', 'When, s', 'What happens', 'Why it costs the train no time'], [
        ('1', '-52', 'Both arms rise in 6 to 7 s. The track is still off, the lamps flash', '20 s before the train would have to brake for a red signal: time even for a second try'),
        ('2', '-36', 'Release: rail relays tested one by one, track on, lamps dark, signal red over yellow (proceed slowly) by -32.7', 'The signal shows proceed before the braking point, -32.2'),
        ('3', '0.5', 'Track off. The arms go down in 10 to 11 s while the lift already works', 'The lift does not wait for the arms; its own switches keep the track off'),
        ('4', '11.5', 'As soon as they are down, the arms rise again, over dead track', 'They are up at 18.5, before the cart is clear at 19.0'),
        ('5', '20.1', 'Cart clear, relay test, track on, the train leaves', 'Same second as without arms (simulated)')], (18, 48, 222, None))
    b = f'''<div class="row" style="gap:22px;margin-top:8px"><div style="width:528px">{t}</div><div style="flex:1">{q.html()}</div></div>
<div class="row" style="gap:26px;margin-top:6px"><div style="flex:1">{ul(['<b>An arm that is up early opens nothing.</b> The track stays off until the lift is clear and the hold relay closes. The early rise is ordered only after both lift switches were seen open since the train stopped.'])}</div><div style="flex:1">{ul(['<b>Added time per beer, simulated:</b> 0.0 s for a single order, 512 beers, 20 to 45 s per stop. Four orders at once: 0.7 s on average.'])}</div></div>'''
    return page('When Do the Arms Move So That No Train Waits?', 'The arms move while something else takes time anyway: they rise before the train comes, go down while the lift works and are up again when it is done.', s.html() + b,
        DET + 'Locomotive in front, from either side; car in front: all times before 0 are 2 s longer. Lift times calculated or allowed for the 20 s stop, 8 s of it for the rolling can. <b>Blue lamp:</b> train held. <b>Amber:</b> lift moving. Nothing is measured. Arms up at rest at B: recommended, see Decisions Required.')
def r2b():
    bud = table(['20 s from the order to the braking point', 's', 'Sum'], [('First try found failed: no “up” after', '8.0', '8.0'), ('Second try, slowest rise', '7.0', '15.0'), ('Reserve; then release is ordered', '1.0', '16.0'), ('Rail relays tested one by one', '0.5', '16.5'), ('Signal shows proceed, 0.5 to 3 s, not measured', '3.0', '19.5'), ('Reserve', '0.5', '<b>20.0</b>')], (None, 34, 40), num=(1, 2))
    live = table(['Track on at A', 's', 'How it is calculated'], [('Track on to braking point', '3.5', '20.0 - 16.5'), ('Braking point to rail cut', '8.8', '1,232 mm; 154 to 103 mm/s at 10.3 mm/s²'), ('Rail cut to arm beam', '5.3', '550 mm / 103 mm/s'), ('Arm beam to mark', '18.1', 'page on stopping at the mark'), ('Hold order', '0.3', 'allowance'), ('<b>Arrival</b>', '<b>36.0</b>', 'car in front: 38.3; 99 % of runs under 38.9 and 41.8'), ('Start; way out; empty for 3 s', '21.1', '1.5 + 10.0 + 5.8 + 3.8; car in front 23.5')], (166, 36, None), num=(1,))
    s = S(960, 158); X = lambda mm: 60 + (mm + 2300)*.385
    s.t(0, 13, 'Where the train is when the arms move, locomotive in front, mm', 13.5, INK, 600)
    y = 76
    s.l(X(-2300), y, X(-1000), y, GN, 5); s.l(X(-1000), y, X(30), y, GN, 5); s.t(X(-1000) + 8, y + 18, 'switched section, on from -35.7 s', 12.5, GN, 600)
    for d, n, t, up, c in ((2232, 'braking point', '-32.2 s', 1, INK), (1000, 'rail cut and signal', '-23.4 s', 1, INK), (450, 'arm and its beam', '-18.1 s', 1, RD), (0, 'mark', '0 s', 1, INK)):
        s.l(X(-d), y - 26, X(-d), y + 14, c, 1.6); a = 'middle' if d else 'middle'; s.t(X(-d), y - 45, n, 12.5, c, 600, a); s.t(X(-d), y - 31, t, 12.5, c, 400, a)
    s.dim(X(-2232), y + 28, X(-1000), y + 28, '1,232 = 154² / (2 x 10.27) + 0.5 s x 154', None, y + 43); s.dim(X(-1000), y + 28, X(-450), y + 28, '550', None, y + 43); s.dim(X(-450), y + 28, X(0), y + 28, '450', None, y + 43)
    s.tt(0, y + 64, ['<tspan font-weight="600">Order to rise at -52.2 s:</tspan> at 154 mm/s the nose is then 3.1 m (10 ft) before the braking point. So the order must come from a forecast, not from a sensor at the lift. It may be wrong', 'by 5 s when the arms are ordered and by 1.5 s at the release. The release is tied to a sure place: a block limit or a tag. A wrong forecast costs time, never safety: the signal stays red.'], 12.5, head=0)
    s.t(960, 13, 'Times: front of the train there; mark: car in place', 12.5, GR, 400, 'end')
    cs = table(['Case', 'What the arms do', 'Time lost'], [
        ('Train late', 'wait up; track off; release follows the real train', '0'), ('Train does not come', 'go down when the plan is withdrawn', '0'), ('Straight back from B to A', 'ordered while the train still stands at B', '0'),
        ('First try fails', 'second try; during a visit the stop takes 28 s, not 20 s', '0; 8 s'), ('Second beer train close behind', 'at A they must go down once to set the timer back: 21 to 25 s after “empty”, without arms 5 to 7 s', '<span class="rd">up to 17 s</span>'),
        ('Empty train leaves without plan', 'rise only then', '<span class="rd">7 to 17 s</span>'), ('Lift jams in the train path', '15 s after “up” they go down; the operator is called', 'stop'), ('Train at under 72 % speed', 'stay down; train held one block before A. Car in front: 82 %', 'held')], (178, None, 66))
    sm = table(['Simulated on the layout map', 'Beers', 'Rise after the lift', 'As drawn'], [('One order, 45 s per stop', '256', '+4.2 s', '0.0 s'), ('One order, 30 s per stop', '128', '+4.2 s', '0.0 s'), ('One order, 20 s at A, 26 s at B', '128', '+3.2 s', '0.0 s'), ('Six orders, 2 to 10 min apart', '384', 'not run', '+1.7 ±1.8 s'), ('Four orders at once, 45 s', '256', '+18.5 ±7.9 s', '+0.7 ±2.1 s')], (None, 44, 98, 80), num=(1,))
    b = f'''{s.html()}<div class="row" style="gap:22px;margin-top:4px"><div style="width:420px">{bud}</div><div style="flex:1">{live}</div></div>
<div class="row" style="gap:22px;margin-top:8px"><div style="width:560px">{cs}</div><div style="flex:1">{sm}<div style="margin-top:6px"><h2>At the lift</h2>{ul(['<b>Rise 9 s before the earliest “clear”:</b> 7 s for the stroke, 1.5 s for an early lift, 0.5 s reserve. Ordered 3 s too late it costs 1 s at most.', '<b>Without a second try</b> on the way in, 11 s before the braking point would do.', '<b>Shortest stop at A: about 19.6 s.</b> 0.5 + 11 s down + 7 s up + 1.1 s tests.', '<b>Bench:</b> 100 visits at A, B and D with the lift at its fastest, arms up first in 100; 50 forecasts from each side, signal in time in 50.'])}</div></div></div>'''
    return page('When Do the Arms Move So That No Train Waits? In Detail', 'Two sums set the timing: 20 s before the braking point for the way in, 9 s before the lift is clear for the way out.', b,
        'Times calculated from estimated strokes: up 6 to 7 s, down 10 to 11 s. Not caused by the arms and in no simulated time yet: the exact, slow stop, 12 to 15 s per lift longer than one smooth braking (calculated). ±: 95 % confidence range of the average.')
