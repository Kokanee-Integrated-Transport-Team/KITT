import os, sys, math; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, '..', '..', 'lib')); sys.path.insert(0, os.path.join(H_, '..', '100-layout-map'))
from rk import *
from g1map import P, ROOM, subpaths, View
# The Fort Langley wye with both rails drawn. Rail sides from the direction each map path is written (consistent round the kitchen loop).
# Gaps P-G1 (568, 296), P-G2 (563, 312), P-G3 (556, 472) from the turning design, lines 70 to 77 and section 3.3 (settings M and Y).
def split(path, x, y):
    q = [p for sp in subpaths(path) for p in sp]; i = min(range(len(q)), key=lambda j: math.dist(q[j], (x, y)))
    f = lambda pp: 'M' + 'L'.join(f'{a:.2f} {b:.2f}' for a, b in pp)
    return f(q[:i + 1]), f(q[i:])
WYEw, WYEe = split(P['WYE'], 563, 312); ARRSe, ARRSw = split(P['ARRS'], 556, 472)
MAIN = [(P['N1'], 'a'), ('M568 296 H608', 'a'), (P['WTOP'], 'a'), (P['WJ'], 'a'), (P['WC'], 'a'), (P['WLOW'], 'a'), (P['S1'], 'a'), (ARRSe, 'a'), (WYEe, 'b')]
SECT = [P['NB'], 'M528 296 H568', WYEw, ARRSw]
RED, BLK, SH = '#c8102e', '#2f3034', '#fde7c4'
def panel(s, ox, oy, state, n, title, train):
    v = View(ox, oy + 40, 1.12, 470, 284); X, Y = v.X, v.Y
    s.t(ox, oy + 12, f'**{n}**  {title[0]}', 12.5, INK); s.t(ox, oy + 26, title[1], 12, GR)
    s.add(f'<clipPath id="k{n}"><rect x="{ox}" y="{oy + 40}" width="{(645 - 470)*1.12:.0f}" height="{(522 - 284)*1.12:.0f}"/></clipPath><g clip-path="url(#k{n})">')
    for r in ROOM: s.p(v.d(r), '#e3e4e7', 1.4)
    for d in SECT: s.p(v.d(d), SH, 13)
    x_ = RED if state == 'M' else BLK; o_ = BLK if state == 'M' else RED
    for d, side in MAIN:
        a, b = v.rails(d, 2.6); ca, cb = (RED, BLK) if side == 'a' else (BLK, RED); s.p(a, ca, 1.9); s.p(b, cb, 1.9)
    for d in SECT:
        a, b = v.rails(d, 2.6); s.p(a, x_, 1.9); s.p(b, o_, 1.9)
    for pts in train: s.p(v.d(pts), '#4a4b50', 7)
    s.add('</g>')
    for (x, y, nm, dx, dy, a, vert) in ((568, 296, 'P-G1', 0, -9, 'middle', 0), (563, 312, 'P-G2', -9, 4, 'end', 1), (556, 472, 'P-G3', -6, -16, 'end', 0)):
        if vert: s.l(X(x) - 6, Y(y) - 2, X(x) + 6, Y(y) + 2, '#0000dd', 2.6)
        else: s.l(X(x) - 1, Y(y) - 7, X(x) + 1, Y(y) + 7, '#0000dd', 2.6)
        s.t(X(x) + dx, Y(y) + dy, nm, 12, '#0000dd', 600, a)
        if nm == 'P-G3': s.lead(X(x) - 5, Y(y) - 14, X(x) - 1, Y(y) - 7, '#0000dd')
    s.t(X(642), Y(296) - 7, 'Nelson Line', 12, GR, 400, 'end'); s.t(X(574), Y(410), 'west side', 12, GR, 400)
    s.t(X(474), Y(352), 'Port Line', 12, '#9a6206', 600); s.t(X(474), Y(352) + 13, 'reversing', 12, '#9a6206'); s.t(X(474), Y(352) + 26, 'section', 12, '#9a6206')
    s.t(X(578), Y(512), f'section set: {state}', 12.5, x_, 600)
    return v
