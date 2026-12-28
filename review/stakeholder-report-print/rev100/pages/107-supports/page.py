import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Section across the track through a type H hanger, to scale, geometry from the track supports drawing script (TS-2)
s = S(600, 338); K = .54
X = lambda x: 122 + (x + 250)*K; Y = lambda h: 10 + (2690 - h)*K
STL, PLY, CON = '#9aa3ad', '#d8b07a', '#e4e5e8'
s.r(X(-250), Y(2690), 500*K, (2690 - 2591)*K, CON, GR, .8); s.r(X(-250), Y(2690), 500*K, (2690 - 2591)*K, 'url(#ha)', 'none')
s.t(X(0), Y(2690) + 16, 'concrete beam, seen along the track', 12, INK, 600, 'middle')
for sg in (-1, 1):
    s.r(X(sg*170 - 20.5), Y(2591), 41*K, (2591 - 2144)*K, STL, INK, .8)
    s.r(X(sg*170 - 75), Y(2591), 150*K, 8*K, '#333', INK, .5)
    for q in (-50, 50): s.l(X(sg*170 + q), Y(2591), X(sg*170 + q), Y(2641), RD, 2)
s.r(X(-230), Y(2185), 460*K, 41*K, STL, INK, .8)
for sg in (-1, 1): s.r(X(sg*105 - 20.5), Y(2267), 41*K, 82*K, STL, INK, .8)
s.r(X(-125), Y(2285), 250*K, 18*K, PLY, INK, .8)
for sg in (-1, 1): s.r(X(sg*131 - 6), Y(2385), 12*K, 118*K, PLY, INK, .8)
s.r(X(-17), Y(2297), 34*K, 12*K, '#8a6d4b', INK, .5)
for sg in (-1, 1): s.r(X(sg*8.8 - 1), Y(2300), 2*K, 3*K, '#111', '#111', .3)
s.r(X(-33), Y(2380), 66*K, 80*K, 'none', GR, 1, 0, '4 3')
# dimensions
s.dim(X(-205), Y(2300), X(-205), Y(2591), '291', tx=X(-205) - 6, ty=Y(2450), a='end', z=12)
s.l(X(-215), Y(2300), X(-40), Y(2300), BL, .6, '2 2'); s.t(X(-252) - 4, Y(2300) + 4, 'rail 2300', 12, BL, 400, 'end')
s.t(X(-252) - 4, Y(2144) + 4, 'lowest steel 2144', 12, INK, 400, 'end')
s.t(X(-252) - 4, Y(2591) + 4, 'beam 2591', 12, INK, 400, 'end')
s.dim(X(-170), Y(2122), X(170), Y(2122), '', z=12); s.t(X(0), Y(2122) + 15, '340 between posts', 12, INK, 400, 'middle')
s.dim(X(-125), Y(2232), X(125), Y(2232), '', z=12); s.t(X(0), Y(2232) + 15, 'deck 250', 12, INK, 400, 'middle')
# leaders, right side
LX = X(250) + 12
for (x, h, ty, t) in ((190, 2610, 2640, ['2 anchors a post, 100 apart,', 'hole 60 deep at most']), (190, 2480, 2500, ['post 41 x 41 steel strut']),
                      (137, 2370, 2410, ['catch edge, 100 above the deck']), (33, 2350, 2350, ['car with a can: 66 wide, 80 high']),
                      (110, 2276, 2300, ['fire-retardant plywood, 18']), (120, 2225, 2240, ['carrier rail 41 x 82, two']),
                      (200, 2165, 2180, ['trapeze 41 x 41; nuts and', 'shims set the level'])):
    s.lead(LX - 4, Y(ty) - 4, X(x), Y(h)); s.tt(LX, Y(ty), t, 12, INK, dy=13, head=0)

