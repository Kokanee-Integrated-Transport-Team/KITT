import os, sys, re, io; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
MAPF = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', '..', 'layout-map', 'index.html'))
src = io.open(MAPF, encoding='utf-8').read(); i0 = src.index('const P={N1:'); P = dict(re.findall(r"(\w+):'(M[^']+)'", src[i0:src.index('};', i0)]))
def mk(ox, oy, sc, x0, y0):
    def tr(d):
        out, nums = [], re.findall(r'[MHVQLCA]|-?[\d.]+', d); cmd = ''; j = 0
        for t in nums:
            if t in 'MHVQLCA': cmd = t; out.append(t); j = 0; continue
            v = float(t)
            if cmd == 'H': out.append(f'{ox + (v - x0)*sc:.1f}')
            elif cmd == 'V': out.append(f'{oy + (v - y0)*sc:.1f}')
            elif cmd == 'A': out.append(f'{v*sc:.1f}' if j in (0, 1) else t if j in (2, 3, 4) else f'{(ox + (v - x0)*sc) if j == 5 else (oy + (v - y0)*sc):.1f}'); j += 1
            else: out.append(f'{(ox + (v - x0)*sc) if j % 2 == 0 else (oy + (v - y0)*sc):.1f}'); j += 1
        r = ''
        for t in out: r += t if t in 'MHVQLCA' else (',' if r and r[-1] not in 'MHVQLCA' else '') + t
        return r
    return tr, (lambda x: ox + (x - x0)*sc), (lambda y: oy + (y - y0)*sc)
HL = '#f9d9a6'   # reversing section, shaded
s = S(540, 352)
def gap(X, Y, x, y, name, dx=8, dy=4, a='start', vert=0):
    if vert: s.l(X(x) - 6, Y(y), X(x) + 6, Y(y), RD, 2.6)
    else: s.l(X(x), Y(y) - 6, X(x), Y(y) + 6, RD, 2.6)
    s.t(X(x) + dx, Y(y) + dy, name, 12, RD, 600, a)
# ----- left: lounge triangle, wellness room part, TB -----
tr, X, Y = mk(4, 34, 1.38, 690, 120)
s.t(4, 13, 'Lounge triangle, wellness room part', 12.5, INK, 600); s.t(4, 27, 'Phase 1 with the triangle in use; Phase 2', 12, GR)
s.p(tr('M800.1 120V277.3H907.2'), '#d3d4d7', 2)
s.t(X(850), Y(232), 'wellness room', 12, GR, 600, 'middle')
for d in (P['WW'], P['WA'], P['WT'], P['WQ'], P['WX'], P['WE'], 'M751.6 287.5Q760.5 279 760.5 262', 'M769.4 287.5Q760.5 279 760.5 262', 'M891.4 264Q891.4 286.4 877.1 293.1', 'M891.4 264V299'):
    s.p(tr(d), HL, 12)
for k in ('N1', 'L1', 'L2', 'L3', 'N2', 'WW', 'WA', 'WT', 'WQ', 'WX', 'WE'): s.p(tr(P[k]), BL, 2.6)
s.p(tr('M891.4 264V345'), BL, 2.6)
s.p(tr('M891 335A39 39 0 0 0 852 296'), BL, 2.2, dash='6 4')
for (x, y) in ((725, 296), (796, 296), (760.5, 262), (891.4, 264), (852, 296), (891.4, 335)): s.c(X(x), Y(y), 4, '#fff', INK, 1.6)
s.t(X(725), Y(296) + 18, 'TW', 12, INK, 400, 'middle'); s.t(X(796), Y(296) + 18, 'TL', 12, INK, 400, 'middle'); s.t(X(754), Y(262) + 4, 'TN', 12, INK, 400, 'end'); s.t(X(897), Y(262), 'TE', 12, INK)
gap(X, Y, 751, 288, 'W-G1', -6, -8, 'end'); gap(X, Y, 770, 288, 'W-G2', 6, -8); gap(X, Y, 877, 293, 'W-G3', -4, -10, 'end'); gap(X, Y, 891, 299, 'W-G4', 8, 4, vert=1)
for (x, y, w, h) in ((796, 134, 8, 27), (878, 273, 27, 8)): s.r(X(x), Y(y), w*1.38, h*1.38, '#fff', INK, 1.3)
s.t(X(792), Y(150), 'hatch 1', 12, INK, 600, 'end'); s.t(X(874), Y(268), 'hatch 2', 12, INK, 600, 'end')
s.t(X(836), Y(330), 'TB, 1.71 m, R 1.09 m', 12, BL, 600, 'end'); s.t(X(836), Y(330) + 14, '(proposed)', 12, BL, 400, 'end')
s.t(X(898), Y(320), 'E1', 12, BL)
s.t(X(820), Y(175), 'reversing section', 12, AMD, 600, 'middle'); s.t(X(820), Y(189), '11.4 m gap to gap', 12, AMD, 400, 'middle')
# ----- right: Fort Langley wye, Port Line part, TS -----
tr2, X2, Y2 = mk(330, 34, 1.22, 455, 280)
s.t(330, 13, 'Fort Langley wye', 12.5, INK, 600); s.t(330, 27, 'Phase 3', 12, GR)
for d in (P['NB'], 'M528 296H568', 'M528 296Q552.8 296 561.6 310.4', 'M556 471Q546 472 546 490V501Q546 527 522 527Q496.5 527 496.5 501V420'):
    s.p(tr2(d), HL, 12)
