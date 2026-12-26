"""lean_inputs.py: every change against the old cost book, in one place. Change a number here and run build_cost_book.py again.
FORGOTTEN: parts that today's design needs and the old book left out. They are in both columns.
LEAN: each saving with who must accept it. They are only in the lean column.
Shelves and supports are not touched: SHELVES below is the one switch for the support designer's price.
All new prices are estimates from general knowledge (low, middle, high). No seller was read."""
import copy

# The price from the track support design replaces today's lines when it is there: {phase: [low, middle, high]} in Canadian dollars, or None.
# The figures are for the layout as drawn. Options that add or remove shelf keep today's rates until that design gives its own.
SHELVES = None
SHELF_NOTE = 'design in work by the track support designer, price to follow from that design'

FORGOTTEN = {
 'curtain_relay': 'Interface relays for the light curtains. Some curtain types need none: the least certain of the added parts',
 'latch': 'Wired latch: the rails at a lift place stay dead after a reset. Recommended by both designs, not drawn yet',
 'early_beam': 'Light beam that proves the upper lift opening empty, so that the train may leave early. Accepted by the host; a second safety check is still to be done',
 'lower_can_parts': 'Two switches, a latch and cable for the can that waits just below the track'}
RANGE = 'Only the low or high figure changed: '
# id: title, verdict, what must be accepted, who, what is given up or the risk
LEAN = {
 'beams': ('Tested light beams in place of four light curtains at the wall hatches', 'only if', 'A finger or a flat hand is no longer seen, a fist or an arm is', 'Owners, after a second safety check', 'If the slipping clutch seizes, only the contact edge is left'),
 'scan': ('One concrete scan for all three phases in place of three', 'only if', 'The layout of all phases and every drill hole are fixed before Phase 1 is constructed', 'Owners, track support designer, second engineer', 'A support that moves later needs a new scan'),
 'module': ('One safety relay module for each station in place of one for each machine, stop buttons with two contacts', 'only if', 'One failed module stops both machines of a station', 'Owners, after a second safety check; stop circuit designer', 'Motor and brake of a machine then share one contact. No module type is chosen yet'),
 'guard': ('Lift guards with plywood sides and a clear front', 'likely', 'Plywood sides are enough; closed on all sides, with door switch', 'Lift designer', 'Own hours are not counted'),
 'outlet': ('Fridge on the circuit of the trains in place of a circuit of its own', 'only if', 'The earlier no to receptacle changes is withdrawn, and a fault of the fridge can stop the trains', 'Owners', 'The project reviews advise against it. Breaker size and other loads are not known yet'),
 'memory': ('Main computer with 8 GB of memory in place of 16 GB', 'only if', '8 GB is enough, shown by measuring the use', 'Owner who approved the 16 GB computer', 'A larger one is needed later if the use grows'),
 'borrow': ('Force gauge and bench supply borrowed', 'only if', 'The firm has a gauge to 50 N (11 lbf) and a bench supply that limits the current', 'Owners', 'Bought after all if not'),
 'spool': ('Printing filament already paid is used first', 'only if', 'Approximately 3 kg (6.6 lb) is left on the spools', 'Owners: weigh the spools', 'The quantity left is not recorded'),
 'fridgeparts': ('Fridge parts already paid are used', 'only if', 'The $155 of fridge controls and hardware covers part of the dispenser', 'Lift designer', 'The contents are not recorded'),
 'late': ('Four turnout controllers bought in Phase 3 in place of Phase 1', 'likely', 'The two controllers left and those at A and B can read all 5 detectors and readers of Phase 1', 'Coordinator', 'A later payment, not a saving. A locked turnout needs a red lamp and a check by hand')}
# component -> change
WHY = {'hatch_light_curtain': 'beams', 'curtain_relay': 'beams', 'concrete_scan': 'scan', 'scan_again': 'scan', 'safety_relay': 'module', 'stop_button_4': 'module', 'guard': 'guard', 'receptacle_circuit': 'outlet', 'computer_set': 'memory', 'test_tools': 'borrow', 'fridge_dispenser': 'fridgeparts',
       **{k: 'late' for k in 'controller_set controller_parts_early controller_set_late hut_extra_set hut_box turnout_link tap_supply_side supply_12v fuse_2a cable_12v cable_tap red_lamp'.split()}, 'filament_kg': 'spool'}

