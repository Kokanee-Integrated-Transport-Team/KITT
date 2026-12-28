import os, sys, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

# Cold box outline with its stated sizes, the text facts of the box, and the barrel shaft line. The release sequence is on 712.
s = S(720, 262)
k = 0.17; B = 246                                   # px per mm; base line
H1, H2, W, D = 1018 * k, 1268 * k, 246 * k, 285 * k
s.t(0, 13, 'Cold box outline, stated sizes in mm', 12.5, GR, 600)
x0 = 30; s.r(x0, B - H1, W, H1, '#fff', INK, 1.6); s.r(x0, B - H2, W, H2 - H1, '#fff', GR, 1.2, dash='4 3')
s.t(x0 + W / 2, B + 14, 'front', 12, GR, 400, 'middle')
s.dim(x0, B - H1 + 14, x0 + W, B - H1 + 14, '', ); s.t(x0 + W / 2, B - H1 + 30, '246', 12, INK, 600, 'middle')
s.dim(x0 - 10, B, x0 - 10, B - H1, ''); s.t(x0 - 14, B - H1 / 2, '1018', 12, INK, 600, 'middle', rot=-90)
x1 = 110; s.r(x1, B - H1, D, H1, '#fff', INK, 1.6); s.r(x1 + D, B - 22, 63 * k, 10, '#fff', BL, 1.4)
s.t(x1 + D / 2, B + 14, 'side', 12, GR, 400, 'middle')
s.dim(x1, B - H1 + 14, x1 + D, B - H1 + 14, ''); s.t(x1 + D / 2, B - H1 + 30, '285', 12, INK, 600, 'middle')
s.tt(x1 + D + 16, B - H2 + 10, ['1268 mm high with', 'the first cooling unit', 'on top (dashed)'], 12, GR, dy=14, head=0)
s.lead(x1 + D + 14, B - 30, x1 + D + 6, B - 18); s.tt(x1 + D + 16, B - 48, ['motor 63 mm out of', 'the back; height not stated'], 12, INK, dy=14, head=0)
s.tt(290, 34, ['**Can track:** 24 cans, one zig-zag track,', '9 ramps at 4&deg;, 30&deg; kicker at each turn',
               '**Insulation:** XPS 25 mm on the wall side and', 'the lift side, 50 mm back, top and bottom',
               '**Shell:** PETG liner, 3 mm sheet outside', '**Loading door:** clear, two 3 mm acrylic', 'panes, magnetic gasket',
               '**Outlet door:** about 11 g, 8 mm foam core,', 'closes by weight, opened by the can'], 12, INK, dy=16, head=0)
y0 = 66; xs = 520; s.t(xs, 13, 'Shaft line, warm side at right', 12.5, GR, 600)
s.r(xs, y0 - 22, 76, 44, '#fff', INK, 1.6); s.t(xs + 38, y0 + 4, 'barrel', 12, INK, 600, 'middle', 0)
s.r(xs + 78, y0 - 30, 14, 60, 'url(#ha)', GR, 1)
s.l(xs + 76, y0, xs + 112, y0, INK, 2.2); s.r(xs + 112, y0 - 7, 12, 14, '#fff', INK, 1.3)
s.r(xs + 124, y0 - 19, 38, 38, '#fff', BL, 1.6); s.l(xs + 162, y0, xs + 174, y0, INK, 2); s.r(xs + 174, y0 - 12, 8, 24, '#fff', INK, 1.3)
s.r(xs + 186, y0 - 22, 14, 8, '#fff', GR, 1.2); s.r(xs + 186, y0 + 14, 14, 8, '#fff', GR, 1.2)
s.tt(xs, y0 + 50, ['Barrel 76 mm dia., 144 mm long', 'Stainless shaft 5 mm through a', 'printed cartridge; flexible coupling', 'NEMA 17, 0.59 N.m, direct, no gears', 'Cam with HOME and LOAD lever', 'switches, motor tail shaft'], 12, INK, dy=15, head=0)

tq = [('Return stroke, tester', '3 cans, no friction', '1.06 N.m'), ('Return stroke, tester', '2 cans, no friction', '0.70 N.m'),
      ('Return stroke, tester', '1 can, no friction', '0.34 N.m'), ('Leaving HOME, tester', '3 cans, friction 0.3', '0.16 N.m'),
      ('Return stroke, full cold box', 'worst case, no friction', '0.92 N.m'), ('Return stroke, full cold box', 'with friction', 'about 0.4 N.m')]
fails = [('Barrel back-drive', 'loads above 0.59 N.m holding: steps lost; the switches re-reference'),
         ('Outlet door sticks', 'could stop a can under it'),
         ('Thermistor shorted or pinched', '<span class="rd">reads 0 V, taken as very hot: compressor runs without stopping;</span> open reads very cold'),
         ('Reset or trigger wire cut', 'relay box must be off (required; box not chosen)'),
         ('Can stalls in the outlet', 'no next cycle; sensor not chosen')]
nk = [('Cooling unit, refrigerant, mains statement', 'required before any build', 'lift designer'),
      ('Barrel hold method', 'required before link and live tests', 'lift designer'),
      ('Relay box model; thermistor pin, filter', 'compressor switching, sensor fault check', 'lift designer'),
      ('Can size, capacity, target temperature', 'sizes the box and the can track', 'host'),
      ('Gap behind the lift; box direction', 'box sized to the measured gap', 'coordinator, lift designer'),
      ('Time to deliver a can (10 s used: assumed)', 'sets how early the can is ordered', 'lift designer, bench'),
      ('120 V outlet, own circuit, GFCI', 'supply to the cooling unit', 'host')]
body = (s.html()
        + '<div class="row" style="gap:20px;margin-top:4px"><div style="flex:0 0 362px"><h2>Barrel torque <span>(est., against 0.59 N.m holding)</span></h2>' + table(['Case', 'Load', 'Torque'], tq, (150, 134, None))
        + '<p style="margin-top:4px">Why it matters: the return stroke exceeds the holding torque with 2 or 3 cans in the tester and with a full cold box (worst case); this decides the 3:1 gear stage question and the barrel hold.</p>'
        + '</div><div style="flex:1"><h2 class="rd">Failures</h2>' + table(['Failure', 'Result'], fails, (130, None)) + '</div></div>'
        + '<div class="row" style="gap:20px"><div style="flex:2"><h2>Not known</h2>' + table(['Item', 'Why it matters', 'Finds out'], nk, (196, 190, None))
        + '</div><div style="flex:1"><h2 class="rd">Conflicts</h2>' + ul(['<b>Dispenser:</b> servo in the main branch draft; NEMA 17 barrel in the lift designer&rsquo;s design (newer).',
                                                                          '<b>Cooling:</b> Peltier draft on main; donor compressor loop accepted by the host; a small whole fridge on top proposed later: not chosen.',
                                                                          '<b>Gap behind the lift:</b> about 300 mm, then about 248 mm: not measured.',
                                                                          '<b>Capacity:</b> 3-can tester; 24 cans in the design; open question to the host.']) + '</div></div>')
foot = (st('designed') + ' Concept and 3-can bench tester designed; nothing printed or tested; fridge parked until a cooling unit is chosen. Release sequence: Fridge: One Can per Order. '
        'The tester prints in two plates, about 306 g PLA, 7 h 51 min (lift designer&rsquo;s slice); plate layout and part sizes are in the lift designer&rsquo;s files, not in the repository. '
        'Sources: fridge issue body and comments of 20 to 27 December; fridge research and placeholder firmware on main.')
finish(__file__, port('Fridge: Cold Box, Barrel Drive, Open Items', body, foot=foot))
