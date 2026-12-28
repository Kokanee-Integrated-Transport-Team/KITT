import os, sys, re, io; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Phase 1 track at the wellness room, from the layout map (layout-map/index.html line 202), 36.1 map units per metre
MAPF = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', '..', 'layout-map', 'index.html'))
src = io.open(MAPF, encoding='utf-8').read(); i0 = src.index('const P={N1:'); P = dict(re.findall(r"(\w+):'(M[^']+)'", src[i0:src.index('};', i0)]))
x0, y0, sc = 708, 108, 1.36
def tr(d):  # map path -> page coordinates
    out, nums = [], re.findall(r'[MHVQLC]|-?[\d.]+', d); i = 0; cmd = ''; xy = 0
    while i < len(nums):
        t = nums[i]
        if t in 'MHVQLC': cmd = t; out.append(t); i += 1; xy = 0; continue
        v = float(t)
        if cmd == 'H': out.append(f'{(v - x0)*sc:.1f}')
        elif cmd == 'V': out.append(f'{(v - y0)*sc:.1f}')
        else: out.append(f'{((v - x0) if xy % 2 == 0 else (v - y0))*sc:.1f}'); xy += 1
        i += 1
    r = ''
    for t in out: r += t if t in 'MHVQLC' else (',' if r and r[-1] not in 'MHVQLC' else '') + t
    return r
X = lambda x: (x - x0)*sc; Y = lambda y: (y - y0)*sc
s = S(280, 272)
s.r(X(800.1), Y(120), X(907.2) - X(800.1), Y(277.3) - Y(120), '#f3f4f7')
s.t(X(853), Y(175), 'wellness room', 12, GR, 600, 'middle'); s.t(X(745), Y(200), 'lounge', 12, GR, 600, 'middle')
for k in ('L1', 'L3'): s.p(tr(P[k]), '#9fd4ee', 2.4, dash='4 3')
for k in 'N2 L2 WE WA WT WQ WX WW'.split(): s.p(tr(P[k]), '#1a9fd8', 3.2)
s.p(tr('M891.4 264 V300'), '#9fd4ee', 2.4, dash='4 3'); s.p(tr('M725 296 H712'), '#9fd4ee', 2.4, dash='4 3')
for (x, y, w, h) in ((796, 134, 8, 27), (878, 273, 27, 8)): s.r(X(x), Y(y), w*sc, h*sc, '#fff', INK, 1.5)
for (x, y, w, t) in ((828, 122.6, 16, 'A'), (868, 205, 16, 'B')):
    s.r(X(x), Y(y), w*sc, 15*sc, '#e4f4fc', '#1a9fd8', 1.6); s.t(X(x + w/2), Y(y) + 17, t, 12.5, INK, 600, 'middle', 0)
s.t(X(793), Y(129), 'hatch 1', 12.5, INK, 600, 'end'); s.t(X(874), Y(300), 'hatch 2', 12.5, INK, 600, 'end')
for (x, y, t, a) in ((760.5, 262, 'TN', 'end'), (725, 296, 'TW', 'middle'), (796, 296, 'TL', 'middle'), (891.4, 264, 'TE', 'start')):
    s.c(X(x), Y(y), 4, '#fff', INK, 1.6)
s.t(X(756), Y(260), 'TN', 12, INK, 400, 'end'); s.t(X(725), Y(296) - 8, 'TW', 12, INK, 400, 'middle'); s.t(X(796), Y(296) - 8, 'TL', 12, INK, 400, 'middle'); s.t(X(897), Y(262), 'TE', 12, INK)
s.l(X(712), Y(160), X(712) + 36.1*sc, Y(160), INK, 1.6); s.t(X(712) + 18*sc, Y(160) - 4, '1 m', 12, INK, 400, 'middle')

side = ul([
    '<b>Two motorized hatches</b> where the Phase 1 loop enters and leaves the wellness room. Each closes its opening for privacy and sound.',
    '<b>Motors from the start,</b> no hand-pulled version. Phase 1 work.',
    '<b>Walls not fire-rated:</b> the hatch is not a fire closure.',
    '<b>Trains may run with people in the room.</b> A shut hatch stops the trains: all track goes dead while a hatch is not proven open (proposed, owners to agree).',
    '<b>Nothing built, bought, cut or measured.</b> Every size and force is an estimate or an assumption.',
    '<b>No motor runs</b> before the bench emergency stop is built and tested.'])