CB = 'Cables (metres of cable, all estimates)'
def apply(SCEN, C, price, OPT, add, KN, ES):
    P = lambda i, *v: price.__setitem__(i, (list(v), ES, 'estimate of this step, general knowledge'))
    q = lambda k, p, *v: C[k]['q'].__setitem__(p, list(v))
    def like(k, o, n, p): OPT[o]['change'][k] = {f'phase_{p}': n}
    st, li, ho = 'Stops and safety relays', 'Lifts, fridge and unloaders', 'Wall openings and hatches'
    # ---- forgotten parts, in both columns
    P('_crel', 90, 160, 280); add('curtain_relay', ho, 'Interface relay for the light curtains', 'each', {1: [0, 2, 4]}, [['_crel', 1]], 'Two assumed; none if curtains can be chained; high: one for each curtain')
    P('_latch', 20, 32, 50); add('latch', st, 'Wired latch: the rails of a lift place stay dead after a reset', 'each', {1: 4, 3: 2}, [['_latch', 1]], 'Two for each lift place')
    P('_beam', 6, 9, 14); add('early_beam', li, 'Light beam: upper lift opening is empty, so the train may leave early', 'each', {1: 1}, [['_beam', 1]], 'One for each loading place')
    P('_low', 13, 19, 26); add('lower_can_parts', li, 'Parts for the can that waits just below the track', 'set', {1: 1}, [['_low', 1]], 'One for each loading place')
    for o, n, p in (('unload_C', 2, 2), ('unload_Nelson', 2, 2), ('unload_D_out', -2, 3), ('load_creston_extra', 2, 2)): like('latch', o, n, p)
    like('early_beam', 'load_creston_extra', 1, 2); like('lower_can_parts', 'load_creston_extra', 1, 2)
    # ---- ranges
    price['stop2'] = ([18, 18, 40], *price['stop2'][1:]); q('hatch_node', 1, 2, 2, 2); q('loading_lift', 1, 0, 1, 1)
    for p in (1, 2, 3): q('drill_hire', p, 0, 1, 1)
    if SCEN != 'lean': return
    # ---- lean
    P('hcurtain', 115, 222, 430); C['hatch_light_curtain']['name'] = 'Guarding of a wall face at a hatch: light curtain today, three tested light beams lean'; q('curtain_relay', 1, 0, 0, 0)
    q('safety_relay', 1, 6, 6, 6); q('safety_relay', 3, 1, 1, 1); P('estop4', 18, 18, 40)
    for o, n in (('unload_C', 1), ('unload_Nelson', 1), ('unload_D_out', -1), ('load_creston_extra', 1)):
        for p in OPT[o]['change']['safety_relay']: OPT[o]['change']['safety_relay'][p] = n
    P('guard', 60, 95, 170); P('scan', 400, 900, 1500); q('concrete_scan', 2, 0, 0, 0); q('concrete_scan', 3, 0, 0, 0)
    P('_scan2', 1000, 1000, 1000); add('scan_again', C['concrete_scan']['group'], 'Second scan visit after all, high figure only', 'each', {2: [0, 0, 1], 3: [0, 0, 1]}, [['_scan2', 1]], 'Only if a support moves')
    for k in ('receptacle_circuit', 'fridge_dispenser'):                      # a second loading place keeps today's price
        C[k + '_2'] = {**copy.deepcopy(C[k]), 'id': k + '_2', 'q': {p: [0] * 3 for p in (1, 2, 3)}}; ch = OPT['load_creston_extra']['change']; ch[k + '_2'] = ch.pop(k)
    P('_out', 60, 180, 450); C['receptacle_circuit']['made'] = [['_out', [1] * 3]]; q('receptacle_circuit', 1, 1, 1, 1)
    P('_disp', 60, 130, 280); C['fridge_dispenser']['made'] = [['_disp', [1] * 3]]
    P('_comp', 240, 330, 573.81); C['computer_set']['made'] = [['_comp', [1] * 3]]
    P('_tools', 25, 45, 330); C['test_tools']['made'] = [['_tools', [1] * 3]]
    # four controllers wait for Phase 3; their servos and switches are in hand and stay in Phase 1
    q('controller_set', 1, 2, 2, 2); tc = 'Turnout control'
    add('controller_parts_early', tc, 'Turnout controller: servo and two switches for the four that wait, in hand', 'set', {1: 4}, [['servo', 1], ['pswitch', 2]], 'In hand')
    L = list(C.items()); e = L.pop(); L.insert([a for a, _ in L].index('controller_set') + 1, e); C.clear(); C.update(L)   # the parts in hand go to the same places as today
    add('controller_set_late', tc, 'Turnout controller for the four that wait, without servo and switches', 'set', {3: 4}, [['ctl_rest', 1], ['ctl_est', 1]], 'Moved here from Phase 1')
    P('_lamp', 1, 3, 6); add('red_lamp', tc, 'Fixed red lamp at a turnout not in use yet', 'each', {1: 4}, [['_lamp', 1]], 'Turnouts that wait show red')
    for k in ('hut_extra_set', 'hut_box', 'turnout_link'): q(k, 1, 2, 2, 2); q(k, 3, 8, 8, 8)
    for k, a, b in (('tap_supply_side', 12, 18), ('supply_12v', 4, 5), ('fuse_2a', 6, 9)): q(k, 1, a, a, a); q(k, 3, b, b, b)
    k = lambda c, p, f: C[c]['q'].__setitem__(p, [x * f for x in C[c]['q'][p]])
    k('cable_12v', 1, 72 / 120); k('cable_12v', 2, 82 / 102); k('cable_tap', 1, 48 / 96); k('cable_tap', 2, 82 / 102); k('cable_tap', 3, 188 / 120)
    q('cable_12v', 3, .7 * 68, 68, 1.4 * 68)
    q('filament_kg', 1, 0, 176 / 30, 517 / 38); q('filament_kg', 3, 108 / 22, 205 / 30, 325 / 38)

