import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': GN, 'bought': AMD, 'designed': BL, 'proposed': GR, 'unknown': RD}
s = Lad(960, 452)

def con(x, y, c=INK, lab='', sub=''):
    s.l(x, y, x + 30, y - 9, c, 2); s.c(x, y, 2.4, c, c); s.c(x + 30, y, 2.4, c, c)
    if lab: s.t(x + 15, y - 14, lab, 12, INK, 600, 'middle')

def fuse(x, y, lab, c=INK):
    s.r(x, y - 6, 22, 12, '#fff', c, 1.3); s.t(x + 11, y - 11, lab, 12, c, 600, 'middle')

# column heads
heads = [(0, '24 V supply'), (128, 'Fuse'), (182, 'Master stop relays'), (330, 'Cable to the machine'), (604, 'Machine end'), (768, 'With no 24 V')]
for x, h in heads: s.t(x, 14, h, 12.5, GR, 600)
s.l(0, 22, 960, 22, LG, 1)

M = [('Fridge', 'a', '4 A', 'W17: 1.31 mm2 (16 AWG) pair', '4 to 8 m (13 to 26 ft)', 'Rev H board, 2.0 A (E)', ['not stated: lift designer']),
     ('Track lift', 'a', '4 A', 'W17, as above', '', 'Rev H board, 3.0 A (E)', ['not stated: lift designer']),
     ('Unloader', 'b', '4 A', 'W17, as above', '', 'board open, 1.6 A (E)', ['plates spring open']),
     ('Wall lift', 'b', '4 A', 'W17, as above', '', 'Rev H board, 2.2 A (E)', ['brake grips']),
     ('Hatch 1', 'a', 'not known', 'W30: two 2-core 0.82 mm2', '(18 AWG), 12 m (39 ft) out and back', 'Rev H J2, stepper up to 1.2 A', ['spring opens the panel']),
     ('Hatch 2', 'b', 'not known', 'W30, as above', '', 'Rev H J2, stepper up to 1.2 A', ['spring opens the panel'])]
for i, (m, g, f, c1, c2, end, nop) in enumerate(M):
    y = 50 + 42 * i; hatch = m.startswith('Hatch')
    col = GR if not hatch else RD
    s.r(0, y - 15, 112, 30, '#fff', GR, 1.5); s.t(6, y + 4.5, f'{m}, group {g}', 12.5, INK, 600, 'start', 0)
    s.l(112, y, 128, y, INK, 2.2); fuse(128, y, f, RD if hatch else INK); s.l(150, y, 188, y, INK, 2.2)
    con(188, y, lab=f'K-S1{g}'); s.l(218, y, 252, y, INK, 2.2); con(252, y, lab=f'K-S2{g}'); s.l(282, y, 330, y, INK, 2.2, '5 4' if hatch else '')
    s.l(330, y, 600, y, INK, 2.2, '5 4' if hatch else '')
    s.t(336, y - 6, c1, 12, INK);
    if c2: s.t(336, y + 14, c2, 12, GR)
    if not hatch:
        s.r(600, y - 11, 36, 22, '#fff', GR, 1.5); s.t(618, y + 4.5, 'TB', 12, INK, 600, 'middle', 0)
        s.l(636, y, 648, y, INK, 2.2); s.t(652, y + 4.5, end, 12, INK, 400, 'start', 0)
    else:
        s.t(604, y + 4.5, end, 12, INK, 400, 'start', 0)
    s.t(768, y + 4.5, nop[0], 12, INK)
s.t(0, 300, 'Each supply: 24 V, Class 2 (power-limited), floating, model not chosen. K-S: Omron G7SA-3A1B, 24 V coil, force-guided. TB: terminal block with 100 uF 50 V and a clamp below 38 V.', 12, GR)
s.t(0, 316, 'Hatch rows dashed: the stop draft drew a hand-pulled hatch (1 A fuse, 0.6 A); the hatch is motorized by host decision, so its supply and fuse are not known yet.', 12, RD)

