import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

def stepbox(s, x, y, w, h, n, head, lines, chk):
    c = BL if chk else GR
    s.r(x, y, w, h, BLF if chk else '#fff', c, 1.5, 3)
    s.t(x + 8, y + 18, str(n), 14, c, 600, 'start', 0)
    s.t(x + 26, y + 18, head, 12.5, INK, 600, 'start', 0)
    for i, l in enumerate(lines): s.t(x + 8, y + 35 + 14 * i, l, 12, GR, 400, 'start', 0)

# ---- power on, test oval ----
s = S(720, 204)
s.t(0, 13, 'Blue: a check that must pass, else no power', 12, BL)
W, H, G = 168, 80, 16
S1 = [('Feeders in', ['as the stage allows;', 'A2 plug out; stop', 'plugged in, ON not pressed'], 1),
      ('Always-on bar', ['Pi, nodes, hut 0 boot;', 'nothing moves, lamps', 'dark, frogs dead'], 1),
      ('ON at the stop', ['both boards boot', 'STOPPED, outputs off', '(start script: POWEROFF)'], 1),
      ('Broker started', ['operator starts it on', 'the Pi; it resets the', 'command station by pulse'], 0),
      ('Broker loop', ['Pi-alive latch 200', 'refreshed; speed 0 to', 'the session loco'], 0),
      ('Clear stop, power on', ['two operator commands:', '968, then 950; CS-MAIN', 'on, booster powers A1, A2'], 0),
      ('Outputs proven', ['each node sees valid DCC', 'within 250 ms; Pi sets', '241, 242; 950 sets 201'], 1),
      ('Lamp green', ['hut 0 shows track power', 'proven on; steps 6 to 8', 'under 1 s'], 0)]
for i, (hd, ls, ck) in enumerate(S1):
    r, c = divmod(i, 4); x = c * (W + G); y = 22 + r * (H + 22)
    stepbox(s, x, y, W, H, i + 1, hd, ls, ck)
    if c < 3: s.ar(x + W + 2, y + H / 2, x + W + G - 2, y + H / 2, GR, 1.4)
s.p(f'M{3 * (W + G) + W / 2} {24 + H}L{3 * (W + G) + W / 2} {24 + H + 12}L{W / 2} {24 + H + 12}', GR, 1.4); s.ar(W / 2, 24 + H + 11, W / 2, 24 + H + 23, GR, 1.4)

trip = table(['Event', 'What happens, in order', 'Restore'], [
    ('<span class="rd">Short on CS-MAIN</span>', 'driver limits current within microseconds; firmware cuts after 5 ms (driver fault line active) or 100 ms (current alone); off 40 ms, then re-powers and raises the overload event; handler 961 runs POWEROFF first, latches 203 and 202, stops every loco', 'only by a restart (the stop), then clear stop, power on'),
    ('<span class="rd">Short on A1 or A2</span>', 'booster cuts that output (5 or 100 ms), re-powers after 40 ms; its handler switches A1 and A2 off, latch 209; Pi clears 242 or 243; guard sequence 963: all off; other locos stopped about 0.45 s later', 'booster reset button or the stop; clear stop; power on'),
    ('<span class="rd">RailSync lost</span>', 'booster firmware switches both outputs off 100 ms after the last valid packet; no script handler involved', 'repair; clear stop; power on'),
    ('<span class="rd">Output not proven</span>', 'a node does not report its output live within 3 s of power on: sequence 965, full stop', 'clear stop; power on'),
    ('<span class="rd">Pi silent</span>', 'Pi-alive latch 200 not refreshed while power is commanded: sequence 964, full stop within 0.5 to 1.0 s', 'clear stop; power on')], (120, 420, None))

stop = ul(['<b>TRACK POWER STOP pressed:</b> both supplies lose 120 V and both boards go dead. A train coasts while the supplies drain (time not known). ON restarts both boards STOPPED, outputs off.',
           '<b>Script stop, sequence 960:</b> latch 202 (STOPPED), clear 205 and 201, stop every loco, wait 100 ms, POWEROFF. POWEROFF acts on the command station outputs only; the booster follows 100 ms after RailSync stops.',
           '<b>Return:</b> clear stop (968) is refused while the move lock, 203 or 205 is set; it resumes the locos at speed 0 and clears 202. Then a separate power on (950). After both, every loco is still at stop.'])

# ---- full-size return after a master stop ----
s2 = S(720, 102)
s2.t(0, 13, 'Full size, stop design (proposed): return after a master stop', 12.5, INK, 600)
R = [('Cause', ['removed;', 'buttons out']), ('Throttles', ['all to 0']), ('RESET M', ['machines', 'powered, still']), ('RESET 1, 2', ['at the hatches:', 'proven open']),
     ('RESET T', ['refused while', 'a hatch is shut']), ('RESET A, B', ['lift spots']), ('Confirm', ['clear stop,', 'speed 0,', 'power on'])]
w2, g2 = 92, 12
for i, (hd, ls) in enumerate(R):
    x = i * (w2 + g2); ck = hd in ('RESET T', 'RESET 1, 2')
    s2.r(x, 24, w2, 74, BLF if ck else '#fff', BL if ck else GR, 1.4, 3)
    s2.t(x + 6, 41, f'{i + 1}', 13, BL if ck else GR, 600, 'start', 0); s2.t(x + 20, 41, hd, 12, INK, 600, 'start', 0)
    for j, l in enumerate(ls): s2.t(x + 6, 58 + 14 * j, l, 12, GR, 400, 'start', 0)
    if i < 6: s2.ar(x + w2 + 1, 57, x + w2 + g2 - 1, 57, GR, 1.3)
after = ul(['<b>After the track stop button (EST) alone:</b> steps 1, 2, 5, 7. <b>After a hatch stop or a shut hatch:</b> steps 1, 2, 4 (that hatch), 5, 7.',
 'RESET T is accepted only through the rest contacts of K-T1 and K-T2: a welded relay contact refuses it.',
 '<span class="rd"><b>A 15 V supply fails and returns:</b></span> relay K-V drops the track safety relay; the track stays dead until RESET T.',
 '<span class="rd"><b>Very short dip, or K-V welded:</b></span> K-V may not drop; the command station then restarts STOPPED by its program only (weak point in the stop design).'])

body = ('<h2 style="margin-top:2px">Power On, Test Oval <span>(designed)</span></h2>' + s.html() + '<h2>Trips <span>(test oval, designed)</span></h2>' + trip
        + '<h2>Stop and Return <span>(test oval, designed)</span></h2>' + stop + s2.html() + after)
foot = ('Latches: on/off flags in the command station script (EX-RAIL, the DCC-EX scripting language). Firmware times from the DCC-EX source as read for the draft; the 40 ms retry differs from the 10 s on the main lap-test notes (not settled). '
        'Trip levels 3000 and 2000 mA not settled. Sources: test oval system definition, sections 7 to 9 (24 December); stop design, section 3.6 (proposed, 25 December); host decisions to 27 December.')
finish(__file__, port('Track Power: Trip, Stop and Return', body, foot=foot))
