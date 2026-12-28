import os, sys, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

# One can out of the fridge: four states, side view, outlet on the right. Schematic; barrel 76 mm and can 66 mm drawn at 0.9 px/mm.
K = 0.9; RB, RC = 38 * K, 33 * K          # barrel and can radius
D0, RP = 24, 31                            # pocket circle: centre offset and radius (schematic, pocket shape not in a source)
PW_, PH, GAP = 228, 250, 16
s = S(960, PH)

def rot(x, y, a): c, n = math.cos(a), math.sin(a); return x * c - y * n, x * n + y * c
def barrel(cx, cy, phi, col=INK):
    """crescent: barrel disc minus pocket disc, pocket facing angle phi (degrees, SVG: 0 right, -90 up)"""
    xi = (D0 * D0 + RB * RB - RP * RP) / (2 * D0); yi = math.sqrt(RB * RB - xi * xi)
    a = math.atan2(yi, xi); pts = []
    for i in range(61): t = a + (2 * math.pi - 2 * a) * i / 60; pts.append((RB * math.cos(t), RB * math.sin(t)))
    b0 = math.atan2(-yi, xi - D0); b1 = math.atan2(yi, xi - D0)
    b0 = b0 + 2 * math.pi if b0 < 0 else b0
    for i in range(41): t = b0 + (b1 - b0) * i / 40; pts.append((D0 + RP * math.cos(t), RP * math.sin(t)))
    f = math.radians(phi); q = [rot(x, y, f) for x, y in pts]
    s.p('M' + 'L'.join(f'{cx + x:.1f} {cy + y:.1f}' for x, y in q) + 'Z', col, 1.7, f='#5a5c66')
