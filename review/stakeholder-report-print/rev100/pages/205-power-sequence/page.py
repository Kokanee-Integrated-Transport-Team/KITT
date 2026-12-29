import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Takes the failure cases, conflicts and not-known items of the dropped page 206-power-open (27 December revision).

def stepbox(s, x, y, w, h, n, head, lines, chk):
    c = BL if chk else GR
    s.r(x, y, w, h, BLF if chk else '#fff', c, 1.5, 3)
    s.t(x + 8, y + 17, str(n), 14, c, 600, 'start', 0)
    s.t(x + 26, y + 17, head, 12.5, INK, 600, 'start', 0)
    for i, l in enumerate(lines): s.t(x + 8, y + 33 + 14 * i, l, 12, GR, 400, 'start', 0)

# ---- power on, test oval ----
s = S(720, 160)
s.t(2, 13, 'Blue: a check that must pass, else no power', 12, BL)
W, H, G = 168, 60, 16
S1 = [('Feeders in', ['A2 plug out; stop', 'plugged in, not on'], 1), ('Always-on bar', ['Pi, nodes, hut 0 boot;', 'frogs dead'], 1),
      ('ON at the stop', ['both boards boot', 'STOPPED, outputs off'], 1), ('Broker started', ['program on the Pi;', 'resets the command station'], 0),
      ('Broker loop', ['Pi-alive latch 200;', 'speed 0 to the loco'], 0), ('Clear stop, power on', ['two operator commands,', '968 then 950'], 0),
      ('Outputs proven', ['each node sees DCC in', '250 ms; 950 sets 201'], 1), ('Lamp green', ['hut 0: track power', 'proven on; under 1 s'], 0)]
for i, (hd, ls, ck) in enumerate(S1):
    r, c = divmod(i, 4); x = c * (W + G); y = 22 + r * (H + 18)
    stepbox(s, x, y, W, H, i + 1, hd, ls, ck)
    if c < 3: s.ar(x + W + 2, y + H / 2, x + W + G - 2, y + H / 2, GR, 1.4)
s.p(f'M{3 * (W + G) + W / 2} {22 + H}L{3 * (W + G) + W / 2} {22 + H + 9}L{W / 2} {22 + H + 9}', GR, 1.4); s.ar(W / 2, 22 + H + 8, W / 2, 22 + H + 18, GR, 1.4)

R_ = lambda t: f'<span class="rd">{t}</span>'
fail = table(['Event', 'What happens', 'Limit or way back'], [
    (R_('TRACK POWER STOP'), 'both supplies lose 120 V; train coasts while they drain (time not known)', 'ON: boards restart STOPPED'),
    (R_('Short on CS-MAIN'), 'cut after 5 or 100 ms; POWEROFF first; locos stopped', 'the stop; clear stop; power on'),
    (R_('Short on A1 or A2'), 'booster cuts; A1, A2 off; guard 963: all off', 'booster reset or the stop'),
    (R_('RailSync lost'), 'booster outputs off 100 ms after the last packet', 'repair; clear stop; power on'),
    (R_('Output not proven, Pi silent'), 'no live report in 3 s, or Pi-alive lost: full stop', 'clear stop; power on'),
    (R_('Train on a cut, CS-MAIN off'), 'booster feeds the CS-MAIN bus: steady DC', 'ended by the 100 ms RailSync rule'),
    (R_('Booster processor hangs'), 'steady DC possible through a train on a cut', 'only the stop and a watchdog'),
    (R_('Booster out of phase'), 'short at the first wheel across a cut', 'phase test before service'),
    (R_('Ordinary USB lead, isolator 1'), '5 V keeps the logic alive through a stop', 'lead with no 5 V conductor'),
    (R_('Stop contact welds'), 'the stop has no effect', 'stop plug out, then five board plugs'),
    (R_('Supply folds back on a short'), 'board restarts STOPPED; booster stays off', 'broker alarm'),
    (R_('Mains on one rail'), 'whole track at 120 V to earth; nothing flows', 'none: floating protects equipment only'),
    (R_('Mains across both rails'), 'drivers, supplies, decoders lost', 'tap fuses open at 94 to 118 mA'),
    (R_('K-T onto a board (full size)'), '15 V onto about 330 uF, surge not limited', 'open test item')], (184, 300, None))

s2 = S(720, 84)
s2.t(2, 13, 'Full size, stop design (proposed): return after a master stop', 12.5, INK, 600)
R = [('Cause', ['removed']), ('Throttles', ['all to 0']), ('RESET M', ['machines on']), ('RESET 1, 2', ['hatches open']),
     ('RESET T', ['refused if', 'a hatch is shut']), ('RESET A, B', ['lift spots']), ('Confirm', ['speed 0,', 'power on'])]
w2, g2 = 92, 12
for i, (hd, ls) in enumerate(R):
    x = i * (w2 + g2); ck = hd in ('RESET T', 'RESET 1, 2')
    s2.r(x, 22, w2, 58, BLF if ck else '#fff', BL if ck else GR, 1.4, 3)
    s2.t(x + 6, 38, f'{i + 1}', 13, BL if ck else GR, 600, 'start', 0); s2.t(x + 20, 38, hd, 12, INK, 600, 'start', 0)
    for j, l in enumerate(ls): s2.t(x + 6, 54 + 14 * j, l, 12, GR, 400, 'start', 0)
    if i < 6: s2.ar(x + w2 + 1, 51, x + w2 + g2 - 1, 51, GR, 1.3)
after = ul(['<b>After EST alone:</b> steps 1, 2, 5, 7. <b>After a hatch stop:</b> 1, 2, 4 (that hatch), 5, 7. A welded K-T contact refuses RESET T.',
            R_('<b>15 V supply fails and returns:</b>') + ' K-V drops the track safety relay; track dead until RESET T. ' + R_('<b>Very short dip, or K-V welded:</b>') + ' the command station restarts STOPPED by its program only (weak point).'])
open_ = ul(['<b>Return, test oval:</b> clear stop (968), refused while the move lock or a trip latch is set; then power on (950). After both, every loco is still at stop.',
            '<b>Open between sources:</b> where the stop cuts (oval: 120 V side; stop design: 15 V and 24 V outputs, drawn for one supply per machine); trip current 3.0 or 2.0 A; RailSync source, and the loss handler required before a live run that the oval leaves out on purpose; cleaning rule, four or five plugs; firmware retry, 40 ms or 10 s.',
            '<b>Not covered:</b> steady DC of one polarity is not seen, and no screen text means safe to touch. Other unknowns of this chapter: see Not Known: Who Finds Out.'])

body = ('<h2 style="margin-top:2px">Power On, Test Oval <span>(designed)</span></h2>' + s.html()
        + '<h2>Trips and Failures <span>(test oval, designed, unless marked)</span></h2>' + fail
        + s2.html().replace('<svg ', '<svg style="margin-top:6px" ', 1) + after + open_)
foot = ('Latches: on/off flags in the command station script (EX-RAIL). Firmware times from the DCC-EX source as read for the draft. Five board plugs: two green on each board and the booster RailSync plug. '
        'Sources: test oval system definition, sections 7 to 9 (24 December); stop design (proposed, 25 December); safety rules and lap-test notes on main; host decisions to 27 December.')
finish(__file__, port('Track Power: Trip, Stop and Return', body, foot=foot))
