import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

s = Lad(960, 292)
P = 90
# rails: track power through four relay contacts in series, both rails
x, c = s.row(34, 'Rails', 'track output, both rails', [('K4a', 'hatch relay', 1), ('K4b', 'hatch relay', 1), ('K-R1', 'rail relay', 1), ('K-R2', 'rail relay', 1)], None, 1, pitch=P, tail=20)
s.box(x, 34, 'tap 2', 64, 1, fill=1); s.l(x + 64, 34, x + 84, 34, GN, 2); s.box(x + 84, 34, 'BD20', 64, 1, fill=1); s.l(x + 148, 34, x + 168, 34, GN, 2)
s.box(x + 168, 34, 'dead section, both rails cut', 210, 1, fill=1)
s.t(x + 32, 62, 'read on A12', 12, GR, 400, 'middle'); s.t(x + 116, 62, 'detector', 12, GR, 400, 'middle'); s.t(x + 273, 62, 'A or B; length below', 12, GR, 400, 'middle')
# clear lines feed the rail relay coils
x1, _ = s.row(112, 'Clear line 1', '12 V, 0.25 A fuse', [('T1', 'photorelay', 1), ('SR-3', 'stop relay', 1), ('S-CLR1', 'machine clear', 1), ('U1', 'arm 1 up', 1), ('K-TMR', 'A only, timer', 1), ('K-H', 'pole 1', 1)], ('K-R1 coil', 92, 'coil'), 1, pitch=P, tail=20)
x2, _ = s.row(190, 'Clear line 2', '12 V, same fuse', [('T2', 'photorelay', 1), ('SR-4', 'stop relay', 1), ('S-CLR2', 'machine clear', 1), ('U2', 'arm 2 up', 1), ('K-TMR', 'A only', 1), ('HUT', 'A only, points', 1), ('K-H', 'pole 2', 1)], ('K-R2 coil', 92, 'coil'), 1, pitch=P, tail=20)
s.t(x1 + 8, 108, 'diode and 15 V zener', 12, GR); s.t(x1 + 8, 122, 'across each K-R coil', 12, GR)
x3, _ = s.row(262, 'Hold relay K-H', '5 V switched by K-KA', [('K-KA', 'keep-alive', 1), ('D6', 'node output', 1)], ('K-H coil', 82, 'coil'), 1, pitch=P, tail=20)
s.note(x3 + 22, 238, ['Hold and keep-alive', 'K-KA holds only while the main loop pulses D7.', 'Frozen program: K-KA drops, K-H opens: rails dead.', 'Drawn LIVE, every contact closed. At A, S-WAIT lies parallel to S-CLR1.'])
s.t(560, 104 - 64, '', 12)

heads = ['Between the cuts', 'Lift design', 'Barrier arms design', 'Backing design']
rows = [('A', '1.65 m with 3 s keep-alive, 1.13 m without', '2.00 m', '1.00 m each side, 2.00 m in all'),
        ('B', '1.97 m with 3 s keep-alive, 1.45 m without', '2.20 m', '1.10 m each side; 1.04 m needed')]
left = '<h2>Dead rail length <span>(three proposals, not decided; nothing measured; sections level)</span></h2>' + table(heads, rows, (60, 168, 92, None))
heads2 = ['Part', 'Model', 'Status']
rows2 = [('K-R1, K-R2', 'Omron G7SA-2A2B 12 V, 30 mA; arms design: G7SA-3A3B, 41.7 mA, socket P7SA-14', st('proposed')),
         ('K-H, K-KA', 'Omron G2R-2 5 V, per zone node', st('proposed')),
         ('T1, T2', 'Toshiba TLP241A photorelay, fed from the K-KA switched 5 V', st('proposed')),
         ('K4a, K4b', 'Omron G7SA-3A3B 24 V, 20.8 mA; hatch relays, see the hatch pages', st('proposed')),
         ('SR-3, SR-4', 'contacts of the machine stop relay (24 V, two channels); model not chosen', st('proposed')),
         ('Node supply', 'buck converter, 24 V main to 12 V (replaces the GST40A12); rating, model not known', st('unknown'))]
left += '<div style="margin-top:8px">' + table(heads2, rows2, (90, 330, None)) + '</div>'
right = '<h2>How the cut works, and run-on</h2>' + ul([
    '<b>K-H opens within 20 ms</b> on HOLD, a clear line opening, tap 1 or tap 2 dark for 250 ms, FAULT, or a start; at A also when the opening beam is blocked 50 ms. Only RELEASE closes it.',
    '<b>Overrun cut: up to 70 ms</b> (K-H 20 ms, relay release under 50 ms, bench B29); figure accepted for the report. Backing design estimate: 20 to 40 ms. Neither measured.',
    '<b>Run-on</b>, distance travelled after the rails go dead: 0.05 m from Slow, 103 mm/s (estimate); simulated 9 to 300 mm. Measured per locomotive (bench T9, T10); the result sets the dead rail length.',
    '<b>Stored power:</b> a 3 s keep-alive adds 0.26 m; such locomotives are barred until measured.',
    '<b>Pushed cars:</b> dead rails stop the locomotive, not a car ahead of it. A, 1.00 m, car leading: 68 % stop before the arm, worst 0.14 m before the machine (simulated).',
    '<b>Timer K-TMR, A only:</b> decided 60 s up per raise; the arms design proposes 47 s of live rails; not settled.',
    '<b>States:</b> only LIVE (both relays in, tap 2 live) counts as free; a detector on dead rails reads empty.'])
body = s.html() + f'<div class="row" style="margin-top:4px;gap:22px"><div style="flex:1.12">{left}</div><div style="flex:1">{right}</div></div>'
foot = ('Same circuit at A and B; K-TMR and HUT at A only. B has no points and no timer; it adds guard beams 0.90 m from the lift centre that cut all track by wire. '
        'Sources: lift and hatch design (sections 2, 3.1, 4.1, 4.4, 5; bench B29), barrier arms design (sections 3, 5), backing design (sections 1, 5), all proposed, 25 December; host values for the report, 26 December.')
finish(__file__, land('Dead Rails and Run-On at A and B', body, foot=foot))
