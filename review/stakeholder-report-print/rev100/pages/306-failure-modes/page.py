import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

P = st('proposed'); Dz = st('designed')
rows = [('Turnout hut failure', 'keep-alive relay K-KA in the hut opens when the program stops pulsing (about 0.1 s); undervoltage monitor opens it first at low 5 V. R.O.N.A.L.D.: hut frame older than 250 ms',
         'servo, lamps, frog and route relay drop together; points stay put; a train on a live route stops in about 0.45 s; the block counts occupied',
         'light 5 flashes, P and lights 2 to 4 dark; signals dark = Stop. KITT LINK: block unknown (proposed)',
         'hut restarts with throws held; a person commands each turnout again', Dz),
        ('Network cable break', 'R.O.N.A.L.D.: state frames from huts beyond the break older than 250 ms',
         'full stop within 250 ms: every latch cleared, all track off, command station STOPPED; lined latches expire, so no train enters a turnout',
         'huts run on locally; light 1 still shows train current. KITT LINK: huts beyond the break unknown (proposed)',
         'cable repaired; a person gives "clear stop", then "power on"; a returning link never restarts a train', P),
        ('Main computer failure', 'command station: "Pi alive" latch not refreshed (sent every 100 ms, checked every 500 ms). Lift boards: heartbeat missed. Order station: no line for 3.5 s',
         'every loco stopped in 0.5 to 1.0 s, stored speeds overwritten; every block occupied; lifts stop and latch; unloader opens, can lowered; stop buttons work without it',
         'KITT LINK dark; light 4 flashes after 5 s without status; enclosure lamp red flashing after 3 s; order station shows offline',
         'a person restarts R.O.N.A.L.D.; nothing starts by itself; "clear stop" sends speed 0 to every loco before "power on"', P),
        ('RFID reader failure', 'hut reads the reader in a bounded slice each loop; no frame or reader rail lost: reader FAULT on CAN',
         'trains run on; identity unknown for that pass; turnout, frog, lamps and lined state unaffected; no lift moves without a valid read',
         'KITT LINK: reader fault on the hut (proposed); block lights unaffected',
         'reader recovers at the next hut power cycle; three misses in a row: a person inspects (proposed)', Dz),
        ('Unexpected tag', 'R.O.N.A.L.D. compares each read with the train it expects at that reader; a reader not commissioned, or a train read going the other way, also counts',
         'on a live route: full stop of all trains; in the planner: every train holds',
         'KITT LINK: notice with the reader and the tag read (proposed)',
         'a person states where the train is; the plan is made again from there', P),
        ('Detached car', 'occupancy detector: the car\'s resistor wheelsets (3.3 kohm, four per car) keep its block occupied after the loco leaves; its tag is missing at the next reader',
         'block behind the train stays reserved: no train is admitted into an occupied block; at a lift, the beam picture and the car\'s own tag refuse a loco without its car',
         'light 1 stays lit by wire, without the hut program or the computer. KITT LINK: occupied block with no train (proposed)',
         'a person couples or removes the car; the block reads clear; R.O.N.A.L.D. is told the car was removed', P)]
tb = '<style>.fm td{font-size:11.8px;line-height:1.2;padding:3px 6px 3px 0}.fm td:first-child{font-weight:600}.fm th{font-size:11.8px}</style><div class="fm">' + table(['Fault', 'Detected by', 'Switches off or holds', 'Shows on block lights, KITT LINK', 'Service resumes', 'Status'], rows, (80, 150, 168, 138, 128, None)) + '</div>'
b = [tb]
b.append('<h2>Other Faults, as Designed</h2>')
b.append(table(['Fault', 'Response', 'Status'], [
    ('Occupancy detector failure', 'loop-back wire drives it 20 ms each second while clear; no response: unproven, block occupied', st('designed')),
    ('Turnout motor jam', 'servo power off within 2 s; position unknown; no resend; a person commands again', st('designed')),
    ('Loss of power and return', 'trains stop; huts restart, nothing moves, signals at Stop; a person starts the next run', st('designed'))], (170, 476, None)))
b.append('<h2>Residual Weaknesses</h2>')
b.append(ul(['<b>Run-on after track power is cut:</b> not measured. In the 0.25 s of a master stop a train at 60 scale mph travels 78 mm (3 in), plus run-on (estimate).',
             '<b>Expiry on the command station:</b> "Pi alive" and turnout latch expiry required before any automated run; neither built.',
             '<b>Vehicles drawing no current:</b> seen by no detector. Resistor wheelsets: purchase approved, order not known.']))
foot = ('Objective: no single fault leads to a collision or an injury. Light 1: train current from the detector; P: hut powered; 4: computer lost; 5: hut program lost. Proposed: the coordinator\'s design, not built or tested. Lift, unloader, can and hand faults: Beer-Handling Equipment pages. '
        'Sources: turnout, detection, signal and control fact sheets; planner and dispatch documents on main; reader sheet of 25 December.')
finish(__file__, port('Failure Modes and Responses', ''.join(b), foot=foot))
