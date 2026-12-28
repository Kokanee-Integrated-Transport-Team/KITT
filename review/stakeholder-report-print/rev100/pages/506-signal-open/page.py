import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

R = lambda t: f'<span class="rd">{t}</span>'
T = lambda h: h.replace('<table>', '<table style="font-size:11.5px;line-height:1.16">', 1)
fail = T(table(['Failure', 'Result stated in the design'], [
    'Signals',
    ('Hut program hangs or resets', 'keep-alive times out in about 0.1 s: lamps, servo and frog feed drop together'),
    ('Aspect packets stop arriving', 'head falls to 439 after the hut window, 1250 ms in the oval draft'),
    (R('K-KA contact welds'), 'a hung hut keeps its last lamps; found only at the next start (lamp rail read on D29)'),
    (R('Timer input D7 floats in reset'), 'noise could hold K-KA in with no program; 10 kohm from D7 to 0 V advised'),
    (R('Command station hangs, power on'), 'heads fall to 439 after 1250 ms; trains run on at their last speed'),
    (R('Lamp conductor touches 0 V'), 'that lamp lights, a green included; nothing notices'),
    (R('LED burnt out'), 'light dark; no lamp current measured; automated moves do not read lamps'),
    (R('Wrong code, same speed'), 'passes the hut check; each signal and route to be tested once with the real program'),
    ('Tap B open (next track output)', 'that hut keeps its entry signal at 439 by its own check'),
    ('Next signal drops', 'signal behind may show 405 or 409 until report and refresh catch up (2.5 s freshness)'),
    'Block lights',
    ('Lamp +5 V conductor open', 'P and 2 to 4 dark: P dark means the fixture is not to be trusted'),
    (R('Shared 0 V of P and 5 open'), 'both warning lights dark; own 0 V for light 5 advised'),
    (R('Light 5 conductor open'), 'a stopped hut is not shown'),
    (R('BD20 of B1, 9 and 10 December'), 'read occupied with no train, cause not found: light 1 may light with no train'),
], (206, None)))

conf = T(table(['Topic', 'Older source', 'Governs (newer)'], [
    ('Lights per turnout', 'design document: 3 sets everywhere, 27', 'host: entry, main, siding forms, 12; document and program not changed'),
    ('Beam broken by the train', 'design document: fouled beam gives 439', 'host: a train holding the route keeps it; points must still prove'),
    ('Lamp driver', 'one PCA9685 per hut', 'plain pins, TBD62083APG (working assumption); choice open'),
    ('Timing', 'refresh 1 s, window 2.5 s, output 1.0 s', 'oval draft: 500 ms, 1250 ms, 250 ms; ' + R('not settled')),
    ('Block light colours', 'main branch: 3 white, 2 red', 'host: P lunar white, 1, 2 red, 3 white, 4, 5 yellow'),
    ('Track output cuts', 'host: no signal leads across a cut', 'design document: not possible by cuts alone; cuts go where the final layout needs them (host, 27 December)'),
    ('Relays in the hut', 'parts list: screw sockets', 'G2R-1-E and G2R-2 do not fit them (found 25 December)'),
], (128, 216, None)))

nk = T(table(['Not known', 'Who', 'Not known', 'Who'], [
    ('LED model, voltage, current', 'host, coordinator', 'Lamp fuse part, 0.5 or 0.25 A', 'host decides'),
    ('Light 5 LED type; start at 220 ohm', 'bench test', 'Resistor value per colour', 'bench test'),
    ('Colour and channel per pin; plug pins', 'coordinator', 'Terminal board, hut box', 'coordinator'),
    ('Driver; Mega or Nano; per pair or not', 'host', 'Design document, program updated', 'coordinator'),
    ('DCC-EX version, new command station', 'coordinator, bench', 'Packet burst time, hut window', 'bench test'),
    ('Crushed cable: false green possible', 'bench test', 'Flash rate and other owner questions', 'host'),
    ('Signals at arms and hatches', 'arm, hatch designers', 'Mast positions, wire lengths', 'coordinator, site'),
    ('K-KA pole 2 proves pole 1 open', 'coordinator', 'BD20 fast enough for 20 ms test', 'bench test'),
    ('Number of block light fixtures', 'host', 'Light order seen from the aisle', 'coordinator'),
    ('No plug at the foot, block lights', 'host', 'Data path for lights 3 and 4', 'host approves'),
    ('Junction signals: train may stop on a leg', 'coordinator', '24 V supply, buck converters: models', 'coordinator'),
], (196, 92, 196, None)))

body = ('<h2 style="margin-top:4px">Failure Cases <span>(red: not covered or open; these set the bench tests)</span></h2>' + fail + '<h2>Conflicts Between Sources <span>(the newer governs; the older document still needs its change)</span></h2>' + conf + '<h2>Not Known <span>(and who settles each)</span></h2>' + nk)
foot = ('Signals at barrier arms and hatches are not designed; junction signals are proposed on their own page. '
        'Sources: test oval system draft (proposed); CROR signal design document (open); pin-by-pin hut check; hardware check of 25 December; host decisions of 20 to 25 December; block lights document on the main branch.')
finish(__file__, port('Signals: Failures, Conflicts, Not Known', body, foot=foot))
