import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

def d(t, before): return f'{t}<br><span style="font-weight:400;color:#6c6d6f">{before}</span>'
heads = ['', 'Decision, needed before', 'Options and what each changes']
rows = [
 'Power and control',
 ('24', d('Control enclosure location', 'any long cable'), 'print area; pool table room; arrival area; wellness room by the door, with a master stop outside it (rec. for Phase 1); lounge side of that wall'),
 ('25', d('KITT LINK screen location', 'any long cable'), 'wall facing the arrival, keyboard in sight of lift B (rec.); wellness room wall, lounge side; floor stand'),
 ('26', d('Ground-fault protection', 'full layout power'), 'one device; two or three groups; four groups: electronics, track, machines, tools; the fridge on its own receptacle (rec.)'),
 ('27', d('24 V supplies for the machines', 'lift wiring'), 'one supply and fuse per machine, each cut by the master stop (rec.); one 75 W supply for loading lift and unloader (lift designer; not checked against the load)'),
 ('28', d('Motor feed J2 on the boards at B', 'stop wiring'), 'no wire link, the station stop relay contact goes in J2 (stop design); the lift designer asks for this to be confirmed; not answered'),
 ('29', d('RailSync source for the booster', 'first live run'), 'a dedicated command station output (earlier decision); the main track bus through 1.8 kohm (oval draft); left open for this report'),
 ('30', d('Phase 1 track feed and booster', 'Phase 1 track'), 'three outputs on two boards: stations on the command station, loop and wellness room on the booster (stop design); one output for the loop. Oval boards move to Phase 1'),
 ('31', d('Feeder turns through each BD20', 'after the bench test'), 'one turn: 8 mA trip, two axles needed (9.1 mA); two turns: 4 mA, one axle does. The hole size for the feeder and four self-test turns is not published'),
 ('32', d('Controllers at the turnouts', 'hut purchase'), 'one hut per turnout (rec.); one Mega for both turnouts of a siding (study); smaller boards. Lamps: plain pins through a driver chip, or an LED driver board per controller'),
 ('33', d('Tag readers', 'hut design, shelves'), 'one per block, 16, of which 15 are ordered (proposal); 24 (earlier draft); at the lifts on zone nodes, as the Rev H has no free input or serial port; cable below the shelf (rec.) or on top'),
 ('34', d('Link to the machine boards', 'lift wiring'), 'Rev H J5 per board by a USB-serial adapter, an isolator each; or one RS-485 station bus on Cat5e. To be settled after the stakeholder meeting'),
 ('35', d('Debug mode entry', 'software rules'), 'from admin mode only (older rule); from normal or admin mode (later owner instruction)'),
 ('36', d('Smaller items', 'before first power-on'), 'main computer supply new, or the old one after its recheck; keyboard wired or wireless; a small UPS for the main computer; place, colour and pin of the LIVE TEST light'),
 'Equipment and operation',
 ('37', d('Fridge', 'lift A placed'), 'small complete commercial fridge on top (rec., after size and wall checks); cooling unit from another fridge. Capacity, can size (355 or 473 mL) and temperature also open'),
 ('38', d('Cancelled orders', 'lift programs'), 'cancel until the can is on the train (rec.); return the can to the fridge, not designed'),
 ('39', d('Right-of-way rules for beer', 'dispatcher in use'), 'change the first four, each tested: beer minutes middle, 90 %, worst from 2.2, 6.7, 9.5 to 2.0, 2.2, 2.2 (simulated, loaded train waiting at D); or keep them'),
 ('40', d('Beer car ahead of its locomotive', 'first delivery'), 'permitted after each locomotive passes a reversing test (rec.); not permitted'),
 ('41', d('Freight locomotives', 'Phase 1 track'), 'both in front, the train turns round; one at each end; both at one end, cars pushed one way'),
 ('42', d('Beer at C, Creston, Nelson', 'Phase 2 and 3 design'), 'none now, review after Phase 1; each needs lifts, turnouts or a way back for an unordered can. Also open: bypass at B; loaded train waiting at D'),
 ('43', d('Budget, parts on hold, passenger train', 'next order'), 'decide Phase 1 once its prices are in; Phase 1 parts only; one long car as a test first'),
 ('44', d('Operator call-out after a stop', 'unattended operation'), 'lamps, sounder, screen and a Teams message (rec.); text modem instead; lamps and screen only'),
 ('45', d('Signals and block lights', 'signal printing'), 'owner questions of the signal design (flash rate, slow step and others); new mast forms written into the design and code; number of block light fixtures; plug at the fixture foot or not'),
 ('46', d('Tag readers as train detectors', 'until the BD20s arrive'), 'interim only, failing toward occupied, on a written design; or BD20 detectors only, as decided before'),
]
body = '<style>.pp table{font-size:12px;line-height:1.2}.pp td{padding-top:2px;padding-bottom:2px}</style>' + table(heads, rows, (24, 196, None))
foot = ('rec.: recommended in the coordinator&rsquo;s design notes; the owners decide. Right-of-way figures: the train planner of the control program, simulated, four trains. '
        'Decided and left out: train leaves the loading lift early; barrier arms in Phase 1; hatches motorized; walls not fire-rated.')
finish(__file__, port('Decisions Required, Continued', body, foot=foot))