heads = ['Type', 'What it is', 'Phase 1', 'Why it matters', 'Status']
rows = [('H, beam hanger', '4 posts, 2 trapezes, a diagonal each side; H1: 2 posts, 1 trapeze', 'H1 to H3', 'where the track crosses under a beam', st('designed')),
        ('R, cross rail', 'strut 41 x 82, 2330 mm long, between beam sides 2340 mm apart; 2 posts, 1 trapeze, knee brace', 'R1 to R8', 'spans the 3 m between beams with no floor posts; R8 posts 650 apart pass both hatch 2 tracks', st('designed')),
        ('S and D, deck', '250 wide on two carrier rails; double deck 350 wide for tracks 61 apart; edges 100 high', '13 pieces, 16.1 m', 'edges catch a derailed car at 2.3 m, as accepted over the pool table', st('designed')),
        ('J, hatch joint', 'shelf ends 20 mm before the hatch frame; at hatch 2 the deck end widens to 290', '2', 'nothing in the panel path: the hatch closes freely', st('designed') + ' no drawing'),
        ('W, wall passage', 'kitchen west wall, framed 650 wide, 2110 to 2490 above the floor', 'Phase 2', 'track passes the wall and touches nothing', st('designed')),
        ('Anchors', '4 kN pull, 2 kN sideways, cracked concrete, earthquake, overhead; hole 60 mm max', '52', 'every load reaches the beams through them', st('unknown') + ' none found')]
frames = ul([
    '<b>Lounge and east side:</b> cross rails R1 to R7 between beams 3 m apart. <b>Under a beam:</b> hangers H1 to H3.',
    '<b>At the hatches:</b> the shelf stops at the frame and does not touch it. R8, H2 and H3 hold the two tracks outside hatch 2.',
    '<b>Nothing fixed</b> to the east wall, lights, ducts, pipes or the sprayed ceiling finish (treated as hazardous).'])
loads = ul([
    '<b>Loads (estimate):</b> shelf 19 kg/m, 25 kg/m at 500 wide; a person 1000 N down at the edge or 500 N sideways; earthquake 1.56 x weight from an assumed S(0.2) of 1.3, Sp 4.0.',
    '<b>Results:</b> carrier, person at mid-span of 2.65 m: 68 % used. Carrier tip at hatch 2, 290 deck, person 0.80 m past the last frame: 91 %, the highest. R8 trapeze 53 %. Anchor pull 1.5 kN worst (about 1.8 kN at H1), sideways 0.6 kN.',
    '<b>R7</b> cannot move nearer the wall (duct enclosure): 9 % in hand at the hatch 2 tip, on an estimated track position.',
    '<b>Paper check, not sealed.</b> A second engineer checks it before anything is fixed.'])
more = ul([
    '<b>Beams</b> 2591 mm above the floor as stated by the support designer, 2616 on the drawings; not measured. 3.05 m apart, 710 wide.',
    '<b>Steel, Phase 1:</b> 91.9 m, about 350 kg. Priced lines $4,929.26 (back-to-back rails) or $9,219.06 (deep rails) CAD: not the full cost.'])
more2 = ul(['<b>Not designed yet:</b> supports for the hatch 2 triangle corner (shelf about 1.1 x 1.1 m), the south triangle, the kitchen sidings and a second track on the kitchen south-east. They follow the chosen layout.',
    '<b>Tolerances proposed:</b> rail step 0.25 mm at a joint; level 1 mm per metre; sag 1 mm.'])
body = (f'<div style="margin:0 0 3px">Status: track supports {st("designed")} on paper by the track supports designer; not approved, nothing bought or fixed. Section to scale, mm above the floor.</div>'
        + f'<div class="row" style="gap:12px;align-items:flex-start">{s.html()}<div style="flex:1"><h2 style="margin-top:0">Where the frames stand</h2>{frames}<h2>Loads and results</h2>{loads}</div></div>'
        + f'<div style="margin-top:4px">{table(heads, rows, (104, 330, 92, 270, None))}</div>'
        + f'<div class="row" style="gap:22px;margin-top:4px"><div style="flex:1">{more}</div><div style="flex:1">{more2}</div></div>')
foot = ('Anchor type and strut connection ratings: not known (track supports designer, second engineer). '
        'Sources: track supports design and materials list of 26 December (drawing script TS-2, load check); owner decision of 22 December (second engineer).')
finish(__file__, land('Track Supports', body, foot=foot))
