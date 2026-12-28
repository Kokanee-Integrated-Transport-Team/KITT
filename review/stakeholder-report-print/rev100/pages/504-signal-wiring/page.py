import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

LAMP = {'g': '#19b24a', 'y': '#f0b400', 'r': '#e0202e'}
PL, PART, DK = '#e8742a', '#c9cbd0', '#2b2c30'
K = 2.6                       # px per mm, masts drawn to scale
SH = 380                      # shelf top
def mast(s, x, sets, vis, plate=0):
    """front view to scale from the mast CAD draft: base 2, foot 15 x 16 wide, mast 4.0 OD, head 8.6 wide; returns top y"""
    y = SH - 2*K; s.r(x-8*K, y, 16*K, 2*K, PART, GR, 1)
    y -= 15*K; s.r(x-8*K, y, 16*K, 15*K, PART, GR, 1.2, 1.5)
    y -= vis*K; s.r(x-2*K, y, 4*K, vis*K, PART, GR, 1)
    if plate: s.r(x-4.3*K, y+4*K, 8.6*K, 8.6*K, '#fff', DK, 1.2); s.t(x, y+11.2*K, 'A', 12, DK, 600, 'middle', 0)
    hh = 5.5 + sets*20.1 + (sets-1)*5 + 1.2; y -= hh*K
    s.r(x-4.3*K, y, 8.6*K, hh*K, DK, DK, 1, 3)
    for st_ in range(sets):
        for i, c in enumerate('ryg'):
            z = 5.5 + st_*25.1 + 6.7*(i+.5); s.c(x, y+(hh-z)*K, 2.5*K, LAMP[c], LAMP[c], .6)
    return y

s = S(960, 444)
# ---------------- masts to scale
s.r(0, SH, 390, 22, 'url(#ha)', GR, 1); s.r(0, SH, 390, 22, 'none', GR, 1.2)
xs = (60, 236, 348)
te = mast(s, xs[0], 2, 45); tm = mast(s, xs[1], 1, 45, 1); ts = mast(s, xs[2], 1, 15)
for x in xs:
    s.r(x-7*K/2-1, SH, 7*K+2, 22, '#fff', 'none', 0)
    s.l(x, SH-4, x, SH+40, PL, 3); s.l(x, SH+40, x+24, SH+40, PL, 3)
for x, top, v in ((xs[0], te, '113.9 mm'), (xs[1], tm, '88.8 mm'), (xs[2], ts, '58.8 mm')):
    s.dim(x-36, top, x-36, SH, '', x-36, top); s.t(x-42, (top+SH)/2, v, 12, INK, 400, 'middle', 1, -90)
s.t(xs[0], te-10, 'Entry', 13.5, BL, 600, 'middle'); s.t(xs[1], tm-10, 'Main', 13.5, BL, 600, 'middle'); s.t(xs[2], ts-10, 'Siding', 13.5, BL, 600, 'middle')
s.lead(xs[0]+12, te+40, 96, te+30); s.t(100, te+26, 'head 8.6 mm wide,', 12); s.t(100, te+40, '51.9 mm tall (two sets)', 12, GR)
s.lead(xs[0]+5, 300, 92, 300); s.t(96, 296, 'mast 4.0 mm OD,', 12); s.t(96, 310, '2.6 mm bore', 12, GR)
s.t(0, SH+60, 'Front views to scale, at 439 Stop; 5 mm lights at 6.7 mm pitch.', 12, GR)
s.t(xs[0]+30, SH+36, 'flat cable', 12, GR)

# ---------------- foot, section (6 px per mm)
F, X0, Y0 = 5.4, 660, 184           # X0: foot centre; Y0: shelf top
s.t(420, 14, 'Foot of the entry mast, section along the base', 13.5, INK, 600); s.t(420, 30, 'foot 22 x 16 x 15 mm, holds the resistor board', 12, GR)
bx0 = X0 - 19*F
s.r(bx0, Y0-2*F, 38*F, 2*F, PART, GR, 1.2)                          # base plate 38 long, 2 thick
s.r(X0-11*F, Y0-17*F, 22*F, 15*F, 'none', GR, 1.6, 2)              # foot 22 long, 15 tall
s.r(X0-11*F+1.2*F, Y0-17*F+5*F, 19.6*F, 10*F, '#fff', 'none', 0)  # hollow
s.r(X0-9.2*F, Y0-6*F, 18.4*F, 1.2*F, '#3d8a4a', '#2f6f3a', 1)     # resistor board 18.4 long
for i in range(6): xr = X0 - 6.35*F + i*2.54*F; s.r(xr-.9*F, Y0-8.2*F, 1.8*F, 2.2*F, '#d6b98a', '#8a6d3e', .8)
s.r(X0-2*F, Y0-17*F-24, 4*F, 24+4*F, PART, GR, 1.2)                # mast, 4 mm into the foot
s.l(X0, Y0-17*F-24, X0, Y0-9*F, BL, 2.4)                           # 7 conductors down the mast
s.r(X0-7*F, Y0-2*F, 14*F, 2*F, '#fff', 'none', 0)                  # slot 14 long
for xx in (X0-15*F, X0+15*F): s.r(xx-1.7*F, Y0-2*F, 3.4*F, 2*F, '#fff', GR, .8)
s.r(bx0-10, Y0, 38*F+20, 28, 'url(#ha)', GR, 1); s.r(X0-7*F, Y0, 14*F, 28, '#fff', 'none', 0); s.r(bx0-10, Y0, 38*F+20, 28, 'none', GR, 1.2)
s.r(X0-3.5*F, Y0-5*F, 7*F, 3*F, PL, PL, 1)                         # flat cable leaving the board
s.r(X0-4.2*F, Y0-4.6*F, 8.4*F, 1.4*F, '#f4f4f4', GR, 1)            # cable tie
s.p(f'M{X0-3.5*F:.0f} {Y0-2*F:.0f}V{Y0+40}', PL, 5); s.p(f'M{X0+3.5*F:.0f} {Y0-2*F:.0f}V{Y0+40}', PL, 5)
s.r(X0-3.5*F, Y0-2*F, 7*F, 42+2*F, PL, PL, 1)
s.lead(X0, Y0-19*F, X0+70, Y0-19*F-12); s.t(X0+76, Y0-19*F-14, '7 conductors from the lights,', 12, INK, 600); s.t(X0+76, Y0-19*F, '0.05 mm² (30 AWG): 1 common +5 V, 6 lamps', 12, GR)
s.lead(X0+5*F, Y0-7.6*F, X0+150, Y0-60); s.t(X0+154, Y0-64, 'board 12.4 x 18.4 mm:', 12, INK, 600); s.t(X0+154, Y0-50, '6 x 470 ohm at 2.54 mm', 12, GR)
s.lead(X0-4*F, Y0-4*F, bx0-16, Y0-62); s.t(bx0-20, Y0-66, 'cable tie: cannot pass', 12, INK, 600, 'end'); s.t(bx0-20, Y0-52, 'the slot, takes the pull', 12, GR, a='end')
s.lead(X0-15*F, Y0-F, bx0-16, Y0-22); s.t(bx0-20, Y0-26, 'M3 screw hole,', 12, INK, 600, 'end'); s.t(bx0-20, Y0-12, 'base 16 x 38 mm', 12, GR, a='end')
s.lead(X0+3.5*F, Y0+22, X0+150, Y0+12); s.tt(X0+154, Y0+8, ['slot 2 x 14 mm; shelf hole', '14 mm (9/16 in); flat cable', '10 x 0.08 mm² (28 AWG)'], 12, GR, dy=14, hc=INK)
s.t(bx0-20, Y0+20, 'shelf', 12, GR, a='end')

