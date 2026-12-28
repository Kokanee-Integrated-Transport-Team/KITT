import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': GN, 'bought': AMD, 'designed': BL, 'proposed': GR, 'unknown': RD}
s = S(720, 76)
B = [(0, 96, ['Wall outlet', '120 V, 15 A'], INK), (116, 110, ['TRACK POWER', 'STOP, latching'], GR), (246, 112, ['2 supplies', '15 V 5 A'], AMD),
     (378, 118, ['command station', 'and booster'], AMD), (516, 96, ['4 outputs', 'trip in firmware'], BL), (632, 88, ['rails laid', 'B1 to B6'], GN)]
chain(s, 6, 50, [(x, w, l, c) for x, w, l, c in B])
s.t(0, 71, 'Box colour = status, as in the tables below (test oval).', 12, GR)

how = ul([
    '<b>DCC</b> (Digital Command Control): one bipolar square wave on the two rails, switched from the 15 V supply, is both the locomotive supply and the command signal. Track voltage equal to supply voltage: not yet measured.',
    '<b>Command station:</b> a DCC-EX EX-CSB1 board. Its ESP32 processor forms the DCC packets; two TI DRV8874 H-bridge drivers (they switch the supply across the rails in either polarity) feed track A and track B, 5 A each.',
    '<b>Booster:</b> a second EX-CSB1, set as booster in firmware. It copies the command station waveform from a two-wire RailSync input (J110, an optocoupler: signal by light, no conductive path) and drives two more outputs from its own 15 V supply.',
    '<b>Track outputs</b> are separated by cuts in both rails, placed where the final layout needs them. Each output trips in firmware on overcurrent and stays off until an operator restores it (host decision).',
    '<b>Stop:</b> the latching TRACK POWER STOP removes both 15 V supplies. The Pi, turnout nodes and hut 0 stay powered so they report which outputs are dead.',
    '<b>Nodes</b> read DCC through fused taps and optocouplers: a dead output gives no throw, no proceed.'])

cmp = table(['', 'Test oval', 'Full-size Phase 1'], [
    ('Design state', 'system definition draft, revision 4: designed', 'stop design, lift and hatch design, turning design: proposed'),
    ('Boards', 'command station and booster, bought', 'the same two boards, after the oval tests pass'),
    ('Track outputs', 'CS-MAIN (B1, B2), A1 (B3, B4), A2 (B5, B6), CS-PROG', 'not settled: three outputs, or one for the Windermere loop'),
    ('Trip setting', '3000 mA command station, 2000 mA booster', '3.0 or 2.0 A: host decision outstanding'),
    ('Stop cuts', '120 V side of both 15 V supplies', '15 V supply outputs, relays K-T1, K-T2'),
    ('Reversing', 'none', 'reversing sections proposed: Windermere, Port'),
    ('Hut supplies', 'PSU-A, PSU-B, 12 V', 'one 24 V main, bucks to 12 V; ratings not known')], (96, 300, None))

hw = table(['Part', 'Model', 'Qty', 'Status'], [
    ('Command station, booster', 'DCC-EX EX-CSB1 kit, 15 V 5 A supply; due 4 to 12 January 2027', '2', st('bought')),
    ('Motor shield', 'EX-MotorShield8874 (BOM); state after the fault not known', '1', st('bought')),
    ('USB isolators', 'Adafruit 2107; arrival not recorded', '4', st('bought')),
    ('Occupancy detectors', 'NCE BD20: 4 in hand, 3 more ordered', '7', st('bought')),
    ('Strips, tap fuses, buses', 'TS-MAIN, TS-A1, TS-A2, TS-PROG; 32 mA fuses; 1.31 mm2 (16 AWG)', 'lot', st('designed')),
    ('TRACK POWER STOP', 'POWERTEC 71755 paddle switch, 120 V 9 A, candidate', '1', st('proposed')),
    ('Insulated rail joiners', 'code 100, for 8 cuts', '16', st('unknown')),
    ('Full-size stop and 24 V', 'safety relays, K-T, K-S; 24 V main and bucks', 'set', st('proposed'))], (150, 400, 40, None))

today = ul(['<b>Power ban</b> since the 15 December 2026 fault. Nothing in this chapter is powered.',
            '<b>Return conditions</b> (host decision): isolators in every USB link, each 0 V floating; fault items checked; main branch audited; all recorded. None met. Each power-on then needs a yes from the host or operator.',
            '<b>GFCI</b> (trips on a small leakage current to ground): required for the full layout only. None fitted.'])
body = s.html() + '<h2>How the Rails Are Fed</h2>' + how + '<h2>Test Oval and Full-Size Layout <span>(what the oval proves before the shelves)</span></h2>' + cmp + '<h2>Hardware Status</h2>' + hw + '<h2>Power Today</h2>' + today
foot = 'Sources: test oval system definition, revision 4 (draft, 24 December); EX-CSB1 part file and published design; stop design, lift and hatch design, turning design (proposed, 25 December); host decisions to 27 December; host expense list; safety rules on main.'
finish(__file__, port('Track Power and DCC', body, foot=foot))
