import os, sys, re, io; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

# Map: the drawing of the Layout Plan by Phase page (100-layout-map: track from layout-map/index.html, phase sets as there),
# redrawn at cover size. Added: the south triangle and the hatch 2 triangle; places confirmed by the host on 28 December, geometry the coordinator's proposed drawing.
MAPF = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', '..', 'layout-map', 'index.html'))
src = io.open(MAPF, encoding='utf-8').read(); i0 = src.index('const P={N1:'); P = dict(re.findall(r"(\w+):'(M[^']+)'", src[i0:src.index('};', i0)]))
KIT = set('N1 L1 L3 E1 E2 CM CR NW NL S1 WLOW WC WB WJ WTOP'.split()); OFF = set('ARRS SM SS UT NM NS NB NA WYE'.split())
ph = lambda k: 3 if k in OFF else 2 if k in KIT else 1
C = {1: '#1a9fd8', 2: '#0000dd', 3: '#f08519'}
x0, y0, sc = 70, 116, .855
def tr(d):
    out, nums = [], re.findall(r'[MHVQLCA]|-?[\d.]+', d); cmd = ''; j = 0
    for t in nums:
        if t in 'MHVQLCA': cmd = t; out.append(t); j = 0; continue
        v = float(t)
        if cmd == 'H': out.append(f'{(v - x0)*sc:.1f}')
        elif cmd == 'V': out.append(f'{(v - y0)*sc:.1f}')
        elif cmd == 'A': out.append(f'{v*sc:.1f}' if j in (0, 1) else t if j in (2, 3, 4) else f'{((v - x0) if j == 5 else (v - y0))*sc:.1f}'); j += 1
        else: out.append(f'{((v - x0) if j % 2 == 0 else (v - y0))*sc:.1f}'); j += 1
    r = ''
    for t in out: r += t if t in 'MHVQLCA' else (',' if r and r[-1] not in 'MHVQLCA' else '') + t
    return r
X = lambda x: (x - x0)*sc; Y = lambda y: (y - y0)*sc
s = S(720, 380)
for d in ('M478 554.5H74.5V120H907.2V495.1H601V484M601 455V348.8', 'M74.5 554.5V405H478V554.5', 'M800.1 120V277.3H907.2'): s.p(tr(d), '#d3d4d7', 2.2)
for x, y, t in ((330, 346, 'WORKSTATIONS'), (690, 250, 'LOUNGE'), (845, 236, 'WELLNESS'), (845, 250, 'ROOM'), (276, 486, 'OFFICES AND BOARDROOM'), (712, 392, 'KITCHEN')):
    s.t(X(x), Y(y), t, 12, '#9b9ca1', 600, 'middle', 0)
for n in (3, 2, 1):
    for k, v in P.items():
        if k in ('CR', 'NL') or ph(k) != n: continue
        s.p(tr(v), C[n], 3.4)
for k in ('CR', 'NL'): s.p(tr(P[k]), C[2], 2, dash='5 4')
# south triangle: mirror of the Fort Langley wye (WYE, WTOP) about the middle of the kitchen west side (map y 382.9)
south = ['M568 413.8V429.8Q568 469.8 608 469.8', 'M528 469.8Q568 469.8 568 429.8V413.8', 'M528 469.8H566']
hatch2 = ['M891 335A39 39 0 0 0 852 296']           # turn-back leg TB, turning design (centre at map 852, 335)
for d in south + hatch2: s.p(tr(d), RD, 3, dash='6 3')
s.t(X(614), Y(506), 'south triangle', 12, RD, 600, 'start'); s.t(X(614), Y(506) + 13, 'aligned with the wye', 12, RD, 400, 'start')
s.l(X(616), Y(495), X(602), Y(473), RD, 1)                     # leader to the red dashed curve
s.t(X(880), Y(364), 'hatch 2 triangle', 12, RD, 600, 'end')
s.t(X(548), Y(330), 'Fort Langley wye', 12, C[2], 600, 'end'); s.t(X(760), Y(333), 'lounge triangle', 12, C[1], 600, 'middle')
for x, y, t in ((828, 122.6, 'A'), (868, 205, 'B')):
    s.r(X(x), Y(y), 16*sc, 15*sc, '#e4f4fc', C[1], 1.4); s.t(X(x + 8), Y(y) + 10, t, 12, INK, 600, 'middle', 0)
