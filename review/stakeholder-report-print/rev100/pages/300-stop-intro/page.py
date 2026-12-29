import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

b = []
b.append(ul(['<b>Nothing in the stop chain is built.</b> Relay type proposed (Omron G7SA); safety relay, buttons, loop supply, optos, K-V, damping parts and clamps not chosen. Coordinator proposal, second version, 25 December; no safety rating claimed. ' + st('proposed')]))
reqs = [('1', 'A stop at every station: loading lift, unloader, wall lift, fridge, hatches, order station', 'not built'),
        ('2', 'A master stop: drops track power and station power', 'not built'),
        ('3', 'No stop through the Pi; a station stop removes its motor power directly', 'not built'),
        ('4', 'A stop inside the wellness room', 'not built'),
        ('5', 'Test track: latching TRACK POWER STOP before the first live run; release restores no stored speed', 'not fitted'),
        ('6', 'KITT LINK shows stop states as indication only', 'nothing writes them yet'),
        ('7', 'A person starts every run; no automatic start after a power cut, restart or stop', 'decided')]
b.append(table(['', 'Requirement (decided)', 'Status'], reqs, (18, 530, None)))
def nc(s, x, y):
    s.l(x, y, x+8, y, INK, 1.2); s.c(x+9, y, 1.6, INK, INK, 0); s.l(x+9, y+2, x+20, y-1, INK, 1.4); s.c(x+21, y, 1.6, INK, INK, 0); s.l(x+21, y, x+29, y, INK, 1.2)
s = S(720, 214)
s.t(0, 12, 'Example: stop ES1 at A, one station loop as proposed. Drawn released: every contact closed, both safety relays in.', 12, GR)
s.r(0, 26, 150, 182, '#fff', GR, 1.4); s.t(8, 44, 'ES1 at A', 12.5, INK, 600); s.t(8, 58, 'red latching mushroom', 12, GR); s.t(8, 72, '4 NC blocks, forced open', 12, GR)
Y = [96, 124, 162, 188]
for k, y in enumerate(Y):
    s.t(8, y+4, f'ES1.{k+1}', 12.5, INK, 600); nc(s, 70, y); s.l(99, y, 150, y, INK, 1.2)
s.r(222, 26, 168, 120, '#fff', GR, 1.4); s.t(230, 44, 'SR loading lift', 12.5, INK, 600); s.t(230, 58, 'safety relay, type not chosen', 12, GR)
s.r(222, 154, 168, 54, '#fff', GR, 1.4); s.t(230, 172, 'SR fridge', 12.5, INK, 600); s.t(230, 186, 'same circuit; ES1.3 on S11-S12,', 12, GR); s.t(230, 200, 'ES1.4 on S21-S22', 12, GR)
for (y0, y1, lab) in [(96, 82, 'S11-S12, channel 1'), (124, 104, 'S21-S22, channel 2')]:
    s.p(f'M150 {y0}L180 {y0}L180 {y1}L220 {y1}', BL, 1.3, ex=f'marker-end="url(#m{BL[1:]})"'); s.t(230, y1+4, lab, 12, BL)
for y in (162, 188): s.p(f'M150 {y}L220 {y}', BL, 1.3, ex=f'marker-end="url(#m{BL[1:]})"')
s.t(156, 145, 'RESET A', 12, INK, 600); s.p('M204 141L210 141L210 130L220 130', BL, 1.3, ex=f'marker-end="url(#m{BL[1:]})"'); s.t(230, 134, 'start: via K-RUN rest contact', 12, BL)
O = [(40, 'contact 1', 'Rev H J2: motor feed. Motor off in under 0.1 s'), (66, 'contact 2', 'brake feed: brake grips; opto to J6: STOP reported'),
     (92, 'contact 3', '"clear" line 1: rail relay K-R1 drops'), (118, 'contact 4', '"clear" line 2: rail relay K-R2 drops; rails at A dead')]
for y, c, t2 in O:
    s.l(390, y, 448, y, INK, 2.0); s.t(394, y-4, c, 12, GR); s.t(454, y+4, t2, 12, INK)
s.t(454, 140, 'Fridge SR: contacts 1 and 2 as above; contacts 3', 12, GR); s.t(454, 154, 'and 4 serve only the loading lift and the unloader.', 12, GR)
s.t(454, 180, 'A stop removes power by contact. The program on', 12, GR); s.t(454, 194, 'Rev H only reads J6; no message clears a STOP.', 12, GR)
b.append('<h2>How a Stop Works <span>named circuit, proposed</span></h2>' + s.html())
b.append(ul(['<b>Two channels per stop:</b> each channel is one NC contact of the same button. A broken wire or a lost supply drops the safety relay, as a press does.',
             '<b>Safety relay (SR):</b> compares S11-S12 with S21-S22, finds a short between them, accepts RESET only after press and release.',
             '<b>The master stop</b> cuts at the 15 V and 24 V supply outputs; <b>the track stop (EST)</b> cuts the 15 V only (next pages). A stop does not free a trapped hand; the fridge 120 V, turnout huts and zone nodes stay energized.']))
btn = [('ES1', 'A: fridge and loading lift', '4', 'station: both motors, rails at A'),
       ('ES2a, ES2b', 'B: wall lift; unloader', '4 each', 'station: both machines, rails at B'),
       ('ES3, ES4', 'hatch 1; hatch 2', '2', 'magnet, all track; spring not decided'),
       ('EST', 'at the stop relays and supplies; place not known', '2', 'all track: cuts the 15 V only'),
       ('MS1, ES5, MS2, ES6', 'beside EST; wellness room; lounge side; order station', '2', 'master: all track, machines, hatches'),
       ('more master', 'one within 6 m (20 ft) of each work place (estimate)', '2', 'as MS1')]
b.append('<h2>The Ten Buttons <span>red latching mushroom; none chosen ' + st('proposed') + '</span></h2>')
b.append(table(['Button', 'Place', 'NC blocks', 'Removes'], btn, (118, 300, 66, None)))
b.append('<h2>What Exists Today: Software Stops Only</h2>')
b.append(ul(['<b>Supervised drive, test track:</b> a fixed stop sequence ends with track power off, confirmed only by &lt;p0. Live runs refused today.',
             '<b>Throttle window:</b> STOP and EMERGENCY STOP built; dry run, sends nothing. <b>KITT LINK:</b> view only. <b>On-screen stop:</b> proposed only; needs a working computer, stops no machine. Not emergency stops.']))
foot = ('Stop relays and supplies (EST, MS1, SR-M, SR-T, K-S, K-T): place not known, host decides; earlier proposal in or at the wellness room. K-S contacts and 4 A fuse: drawn for one 24 V supply per machine; to be revised for the 24 V main (host intent, not designed; coordinator). '
        'Sources: host decisions on stops and restarts; stop design draft of 25 December, second version (proposed); supervised drive and throttle documents on main; control and safety fact sheet.')
finish(__file__, port('Stop Chain', ''.join(b), foot=foot))
