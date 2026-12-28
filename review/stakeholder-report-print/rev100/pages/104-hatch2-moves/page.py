import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
ST_ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'study'))
sys.path.insert(0, os.path.join(ST_, 'hatch-review', 'hatch-2-smaller')); sys.path.insert(0, os.path.join(ST_, 'how-examples', 'hatch-2-options'))
import geo
# plan to scale: x = mm west of the kitchen track, y = mm south of the hatch 2 wall centre (as the width study)
s = S(500, 350); k = .0805; X = lambda x: 4 + (5700 - x)*k; Y = lambda y: 2 + (y + 1900)*k; P = lambda p: 'M' + 'L'.join(f'{X(x):.1f} {Y(y):.1f}' for y, x in p)
s.r(X(2510), Y(-1900), X(-457) - X(2510), Y(-59) - Y(-1900), '#eef2fb')
for x, n in ((2243, 'beam 8'), (5291, 'beam 7')):
    s.r(X(x + 355), Y(-1900), 710*k, Y(2250) - Y(-1900), '#ecedf0', '#c5c7cc', .7); s.t(X(x), Y(2250) - 5, n, 12, GR, a='middle')
s.r(X(2570), Y(-1900), 118*k, Y(59) - Y(-1900), '#5a5c61')
s.r(X(2570), Y(-24), X(457) - X(2570), 48*k, '#b9d6e8', '#7fa6bd', .7)
s.r(X(457), Y(-59), X(100) - X(457), 118*k, '#5a5c61'); s.r(X(-100), Y(-59), X(-457) - X(-100), 118*k, '#5a5c61'); s.r(X(-457), Y(-1900), 100*k, Y(2250) - Y(-1900), '#5a5c61')
a1, b1 = geo.opt('1'); a2, b2 = geo.opt('2a')
qd = lambda x1, d: 'M' + 'L'.join(f'{X((1-t)**2*x1 + (1-(1-t)**2)*3626):.1f} {Y((1-t*t)*d + t*t*(d - 942)):.1f}' for t in [i/20 for i in range(21)])
for p in (P(geo.cut(a1.p, -538, 1000, 5650)), qd(4609, 518), qd(2643, 518)): s.p(p, '#8d9097', 1.6, dash='4 3')
s.p(P([(-424, 3626), (-1900, 3626)]), '#8d9097', 1.6)
s.p(P([(100, 0), (2250, 0)]), GN, 2, dash='7 4')
for p in (P([(-1900, 0), (100, 0)]), P(geo.cut(a2.p, 100, 1200, 5650)), qd(4609, 1071), qd(2643, 1071), P([(129, 3626), (-424, 3626)])): s.p(p, BL, 2.3)
# six-car beer train at B
s.r(X(45), Y(-1900), 90*k, Y(-469) - Y(-1900), AM, AMD, 1); s.t(X(150), Y(-1790), '**B**', 13.5, INK, a='end'); s.l(X(130), Y(-1810), X(-130), Y(-1810), INK, 1.6)
s.tt(X(1800), Y(-1500), ['six beer cars at B:', 'end 0.39 m short', 'of the hatch panel'], 12, AMD, dy=13.5, head=0); s.lead(X(700), Y(-1330), X(50), Y(-700), AMD)
s.l(X(170), Y(-230), X(-170), Y(-230), RD, 3); s.t(X(1330), Y(-360), 'stop line', 12, RD, 600); s.l(X(700), Y(-330), X(190), Y(-235), RD, .9)
s.c(X(0), Y(-538), 3.8, '#fff', '#8d9097', 1.6); s.c(X(0), Y(100), 4.3, '#fff', INK, 2)
c3 = geo.K.leg(100, 900).at(1500 + 100 + 970)
s.l(X(c3[1]) - 5, Y(c3[0]) - 8, X(c3[1]) + 5, Y(c3[0]) + 8, RD, 2.4); s.l(X(110), Y(1070), X(-110), Y(1070), RD, 2.4)
s.t(X(c3[1]) - 2, Y(c3[0]) - 12, 'W-G3', 12, RD, 600, 'end'); s.t(X(130), Y(1070) + 16, 'W-G4', 12, RD, 600, 'end')
s.l(X(1900), Y(170), X(-457), Y(170), '#9aa79d', 2, '3 3'); s.l(X(1900), Y(470), X(-457), Y(470), GN, 3); s.t(X(1850), Y(470) + 13, 'R8', 12, GN, 600)
s.ar(X(1500), Y(185), X(1500), Y(440), GN, 1.2); s.t(X(1440), Y(350), '0.3 m', 12, GN); s.t(X(420), Y(-110), 'hatch 2', 12, INK, 600, 'end')
for x, n in ((2243, 'H2'), (5291, 'H3')):
    s.r(X(x + 250), Y(518 - 170), 500*k, 340*k, 'none', '#8d9097', 1.1, dash='3 3'); s.r(X(x + 250), Y(1071 - 170), 500*k, 340*k, 'none', GN, 2); s.t(X(x), Y(1071) + 170*k + 14, n, 12, GN, 600, 'middle')
