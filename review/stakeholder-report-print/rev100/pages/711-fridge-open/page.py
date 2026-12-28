import os, sys, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

s = S(720, 238)
s.t(0, 14, 'Release barrel, schematic, not to scale', 12.5, GR, 600)
# can track end, 4 degrees
k = math.tan(math.radians(4))
s.l(0, 66, 128, 66 + 128 * k, INK, 1.8)
for i, x in enumerate((26, 64, 102)): s.c(x, 66 + x * k - 17, 16, '#fff', GR, 1.3)
# barrel at LOAD: pocket up, can in it
cx, cy, R = 168, 128, 34
s.c(cx, cy, R, '#fff', INK, 1.8)
s.p(f'M{cx - 26} {cy - 22}A30 30 0 0 0 {cx + 26} {cy - 22}', BL, 1.6)
s.c(cx, cy - 26, 16, '#fff', BL, 1.6)
s.c(cx, cy, 4, INK, INK, 0)
s.p(f'M{cx - 50} {cy + 10}A52 52 0 0 0 {cx - 10} {cy + 50}', GR, 1.3, ex='marker-end="url(#m6c6d6f)"')
s.p(f'M{cx + 10} {cy + 50}A52 52 0 0 0 {cx + 50} {cy + 10}', BL, 1.3, ex='marker-end="url(#m0000dd)"')
s.t(cx - 58, cy + 62, '95&deg; back: LOAD', 12, GR, 600, 'end'); s.t(cx + 52, cy + 62, '95&deg; forward: HOME, can out', 12, BL, 600, 'start')
# wall, door, ramp, cart
s.r(258, 40, 14, 120, 'url(#ha)', GR, 1)
s.l(212, 150, 386, 150 + 174 * math.tan(math.radians(5)), INK, 1.8)
s.l(265, 108, 265, 146, BL, 2.4); s.c(265, 108, 2.4, BL, BL)
s.r(392, 158, 66, 16, '#fff', BL, 1.6); s.t(425, 192, 'lift cart', 12, INK, 600, 'middle')
L = [((60, 52), (0, 34), ['Can track: 24 cans, 9 ramps at 4&deg;, kicker at each turn']),
     ((265, 126), (280, 70), ['Outlet door: about 11 g, 8 mm foam core,', 'pushed open by the can (about 0.26 N)']),
     ((330, 156), (300, 228), ['Ramp 5&deg;; 0.31 to 0.37 m/s at the cart (est.)']),
]
s.t(cx, 214, 'Barrel 76 mm dia., 144 mm long, one pocket', 12, INK, 400, 'middle')
for q, to, ls in L: s.lead(to[0] + 2, to[1] - 4, q[0], q[1]); s.tt(to[0], to[1], ls, 12, INK, dy=14, head=0)
# axial view
y0 = 96; s.t(500, y0 - 44, 'Shaft line, warm side at right', 12.5, GR, 600)
s.r(500, y0 - 22, 92, 44, '#fff', INK, 1.6); s.t(546, y0 + 4, 'barrel', 12, INK, 600, 'middle', 0)
s.r(594, y0 - 30, 14, 60, 'url(#ha)', GR, 1)
s.l(592, y0, 628, y0, INK, 2.2); s.r(628, y0 - 7, 12, 14, '#fff', INK, 1.3)
s.r(640, y0 - 19, 38, 38, '#fff', BL, 1.6); s.l(678, y0, 690, y0, INK, 2); s.r(690, y0 - 12, 8, 24, '#fff', INK, 1.3)
s.r(702, y0 - 22, 14, 8, '#fff', GR, 1.2); s.r(702, y0 + 14, 14, 8, '#fff', GR, 1.2)
s.tt(500, y0 + 52, ['Stainless shaft 5 mm through a printed', 'cartridge; flexible coupling', 'NEMA 17, 0.59 N.m, direct, no gears;', '63 mm out of the back of the box', 'Cam with HOME and LOAD lever switches'], 12, INK, dy=14, head=0)

