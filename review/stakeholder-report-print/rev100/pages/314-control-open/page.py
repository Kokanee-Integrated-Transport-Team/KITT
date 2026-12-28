import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

b = []
b.append('<h2 style="margin-top:2px">Failures a Source States</h2>')
b.append(table(['Failure', 'What happens'], [
    ('Pi stops during a supervised drive', 'the loco keeps its last speed (cap: step 24 for 6313, 60 for 645) until track power is cut by hand; accepted for the test track only'),
    ('Drive program killed', 'the guardian sends the stop sequence and waits 1 s for the power-off reply'),
    ('Command station restarts', 'every output starts off; EX-RAIL starts fresh; the loco table empties'),
    ('Hut 0 silent', 'lamp red flashing in 3 s; DTR reset after 3 s; after 3 resets in 60 s the letters stay held'),
    ('Dispatcher send fails', 'link down before a byte: failed, halt. Partial write or timeout: outcome unknown, never retried'),
    ('CAN adapter unplugged', 'the interface disappears; listen-only is not restored after a replug'),
    ('Remote session on the Pi', 'KITT LINK becomes view only in every mode; every stop stays available')], (196, None)))
b.append('<h2 class="rd">Not Covered</h2>')
b.append(ul(['<b>"Pi alive" expiry on the command station:</b> required before any Pi-commanded run except the supervised drive. Not built: EX-RAIL on main holds routes 1, 2, 3, 101 and sequence 201 only.',
             '<b>Latch that expires on its own:</b> required before any automated run. Not built.',
             '<b>Temperature bar board</b> that still acknowledges writes with a stuck output: not detected.']))
b.append('<h2>Conflicts Between Sources</h2>')
b.append(table(['Topic', 'Source A', 'Source B', 'Governs'], [
    ('Hut 0 power', 'firmware README: from the Pi\'s USB', 'host: own supply, USB data only', 'host'),
    ('EX-CSB1 supply', 'system file and concept: 12 V', 'purchase: kit with 15 V 5 A', 'purchase'),
    ('Isolator chip', 'communications paper: ADuM3160', 'inventory: ADuM4160 and ADuM5000', 'inventory'),
    ('Common ground', 'enclosure concept: grounds common', 'installation manual: no common ground point', 'manual'),
    ('BD20 inputs', 'installation manual: hut 0 D24 to D29', 'host: on the turnout Megas, via CAN', 'host'),
    ('Rev H link', 'board README: its USB-C', 'host: J5 only; USB-C on the bench', 'host'),
    ('SSH on the Pi', 'readiness document: enable SSH', 'host: no SSH, firewall blocks all incoming', 'host'),
    ('Station bus', 'host: CAN or RS-485 on Cat5e', 'Phase 1 draft: RS-485', 'open'),
    ('Enclosure place', 'layout document: electrical middle; Phase 1 draft: at E2', 'proposal: in or at the wellness room', 'open'),
    ('Watchdog change', 'stacked on a superseded change', 'conflicts with main; who reworks it: not known', 'open')], (110, 236, 250, None)))
b.append('<h2>Not Known</h2>')
b.append(table(['Item', 'Finds out'], [
    ('Whether the replacement Pi, M.2 HAT+ and 27 W supply are ordered; UPS for the Pi wanted or not', 'host'),
    ('Hut 0 supply input and voltage; which 5 V feeds the temperature bar and EPICAC', 'coordinator proposes, host decides'),
    ('Isolation rating of the Adafruit 2107; part for the lead with no 5 V wire', 'coordinator; host builds the lead'),
    ('CAN adapter: listen-only support, terminator switch, current behind the isolator', 'bench check on arrival'),
    ('Station bus medium and adapter; keyboard wired or wireless', 'coordinator; host decides'),
    ('Watchdog bench test on this Mega; office network details; Pi operating system version', 'host')], (470, None)))
foot = 'Sources: supervised drive, safe start, dispatch, kitt_mega and permission documents on main; host decisions; communications paper and drafts (proposed); GitHub state of the watchdog change, 27 December; fact sheet H, sections 6 to 8, with corrections.'
finish(__file__, port('Control: Failures, Conflicts, Not Known', ''.join(b), foot=foot))