for k in ('NB', 'NA', 'WYE', 'WTOP', 'WJ', 'WC', 'WLOW'): s.p(tr2(P[k]), BL, 2.6)
s.p(tr2('M608 296H618'), BL, 2.6); s.p(tr2('M586 469.8Q568 469.8 568 452V446'), BL, 2.6)
s.p(tr2('M586 469.8H566Q546 469.8 546 490V501Q546 527 522 527Q496.5 527 496.5 501V420'), BL, 2.6); s.p(tr2('M586 469.8H618'), BL, 2.6)
s.p(tr2('M568 446V500'), BL, 2.2, dash='6 4')
for (x, y) in ((528, 296), (608, 296), (568, 352), (568, 446), (586, 469.8)): s.c(X2(x), Y2(y), 4, '#fff', INK, 1.6)
gap(X2, Y2, 568, 296, 'P-G1', 0, -10, 'middle'); gap(X2, Y2, 563, 312, 'P-G2', -8, 6, 'end', vert=1); gap(X2, Y2, 556, 472, 'P-G3', -6, -8, 'end')
s.t(X2(574), Y2(492), 'TS, 1.5 m', 12, BL, 600); s.t(X2(574), Y2(492) + 14, '(proposed)', 12, BL)
s.t(X2(458), Y2(296) - 8, 'to the offices', 12, BL, 400, 'start'); s.t(X2(502), Y2(430), 'Port Line', 12, BL, 400, 'start')
s.t(X2(462), Y2(338), 'reversing section:', 12, AMD, 600); s.t(X2(462), Y2(338) + 14, 'whole Port Line,', 12, AMD); s.t(X2(462), Y2(338) + 28, '30.2 m gap to gap', 12, AMD)
s.t(X2(572), Y2(400), 'siding at C', 12, BL); s.t(X2(626), Y2(296) + 16, 'Nelson Line', 12, BL, 400, 'end')

side = ul([
    '<b>Why a reversing section:</b> a triangle or wye brings a train back onto its own track facing the other way, so the two rails meet with opposite polarity (which rail is fed from which side). The section&rsquo;s output exchanges its rails while the whole train is inside.',
    '<b>Gaps:</b> both rails, opposite each other, about 1 mm, filled; each beyond the frog of its turnout and a block limit. All gaps of a section are needed.',
    '<b>Full length:</b> isolating the short third side gives 1.45 m at the triangle and 1.7 m at the wye: FREIGHT-01 and PASS-01 do not fit. The whole wellness room part (11.4 m) and the whole Port Line (30.2 m) take the 5.1 m train with 6.3 m to spare.',
    '<b>One way only:</b> as drawn, a train can turn from clockwise to counter-clockwise but never back. TB and TS are legs laid the other way; with both, every train has the same ways to turn either way round.'])
heads = ['Phase', 'Gaps', 'Reversing outputs', 'Trains turn']
rows = [('1, loop only', 'W-G1 to W-G3 cut now, bridged by a wire link', 'none', 'no; by hand only'),
        ('1, triangle and N1 tail (3.2 m)', 'W-G1, W-G2, W-G3', '1', 'both ways, one back-up move each'),
        ('2', 'add W-G4', '1', 'one way forward, back with a back-up move'),
        ('2 with TB', 'the same four', '1', 'both ways, forward only'),
        ('3 with TB and TS', 'add P-G1 to P-G4: eight in all', '2', 'four ways in each direction')]
hb = ul(['<b>Hatches:</b> both lie inside the wellness reversing section; hatch 2 is 0.37 m from the toe of TE, so W-G3 and W-G4 lie outside it. A train across a gap can feed the room until all track is off, under 0.2 s.',
          '<b>Electrics:</b> rail cuts at the triangle laid with the track, the piece unfed and locked until a train may turn. The straight side needs its own swapping output: a third command station or a reverser board, not chosen.'])
body = (f'<div style="margin:0 0 3px">Status: reversing sections and gaps {st("proposed")} in the coordinator&rsquo;s turning design (paper); triangle and wye {st("designed")} on the map; polarity change and swapping output not designed.</div>'
        + f'<div class="row" style="gap:18px;align-items:flex-start">{s.html()}<div style="flex:1">{side}</div></div>'
        + f'<div class="row" style="gap:22px;margin-top:4px"><div style="flex:1.5">{table(heads, rows, (170, 190, 76, None))}</div><div style="flex:1">{hb}</div></div>')
foot = ('Plans from the layout map, &plusmn;15 %; gap places from the map, to be marked on the shelf after measuring. Clockwise and counter-clockwise are names only; no direction is preferred. '
        'The live map does not yet turn trains at the triangle. Sources: turning design, second version, 25 December (proposed); layout phase map; host decisions of 24 and 25 December (triangle, wye, full-length turning).')
finish(__file__, land('Reversing Sections: Wye and Triangle', body, foot=foot))
