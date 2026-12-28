import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

R = lambda t: f'<span class="rd">{t}</span>'
T = lambda h: h.replace('<table>', '<table style="font-size:11.5px;line-height:1.16">', 1)
# failure cases drawn at the place each occurs: signal path (top), block lights (bottom); red bar = not covered or open
d = S(720, 318)
def co(x, y, lines, red, up):
    """callout beside column x: bar joins it to the box (box top 82 or 214, box bottom 120 or 252)"""
    c = RD if red else GR; n = len(lines)
    d.tt(x + 8, y, lines, 12, GR, 'start', 14, 1, RD if red else INK)
    if up: d.l(x + 3, y - 11, x + 3, up, c, 2)
    else: d.l(x + 3, y - 18, x + 3, y + 14 * (n - 1) + 3, c, 2)
d.t(0, 12, 'Signal path, command station to lamp', 12.5, INK, 600)
chain(d, 82, 38, [(i * 120, 108, l) for i, l in enumerate((['Command station', 'EX-RAIL: aspect'], ['Track outputs', 'DCC, taps A, B'], ['Hut program', 'checks, may lower'],
                                                          ['Keep-alive', 'D7, timer, K-KA'], ['Lamp conductor', 'cable and mast'], ['LED', 'in the head']))])
UP = [(['Hangs, power on', 'heads 439 after', '1250 ms; trains run', 'on at last speed'], 1),
      (['Packets stop', 'head 439 after the', 'hut window, 1250 ms', 'in the oval draft'], 0),
      (['Hangs or resets', 'keep-alive out in', 'about 0.1 s: lamps,', 'servo, frog feed off'], 0),
      (['Contact welds', 'hung hut keeps its', 'last lamps; found at', 'next start (D29)'], 1),
      (['Touches 0 V', 'that lamp lights,', 'a green included;', 'nothing notices'], 1),
      (['Burnt out', 'light dark, not', 'measured; automated', 'moves read no lamps'], 1)]
DN = [(['Next signal drops', 'signal behind may', 'show 405 or 409 until', 'refresh, 2.5 s window'], 0),
      (['Tap B open', 'that hut keeps its', 'entry signal at 439', 'by its own check'], 0),
      (['Wrong code', 'same speed passes', 'the check; test each', 'signal, route once'], 1),
      (['D7 floats in reset', 'noise could hold', 'K-KA in; 10 kohm', 'D7 to 0 V advised'], 1)]
for i, (l, r) in enumerate(UP): co(i * 120, 30, l, r, 82)
for i, (l, r) in enumerate(DN): co(i * 120, 138, l, r, 0)
d.t(0, 204, 'Block lights', 12.5, INK, 600)
for i, l in enumerate((['Lamp +5 V', 'P and lights 2 to 4'], ['Shared 0 V', 'P and light 5'], ['Light 5 conductor', 'stopped-hut light'], ['BD20, block B1', 'occupancy detector'])):
    bx(d, i * 120, 214, 108, 38, l)
for i, (l, r) in enumerate([(['Open', 'P, 2 to 4 dark;', 'P dark: not trusted'], 0), (['Open', 'both warning lights', 'dark; own 0 V advised'], 1),
                            (['Open', 'a stopped hut is', 'not shown'], 1), (['Occupied, no train', '9 and 10 December;', 'cause not found;', 'light 1 lit falsely'], 1)]):
    co(i * 120, 270, l, r, 0)
d.l(491, 226, 491, 244, RD, 2); d.t(499, 240, 'not covered or open', 12, RD, 600)
d.l(491, 256, 491, 274, GR, 2); d.t(499, 270, 'result stated in the design', 12, GR)

conf = T(table(['Topic', 'Older source', 'Governs (newer)'], [
    ('Lights per turnout', 'design document: 3 sets everywhere, 27', 'host: entry, main, siding forms, 12; document and program not changed'),
    ('Beam broken by the train', 'design document: fouled beam gives 439', 'host: a train holding the route keeps it; points must still prove'),
    ('Lamp driver', 'one PCA9685 per hut', 'plain pins, TBD62083APG (working assumption); choice open'),
    ('Timing', 'refresh 1 s, window 2.5 s, output 1.0 s', 'oval draft: 500 ms, 1250 ms, 250 ms; ' + R('not settled')),
    ('Block light colours', 'main branch: 3 white, 2 red', 'host: P lunar white, 1, 2 red, 3 white, 4, 5 yellow'),
    ('Track output cuts', 'host: no signal leads across a cut; design document: not possible by cuts alone', 'open, host decides: tap B on each hut (as on Signals: Hardware), or the command station proves the next track output'),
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
    ('Proof of the next track output', 'host', '', ''),
], (196, 92, 196, None)))

body = ('<h2 style="margin-top:4px">Failure Cases <span>(at the place each occurs; red: not covered or open; these set the bench tests)</span></h2>' + d.html() + '<h2>Conflicts Between Sources <span>(the newer governs, except where open; the older document still needs its change)</span></h2>' + conf + '<h2>Not Known <span>(and who settles each)</span></h2>' + nk)
foot = ('Signals at barrier arms and hatches are not designed; junction signals are proposed on their own page. '
        'Sources: test oval system draft (proposed); CROR signal design document (open); pin-by-pin hut check; hardware check of 25 December; host decisions of 20 to 25 December; block lights document on the main branch.')
finish(__file__, port('Signals: Failures, Conflicts, Not Known', body, foot=foot))
