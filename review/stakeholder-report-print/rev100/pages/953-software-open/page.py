import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

def tag(t, c): return f'<span class="st" style="color:{c};border-color:{c}">{t}</span>'
M, D_, W = tag('MERGED', GN), tag('DESIGN', BL), tag('TO WRITE', GR)
b = []
b.append('<h2 style="margin-top:2px">Status by Program <span>merged: on main with tests or simulation; none run on hardware since the fault</span></h2>')
b.append(table(['Program', 'Runs on', 'State', ''], [
    ('KITT LINK; occupancy engine; orders service; mega_feed', 'Pi', 'KITT LINK view only; mega_feed writes lamp letters only', M),
    ('Throttle window', 'Pi', 'dry run; STOP and EMERGENCY STOP always work', M),
    ('Supervised lap; supervised drive with guardian', 'Pi', 'live runs refused today', M),
    ('Traffic planner; right of way; dispatcher', 'Pi', 'dry run; planner not connected to the dispatcher', M),
    ('Scaffolds: orchestrator, sensor gateway, load cell, dashboard', 'Pi', 'MQTT topic names only; no client', M),
    ('Viewer intents to the drive: up, down, stop, finish, estop', 'Pi', 'design open; not on main', D_),
    ('Broker with "Pi alive" sender; CAN reader; station bus service', 'Pi', 'listed in the test-oval draft', W),
    ('kitt_mega 2', 'hut 0', 'not flashed; the board runs the pin-test sketch', M),
    ('AVR watchdog, 2 s', 'hut 0', 'open change; conflicts with main', D_),
    ('LIVE TEST letters T, E, K', 'hut 0', 'write path approved as a design; reflash and merge need their own yes', D_),
    ('EX-RAIL: routes 1, 2, 3, 101; sequence 201', 'EX-CSB1', '"Pi alive" expiry and self-expiring latch not built', M),
    ('Lift board firmware', 'Rev H', 'the elevator program reviewed on 24 December breaks bench stop rules 1, 7, 9 and 10', D_)], (262, 56, 330, None)))
b.append('<h2>Conflicts Between Sources</h2>')
b.append(table(['Topic', 'Source A', 'Source B', 'State'], [
    ('Entry to developer mode', 'safety rules: only from admin', 'permission document: from normal or admin', 'not resolved; the safety rules govern'),
    ('People at live runs', 'safety rules: two at the full layout', 'host: one person per supervised run; unattended deliveries after acceptance', 'host newest; rules wording not changed'),
    ('Dispatcher live sign-off', 'design: standing sign-off of two names', 'host: a yes at the console for each serve', 'host governs'),
    ('MQTT broker file', 'offers a listener open to the office network', 'host reading: no listener reachable off the Pi', 'reading to confirm'),
    ('MQTT as the bus', 'services and architecture documents', 'code: no MQTT client; sockets and serial', 'code governs'),
    ('Kill all tasks first in the stop sequence', 'built drive sequence', 'test-oval draft: removed; it deletes the guard loop', 'not settled'),
    ('Lamp letters', 'built: R = track power off', 'test-oval draft: only G and F sent', 'not settled')], (148, 168, 220, None)))
b.append('<h2>Not Known</h2>')
b.append(table(['Item', 'Finds out'], [
    ('Code of the central control programs of the test-oval draft: broker, CAN reader, station bus service', 'coordinator'),
    ('Program that writes the stop state files read by KITT LINK', 'coordinator'),
    ('Size and split of the code base', 'coordinator, by a count on main'),
    ('Rule for entering developer mode', 'host, by a change to the safety rules'),
    ('LIVE TEST hold pin, colour and place; acceptance of the dark window when the enclosure is unpowered', 'host'),
    ('Operating system version on the replacement Pi', 'host, at installation')], (470, None)))
foot = 'Sources: services, firmware, permission, link monitor and dispatch documents on main; host decisions; LIVE TEST light design (open); stop design draft, section 4.2 (proposed); test-oval draft (proposed); fact sheet H, sections 7 and 8.'
finish(__file__, port('Software: Status, Conflicts, Not Known', ''.join(b), foot=foot))
