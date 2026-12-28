import os, sys; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, '..', '..', 'lib')); sys.path.insert(0, H_)
from rk import *
from g1map import P, ADD, ROOM, ph, metres, View, COL as C
# track per phase, calculated from the map path data (L3, CR, NL left out, as the map page counts)
cum = [sum(metres(v) for k, v in P.items() if k not in ('L3', 'CR', 'NL') and ph(k) <= n) for n in (1, 2, 3)]
add = [cum[0], cum[1] - cum[0], cum[2] - cum[1]]; ft = lambda m: f'{m:.1f} m ({m*3.2808:.0f} ft)'
s2 = metres(ADD['S2']); east = (440 - 277.3)/36.1      # S2 drawn in the layout study; east side second track not drawn: hatch 2 wall line to the south-east corner
s = S(604, 306); v = View(14, 6, .68, 74.5, 120); X, Y = v.X, v.Y
for r in ROOM: s.p(v.d(r), '#d3d4d7', 2)
for x, y, t in ((300, 250, 'WORKSTATIONS'), (690, 236, 'LOUNGE'), (846, 248, 'WELLNESS'), (276, 486, 'OFFICES'), (720, 410, 'KITCHEN')):
    s.t(X(x), Y(y), t, 12, '#9b9ca1', 600, 'middle', 0)
for n in (3, 2, 1):
    for k, d in P.items():
        if k in ('CR', 'NL') or ph(k) != n: continue
        s.p(v.d(d), C[n], 3.2)
for k in ('CR', 'NL'): s.p(v.d(P[k]), C[2], 1.8, dash='4 3')
for k in ('TB', 'TSL', 'ARA'): s.p(v.d(ADD[k]), BL, 2, dash='5 3')
for (x, y, w, h) in ((796, 134, 8, 27), (878, 273, 27, 8)): s.r(X(x), Y(y), w*.68, h*.68, '#fff', INK, 1.2)
s.t(X(790), Y(170), 'hatch 1', 12, INK, 600, 'end'); s.t(X(872), Y(272), 'hatch 2', 12, INK, 600, 'end')
used1 = [(804, 147.5), (868, 147.5)]; rough1 = [(725, 296), (796, 296), (760.5, 262), (891.4, 264)]
rough2 = [(586, 469.8), (608, 296), (568, 352), (528, 296)]; used2 = [(568, 446), (568, 358)]
used3 = [(452, 386.2), (180, 386.2), (180, 296), (463, 296)]
for pts, n, rr in ((used1, 1, 0), (rough1, 1, 1), (used2, 2, 0), (rough2, 2, 1), (used3, 3, 0)):
    for x, y in pts:
        s.c(X(x), Y(y), 3.8, '#fff', C[n], 1.6)
        if rr: s.c(X(x), Y(y), 1.7, RD, RD, 0)
def place(x, y, t, col, fill, dash=''):
    s.r(X(x), Y(y), 15, 14, fill, col, 1.4, 0, dash); s.t(X(x) + 7.5, Y(y) + 11, t, 12, INK, 600, 'middle', 0)
place(826, 112, 'A', C[1], '#e4f4fc'); place(866, 196, 'B', C[1], '#e4f4fc'); place(294, 391, 'E', C[3], '#fef1e2'); place(850, 352, 'C', GR, '#fff', '3 2')
s.t(X(845), Y(371), 'C, optional', 12, BL, 400, 'end'); s.t(X(866), Y(419), 'Nelson,', 12, BL, 400, 'end'); s.t(X(866), Y(419) + 13, 'optional', 12, BL, 400, 'end')
s.t(X(820), Y(124), 'loading', 12, INK, 400, 'end'); s.t(X(860), Y(209), 'unloading', 12, INK, 400, 'end'); s.t(X(316), Y(402), 'unloading', 12, INK, 400)
s.t(X(722), Y(286), 'lounge triangle', 12, C[1], 600, 'end'); s.t(X(556), Y(282), 'Fort Langley wye', 12, C[2], 600, 'end'); s.lead(X(540), Y(285), X(529), Y(294.5), C[2])
s.t(X(842), Y(318), 'hatch 2 triangle', 12, BL, 600, 'end'); s.t(X(842), Y(318) + 13, '(proposed)', 12, BL, 600, 'end'); s.lead(X(845), Y(315), X(878), Y(309), BL)
s.t(X(575), Y(512), 'south triangle (proposed)', 12, BL, 600, 'start'); s.t(X(545), Y(372), 'west siding', 12, C[2], 400, 'end'); s.lead(X(546), Y(374), X(548), Y(392), C[2])
s.t(X(755), Y(205), 'Windermere Line', 12, C[1], 600, 'end'); s.t(X(720), Y(462), 'Nelson Line', 12, C[2], 600, 'middle'); s.t(X(110), Y(282), 'BC Rail Port Line', 12, C[3], 600)
s.l(X(640), Y(548), X(640 + 36.1*5), Y(548), INK, 1.3); s.t(X(640 + 36.1*2.5), Y(548) - 4, '5 m (16 ft)', 12, INK, 400, 'middle')

