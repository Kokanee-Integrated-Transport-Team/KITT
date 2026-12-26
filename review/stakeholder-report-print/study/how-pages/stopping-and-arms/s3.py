import io, json, os
from kit import *
from train import *
NUM = json.load(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'numbers.json')))
def s3a():
    s = S(960, 344); k = .66; X = lambda m: 150 + (m + 1150)*k
    def row(y0, title, sub, cut, arm, path, name):
        s.l(X(-1150) - 0, y0 + 2, X(-cut), y0 + 2, GN, 4); s.l(X(-cut), y0 + 2, X(60), y0 + 2, RD, 4); s.l(X(-cut), y0 - 12, X(-cut), y0 + 14, INK, 1.8)
        arm_end(s, X, k, y0, -arm, up=0); s.l(X(-arm), y0 - 11, X(-arm), y0 - 34, RD, 1)
        s.r(X(-path), y0 - 66, X(60) - X(-path), 66, 'url(#ha)', INK, 1.2); s.t(X(-20), y0 - 30, name, 12.5, INK, 600, 'middle')
        s.t(0, y0 - 36, title, 13, INK, 600); s.tt(0, y0 - 21, sub, 12.5, head=0)
    # row 1
    y = 76; row(y, 'At A', ['locomotive', 'in front'], 1000, 450, 95, 'lift')
    loco(s, X, k, y, -730 - 120.5); car(s, X, k, y, -730 - 241 - 112.5, load=1)
    s.t(X(-450), y - 38, 'arm, down', 12.5, RD, 600, 'middle'); s.t(X(-1000), y + 27, 'rail cut, 1,000 mm (39 in) before the mark', 12.5, INK, 600)
    s.dim(X(-730), y + 14, X(-450), y + 14, '280 mm (11 in)', X(-590), y + 27); s.dim(X(-450), y + 14, X(-95), y + 14, '355 mm (14 in)', X(-272), y + 27)
    y = 188; row(y, 'At A', ['car in front'], 1000, 450, 95, 'lift')
    s.r(X(-450), y - 5, X(-236) - X(-450), 7, '#f4c9cf'); s.l(X(-236), y - 24, X(-236), y + 8, RD, 1.6);
    car(s, X, k, y, -484 - 112.5, load=1); loco(s, X, k, y, -484 - 225 - 120.5)
    s.t(X(-236), y - 28, 'worst of 40,000 runs', 12.5, RD, 600, 'middle')
    s.dim(X(-236), y + 14, X(-95), y + 14, '140 mm (5.5 in)', X(-160), y + 27); s.tt(X(-484), y + 27, ['front rests 34 mm (1.3 in) before the arm'], 12.5, a='end', head=0)
    y = 300; row(y, 'At B', ['freight train,', 'locomotives in front'], 1100, 480, 122, 'unloader')
    f = -(480 + 349); loco(s, X, k, y, f - 120.5 + 14, L=213); s.r(X(-1150), y - 48*k, X(f - 215) - X(-1150), 36*k, '#8e9199', INK, 1.1); s.r(X(-1150), y - 11.6*k, X(f - 215) - X(-1150), 3.5*k, DK)
    s.l(X(-900), y - 58, X(-900), y + 12, BL, 1.8); s.t(X(-900), y - 63, 'guard beam, 900 mm (35 in)', 12.5, BL, 600, 'middle')
    s.dim(X(f), y + 14, X(-480), y + 14, '350 mm (14 in)', X(-655), y + 27); s.t(X(-1100), y + 27, 'rail cut, 1,100 mm (43 in)', 12.5, INK, 600)
    s.dim(X(-480), y + 14, X(-122), y + 14, '358 mm (14 in)', X(-300), y + 27)
    t = table(['', 'What stops the train', 'How it works', 'Kind', 'Time and distance'], [
        ('1', 'Signal at the rail cut, red over red', 'The main computer releases no train past it; from 154 mm/s the train starts to brake 1.23 m (4 ft) before the cut', 'program', 'before the cut'),
        ('2', 'Track off, unless both arms are up and the lift is clear', 'Switches at arms and lift feed the coils of two rail relays; one open switch is enough. The gears of a locomotive without power hold it (assumption)', '<b>wired</b>', 'run-on 50 mm (2 in) from 103 mm/s, 9 to 300&nbsp;mm in the simulation'),
        ('3', 'Guard beam, B only', 'Dark while B is not released: all track goes off, whatever leads the train. The next pair of pages shows how', '<b>wired</b>', 'off in 0.25 s or less'),
        ('4', 'Second beam of the pair', 'Changes when the car is 8 mm past. The zone controller opens the hold relay itself, without network or main computer', 'zone controller', '20 to 40 ms; car rests 18 mm (0.7 in) past the mark or less'),
        ('5', 'Time limit, or far arm beam dark', 'No mark 35 s after the arm beam: hold relay opens. The slowest allowed train needs 26&nbsp;s, with the car in front 30&nbsp;s', 'zone controller', '35 s'),
        ('6', 'Track timer, A only', 'Counts the seconds with the track on and opens both relay coils', '<b>wired</b>', '47 s (44.5 to 49.5)')], (18, 200, None, 94, 210))
    return page('What If the Car Overruns, or the Train Does Not Stop?', 'Six stops, one behind the other. Three of them are wires and relays alone and work with every program dead.', s.html() + '<div style="height:5px"></div>' + t,
        DET + '<span class="gn">Green: track on.</span> <span class="rd">Red: track off, arm.</span> Trains drawn where they come to rest from 103 mm/s with a run-on of 50 mm; lengths to scale. Calculated and simulated, not tested. Zone controller: small computer beside each lift. Track lengths and guard beams: recommended, see Decisions Required.')
