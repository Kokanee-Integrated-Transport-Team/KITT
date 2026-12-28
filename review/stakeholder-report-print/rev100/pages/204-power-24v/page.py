import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': GN, 'bought': AMD, 'designed': BL, 'proposed': GR, 'unknown': RD, 'existing': INK}
s = S(960, 410)

def dev(x, y, w, h, head, lines, k, tag=1):
    s.r(x, y, w, h, '#fff', SC[k], 1.6)
    s.t(x + 7, y + 16, head, 12.5, INK, 600, 'start', 0)
    for i, l in enumerate(lines): s.t(x + 7, y + 31 + 14 * i, l, 12, GR, 400, 'start', 0)
    if tag and k != 'existing': s.t(x + 7, y + 31 + 14 * len(lines), ST[k][1], 12, SC[k], 600, 'start', 0)
def fuse(x, y): s.r(x, y - 6, 20, 12, '#fff', INK, 1.3)
def con(x, y, lab=''):
    s.l(x, y, x + 24, y - 8, INK, 2); s.c(x, y, 2.3, INK, INK); s.c(x + 24, y, 2.3, INK, INK)
    if lab: s.t(x + 12, y - 12, lab, 12, INK, 600, 'middle')

# mains to the main supply
dev(0, 150, 112, 60, 'Receptacle', ['circuit N17,', 'breaker not read'], 'existing')
s.l(112, 178, 128, 178, INK, 2.4)
dev(128, 154, 74, 52, 'GFCI', ['group open'], 'proposed', 0)
s.l(202, 178, 216, 178, INK, 2.4)
s.r(216, 118, 150, 120, '#fff', RD, 2.2)
for i, (t, z, c, wt) in enumerate((('24 V main supply', 13.5, INK, 600), ('one for the layout', 12, GR, 400), ('host decision,', 12, GR, 400), ('27 December', 12, GR, 400), ('rating: not known', 12, RD, 600), ('model: not known', 12, RD, 600))):
    s.t(224, 138 + 16 * i, t, z, c, wt, 'start', 0)
s.l(366, 178, 388, 178, INK, 3); s.l(388, 34, 388, 286, INK, 3)

# branch a: always on, buck converters to the huts
y = 40; s.l(388, y, 404, y, INK, 2.4); fuse(404, y); s.l(424, y, 446, y, INK, 2.4)
dev(446, 16, 176, 60, 'Buck converters', ['24 V to 12 V; place not set'], 'unknown')
s.l(622, y, 642, y, INK, 2.4)
dev(642, 16, 158, 60, 'Turnout and zone huts', ['12 V, replaces the', 'separate 12 V supplies'], 'designed', 0)
s.t(826, 30, 'Not cut by any stop:', 12, INK, 600, 'start'); s.t(826, 45, 'huts stay up and report', 12, GR, 400, 'start'); s.t(826, 60, 'which track is dead', 12, GR, 400, 'start')

# branches b: one fused pair per machine, through the master stop relays
s.t(404, 98, 'fuse', 12, GR, 400, 'start'); s.t(826, 98, 'With no 24 V', 12, GR, 600, 'start')
M = [('Fridge', 'a', 'Rev H, 2.0 A (E)', 'motor stops'), ('Track lift', 'a', 'Rev H, 3.0 A (E)', 'motor stops'), ('Unloader', 'b', 'board open, 1.6 A (E)', 'plates spring open'),
     ('Wall lift', 'b', 'Rev H, 2.2 A (E)', 'brake grips'), ('Hatch 1', 'a', 'stepper up to 1.2 A', 'spring opens panel'), ('Hatch 2', 'b', 'stepper up to 1.2 A', 'spring opens panel')]