# how a junction is roughed in: schematic, not to scale
r = S(330, 104)
r.l(6, 70, 324, 70, C[1], 3.2); r.p('M120 70 Q170 70 205 36 L250 -8', C[2], 3.2, dash='5 4')
r.add('<clipPath id="rq"><rect x="0" y="0" width="330" height="104"/></clipPath>')
r.c(120, 70, 4.6, '#fff', C[1], 1.6); r.c(120, 70, 2, RD, RD, 0)
r.l(96, 61, 96, 79, RD, 2.4); r.p('M90 64 C90 50 102 50 102 64', BL, 1.2, dash='2 2'); r.lead(62, 33, 93, 58, INK)
r.r(140, 78, 8, 16, '#3a3b3f', 'none', 0, 2); r.c(144, 82, 2.8, RD, RD, 0)
r.t(4, 62, 'built track', 12, C[1], 600); r.t(4, 92, 'turnout laid', 12, INK); r.lead(78, 90, 116, 73, INK)
r.t(156, 92, 'signal red towards the stub', 12, RD, 400); r.t(4, 14, 'reversing rail cut,', 12, RD, 400); r.t(4, 28, 'bridged by a wire link', 12, BL, 400)
r.t(212, 46, 'power and locking:', 12, RD, 400); r.t(212, 60, 'not known yet', 12, RD, 400)
r.t(240, 16, 'next phase', 12, C[2], 400)
how = ('<h2 style="margin:6px 0 2px">How a junction is roughed in</h2>' + r.html() + ul([
    '<b>Turnout laid</b> with the earlier phase: finished track is not reopened at 2.3 m height.',
    '<b>Signal red</b> towards the unbuilt leg. Power and locking of that leg: not known yet (coordinator).',
    '<b>Reversing rail cuts</b> W-G1 to W-G3: made when the track is laid, bridged by a wire link until trains change their direction of travel there (proposed).']))
key = ('<div style="font-size:12px;line-height:15px">'
       + ''.join(f'<div><span style="display:inline-block;width:24px;height:4px;background:{C[n]};vertical-align:middle;margin-right:6px"></span>Phase {n}: {t}</div>' for n, t in ((1, 'Windermere Line'), (2, 'Nelson Line'), (3, 'BC Rail Port Line')))
       + f'<div><span style="display:inline-block;width:24px;border-top:2px dashed {BL};vertical-align:middle;margin-right:6px"></span>proposed or optional</div>'
       + '<div style="margin-top:3px">White circle: turnout in use. Red centre: roughed in.</div></div>')
side = key + how
heads = ['', 'Phase 1', 'Phase 2', 'Phase 3']
rows = [('Adds', 'loop through the wellness room; fridge; hatch 1 and hatch 2', 'loop round the kitchen; west siding', 'loop past the offices with two passing sidings; Fort Langley wye in use'),
        ('Beer places', 'loading at A, the only loading place; unloading at B', 'C (kitchen east wall, staff lockers) and Nelson: unloading, proposed options', 'unloading at E, the offices'),
        ('Track added; total', f'{ft(add[0])}; {cum[0]:.0f} m', f'{ft(add[1])}; {cum[1]:.0f} m', f'{ft(add[2])}; {cum[2]:.0f} m'),
        ('With double track, kitchen south-east', 'none; bypass at A only', f'+{s2:.1f} m south side (drawn); +{east:.1f} m east side: hatch 2 wall to the south-east corner (not drawn)', 'none added'),
        ('Turnouts laid; in use; roughed in', '6; 2; 4', '12; 8; 4 (10; 6; 4 without the west siding)', '16; 16; 0 (14; 14; 0 without)'),
        ('Roughed in for the next phase', 'lounge triangle TW, TL, TN; TE after B', 'Fort Langley wye WY.E, WY.W, WY.S; south junction TS', 'none'),
        ('Proposed additions', 'triangle in use from the start: 3.2 m of N1 laid early, one reversing output', 'hatch 2 triangle: 1.71 m, 2 turnouts', 'south triangle: 1.50 m leg, 2 turnouts, arrival bend redrawn'),
        ('Wall openings', 'hatch 1 and hatch 2, motorized', 'framed passage, kitchen west wall, 650 mm wide', 'not known'),
        ('Track supports', 'designed: H1 to H3, R1 to R8, 52 anchors', 'rough only: adds H4 to H9, R9 to R12, 64 anchors', 'rough only: type H at every beam'),
        ('Blocks; trains', '5; BEER-01, FREIGHT-01 with 6 box cars', '10; adds BEER-02; FREIGHT-01 with 20 box cars', '16; adds PASS-01')]
css = '<style>.l100 td,.l100 th{font-size:12px;line-height:13.4px;padding:1px 7px 1px 0!important}</style>'
lead = 'Preliminary layout options are proposed. Finalizing the layout and phasing will finalize the controllers and the full communication, logic and power system.'
body = (css + f'<div class="row" style="gap:14px;align-items:flex-start">{s.html()}<div style="flex:1">{side}</div></div>'
        f'<div class="l100" style="margin-top:2px">{table(heads, rows, (196, 230, 270, None))}</div>'
        '<div style="font-size:12px;margin-top:2px"><b>Why it matters:</b> the phase sets what is bought and installed first: track, turnouts with their huts, rail cuts, supports and wall openings. '
        'A turnout roughed in with an earlier phase avoids reopening finished track at 2.3 m height.</div>')
foot = (f'All {st("proposed")}: planning drawing, nothing laid. C and E as read from the host&rsquo;s marks of 27 December (sample page 172); to be confirmed. Curve radius 610 mm (24 in), 560 mm (22 in) only where space limits it. Line names under revision; new names not known yet (host). Rail cut positions follow the final layout. '
        'Lengths calculated from the map path data at 36.1 units per metre (curves sketched, &plusmn;15 %). Sources: layout phase map of 26 December; layout study variants (S2, hatch 2 and south triangle legs); turning design (proposed); host decisions of 24 to 27 December.')
finish(__file__, land('Layout Plan by Phase', body, lead=lead, foot=foot))
