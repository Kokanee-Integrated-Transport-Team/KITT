import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

b = []
b.append('<h2 style="margin-top:2px">Status</h2>')
b.append(ul(['<b>Nothing in the stop chain is built.</b> No button, safety relay, force-guided relay or stop wire exists. ' + st('proposed'),
             '<b>The stop design is a coordinator proposal:</b> second version of 25 December, paper only. No part is chosen. No safety rating is claimed.',
             '<b>The host decided the requirements</b> in the table below. The circuit that meets them is not decided.']))
reqs = [('1', 'A stop button at every station: loading lift, unloader, wall lift, fridge, hatches, order station', 'decided; not built'),
        ('2', 'A master stop for layout power: drops track power and station power', 'decided; not built'),
        ('3', 'No stop runs through the Pi; each station stop removes that station\'s motor power directly', 'decided; not built'),
        ('4', 'A stop inside the wellness room', 'decided; not built'),
        ('5', 'Test track: a latching TRACK POWER STOP, fitted and proven on the bench before the first live run, wired so that release cannot restore stored speeds', 'decided; not fitted'),
        ('6', 'KITT LINK shows stop states as indication only', 'decided; nothing writes the state yet'),
        ('7', 'A person starts every run: no automatic start after a power cut, restart or stop', 'decided')]
b.append(table(['', 'Requirement set by the host', 'Status'], reqs, (18, 462, None)))
s = S(720, 74)
chain(s, 4, 66, [(0, 124, ['button', '2 NC contacts,', 'forced open']), (148, 132, ['safety relay', 'compares the', 'two channels']),
                 (304, 138, ['two relays', 'force-guided,', 'in series']), (466, 112, ['supply output', '15 V or 24 V,', 'plus line']),
                 (602, 118, ['load', 'boards, motors,', 'hatch magnets'])])
b.append('<h2>How the Proposed Chain Works</h2>' + s.html())
b.append(ul(['<b>Closed to run:</b> a broken wire or a lost supply acts as a press. <b>Two channels:</b> one welded contact defeats no stop.',
             '<b>Safety relay:</b> a module that compares the two channels, finds a short between them and accepts RESET only after press and release.',
             '<b>Force-guided relay:</b> a welded working contact holds its rest contact open; that rest contact sits in the RESET path.',
             '<b>The master cuts at the supply outputs</b>, not on the 120 V side: 0.1 to 2 s there is too slow (estimate).',
             '<b>Release starts nothing.</b> RESET starts no machine. R.O.N.A.L.D. is only told, through optocouplers that pass light, not current.',
             '<b class="rd">Not covered:</b> a stop does not free a trapped hand. The fridge 120 V, the turnout huts and the zone nodes stay energized.']))
btn = [('ES1', 'A: fridge and track lift', '4', 'station: both motors, rails at A'),
       ('ES2a, ES2b', 'B: wall lift; unloader', '4 each', 'station: both machines, rails at B'),
       ('ES3, ES4', 'hatch 1; hatch 2', '2', 'hatch magnet and all track'),
       ('EST', 'control enclosure', '2', 'all track'),
       ('MS1, ES5, MS2, ES6', 'enclosure; wellness room; lounge side; order station', '2', 'master: all track, machines, hatches')]
b.append('<h2>The Ten Buttons <span>red latching mushroom; none chosen ' + st('proposed') + '</span></h2>')
b.append(table(['Button', 'Place', 'NC blocks', 'Removes'], btn, (118, 300, 66, None)))
b.append('<p>More master buttons join the same loop: one within 6 m (20 ft) of each work place (estimate).</p>')
b.append('<h2>What Exists Today: Software Stops Only</h2>')
b.append(ul(['<b>Supervised drive, test track:</b> a fixed stop sequence ends with track power off, confirmed only by the reply &lt;p0. Code on main; live runs refused today.',
             '<b>Throttle window:</b> STOP and EMERGENCY STOP always work. The window is a dry run and sends nothing.',
             '<b>On-screen stop in KITT LINK:</b> not an emergency stop. It needs a working computer and stops no machine.']))
foot = 'Sources: host decisions on stops and restarts; stop design draft of 25 December, second version (proposed); supervised drive and throttle documents on main; control and safety fact sheet.'
finish(__file__, port('Stop Chain', ''.join(b), foot=foot))