# component -> (requirement that causes the cost, what falls away if it changes, who may change it, risk)
_t = ('The track length on the map', 'Shorter or fewer tracks need less', 'Owners', 'Beer times and laps change with the track')
_d = ('Blocks: the control program must know where every train is, and which one', 'Falls with each siding or block left out', 'Owners', 'Two trains in one block if a detector is missing')
_c = ('Each controller, detector and machine has a fused feed or wire of its own; stop wires run in cables of their own', 'Falls with each controller or machine left out', 'Coordinator', 'Lengths are from the drawing, not measured')
_a = ('Barrier arms at every lift place, as realistic as real ones', 'All arms and their electronics', 'Owners', 'The arms show the closed track; the dead rails are the real barrier')
_m = ('The beer is loaded and unloaded by machines, without a person', 'All machine parts of the place if cans are handled by hand', 'Owners', 'A person is then needed for every beer')
_s = ('Every station stops its own motors by wire, not through a program, and a person resets it', 'Falls with each machine left out', 'Owners, after a safety check', 'A machine that cannot be stopped at its place')
_h = ('Two wall hatches with motors from the start', 'Falls without a motor; the panel falls only without any hatch', 'Owners', 'A panel pulled by hand: the person does not see the other side')
_p = ('One central computer runs the layout, with a screen for the operator', 'Nothing while the layout runs by itself', 'Owners', 'None found')
_o = ('Parts must be crimped, set, tested and labelled in house', 'Falls if the firm has the tool', 'Owners', 'None')
_u = ('Each turnout has a controller of its own, and its position is proven twice', 'One set for each turnout left out', 'Owners, after a safety check', 'One controller for two turnouts gives up the second proof')
_v = ('Every machine floats by itself, so that a fault stays in one machine', 'Falls with each machine left out', 'Owners, after a safety check', 'The fault of December 2026 spread through shared wiring')
_k = ('PASS-01, one locomotive and 16 cars', 'The whole train: it is for looks and carries no beer', 'Owners', 'None for the beer')
REQ = {**{k: _t for k in 'flex_track_m rail_joiner_metal rail_joiner_insulated roadbed_m track_fixing_m feeder_pair'.split()},
 'turnout': ('16 turnouts: sidings, wye and lounge triangle', 'Two for each siding left out', 'Owners', 'Trains can no longer pass or turn there'),
 'buffer_stop': ('A track that ends needs a stop', 'Nothing', 'Owners', 'A train falls off the end'), 'programming_track': ('Locomotives are set up on a track of their own', 'Nothing', 'Coordinator', 'All locomotives could be changed at once'),
 **{k: _u for k in 'controller_set controller_parts_early controller_set_late hut_extra_set hut_box turnout_link steel_wire tap_supply_side'.split()},
 'rough_in_link': ('Turnouts laid early are held in place', 'Falls when all controllers are bought at once', 'Coordinator', 'A turnout that moves under a train'), 'red_lamp': ('A turnout that is not in use shows red', 'Falls when all controllers are bought at once', 'Coordinator', 'None'),
 'signal_mast': ('Railway signals at every turnout', 'Three for each turnout left out', 'Owners', 'None for the beer: trains obey the program'), 'block_light': ('A light shows each block as free or taken', 'All of them', 'Owners', 'None for the beer'),
 **{k: _d for k in 'detector reader tag resistor_axle'.split()},
 'command_station': ('Power and commands for the track; the second board feeds a part of its own', 'Nothing', 'Coordinator', 'Trains stop'), 'output_board': ('Trains turn round: the wye and the triangle are two reversing sections', 'Falls if trains need not turn in two places', 'Owners', 'Trains must turn and run in both directions'), 'output_board_supply': ('As the second reversing section', 'With that section', 'Owners', 'As above'),
 'reversing_unit': ('Reserve if a board does not reverse by itself; high figure only', 'Already $0 in the middle figure', 'Coordinator', 'None'), 'polarity_gap': ('Trains turn round at the wye and the triangle', 'Falls if trains need not turn', 'Owners', 'Short circuit without the gap'), 'section_soft_start': ('The rails at a lift are dead while the machine moves', 'Falls with each lift place', 'Owners, after a safety check', 'Inrush current trips the track power'), 'track_output_hardware': ('Connections of the track power', 'Nothing', 'Coordinator', 'None'),
 'supply_12v': ('One 12 V supply for two controller boxes, one for each lift place, one for the hatches', 'Falls with each siding or lift place left out', 'Owners, after a safety check', 'A larger shared supply spreads a fault'), 'fuse_2a': _u,
 **{k: _v for k in 'supply_24v_machine supply_24v_hatch supply_24v_stop fuse_24v usb_isolator'.split()},
 'gfci': ('120 V near people, metal rails and a fridge', 'Nothing', 'Nobody: required protection', 'Electric shock'), 'receptacle_circuit': ('The fridge has a circuit and protection of its own, away from the trains', 'The new circuit, if the fridge shares the one of the trains', 'Owners', 'The fridge can then stop the trains, and the trains can warm the beer'), 'power_strip': ('Approximately 14 plugs behind one door', 'Nothing', 'Coordinator', 'Overloaded cords'),
 **{k: _p for k in 'computer_small_parts storage_drive_cooler screen can_gateway lift_bus_adapter'.split()}, 'computer_set': ('An owner approved exactly the 16 GB computer', 'Approximately $240 with 8 GB; no record shows how much is needed', 'Owner who approved it', 'Memory use is not measured yet'),
 'hut0': ('Lamps and stop status work without the main computer', 'Falls if the status lamps go', 'Coordinator', 'No sign of the state when the computer is off'), 'enclosure': ('120 V, supplies and safety relays behind one door', 'Zero if the firm has a spare metal cabinet', 'Owners', 'A printed box is not advised around 120 V'), 'call_card': ('Normal deliveries run unattended: the layout calls an operator', 'All of it if somebody always watches', 'Owners', 'Nobody notices a fault'), 'order_station': ('A tap of a card orders a beer', 'Falls if beers are ordered on a screen', 'Owners', 'None for safety'),
 **{k: _s for k in 'stop_button_4 stop_button_2 push_button safety_relay relay_small'.split()},
 'relay_6pole': ('The rails of a lift place and the hatches are cut by wire; a welded contact must show', 'Two for each lift place left out', 'Owners, after a safety check', 'A train enters while a machine moves'), 'relay_4pole': ('A welded contact must be found by wire before the next movement', 'Falls with each lift place, guard beam or arm left out', 'Owners, after a safety check', 'Ordinary relays cost a third, but do not show a welded contact'),
 'latch': ('No train starts by itself after a reset', 'Falls with each lift place', 'Owners, after a safety check', 'Not drawn yet'),
 **{k: _a for k in 'arm_set arm_electronics arm_servo arm_timer'.split()}, 'hands_out_lamp': ('People may be beside the machines', 'Nothing', 'Owners, after a safety check', 'A hand in the way of a machine'),
 'zone_node': ('The car is identified and placed, and the rails are cut, before a machine moves', 'Falls with each lift place', 'Owners', 'A can lowered beside the car'),
 **{k: _m for k in 'position_beam can_beam machine_board machine_board_modules machine_card machine_box motor contact_switch light_tower unloader'.split()},
 'safety_beam_24v': ('A hand or a train in the way stops the unloader; two of the four are guard beams on the track', 'Two of four if the dead track is long enough by itself', 'Owners, after a safety check', 'A train reaches a moving machine'), 'brake': ('Every machine is safe without power', 'Nothing: the rule was confirmed again', 'Owners', 'A falling full can'),
 'guard': ('People may be beside the machines and nobody watches', 'Nothing', 'Lift designer for the material', 'Pinch points within reach'), 'catch_tray': ('A can that slips must not fall 2.3 m (7 ft 6 in)', 'Nothing', 'Owners, after a safety check', 'A falling full can'), 'floor_frame': ('Lifts stand on the floor and put no load on the shelf', 'Falls if the supports can carry a lift', 'Lift designer and track support designer', 'The shelf bends beside the machine'),
 **{k: ('Cold beer at A without a person', 'The fridge and its parts, $600 to $1,600; cans are then put on the lift by hand', 'Owners', 'Warm beer, and a person for each can') for k in 'fridge fridge_dispenser fridge_relay'.split()},
 'loading_lift': ('Loading at A, 2.3 m (7 ft 6 in) above the floor', 'Nothing while beer is loaded at A', 'Owners', 'One is reported constructed: then this money is already spent or falls away'), 'early_beam': ('The train may leave A as soon as the empty cart is back below the track; loading stop approximately 20 s', 'The beam; the stop is then 34 s', 'Owners', 'Second safety check still to be done'), 'lower_can_parts': ('The can waits just below the track before the train arrives', 'These parts; the stop is then 47 s', 'Owners', 'A brake and a waiting switch are needed'),
 'wall_lift': ('The beer comes down from 2.3 m (7 ft 6 in) to a person', 'Falls if people reach up for the can', 'Owners', 'Reaching up from a chair or ladder'), 'wall_cart': ('One cart for each wall lift', 'With the lift', 'Owners', 'None'),
 'wall_opening': ('The track passes through the two walls of the wellness room', 'Nothing while the line runs through that room', 'Owners', 'Cheapest while the wall is constructed. Not agreed yet'), 'wall_opening_plain': ('The kitchen loop passes the west wall of the kitchen', 'Nothing in Phase 2', 'Owners', 'Cheapest while the wall is constructed'), 'cable_sleeve': ('Cables pass the same walls', 'Nothing', 'Coordinator', 'None'),
 **{k: _h for k in 'hatch_mechanics hatch_drive hatch_contact_edge hatch_motor_safety hatch_open_switch'.split()},
 'hatch_node': ('It tests the stop button of the hatch, reads whether the track is dead, and lets the hatch open if its program freezes', 'Only without any hatch panel', 'Hatch designer', 'A stop button with one dead pole is not found'), 'hatch_light_curtain': ('Hatches with motors: a hand is seen on both faces of the wall before the panel touches it', 'All of it without motors', 'Owners, after a second safety check', 'With beams a finger or a flat hand is not seen'), 'curtain_relay': ('Light curtains need a relay to the stop circuit', 'All of it with light beams', 'Hatch designer', 'None'),
 **{k: _c for k in 'cable_bus cable_block cable_24v cable_12v cable_12v_far cable_tap cable_stop cable_control cable_reader cable_light cable_power_small cable_network cable_lift_bus connector_lot'.split()},
 **{k: ('Two beer trains, so that one can stand ready', 'One train less', 'Owners', 'Paid already') for k in 'loco_beer flat_car can_cradle'.split()}, **{k: ('FREIGHT-01, two locomotives', 'Nothing', 'Owners', 'Paid already') for k in 'loco_freight decoder_lot'.split()},
 'box_car': ('FREIGHT-01 with 20 cars; 6 are in hand', 'All 18 more: they are for looks and carry no beer', 'Owners', 'None for the beer'), **{k: _k for k in 'loco_passenger passenger_car passenger_car_other'.split()},
 'filament_kg': ('Boxes, brackets, masts and machine parts are printed', 'Falls with each part left out', 'Designers', 'The quantity left on the paid spools is not recorded'),
 **{k: _o for k in 'label_tool crimp_tools programmer hand_tools'.split()}, 'test_tools': ('Forces and stops are measured, and a new board is first powered from a supply that limits the current', 'Nothing: the tests stay', 'Owners: does the firm have them', 'A machine supply is no replacement'),
 'ceiling_test': ('The ceiling finish is tested for asbestos before drilling', 'With a record that it is clean', 'Building', 'Dust hazard'), 'drill_hire': ('Anchors in the concrete, follows from the supports', 'Falls with wall brackets, or if the firm has the tools', 'Track support designer; owners', 'None'), 'concrete_scan': ('No drilling into hidden steel or cables, follows from the supports', 'All of it where shelves sit on wall brackets', 'Track support designer and second engineer', 'Drilling into a tensioned cable is dangerous'), 'scan_again': ('A support that moves after the scan', 'Middle figure is $0', 'Track support designer', 'None')}