for i, (m, g, load, nop) in enumerate(M):
    y = 116 + 30 * i
    s.l(388, y, 404, y, INK, 2.2); fuse(404, y); s.l(424, y, 440, y, INK, 2.2)
    con(440, y); s.l(464, y, 484, y, INK, 2.2); con(484, y); s.l(508, y, 600, y, INK, 2.2)
    s.r(600, y - 9, 30, 18, '#fff', GR, 1.3); s.t(615, y + 4, 'TB', 12, INK, 600, 'middle', 0); s.l(630, y, 642, y, INK, 2.2)
    s.r(642, y - 11, 172, 22, '#fff', SC['designed'] if 'Rev H' in load or 'stepper' in load else GR, 1.4)
    s.t(648, y + 4.5, f'{m} ({g}): {load}', 12, INK, 400, 'start', 0)
    s.t(826, y + 4.5, nop, 12, INK, 400, 'start')
s.t(444, 106, 'K-S1', 12, INK, 600, 'start'); s.t(486, 106, 'K-S2', 12, INK, 600, 'start')
s.t(404, 290, 'Each branch: W17, 1.31 mm2 (16 AWG) pair, 4 to 8 m (13 to 26 ft)', 12, GR, 400, 'start')
s.t(826, 296, 'Huts dark: their blocks', 12, INK, 600, 'start'); s.t(826, 311, 'read occupied; no train', 12, GR, 400, 'start'); s.t(826, 326, 'is sent into them', 12, GR, 400, 'start')

# master stop coil control
y0 = 318
chain(s, y0, 44, [(0, 150, ['Stop loop supply', '24 V 1 A, floating']), (170, 170, ['MS1, ES5, MS2, ES6', '2 NC each, 2 channels']), (360, 100, ['SR-M', 'safety relay'])])
s.l(460, y0 + 22, 470, y0 + 22, BL, 1.6, '4 3'); s.l(470, y0 + 22, 470, 290, BL, 1.6, '4 3'); s.t(476, 306, 'coils of K-S1a, K-S1b, K-S2a, K-S2b', 12, BL, 400, 'start')
s.t(476, y0 + 40, 'RESET M through the rest contacts of all four K-S:', 12, GR, 400, 'start'); s.t(476, y0 + 55, 'refused while one is welded. Broken loop wire = stop.', 12, GR, 400, 'start')
s.t(0, 404, 'Proposed. K-S: Omron G7SA-3A1B, 24 V coil, force-guided. TB: machine terminal block with 100 uF 50 V and a clamp below 38 V. Groups a and b as in the stop design. Fuse ratings not set.', 12, GR, 400, 'start')

left = ul(['<b>One main in place of six supplies:</b> the stop design had one Class 2 (power-limited, about 100 W) supply per machine, so a fault stopped one machine. One 24 V main above 100 W is not Class 2: each branch then depends on its own fuse, sized to its cable.',
           '<b>A main supply fault</b> stops every machine and darkens every hut at once. The blocks then read occupied and no train is sent: the system fails toward stop.',
           '<b>RESET M</b> closes live 24 V onto 4 to 8 m of W17 with the board switch J2 open: the swing can reach toward twice the supply, past the 38 V regulator limit. The TB damping is for that.'])
right = ul(['<b>Known loads:</b> four machines 8.8 A (E: 2.0 + 3.0 + 1.6 + 2.2). Not known: hatch motor 24 V load, hut load through the bucks. Main rating: not known until both are set.',
            '<b>Not known:</b> main supply model; buck converter model and place; branch fuse ratings; whether the stop loop supply also comes from the main; whether the test oval changes from its two 12 V supplies.',
            '<b>Track power stays apart:</b> the two 15 V 5 A supplies of the command station and booster are not part of this.'])
body = s.html() + f'<div class="row" style="margin-top:6px;gap:22px"><div style="flex:1.1">{left}</div><div style="flex:1">{right}</div></div>'
foot = ('Host decision of 27 December: one 24 V main supply with buck converters in place of separate 12 V supplies; ratings and models not known. Branches, relays, damping and loads (E): stop design and lift and hatch design (proposed, 25 December), brought forward to the one-supply arrangement. '
        'Hatch motor: wall hatch design (open). Rev H: open board design. Sources: fact sheet A (H-69 to H-75, P-44 to P-57) and corrections.')
finish(__file__, land('24 V Main Supply to the Beer-Handling Equipment and Huts', body, foot=foot))