s.l(X(700), Y(545), X(700 + 36.1*5), Y(545), INK, 1.4); s.t(X(700 + 36.1*2.5), Y(545) - 4, '5 m (16 ft), map scale', 12, INK, 400, 'middle')
key = ''.join(f'<span style="display:inline-block;width:24px;height:4px;background:{C[n]};vertical-align:middle;margin:0 5px 0 14px"></span>Phase {n}, {t}'
              for n, t in ((1, 'Windermere Line'), (2, 'Nelson Line'), (3, 'BC Rail Port Line')))
key += f'<span style="display:inline-block;width:24px;border-top:3px dashed {RD};vertical-align:middle;margin:0 5px 0 14px"></span>added triangles'
key += f'<span style="display:inline-block;width:24px;border-top:2px dashed {C[2]};vertical-align:middle;margin:0 5px 0 14px"></span>optional sidings'

body = f'''<div style="padding:0 0 0 8px">
<div style="font-size:74px;line-height:1;color:#0000dd">KITT</div>
<div style="font-size:23px;color:#6c6d6f;margin-top:8px">Kokanee Integrated Transport Team</div>
<div style="font-size:36px;line-height:1.1;margin-top:18px">Stakeholder Report</div>
<div style="font-size:19px;color:#6c6d6f;margin-top:6px">Revision of 28 December 2026</div>
<div style="font-size:14.5px;margin-top:12px;max-width:660px;line-height:1.35">Automated DCC model railway, HO scale (1:87), that delivers cans of beer in the office: proposed design, hardware, power and logic of each subsystem, prices with a source and the decisions required.</div>
</div>
<div style="margin-top:8px">{s.html()}</div>
<div style="font-size:12px;margin:2px 0 0 -14px">{key}</div>
<div style="font-size:12px;color:#6c6d6f;margin-top:4px;line-height:1.3">Red dashed: the south triangle and the hatch 2 triangle, places confirmed by the host; geometry proposed, not measured. Blue dashed: optional sidings at Creston and Nelson. The rest is the Layout Plan by Phase as drawn on 26 December; no layout is chosen.</div>
<div class="row" style="margin-top:6px;gap:26px">
<div style="flex:1.25"><h2>Status marks used on every page</h2>{table(['Mark', 'Meaning'], [
 (st('built'), 'a source records a test on the bench or on the track'),
 (st('bought'), 'in hand or on order, by a host decision or the expense record'),
 (st('designed'), 'drawn or written in a design file, or decided; not built'),
 (st('proposed'), 'a proposal or open option; no decision adopts it'),
 (st('unknown'), 'no source gives it; the role that finds out is named')], (110, None))}</div>
<div style="flex:1"><h2>Roles named in this report</h2>{table(['Role', 'Scope'], [
 ('host', 'owner; decides and buys'),
 ('lift designer', 'loading lift, fridge, unloader, wall lift, order station, Rev H board; hatch mechanics and motor board'),
 ('hatch designer', 'wall hatch design and track supports'),
 ('coordinator', 'paper designs: test oval, turnout huts, wiring, stops; this report')], (105, None))}</div>
</div>'''
h = port('', body, foot='Sources: fact sheets A to H of 27 December 2026 and their corrections; host decisions and marks to 28 December 2026; layout map of 26 December. Preliminary design; dimensions subject to field verification.')
h = h.replace('<h1></h1>', '')
finish(__file__, h)