steps = [('1', 'none; stepper off at rest', 'barrel re-homed on HOME before each cycle', 'fridge board'),
         ('2', 'barrel 95&deg; back: pocket up, one can drops in', 'LOAD switch', 'fridge board'),
         ('3', 'barrel 95&deg; forward: can rolls out, through the door, onto the cart', 'HOME switch', 'fridge board'),
         ('4', 'cart waits; no next cycle if a can stalls in the outlet', 'beer-on-cart; stall sensor not chosen', 'lift board, fridge board'),
         ('5', 'cooling from the box probe', 'compressor off 3 to 5 min after a stop or start', 'fridge board')]
tq = [('3 cans in the tester', '1.06 N.m', R := ''), ('2 cans', '0.70 N.m', ''), ('1 can', '0.34 N.m', ''),
      ('Leaving HOME, 3 cans (friction 0.3)', '0.16 N.m', ''), ('Return stroke, no friction', '0.92 N.m', ''), ('Return stroke, with friction', 'about 0.4 N.m', '')]
tq = [(a, b) for a, b, c in tq]
fails = [('Barrel back-drive', 'loads above 0.59 N.m holding: steps lost; the switches re-reference'),
         ('Outlet door sticks', 'could stop a can under it'),
         ('Thermistor shorted or pinched', '<span class="rd">reads 0 V, taken as very hot: compressor runs without stopping;</span> open reads very cold'),
         ('Reset or trigger wire cut', 'relay box must be off (required; box not chosen)'),
         ('Can stalls in the outlet', 'no next cycle; sensor not chosen')]
nk = [('Cooling unit, refrigerant, mains statement', 'lift designer'),
      ('Barrel hold method', 'lift designer'),
      ('Relay box model; thermistor pin, filter', 'lift designer'),
      ('Can size, capacity, target temperature', 'host'),
      ('Gap behind the lift; box direction', 'coordinator, lift designer'),
      ('Time to deliver a can (10 s used: assumed)', 'lift designer, bench'),
      ('120 V outlet, own circuit, GFCI', 'host')]
body = (s.html()
        + '<h2>Release cycle <span>(lift designer&rsquo;s description)</span></h2>' + table(['', 'What moves', 'Checked', 'Device'], steps, (18, 330, 250, None))
        + '<div class="row" style="gap:20px"><div style="flex:0 0 300px"><h2>Barrel torque <span>(est., against 0.59 N.m)</span></h2>' + table(['Case', 'Torque'], tq, (210, None))
        + '</div><div style="flex:1"><h2 class="rd">Failures</h2>' + table(['Failure', 'Result'], fails, (130, None)) + '</div></div>'
        + '<div class="row" style="gap:20px"><div style="flex:1.1"><h2>Not known</h2>' + table(['Item', 'Finds out'], nk, (205, None))
        + '</div><div style="flex:1"><h2 class="rd">Conflicts</h2>' + ul(['<b>Dispenser:</b> servo in the main branch draft; NEMA 17 barrel in the lift designer&rsquo;s design (newer).',
                                                                          '<b>Cooling:</b> Peltier draft on main; donor compressor loop accepted by the host; a small whole fridge on top proposed later: not chosen.',
                                                                          '<b>Gap behind the lift:</b> about 300 mm, then about 248 mm: not measured.',
                                                                          '<b>Capacity:</b> 3-can tester; 24 cans in the design; open question to the host.']) + '</div></div>')
foot = (st('designed') + ' Concept and 3-can bench tester designed; nothing printed or tested; fridge parked until a cooling unit is chosen. Box about 285 x 246 x 1018 mm high. '
        'Sources: fridge issue body and comments of 20 to 27 December; lift control board order comments of 21 December; fridge research and placeholder firmware on main.')
finish(__file__, port('Fridge: Release, Failures, Not Known', body, foot=foot))