# ---------------- conductor order
C0 = 276
s.t(420, C0-14, 'Flat cable to the hut, conductor 1 to 10', 13.5, INK, 600)
N = [('+5 V', '', PL), ('green', 'main', LAMP['g']), ('+5 V', '', PL), ('green', 'siding', LAMP['g']), ('+5 V', '', PL), ('yellow', 'siding', LAMP['y']),
     ('yellow', 'main', LAMP['y']), ('+5 V', '', PL), ('red', 'main', LAMP['r']), ('red', 'siding', LAMP['r'])]
for i, (a, b, c) in enumerate(N):
    x = 420 + i*54; s.r(x, C0, 50, 18, c, 'none', 0, 4); s.t(x+25, C0+34, a, 12, INK, 600 if a == 'green' else 400, 'middle'); s.t(x+25, C0+48, b, 12, GR, 400, 'middle')
s.t(420, C0+68, 'Entry mast: upper set "main", lower set "siding". Main and siding masts: +5 V, green, +5 V, yellow, red.', 12, GR)
s.t(420, C0+84, 'Each green lies between two +5 V conductors, so a crushed neighbour gives +5 V, not 0 V. Subject to testing.', 12, INK)

# ---------------- one lamp circuit
R0 = 412
s.t(420, R0-22, 'One lamp, hut to hut', 13.5, INK, 600)
steps = [('lamp +5 V', 'after K-KA'), ('+5 V wire', 'cable, mast'), ('LED', '5 mm'), ('470 ohm', 'foot board'), ('lamp wire', 'mast, cable'), ('TBD output', 'on: 0 V'), ('hut 0 V', 'pin 9 GND')]
for i, (a, b) in enumerate(steps):
    x = 420 + i*77; s.r(x, R0-12, 71, 34, '#fff', BL if i in (5,) else GR, 1.2); s.t(x+35.5, R0+2, a, 12, INK, 600, 'middle', 0); s.t(x+35.5, R0+16, b, 12, GR, 400, 'middle', 0)
    if i: s.ar(x-6, R0+5, x-1, R0+5, INK, 1.4)

rows = [('Lamp conductor open', 'that light dark: the signal shows less than ordered', 'no lamp current is measured'),
        ('One +5 V conductor open', 'the other +5 V conductors still feed the mast', 'not sensed'),
        ('Green bridged to the +5 V beside it', 'green stays dark: it has no path to 0 V', 'not needed'),
        ('+5 V bridged to 0 V', 'lamp fuse trips: all signals, block lights P and 2 to 4 dark = 439', 'dark signal is 439'),
        ('<span class="rd">Lamp conductor touches 0 V</span>', '<span class="rd">that lamp lights, a green included</span>', '<span class="rd">not covered: nothing notices</span>'),
        ('LED burnt out', 'that light dark; CROR 27(b) applies', 'not covered: no current measured')]
tb = table(['Cable fault', 'Lamp shows', 'Detected'], rows, (230, 420, None))
body = s.html() + f'<div style="margin-top:4px">{tb}</div>'
foot = ('Currents at 470 ohm, calculated with typical forward voltages: red 6.3 mA, yellow 5.5 mA, green 3.8 mA (green voltage not verified); values chosen on the bench per colour. LED model not selected. '
        'No plug at the foot: wires go to the hut. ' + st('designed') + ' draft CAD, not printed; wiring ' + st('proposed') + '. '
        'Sources: mast CAD draft of 25 December; signal wiring sheet of 25 December; pin-by-pin hut check; check of the signal paper; host decisions of 25 December.')
finish(__file__, land('Signal Wiring: Mast to Hut', body, foot=foot))