cr = lambda y0: 'M' + f'{X(0):.1f} {Y(y0):.1f}C{X(0):.1f} {Y(y0+277):.1f} {X(565):.1f} {Y(y0+360):.1f} {X(565):.1f} {Y(y0+637):.1f}'
s.add(f'<clipPath id="h2k"><rect x="0" y="0" width="500" height="{Y(2250):.1f}"/></clipPath><g clip-path="url(#h2k)">'); s.p(cr(1460), '#8d9097', 1.4, dash='4 3'); s.p(cr(1930), GN, 1.7, dash='7 4'); s.add('</g>')
import math
tbq = lambda yn: 'M' + 'L'.join(f'{X(1091 - 1091*math.sin(t*math.pi/40)):.1f} {Y(yn + 1091 - 1091*math.cos(t*math.pi/40)):.1f}' for t in range(21))
s.p(tbq(518), '#8d9097', 1.6, dash='2 3'); s.p(tbq(1071), BL, 2, dash='6 3')
for yn in (518, 1071): s.c(X(1091), Y(yn), 3.4, '#fff', BL if yn > 600 else '#8d9097', 1.5); s.c(X(0), Y(yn + 1091), 3.4, '#fff', BL if yn > 600 else '#8d9097', 1.5)
s.tt(X(1720), Y(1700), ['hatch 2 triangle leg', 'R 1.09 m (43 in)'], 12, BL, dy=13.5, head=1)
s.c(X(0), Y(1460), 3.4, '#fff', '#8d9097', 1.5); s.c(X(0), Y(1930), 3.8, '#fff', GN, 2); s.ar(X(-230), Y(1460), X(-230), Y(1915), GN, 1.2)
s.tt(X(1850), Y(1330), ['C turnout, optional:', '0.47 m further south'], 12, GN, dy=13.5, head=0)
s.ar(X(4900), Y(540), X(4900), Y(1055), INK, 1.2); s.t(X(4830), Y(850), '0.55 m', 12, INK, 600)
s.t(X(4880), Y(-1720), '**Lounge**', 12.5); s.t(X(1800), Y(-1720), '**Wellness room**', 12.5)
s.tt(X(4850), Y(-640), ['lounge', 'triangle'], 12, BL, dy=13.5, head=0); s.t(X(4880), Y(1400) + 4, 'lounge track', 12, BL)
s.l(X(4830), Y(1900), X(3830), Y(1900), INK, 2.2); s.t(X(4330), Y(1900) - 5, '1 m (39 in)', 12, INK, a='middle')
s.t(X(1800), Y(-24) + 16, 'glass', 12, GR)

box = ('<div style="border:1.3px solid #6c6d6f;border-radius:4px;padding:6px 9px 4px">'
       '<h2 style="font-size:13.5px;margin:0 0 3px">All arrangements, side by side</h2>' + ul([
    '<b>1, inside:</b> 450 mm (18 in) rough; panel and drive lack at least 63 mm. Host: 450 &ldquo;way too wide&rdquo;.',
    '<b>2a, 2b, 2c, outside:</b> 200 mm (8 in) rough, 134 finished needed. Panel and drive fit by 33 to 52 mm east, 52 to 71 mm to the glass.',
    '<b>2a against 1, simulated:</b> Phase 1 +4 s (&plusmn;3) one beer, +18 s (&plusmn;4) four at once; Phase 2 +6 s (&plusmn;3), +15 s (&plusmn;8).',
    '<b>2a cost:</b> 21 to 34 CAD more in Phase 1 (width study) or 24 to 38 CAD (option sheets of 25 December): not settled.',
    '<b>2a lounge track:</b> 1.07 m (42 in) from the wall centre, over the pool table area; table, lights, sprinklers there not known.',
    '<b>None chosen.</b> Simulated times provisional (map logic repaired after these runs).']) + '</div>')