how = ul([
    '<b>Close:</b> the track goes dead first; 1.5 s later the panel moves at 50 mm/s or less; it stops on a hard stop, a magnet holds it.',
    '<b>Open:</b> the OPEN button, any stop or loss of power releases the magnet; the panel opens (spring in revision 9).',
    '<b>Track back on:</b> only after an operator presses RESET 1 or 2 at the hatch and then RESET T.'])
heads = ['', 'Hatch 1 (drawing HW-1)', 'Hatch 2 (drawing HW-2)']
rows = [
    ('Wall, track', 'W1, under beam 8; one straight track', 'South wall; two tracks after the turnout (frozen, see Hatch 2 pages)'),
    ('Clear width at the panel', '125 mm (5 in); 130 mm if a curve lies within a car length', '250 mm (10 in): 95 track spacing + 2 x 39 + 38.5 each side'),
    ('Clear height', '143 mm: deck underside 2267 to 2410 above the floor (110 above the rail)', 'same'),
    ('Rough opening', '150 x 153 mm (6 x 6 in), sill 2262, head 2415', '350 x 153 mm (14 x 6 in)'),
    ('Panel; frame along the wall', '165 mm wide, 0.21 kg; frame about 465 mm, 60 mm of it for drive, clutch, spring', '290 mm wide, 0.33 kg; frame about 715 mm'),
    ('Clear above the frame', '191 mm at the beam haunch, 291 elsewhere; not measured', 'not known (site list)'),
    ('Status', st('designed') + ' revision 10', st('designed') + ' frozen until the track plan is chosen')]
basis = ul([
    '<b>Wall:</b> 92 mm (3-5/8 in) steel stud, 13 mm (1/2 in) board each side, 117.5 mm; not built.',
    '<b>Can car governs:</b> 66 mm can on its side, about 80 mm above the rail (estimate); half-width 39 mm on a 0.46 m curve.',
    '<b>Finger gap</b> at least 25 mm all round. <b>Clear height</b> 110 mm above the rail (80 + 25 + 5): proposed, open for the owners.',
    '<b>Overlap:</b> the open panel parks 75 mm beyond the opening edge (estimate, settled for this report).'])
open_ = ul([
    f'<b>Door type</b> {st("proposed")}: A rises into the wall, B slides sideways; chosen after the site is measured (lift designer).',
    f'<b>Drive</b> {st("proposed")}: revision 9 closes through a 20 N slip clutch, a 10 N spring opens, a magnet holds. Lift designer: NEMA 17 belt drive both ways, no spring.',
    '<b>Power loss:</b> an owner decision requires a passive safe state, proven with power removed; the spring meets it. It stands until the owners decide.',
    '<b>Hatch 1:</b> &ldquo;north wall (W1)&rdquo; in the hatch design, a north-south wall line on the map; rough 150 x 153 in the design, 200 x 200 in a coordinator check. Not resolved.'])
body = (f'<div class="row" style="gap:18px;align-items:flex-start">{s.html()}<div style="flex:1">{side}<h2 style="margin-top:6px">How it works <span>(detail on the next pages)</span></h2>{how}</div></div>'
        f'<h2>Sizes <span>(estimates, nothing measured)</span></h2>{table(heads, rows, (150, 270, None))}'
        f'<div class="row" style="gap:20px"><div style="flex:1"><h2>Basis of the sizes</h2>{basis}</div><div style="flex:1"><h2>Open</h2>{open_}</div></div>')
foot = ('Plan: Phase 1 track from the layout map, &plusmn;15 %; light blue dashed: turnouts and track roughed in for Phase 2. '
        'Sources: hatch design revision 10 of 27 December (sizes, drawings HW-1, HW-2); lift and hatch design of 25 December (proposed); track supports design of 26 December (heights, headroom); host and owner decisions of 22 to 26 December.')
finish(__file__, port('Wall Hatches', body, foot=foot))