# coil control
y0 = 350
s.t(0, y0 - 8, 'Coil control, master stop (proposed)', 12.5, INK, 600)
chain(s, y0, 46, [(0, 132, ['Stop loop supply', '24 V 1 A, fused 1 A']), (156, 168, ['MS1, ES5, MS2, ES6', '2 NC each, 2 channels']), (348, 104, ['SR-M', 'safety relay'])])
s.l(452, y0 + 14, 510, y0 + 14, BL, 1.6); s.t(458, y0 + 9, 'contact 1', 12, BL)
s.l(452, y0 + 34, 510, y0 + 34, BL, 1.6); s.t(458, y0 + 52, 'contact 2', 12, BL)
s.r(510, y0 + 2, 130, 22, '#fff', GR, 1.5); s.t(575, y0 + 17, 'coils K-S1a, K-S1b', 12, INK, 600, 'middle', 0)
s.r(510, y0 + 26, 130, 22, '#fff', GR, 1.5); s.t(575, y0 + 41, 'coils K-S2a, K-S2b', 12, INK, 600, 'middle', 0)
s.t(156, y0 + 66, 'W80: 4 x 0.33 mm2 (22 AWG), 35 m (115 ft); broken wire = stop', 12, GR)
s.t(156, y0 + 82, 'RESET M: through the rest contacts of all four K-S; refused if one is welded', 12, GR)
s.t(660, y0 + 10, 'Opto across the K-S1 coils to hut 0:', 12, INK, 600)
s.t(660, y0 + 25, 'indication only; lit = run, dark = stop', 12, GR)
s.t(660, y0 + 48, 'Station stop: its safety relay opens J2', 12, INK, 600)
s.t(660, y0 + 63, 'on that Rev H; logic stays on (5 V buck', 12, GR)
s.t(660, y0 + 78, 'is fed ahead of J2)', 12, GR)

rows = [('24 V supplies, 6', 'Class 2, floating; 4 machines, 2 hatches', st('proposed')),
        ('K-S1a, K-S1b, K-S2a, K-S2b', 'Omron G7SA-3A1B, 24 V', st('proposed')),
        ('Damping at each TB', '100 uF 50 V aluminium, clamp below 38 V; neither chosen', st('proposed')),
        ('Rev H board input', 'J1 screw terminal; F1 3 A slow-blow (Littelfuse 0452003.MRL); D1 reverse-polarity diode; C1 470 uF 35 V', st('designed')),
        ('Rev H J2 "MOTOR SW"', '2-pin JST-XH in series with the motor supply after F1 and D1', st('designed'))]
tbl = table(['Part', 'Model, rating', 'Status'], rows, (170, 380, None))
right = ul(['<b>One supply and one fused pair per machine:</b> a damaged cable stops one machine. The host asked for 24 V along the track to be explored this way; the route is not designed.',
            '<b>RESET M</b> closes live 24 V onto 4 to 8 m of W17 with J2 open: the swing can reach toward twice the supply, past the 38 V regulator limit; the TB damping is for that.',
            '<b>Loss</b> in 8 m of 16 AWG: 1.4 to 2.6 % at the loads above (E).'])
body = s.html() + f'<div class="row" style="margin-top:6px;gap:20px"><div style="width:600px">{tbl}</div><div style="flex:1">{right}</div></div>'
foot = ('Groups a and b: each pair of K-S relays switches three supplies. Loads (E): lift and hatch design estimates; motor currents not measured. Rev H: open design; a 10-board order was approved. Supply models: lift designer and hatch designer. '
        'Sources: stop design, second version, and lift and hatch design (both proposed, 25 December); wall hatch design (open); Rev H board files (open); host decisions to 27 December.')
finish(__file__, land('24 V Supplies to the Beer-Handling Equipment', body, foot=foot))