def s3b():
    A = NUM['A']; s = S(960, 234)
    P = lambda d: 240 + (900 - d)*.62        # d = distance of the front from the lift centre
    s.t(0, 13, 'Where the front of the train comes to rest at A, 40,000 runs per bar', 13.5, INK, 600)
    for d, n, c in ((450, 'arm', RD), (95, 'lift', INK)): s.l(P(d), 24, P(d), 210, c, 1.6); s.t(P(d) + 6, 32, n, 12.5, c, 600)
    s.r(P(95), 36, 26, 174, 'url(#ha)')
    for d in (800, 600, 400, 200): s.l(P(d), 38, P(d), 210, LG, .9)
    for d in (800, 600, 400, 200): s.t(P(d), 228, f'{d}', 12.5, INK, 400, 'middle')
    s.t(228, 228, 'mm before the lift centre', 12.5, GR, 400, 'end')
    y = 50
    for h, tt in ((0, 'Track off for 1.00 m (39 in)'), (1, 'Track off for 0.825 m (32 in)')):
        s.t(0, y + 5, tt, 12.5, INK, 600); y += 8
        for n, key in (('locomotive in front', 'loco'), ('freight, locomotives in front', 'freight'), ('car in front', 'car')):
            w, p1, mid, p99, best = A[key][h]; y += 20; a = 450 + w
            bad = w < 0; s.t(228, y + 4, n, 12.5, INK, 400, 'end'); s.l(P(min(450 + best, 900)), y, P(max(a, 60)), y, RD if bad else GN, 2); s.r(P(450 + p99), y - 5, P(450 + p1) - P(450 + p99), 10, '#f4c9cf' if bad else '#cfe6d6', RD if bad else GN, 1.2); s.l(P(450 + mid), y - 7, P(450 + mid), y + 7, INK, 2)
            s.t(850, y + 4, {('loco', 0): '100 %', ('freight', 0): '88 %', ('car', 0): '68 %', ('loco', 1): '91 %', ('freight', 1): '0 %', ('car', 1): '0 %'}[(key, h)], 12.5, INK, 600, 'end'); s.t(954, y + 4, f'{5*round((a - 95)/5)} mm' if a - 95 > 0 else 'touches it', 12.5, RD if a < 95 else INK, 600, 'end')
        y += 20
    s.tt(850, 14, ['rests before', 'the arm'], 12.5, GR, 'end', dy=14, head=0); s.tt(954, 14, ['worst run', 'to the lift'], 12.5, GR, 'end', dy=14, head=0)
    None
    need = table(['Track off, needed before the lift centre, mm', 'arm', 'b', 'run-on', 'margin', 'sum', 'there'], [
        ('Beer train, locomotive in front, B', '480', '220', '50', '100', '850', '1,100'), ('Beer train, car in front, B', '480', '466', '50', '100', '1,096', '1,100'), ('Beer train, car in front, A', '450', '466', '50', '34', '1,000', '1,000'),
        ('Freight, both locomotives in front, B', '480', '410', '50', '100', '1,040', '1,100'), ('Freight, 6 cars or a locomotive behind them, B', '480', '1,820', '50', '100', '<span class="rd">2,450</span>', '1,100'), ('Freight, 20 cars, the same, B', '480', '5,110', '50', '100', '<span class="rd">5,740</span>', '1,100')], (280, 36, 48, 50, 50, 50, None), num=(1, 2, 3, 4, 5, 6))
    b = f'''{s.html()}<div class="row" style="margin-top:7px;gap:24px"><div style="width:570px">{need}<div style="margin-top:7px">{ul(['<b>b</b> = from the front of the train to the last wheel that can still feed a motor. Only when that wheel is past the cut does the drive lose its power.', '<b>Run-on</b> = v²/2a. At 103 mm/s: 50 mm with a = 106 mm/s² (middle), 18 mm with 300, 177 mm with 30. At 134 mm/s and 30 mm/s²: 300 mm.', '<b>0.825 m</b> each side is the length first planned, 1.65 m together. It would need guard beams at A too; the controller has no free input for them.', '<b>Not known yet:</b> whether 1.00 m on both sides fits at A. 5.6 m (18 ft 4 in) are needed for A and B between the hatches; two readings of the layout map give 5.2 and 5.9 m.'])}</div></div>
<div style="flex:1"><h2>Overrun past the mark</h2>{ul(['<b>From creep,</b> 19.5 mm/s at worst: 8 + 0.8 mm in 40 ms + 6.3 mm of braking + 3 mm of slack = 18 mm.', '<b>If the creep order was lost,</b> 65 mm/s: 8 + 2.6 + 70 = 81 mm (3.2 in). Nothing is hit: the nose stops 15 mm before the far arm, which is up.', '<b>Next try:</b> creep back to the same beam, about 5 s. At B two tries. At A the track timer leaves 44.5 - 36.0 = 8.5 s for it, 6.2 s with the car in front; the rule for A is still to be written.'])}
<h2 style="margin-top:6px">What makes it worse</h2>{ul(['<b>Coupler opens:</b> the car rolls on alone, 54 mm (2.1 in) from 103 mm/s, 91 mm from 134 mm/s. Friction 0.01 of its weight.', '<b>Slope of 1 in 100</b> cancels that friction: all switched sections must be level.', '<b>Stored power in a locomotive</b> (3 s) adds 260 mm: such locomotives are barred.', '<b>154 mm/s</b> instead of 103: a car in front reaches the lift at A in 4 % of the runs.'])}</div></div>
<div style="margin-top:8px"><h2>Bench tests before use</h2>{ul(['Each train 20 times from each side onto track that is off, car coupled and uncoupled: 30 mm (1.2 in) or more left before the arm, uncoupled car never at the lift. Overrun at three speeds with the network unplugged: track dead within 50 ms.'])}</div>'''
    return page('What If the Car Overruns, or the Train Does Not Stop? In Detail', 'Track without power stops a locomotive, not the cars ahead of it. So the length that must go off depends on what leads the train.', b,
        'Line: all runs, box: 98 %, black mark: middle. Speed 103 mm/s ±30 %, braking 30 to 300 mm/s², slack 1 to 3 mm per coupler, both sides alike. Locomotives 645 and 688 count 213 mm each, box car 235 mm: estimates.')