s = S(960, 312)
v1 = panel(s, 0, 0, 'Y', 1, ('Enter over P-G2', 'from the west side, up the wye leg'), ['M528 296 Q548 296 557 304'])
v2 = panel(s, 214, 0, 'Y', 2, ('Whole train inside', 'office loop, 29.7 m gap to gap as drawn'), ['M496.5 420 V470'])
v3 = panel(s, 428, 0, 'M', 3, ('First wheel on P-G3: flip', 'section output reverses its rails'), ['M546 514 V490 Q546 476 554 472'])
for v, x0, y0, x1, y1 in ((v1, 548, 304, 534, 297), (v2, 496.5, 432, 496.5, 466), (v3, 546, 506, 546, 490)): s.ar(v.X(x0), v.Y(y0), v.X(x1), v.Y(y1), '#4a4b50', 1.6)
# key
kx = 640
s.t(kx, 44, 'Key', 12.5, INK, 600)
s.l(kx, 60, kx + 26, 60, RED, 2.2); s.t(kx + 32, 64, 'rail on output pole 1', 12); s.l(kx, 76, kx + 26, 76, BLK, 2.2); s.t(kx + 32, 80, 'rail on output pole 2', 12)
s.r(kx, 88, 26, 10, SH); s.t(kx + 32, 97, 'reversing section', 12)
s.l(kx + 13, 106, kx + 13, 120, '#0000dd', 2.6); s.t(kx + 32, 117, 'both rails cut', 12)
s.l(kx, 130, kx + 26, 130, '#4a4b50', 7); s.t(kx + 32, 134, 'train', 12)
s.tt(kx, 154, ['Settings', 'M: matches P-G1, P-G3', 'Y: matches P-G2', 'and P-G4 on the south triangle leg'], 12, INK, dy=14, head=1)
s.tt(kx + 150, 44, ['Flip, step 3', 'contrary rails short through', 'the wheels; the output in', 'auto-reverse mode reverses', 'at its first check. Neighbour', 'output trips after about 5 ms:', 'the flip must come first.'], 12, INK, dy=14, head=1)
heads = ['Phase', 'Rail cuts', 'Reversing outputs', 'Trains change direction']
rows = [('1, loop only', 'W-G1 to W-G3 cut now, bridged by a wire link', 'none', 'no; by hand only'),
        ('1, lounge triangle and N1 tail (3.2 m)', 'W-G1, W-G2, W-G3', '1', 'both ways, 1 back-up move each'),
        ('2', 'add W-G4', '1', 'one way forward; back with 1 back-up move'),
        ('2 with the hatch 2 triangle', 'the same four', '1', 'both ways, forward only'),
        ('3 with both triangles', 'add P-G1 to P-G4: eight in all', '2', 'four ways in each direction')]
note = ul(['<b>Wellness room:</b> the same scheme with W-G1 to W-G4; 11.4 m gap to gap. Both hatches lie inside it.',
           '<b>Why the whole line:</b> the short third side alone is 1.45 m (triangle) or 1.7 m (wye); the 5.1 m freight does not fit. 29.7 m gap to gap as drawn leaves 24.6 m free (30.2 m and 25.1 m with the south triangle).',
           '<b>Gaps:</b> both rails, opposite each other, about 1 mm, filled, beyond the frog. Positions follow the final layout.',
           '<b>Not decided:</b> auto-reverse on this command station is beta in its release notes; test T3. Third output (shield or reverser board) not chosen.'])
body = (f'<div style="margin:0 0 2px">Status: reversing sections and rail cuts {st("proposed")} (turning design, paper); wye {st("designed")} on the map; polarity change not built or tested.</div>'
        + s.html() + f'<div class="row" style="gap:18px;margin-top:2px"><div style="flex:1.5">{table(heads, rows, (176, 176, 66, None))}'
        '<div style="font-size:12px"><b>Why it matters:</b> rail cuts are made when the track is laid; cutting laid track at 2.3 m height is avoided, so the cuts of each phase are marked on the shelf before its track goes in.</div></div>'
        f'<div style="flex:1">{note}</div></div>')
foot = ('Rails drawn from the layout map, plan &plusmn;15 %; rail sides follow the direction of each map path round the kitchen loop. A train decoder does not care which rail is which: locomotives keep their direction through the flip. '
        'Sources: turning design, second version (sections 2, 3.3, 4); command station program on the main branch (trip times); layout phase map.')
finish(__file__, land('Reversing Sections: Wye Polarity', body, foot=foot))