box2 = ('<div style="border:1.3px solid #6c6d6f;border-radius:4px;padding:6px 9px 4px;margin-top:8px">'
       '<h2 style="font-size:13.5px;margin:0 0 3px">2a at the wall</h2>' + ul([
    '<b>Toe 0.18 m</b> from the panel; the lift design asks 0.15 m. Shelf starts 99 mm from the wall centre (59 half wall, 20 trim, 20 gap).',
    '<b>Turnout reached</b> from the pool table side on a stepladder. Light curtain and sleeves on that face must clear the turnout and its motor: sizes not known.']) + '</div>')
N = lambda x='not worked out': f'<span style="color:#6c6d6f">{x}</span>'
T = table(['', '1, 6, HW-2: turnout inside', '2a (2b, 2c): turnout outside', '3: two parallel', '4a, 4b: curve from inside'], [
    ['Supports', 'R7 stays; R8 wide frame (tracks 220 to 410 apart); shelf end 290 wide; carrier tip at hatch 2 91 % used.',
     'H2, H3 slide 0.55 m (2b 0.39, 2c 0.28). R8 moves about 0.3 m south, off the points. Span R8 to H2 about 2.20 m (check covers 2.65 m); highest steel use 77 %; shelf end 250.',
     'H2, H3 slide 0.38 m. ' + N('Spans not calculated.'), 'H2, H3 slide 0.55 or 0.35 m. ' + N('Spans not calculated.')],
    ['Reversing section', 'Gaps W-G3, W-G4 0.60 m from the wall centre. Section 11.4 m.', 'Gaps 1.07 m from the wall centre. Section about 12.4 m. Same number of gaps.', N(), N()],
    ['Stops', 'Map stops trains 0.18 m from the wall centre. B to turnout 1.27 m (1), 1.44 m (6); 5 or 6 beers clear.',
     'Trains stop 0.23 m from the wall centre (0.15 m clear of the panel); 0.41 m with 3 s keep-alive. B to turnout 1.91 m; 6 beers clear.',
     'B to turnout 1.21 m; a 6-car beer train stands on it.', 'As 2a. B to turnout 1.91 or 1.92 m.'],
    ['Kitchen sidings', '2.00 m (1) or 1.83 m (6) to the C turnout: both sidings as drawn.',
     '1.36 m left. C turnout moves 0.47 m south; C and Nelson sidings then 0.2 m too long (0.43 m with the hatch 2 triangle).', '2.06 m: both as drawn.', '1.37 or 1.40 m, S-bend in it. ' + N()],
    ['Lounge', 'Unchanged.', 'Triangle moves 0.55 m, same shape. Phase 3: S-bend of 1.30 m towards the wye, 3.24 m there. Phase 1 loop 14.4 to 15.4 m.',
     'Moves 0.38 m, S-bend.', 'Moves 0.55 or 0.35 m, S-bend.'],
    ['Hatch 2 triangle', 'Fits as drawn (1, 6): T2 on the lounge track, K1 about 1.6 m south of the wall centre.',
     'Moves about 0.08 m further west; 1.47 m of lounge track beside it (was 1.55 m). C and Nelson sidings then 0.43 m too long.', N('Not checked.'), N('Not checked.')]], (86, 214, 330, 140, None))
css = '<style>.h24 td,.h24 th{font-size:12px;line-height:13.3px;padding:1px 8px 1px 0!important}.h24 td:nth-child(3),.h24 th:nth-child(3){background:#eef2fb;padding-left:5px!important}</style>'
body = (css + f'<div style="margin:0 0 4px">Status: every arrangement {st("proposed")}; HW-2 {st("designed")}, frozen. Drawing: 2a to scale in blue, option 1 in grey dashed; hatch 2 triangle leg dashed.</div>'
        + '<div class="row" style="gap:12px">' + s.html() + f'<div style="flex:1">{box}{box2}</div></div><div class="h24" style="margin-top:5px">{T}</div>'
        '<div style="font-size:12px"><b>Why it matters:</b> the hatch 2 arrangement moves the supports, the wellness rail cuts, the stop at B and the kitchen sidings; none is fixed until one is chosen.</div>')
foot = ('Triangle leg with 2a drawn tangent at R 1.09 m for this page. Supports from the schematic plan; map &plusmn;15 %, plans &plusmn;50 mm. W-G3, W-G4: rail cuts ending the wellness reversing section. '
        'Sources: hatch 2 width study and option sheets (25 December); track supports design (26 December); turning design; host decisions of 25 and 26 December.')
finish(__file__, land('Hatch 2: What Moves With Each Arrangement', body, foot=foot))
