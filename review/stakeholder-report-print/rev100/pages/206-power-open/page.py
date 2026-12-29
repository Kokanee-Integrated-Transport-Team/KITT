import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

R = lambda t: f'<span class="rd"><b>{t}</b></span>'
fail = table(['Fault', 'What happens', 'What limits it'], [
    (R('Ordinary USB lead on isolator 1'), 'its 5 V keeps the command station logic alive through a stop', 'lead with no 5 V conductor; check the display is dark with the stop pressed'),
    (R('Stop contact welds'), 'the stop has no effect', 'pull the stop plug from the wall and the five board plugs'),
    (R('Train across a cut as CS-MAIN drops'), 'booster output feeds the CS-MAIN bus and its own RailSync input: steady DC', 'ended by the 100 ms RailSync rule'),
    (R('Booster processor hangs'), 'hardware still copies RailSync; steady DC possible through a train on a cut; screen can show track off', 'only the stop and a watchdog'),
    (R('Supply folds back on a dead short'), 'board browns out, restarts STOPPED; booster stays off', 'broker alarm: restart under load'),
    (R('Booster out of phase'), 'short at the first wheel across a cut', 'phase test: black rails joined through 1 kohm, AC between reds near 0 V in phase, about 30 V out'),
    (R('Mains on one rail'), 'nothing flows; the whole track sits at 120 V to earth', 'nothing: floating protects equipment, not people'),
    (R('Mains across both rails'), 'both drivers, probably both supplies and every decoder lost', 'each tap passes 94 to 118 mA until its fuse opens'),
    (R('K-T closes onto the board (full size)'), 'live 15 V onto about 330 uF with nothing to limit the surge', 'relay switches 6 A at most; open test item')], (176, 268, None))

conf = table(['Topic', 'Older source', 'Newer source', 'Standing'], [
    ('Where the stop cuts', 'oval draft: 120 V side', 'stop design: 15 V and 24 V supply outputs, drawn for one supply per machine', 'none adopted'),
    ('Trip current', 'main files: 5000 mA default', 'oval: 3000 and 2000 mA; lift design: 2.0 A', 'host decision'),
    ('Supply voltage', 'main files: 12 V', 'kits bought with 15 V 5 A', 'main not updated'),
    ('RailSync source', 'host: a dedicated command station output', 'oval: CS-MAIN bus through 1.8 kohm', 'open, for this report'),
    ('RailSync loss handler', 'host: required before any live run', 'oval: none, so the firmware switch-off stays', 'open'),
    ('Wellness route', 'one owner: reversing section', 'host: no reversing section', 'open between owners'),
    ('Cleaning rule', 'safety rules: four feeder plugs', 'oval: five plugs, plus node track plugs', 'safety rules in force'),
    ('Firmware retry', 'lap-test notes: every 10 s', 'oval, from source: 40 ms', 'not settled')], (124, 196, 232, None))

nk = [('15 V supplies: maker, earthing, short-circuit behaviour', 'host, at arrival'), ('Which board is the booster; firmware version', 'host, at arrival'),
      ('Track voltage against supply voltage', 'coordinator, bench'), ('Trip current, 3.0 or 2.0 A', 'host'),
      ('Stop: where it cuts, which part', 'host; coordinator'), ('RailSync source; booster in Phase 1', 'host'),
      ('Polarity swap device, flip time', 'coordinator, bench'), ('Loco currents, keep-alive run-on', 'host, bench'),
      ('Rail resistance (coin test)', 'coordinator'), ('Tap fuse part', 'coordinator'),
      ('Circuit N17 breaker and sharers', 'host'), ('24 V supply models, leakage', 'lift and hatch designers'),
      ('Control enclosure location', 'host'), ('Start-up order of 12, 15, 24 V', 'coordinator'),
      ('Isolators arrived', 'host'), ('New triangle option of 27 December', 'host')]
rows = [(nk[i][0], nk[i][1], '<b>' + nk[i + 1][0] + '</b>', nk[i + 1][1]) for i in range(0, len(nk), 2)]
nkt = table(['Not known', 'Who finds out', 'Not known', 'Who finds out'], rows, (210, 118, 222, None))

body = ('<h2 style="margin-top:2px">Failure Cases</h2>' + fail
        + '<p style="margin:2px 0 0"><b>Not covered:</b> steady DC of one polarity on an output is not seen, and no screen text means safe to touch; a stop does not free a trapped hand.</p>'
        + '<h2>Conflicts Between Sources</h2>' + conf + '<h2>Not Known</h2>' + nkt)
foot = ('Failure cases from the test oval draft (designed) unless marked; full size from the stop design (proposed). Five board plugs: two green on each board and the booster RailSync plug. '
        'Sources: test oval system definition, section 9 (24 December); stop design (25 December); safety rules and lap-test notes on main; host decisions to 27 December.')
finish(__file__, port('Track Power: Failures, Conflicts, Not Known', body, foot=foot))