def can(x, y, c=AM, st=INK): s.c(x, y, RC, c, st, 1.4); s.c(x, y, RC - 7, 'none', '#b8862a', 1)
def arc(cx, cy, r, a0, a1, c=BL):
    n = 24; pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    s.p('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts), c, 2.4, ex=f'marker-end="url(#m{c[1:]})"')

T = [('0', 'No beer ordered'), ('1', 'Load: 95&deg; back'), ('2', 'Release: 95&deg; forward'), ('3', 'Can on the cart')]
for i, (n, title) in enumerate(T):
    x0 = i * (PW_ + GAP); cx, cy = x0 + 66, 168
    s.r(x0, 0, PW_, PH, '#f3f4f7', LG, 1, 5)
    s.c(x0 + 16, 17, 10, BL, BL, 0); s.t(x0 + 16, 21.5, n, 13, '#fff', 600, 'middle', 0); s.t(x0 + 32, 22, title, 13.5, INK, 600, 'start', 0)
    # chute from the can track, cold box wall with the outlet door, ramp 5 degrees, lift cart
    s.l(cx - RC - 3, 34, cx - RC - 3, cy - RB - 6, GR, 1.6); s.l(cx + RC + 3, 34, cx + RC + 3, cy - RB - 6, GR, 1.6)
    wx = x0 + 128; s.r(wx, 34, 10, 104, 'url(#ha)', GR, 1)
    ry = lambda x: cy + RB - 4 + (x - (cx + 20)) * math.tan(math.radians(5))
    s.l(cx + 20, ry(cx + 20), x0 + 172, ry(x0 + 172), INK, 1.8)
    cxr, cyr = x0 + 196, 222                       # cart
    s.r(cxr - 26, cyr - 6, 54, 12, '#fff', BL, 1.6); s.l(cxr - 26, cyr - 6, cxr - 26, cyr - 30, BL, 1.6)
    sw_on = i == 3; sc = GN if sw_on else GR
    s.r(cxr - 6, cyr - 10, 12, 4, sc, sc, 0)
    if i == 0:
        barrel(cx, cy, 5); can(cx, cy - RB - RC)
        s.tt(wx + 16, 52, ['cans from', 'the can track'], 12, GR, dy=14, head=0); s.lead(wx + 14, 58, cx + 20, 70)
        s.l(wx + 5, 138, wx + 5, 176, BL, 2.4)      # door closed
        s.t(x0 + 8, PH - 8, 'HOME made; stepper off', 12, INK, 600, 'start')
        s.tt(cxr + 28, cyr - 52, ['lift cart', 'at bottom'], 12, GR, 'end', 14, 0)
    if i == 1:
        barrel(cx, cy, -90); can(cx, cy - 25); can(cx, cy - 25 - 2 * RC)
        arc(cx, cy, RB + 9, 172, 92); s.t(cx - 54, cy + 58, '95&deg; back', 12.5, BL, 600, 'start')
        s.t(wx + 16, 160, 'door', 12, GR); s.t(x0 + 104, 216, 'ramp 5&deg;', 12, GR)
        s.l(wx + 5, 138, wx + 5, 176, BL, 2.4)
        s.t(x0 + 8, PH - 8, 'LOAD made; can drops 17 mm', 12, INK, 600, 'start')
    if i == 2:
        barrel(cx, cy, 5); can(cx, cy - RB - RC)
        arc(cx, cy, RB + 9, 92, 172); s.t(cx - 54, cy + 58, '95&deg; forward', 12.5, BL, 600, 'start')
        xc = wx + 22; can(xc, ry(xc) - RC)
        s.l(wx + 5, 138, wx + 28, 150, BL, 2.4)     # door pushed open
        s.ar(xc + 10, ry(xc) - RC, xc + 34, ry(xc + 24) - RC, INK, 1.6)
        s.t(x0 + 8, PH - 8, 'HOME made; can rolls out', 12, INK, 600, 'start')
    if i == 3:
        barrel(cx, cy, 5); can(cx, cy - RB - RC)
        s.l(wx + 5, 138, wx + 5, 176, BL, 2.4)
        can(cxr, cyr - 6 - RC)
        s.t(x0 + 8, PH - 8, 'switch closed 1 s: lift rises', 12, GN, 600, 'start')

M = 'Main computer'
rows = [('R.O.N.A.L.D., as coded today', 'no order; lift reports BOTTOM', 'GO to the lift, ARMED back, then dispense to the fridge (fridge program not designed); proposed order: see Sequence and Proofs', 'can committed: a cancelled order is still delivered', 'lift reports BEER 1, then UP'),
        ('Barrel', 'at HOME, pocket to the outlet; stack on the round back', 'turns away from the outlet until the pocket faces up', 'turns to the outlet; next can rides on the round back', 're-homed on HOME before the next cycle'),
        ('Proven by', 'fridge chain: lift cart at bottom, guard shut (W22); door shut', 'LOAD switch (program)', 'HOME switch (program)', 'beer-on-cart switch, lift IN2 (program)'),
        ('If not proven', '<span class="rd">barrel cannot leave HOME</span>', 'cans drive the barrel into LOAD: 1.06 N.m (3 cans, tester) against 0.59 N.m holding (est.); steps lost, switches re-reference', 'door sticks: a can may stop under it; stalled-can sensor not chosen', 'no closure 30 s after GO: NOBEER, lift back to BOTTOM; under 1 s: ignored')]
tab = table(['', 'Step 0', 'Step 1', 'Step 2', 'Step 3'], rows, (96, 216, 216, 216, None))
sen = ul(['<b>Switch on the lift cart</b>, normally open as set in the program: the can lands on the cart and closes it.',
          '<b>Wired</b> from lift board IN2 (GP12) to 0 V; closed reads low = can on cart; pull-up: internal on the Rev G bench board, 10 k on Rev H.',
          '<b>1 s steady</b> within 30 s of GO, then the cart rises: as coded today (order station branch program, run document on main); proposed sequence: see Sequence and Proofs.',
          '<b>Type:</b> fitted in the built lift, not recorded; the lift designer states it.'])
bar = ul(['<b>HOME and LOAD:</b> two lever microswitches (KW11 / SS-5GL size) on the motor tail shaft, warm side.',
          '<b>Printed cam</b> on the motor tail shaft gives the HOME and LOAD positions each stroke; cam action: not known, lift designer.',
          '<b>Barrel hold without power:</b> required; brake, self-locking stage or counterweight not chosen.',
          '<b>Not chosen:</b> stalled-can sensor in the outlet (lift designer).'])
body = (s.html() + f'<div style="margin-top:6px">{tab}</div>'
        + f'<div class="row" style="margin-top:6px;gap:24px"><div style="flex:1"><h2>What sees the can on the cart</h2>{sen}</div><div style="flex:1"><h2>What sees the barrel position</h2>{bar}</div></div>')
foot = (st('designed') + ' Barrel, cam and switches: lift designer&rsquo;s design; 3-can bench tester not printed or tested; fridge parked until a cooling unit is chosen. ' + st('proposed') + ' Fridge chain: coordinator&rsquo;s paper design. '
        'Direction as written in the fridge issue: back = pocket turned away from the outlet to face up; forward = turned to the outlet. Barrel 76 mm dia., 144 mm long, one pocket; schematic, pocket shape not to scale. '
        'Sources: fridge issue body and comments of 20 to 27 December; order station branch lift program; delivery run document on main; lift and hatch design (proposed); host decisions of 27 December.')
finish(__file__, land('Fridge: One Can per Order', body, foot=foot))
