import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

def d(t, before): return f'{t}, <span style="font-weight:400;color:#6c6d6f">{before}</span>'
heads = ['', 'Decision, needed before', 'Options and what each changes']
rows = [
 'Safety and stops, continued',
 ('27', d('Test oval cleaning rule', 'oval cleaning'), 'unplug the feeders of all four outputs (rule in force); five plugs, with RailSync and node track plugs (oval draft)'),
 'Power and control',
 ('28', d('Control enclosure location', 'any long cable'), 'proposed on top of the fridge (host); the top of the fridge is also proposed for the cooling unit (item 42), not checked against each other; earlier: wellness room by the door with a master stop outside it; print area; pool table room; arrival area'),
 ('29', d('KITT LINK screen location', 'any long cable'), 'wall facing the arrival, keyboard in sight of lift B (rec.); wellness room wall; floor stand'),
 ('30', d('Ground-fault protection', 'full layout power'), 'one device; two, three or four groups (electronics, track, machines, tools); the fridge on its own receptacle (rec.)'),
 ('31', d('Motor feed J2 on the boards at B', 'stop wiring'), 'no wire link, the station stop relay contact in J2 (stop design); confirmation asked by the lift designer, not answered'),
 ('32', d('RailSync source for the booster', 'first live run'), 'a dedicated command station output (earlier decision); main track bus via 1.8 kohm (oval draft)'),
 ('33', d('Phase 1 track feed and booster', 'Phase 1 track'), 'three outputs on two boards: stations on the command station, loop and wellness room on the booster (stop design); or one output for the loop'),
 ('34', d('Feeder turns through each BD20', 'after the bench test'), 'one turn: 8 mA trip, two axles needed (9.1 mA); two turns: 4 mA, one axle does; hole size for feeder and self-test turns not published'),
 ('35', d('Controllers at the turnouts', 'hut purchase'), 'one hut per turnout (rec.); one Mega per siding (study); smaller boards; lamps through a driver chip or an LED driver board'),
 ('36', d('Tag readers', 'hut design, shelves'), '16, one per block, 15 ordered (proposal); 24 (earlier draft); at the lifts on zone nodes (no free Rev H port); cable below the shelf (rec.) or on top'),
 ('37', d('Link to the machine boards', 'lift wiring'), 'Rev H J5 per board by a USB-serial adapter, an isolator each; or one RS-485 station bus on Cat5e'),
 ('38', d('Train and turnout control from KITT LINK', 'KITT LINK controls'), 'not barred (host); train throttle panel designed, not on main; turnout control not designed; every request passes the same checks and stops'),
 ('39', d('Debug mode entry', 'software rules'), 'from admin mode only (older rule); from normal or admin mode (later owner instruction)'),
 ('40', d('Smaller items', 'before first power-on'), 'supply for the replacement main computer; keyboard wired or wireless; small UPS; place, colour and pin of the LIVE TEST light'),
 'Equipment, operation and testing',
 ('41', d('Second test table', 'next test stage'), 'an L-shaped test layout besides the oval (host); needs bench work, does not fit in the boardroom; place not chosen'),
 ('42', d('Fridge', 'lift A placed'), 'small complete fridge on top (rec., after size and wall checks); the top of the fridge is also proposed for the control enclosure (item 28), not checked against each other; cooling unit from another fridge; capacity, can size (355 or 473 mL), temperature open'),
 ('43', d('Beer car ahead of its locomotive', 'first delivery'), 'permitted after each locomotive passes a reversing test (rec.); not permitted'),
 ('44', d('Freight locomotives', 'Phase 1 track'), 'both in front, the train changes its direction of travel at a triangle; one at each end; both at one end, cars pushed one way'),
 ('45', d('Parts on hold, passenger train', 'next order'), 'Phase 1 parts only; one long car as a test first'),
 ('46', d('Operator call-out after a stop', 'unattended operation'), 'lamps, sounder, screen, Teams message (rec.); text modem; lamps and screen only'),
 ('47', d('Signals and block lights', 'signal printing'), 'flash rate, slow step and other signal questions; new mast forms; number of block light fixtures; plug at the fixture foot'),
 ('48', d('Tag readers as train detectors', 'until the BD20s arrive'), 'interim only, failing toward occupied, on a written design; or BD20 detectors only, as decided before'),
 ('49', d('Line names', 'next revision'), 'Windermere, Nelson, BC Rail Port Line kept for now; host wants them revised; new names not given'),
]
body = '<style>.pp table{font-size:11.6px;line-height:1.18}.pp td{padding-top:2px;padding-bottom:2px}</style>' + table(heads, rows, (24, 232, None))
foot = ('rec.: recommended in the coordinator&rsquo;s design notes; the owners decide. '
        'Decided, left out: early departure from the loading lift; barrier arms in Phase 1; motorized hatches; walls not fire-rated; one 24 V main with buck converters; a cancelled beer is delivered; rail cuts where the final layout needs them.')
finish(__file__, port('Decisions Required, Continued', body, foot=foot))
