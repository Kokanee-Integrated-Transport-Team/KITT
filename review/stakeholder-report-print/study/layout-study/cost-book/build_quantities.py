"""build_quantities.py: writes quantities.json. What every phase ADDS, for the layout as drawn, and the change for each track option.
Everything is worked out from a few counts (drivers): metres of track, turnouts, blocks, lift places, hatches. An option only changes the drivers, so base and options always agree.
Track lengths: map_sections.json (measure_map.py reads them from the map page). No prices here."""
import io,json,math,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
M=json.load(io.open(D+'map_sections.json',encoding='utf-8')); g=lambda v,k:M[v]['sec'][k]['u']/36.1; m=lambda k:g('drawn',k)
SEC={1:'L2 N2 WW WA WT WQ WX WE L1 L3'.split(),2:'N1 E1 CM E2 NW S1 WLOW WC WB WJ WTOP'.split(),3:'WYE ARRS SM SS UT NM NS NB NA'.split()}
SIDE={1:['WQ'],2:['WB'],3:['SS','NS']}; PH=(1,2,3)
L={p:sum(m(k) for k in SEC[p]) for p in PH}; W={p:sum(m(k) for k in SIDE[p]) for p in PH}
Z=lambda **k:{1:0,2:0,3:0,**{int(a[1]):v for a,v in k.items()}}
# drivers per phase. A triple is low, base, high
BASE={'track_m':L,'shelf_m':{p:L[p]-W[p] for p in PH},'wide_m':W,'turnout':{1:6,2:6,3:4},'block':{1:(5,5,7),2:(5,6,6),3:(6,8,8)},'reader':{1:5,2:5,3:6},'light':{1:5,2:5,3:6},
'load':Z(p1=1),'unload':Z(p1=1,p3=1),'hatch':Z(p1=2),'gap':{1:3,2:1,3:3},'joint':{1:2,2:1,3:0},'far':Z(p3=1),'vehicle':{1:10,2:16,3:17},'xshelf_m':Z(p1=m('L1')+m('L3')),'turnout_run':{1:6*12,2:6*17,3:4*25},'place_run':{1:2*6,2:0,3:20}}
t3=lambda v:v if isinstance(v,(tuple,list)) else (v,v,v)
ITEMS=[]
def I(id,group,name,unit,per=None,const=None,basis='',sure='',rec='',rnd=True,note=''):
    """per: {driver: coefficient or triple}; const: {phase: number or triple}"""
    ITEMS.append(dict(id=id,group=group,name=name,unit=unit,per=per or {},const=const or {},basis=basis,sure=sure,rec=rec,rnd=rnd,note=note))
E='estimate'; DR='design record'; MAP='counted on the map'
# ---- A track
I('flex_track_m','A Track','Flex track, code 100','m',{'track_m':(1.05,1.10,1.15),'turnout':(-.546,-.572,-.598)},basis='Map length less 0.52 m (1 ft 8 in) for each turnout (0.26 m on both legs), plus 10 % waste (5 to 15 %)',sure=MAP,rec='23.8 m (78 ft) bought. About 10 m lies on the test table, about 14 m (46 ft) is left (estimate; count it)',rnd=False)
I('turnout','A Track','Large turnout, code 100, live frog, half right-hand and half left-hand','each',{'turnout':1},{1:(0,0,1)},'Joints of three tracks on the map: 16. Phase split 6, 6, 4 as decided (D-739). High: one spare',MAP,'6 bought. 4 of them are laid on the test table, 2 are free')
I('rail_joiner_metal','A Track','Rail joiner, metal','each',{'track_m':(2.0,2.41,2.9),'turnout':(1.5,1.75,2.1)},basis='Two for each joint; flex track in 0.914 m (36 in) lengths, three ends on each turnout',sure=E,rec='Bought twice with the track; number not recorded')
I('rail_joiner_insulated','A Track','Rail joiner, insulated','each',{'turnout':(2,4,4),'gap':2,'joint':2,'hatch':(0,4,4),'load':4,'unload':4},basis='4 for each turnout (records), 2 for each polarity gap and block joint, 4 for each dead lift section, 4 for each hatch',sure=DR,rec='Not recorded',note='The records have about 45 for the first part and 80 in all; the lift sections and hatches came later')
I('roadbed_m','A Track','Cork roadbed','m',{'track_m':(1.0,1.05,1.1)},basis='Map length plus 5 % waste',sure=MAP,rec='None',rnd=False)
I('track_fixing_m','A Track','Track glue, pins and gap filler','m of track',{'track_m':1},basis='Map length',sure=MAP,rec='One lot of glue bought',rnd=False)
I('feeder_pair','A Track','Track feeder, pair, 0.52 mm² (20 AWG), under 0.3 m (12 in), soldered','each',{'track_m':(.5,.667,.8)},basis='One pair every 1.5 m (5 ft)',sure=DR,rec='20 AWG wire bought, length not recorded; some feeders bought ready-made')
I('buffer_stop','A Track','Buffer stop','each',const={1:(0,1,2)},basis='End of the tail track N1, if trains turn in Phase 1; programming track',sure=E,rec='4 bought')
I('programming_track','A Track','Programming track, 0.3 m (12 in), with changeover switch','each',const={1:1},basis='Records',sure=DR,rec='Track piece in hand')
# ---- B turnout control
I('controller_set','B Turnout control','Turnout controller set, exactly the parts of the corrected price for one set','set',{'turnout':1},basis='One controller for each turnout (D-387)',sure=DR,rec='Approved, no purchase recorded. Servos and position switches inside the set are partly in hand (see "inside_controller_set")',note='Only 2, 8 and 16 turnouts are in use at the end of Phases 1, 2 and 3. See "timing"')
I('hut_extra_set','B Turnout control','Hut parts that no price covers yet: two DCC inputs (optocoupler, diode), fourth relay, coil transistors, voltage monitor, 6 resettable fuses, reverse-polarity diode, coded plugs','set',{'turnout':1},basis='Hut parts list of the hardware check, less what is in the controller set',sure=DR,rec='None')
I('hut_box','B Turnout control','Hut box with servo and switch brackets, printed','each',{'turnout':1},basis='One for each controller',sure=DR,rec='None',note='The plastic is in "filament_kg". Do not price twice')
I('hut_clock','B Turnout control','Clock module with coin cell, switches the street lamps','each',{'turnout':1},basis='One in each hut (D-555)',sure=DR,rec='1 ordered, for the test table')
I('street_lamp','B Turnout control','Street lamp','each',{'turnout':(0,3,4)},basis='3 for each hut (D-396); a drawing shows 4; type not chosen. Decoration: low is none',sure=DR,rec='None')
I('rough_in_link','B Turnout control','Wire link and lock for a turnout that is laid but not yet used','each',const={1:4,2:4},basis='Laid 6, 12 and 16; in use 2, 8 and 16',sure=DR,rec='None')
# ---- C signals
I('signal_mast','C Signals','Turnout signal mast, printed, with foot board','each',{'turnout':3},basis='3 for each typical turnout, 12 lights together',sure=DR,rec='None',note='Its 12 LEDs and resistors are in the controller set. The map draws only 30 signals because it shows one for each stopping point')
I('block_light','C Signals','Block light, printed, 6 lights','each',{'light':1},basis='One for each of the 16 named blocks',sure=DR,rec='None',note='4 of its 6 LEDs are in the controller set; two more cost cents')
# ---- D detection
I('detector','D Detection','Occupancy detector (BD20)','each',{'block':1},basis='16 blocks on the map. Base adds 1 for the triangle, 1 for the wye (one detector may not serve two reversing districts) and 1 for the dead section at D. High as in the records: 21',sure=MAP,rec='4 bought, 3 more released, 18 more approved on a condition')
I('reader','D Detection','Tag reader (PN532)','each',{'reader':1,'load':1},basis='One for each block (D-741), and one more at the entry of every loading place for the barrier arms',sure=DR,rec='15 ordered: 2 short of the 17 needed, not 1 as the report says. The order station has its own')
I('tag','D Detection','Tag, 25 mm (1 in)','each',{'vehicle':(1,1,1.1)},basis='One for each locomotive and car',sure=DR,rec='50 ordered: enough')
# ---- E track power and command
I('command_station','E Track power and command','Command station or booster, each with 15 V supply','each',const={1:2,3:(0,0,1)},basis='Two boards in the newest design. High: a third board instead of the output board below',sure=DR,rec='2 ordered. The first one was destroyed')
I('output_board','E Track power and command','Output board (motor shield) for the second reversing district','each',const={3:(0,1,1)},basis='Turning design: none in Phases 1 and 2, one in Phase 3',sure=DR,rec='1 motor shield bought, type not recorded: it may be this one')
I('reversing_unit','E Track power and command','Separate automatic reversing unit','each',const={1:(0,0,1),3:(0,0,1)},basis='Not needed: the outputs of the boards reverse by themselves. High: the reserve plan, one for each of two districts',sure=DR,rec='None',note='The report counts one in Phase 1 and one in Phase 2 on top of the boards')
I('polarity_gap','E Track power and command','Polarity gap, both rails cut and filled','each',{'gap':1},basis='W-G1 to W-G3, then W-G4, then P-G1 to P-G3',sure=DR,rec='Work only; joiners are counted above')
I('section_soft_start','E Track power and command','Soft start for the rails of a lift section (resistor, bridged after 0.1 s)','each',{'load':1,'unload':1},basis='One for each lift inside a reversing district: A, B and D',sure=DR,rec='None. Not in the report')
I('track_output_hardware','E Track power and command','Terminal strips, plug leads, series resistor and adapters at the boards','set',const={1:1,3:1},basis='Records',sure=DR,rec='Plugs come with the boards')
I('tap_supply_side','E Track power and command','DCC tap: two flameproof resistors, small fuse and holder','each',{'turnout':2,'load':2,'unload':2,'hatch':2},basis='Two for each controller',sure=DR,rec='None')
# ---- F low voltage and mains
I('supply_12v','F Supplies and protection','12 V supply 40 W, with mains cord and adapter','each',{'turnout':.5,'load':1,'unload':1,'hatch':.5},basis='One for two huts (D-633), one for each lift place, one for the two hatches',sure=DR,rec='1 in the turnout order and 1 more approved; no purchase recorded')
I('fuse_2a','F Supplies and protection','2 A fuse with holder, 12 V feed','each',{'turnout':1,'load':1,'unload':1,'hatch':1},basis='One for each controller',sure=DR,rec='None')
I('supply_24v_machine','F Supplies and protection','24 V supply, floating, 3.5 to 4.2 A','each',{'load':2,'unload':2},basis='One for each machine: fridge, loading lift, unloader, wall lift',sure=DR,rec='None')
I('supply_24v_hatch','F Supplies and protection','24 V supply, floating, 3 A, for a motorized hatch','each',{'hatch':1},basis='One for each hatch',sure=DR,rec='None')
I('supply_24v_stop','F Supplies and protection','24 V supply, 1 A, for the stop circuit','each',const={1:1},basis='Stop design',sure=DR,rec='None')
I('fuse_24v','F Supplies and protection','24 V fuse with holder, 1 to 4 A','each',{'load':5,'unload':4,'hatch':1},{1:2},'Supply fuse, brake and card fuses; stop circuit and alarm battery',DR,'None')
I('gfci','F Supplies and protection','GFCI protection (trips on a small leakage current to ground)','each',{'load':1},{1:(1,2,3)},'One for each fridge and two for the layout, so that one fault does not stop everything. High: one more for the tool outlet',DR,'None. Approval needed')
I('receptacle_circuit','F Supplies and protection','New 120 V receptacle on its own circuit','each',{'load':1},{1:(0,0,1)},'One for each fridge. The circuit for the trains, with four receptacles at 2.4 m (7 ft 10 in), is already in the building drawings. High: that one has to be split',DR,'Fridge circuit: not in the fit-out')
I('power_strip','F Supplies and protection','Certified power strip in the enclosure','each',const={1:2,3:(0,1,1)},basis='About 14 plugs in Phase 1',sure=E,rec='1 in hand, to be checked after the fault')
I('usb_isolator','F Supplies and protection','USB isolator with cable and cover','each',const={1:(4,5,5)},basis='Command station, turnout link, lift link, hut 0, order station',sure=DR,rec='4 ordered')
# ---- G control
I('computer_set','G Control','Main computer 16 GB with storage board','set',const={1:1},basis='Records',sure=DR,rec='Approved, no order recorded. The first one was destroyed')
I('computer_small_parts','G Control','Computer power supply, memory card, screen cable, powered USB hub, keyboard, two USB leads without 5 V, one USB lead for hut 0','set',const={1:1},basis='Hardware check',sure=DR,rec='Old supply and two old hubs, to be checked')
I('storage_drive_cooler','G Control','Storage drive and cooler','set',const={1:1},basis='Records',sure=DR,rec='In hand, not tested since the fault')
I('screen','G Control','Screen','each',const={1:1},basis='Records',sure=DR,rec='In hand, not tested since the fault')
I('hut0','G Control','Hut 0: controller for lamps and stop status, with 9 V supply','set',const={1:1},basis='Records',sure=DR,rec='Controller in hand; supply to buy')
I('can_gateway','G Control','Network adapter (CAN) with terminal board and end plugs','set',const={1:1},basis='One for the whole layout',sure=DR,rec='In the approved turnout order, no purchase recorded')
I('lift_bus_adapter','G Control','Adapter for the lift cable (RS-485)','each',const={1:1},basis='One for all machines',sure=DR,rec='None')
I('enclosure','G Control','Control enclosure with rails, terminal blocks and duct','each',const={1:1},basis='In or at the wellness room',sure=DR,rec='None')
I('call_card','G Control','Call card: alarm battery, charger, key switch, two lamps, sounder','set',const={1:1},basis='Unattended operation design',sure=DR,rec='None')
I('order_station','G Control','Order station with card reader and supply','each',const={1:1},basis='One planned, wellness room',sure=DR,rec='Hand-built one in hand; case, data adapter and mounting still to do')
# ---- H stops and safety relays
I('stop_button_4','H Stops and safety relays','Emergency stop button, 4 contacts','each',{'load':1,'unload':2},basis='One at a loading place, two at an unloading place',sure=DR,rec='None')
I('stop_button_2','H Stops and safety relays','Emergency stop button, 2 contacts','each',{'hatch':1},{1:5,2:(0,1,2),3:(0,1,2)},'Track stop, 4 master stops, 2 hatches. Phases 2 and 3: one more for the kitchen and one for the offices (estimate; the rule is one within 6 m (20 ft) of each work place)',DR,'None')
I('push_button','H Stops and safety relays','Push button for reset, home, open and hold','each',{'load':2,'unload':2,'hatch':2},{1:2},'Reset at each place; home at a loading place; hold at an unloading place; reset and open at each hatch; two resets in the enclosure',DR,'None')
I('safety_relay','H Stops and safety relays','Safety relay module, two channels','each',{'load':2,'unload':2,'hatch':1},{1:2},'One for each machine and hatch, two for master and track stop',DR,'None')
I('relay_6pole','H Stops and safety relays','Force-guided relay, 6 poles, with socket','each',{'load':2,'unload':2},{1:2,2:(0,2,4)},'Two rail relays for each lift place; two for the hatches; from Phase 2 the hatches need their own section, so that the kitchen can run while a hatch is shut',DR,'None')
I('relay_4pole','H Stops and safety relays','Force-guided relay, 4 poles, with socket','each',{'load':6,'unload':13,'far':2},{1:6},'Loading place: permission 2, program alive 2, arm 1, timer 1. Unloading place: 2, 2, arm 1, plates 2, ready 2, guard 4. Stop circuit 6. Two more for supplies beyond the first six',DR,'None')
I('relay_small','H Stops and safety relays','Small relay, "15 V is there"','each',const={1:2,3:(0,0,1)},basis='One for each 15 V supply',sure=DR,rec='None')
# ---- J barrier arms
I('arm_set','J Barrier arms','Barrier arm, printed: blade, mast, shield, box, tray edges, sign','each',{'load':2,'unload':2},basis='Two at each lift place (D-758)',sure=DR,rec='None')
I('arm_electronics','J Barrier arms','Arm electronics: 5 V converter, two switches, light beam, 4 lamps, two-head signal','set',{'load':2,'unload':2},basis='One for each arm',sure=DR,rec='None')
I('arm_servo','J Barrier arms','Servo for an arm','each',{'load':2,'unload':2},basis='One for each arm',sure=DR,rec='8 servos bought; 4 are on the test table. The 4 others cover the arms of Phase 1 or 4 huts, not both')
I('arm_timer','J Barrier arms','Hardware timer, 47 s','each',{'load':1},basis='Loading places only',sure=DR,rec='None')
I('hands_out_lamp','J Barrier arms','"Hands out" lamp, sounder and label','set',{'load':1,'unload':1},basis='One for each place',sure=DR,rec='None')
# ---- K lift places and machines
I('zone_node','K Lifts, fridge and unloaders','Zone controller: hut electronics without servo and track relays, in a box','each',{'load':1,'unload':1},basis='One for each lift place',sure=DR,rec='None. Not named in the report table')
I('position_beam','K Lifts, fridge and unloaders','Light beam pair for the car position or a hatch (those of turnouts and arms are in their sets)','each',{'load':4,'unload':5,'hatch':2},basis='Four for either direction, one more for the can, two at each hatch',sure=DR,rec='One lot of beam sensors bought, type not recorded')
I('can_beam','K Lifts, fridge and unloaders','Light beam pair for a can','each',{'load':1,'unload':2},basis='On the train; between the plates; in the tray',sure=DR,rec='Part of the unloader list')
I('safety_beam_24v','K Lifts, fridge and unloaders','Light barrier 24 V, with sender test','each',{'unload':4},basis='Platform, hand, two guard beams on the track',sure=DR,rec='None')
I('machine_board','K Lifts, fridge and unloaders','Machine control board (Rev H)','each',{'load':2,'unload':(2,2,4),'hatch':1},basis='One for each machine and each hatch motor. High: a second board at unloader and wall lift, if the shared inputs fail their test',sure=DR,rec='10 reported ordered; not in the expense records. Enough for all phases as drawn (8), not for C, Nelson and Creston as well (14)')
I('machine_board_modules','K Lifts, fridge and unloaders','Controller module, motor driver, capacitor and sockets for one machine board','set',{'load':2,'unload':(2,2,4),'hatch':1},basis='One set for each board',sure=DR,rec='Not on either parts list; number in hand not recorded')
I('machine_card','K Lifts, fridge and unloaders','Machine card, hand-wired: timer, optocouplers, isolated data link, 5 V converter, soft charge for the motor board','each',{'load':2,'unload':2},basis='One beside each machine board',sure=DR,rec='None',note='The force-guided and safety relays are counted in group H')
I('motor','K Lifts, fridge and unloaders','Stepper motor, NEMA 17','each',{'load':2,'unload':2,'hatch':1},basis='One for each machine and hatch',sure=DR,rec='Some in hand; number not recorded')
I('brake','K Lifts, fridge and unloaders','Brake that holds without power, 24 V','each',{'load':2,'unload':1},basis='Loading lift, fridge barrel, wall lift',sure=DR,rec='None. Not in the report')
I('contact_switch','K Lifts, fridge and unloaders','Position switch on machines and hatches (those of turnouts and arms are in their sets)','each',{'load':17,'unload':16,'hatch':5},basis='Contact list of the lift design',sure=DR,rec='16 bought, 8 needed for the 4 turnouts on the test table (2 each)')
I('fridge','K Lifts, fridge and unloaders','Small fridge, complete unit','each',{'load':1},basis='One for each loading place',sure=DR,rec='None. Not chosen')
I('fridge_dispenser','K Lifts, fridge and unloaders','Fridge dispenser: box, ramps, barrel with gear, door, fan, sensors','set',{'load':1},basis='One for each loading place',sure=DR,rec='Controls and hardware bought for one; gear and box still open')
I('fridge_relay','K Lifts, fridge and unloaders','Certified relay box for the fridge','each',{'load':(0,1,1)},basis='If wanted',sure=DR,rec='None')
I('loading_lift','K Lifts, fridge and unloaders','Loading lift, mechanical parts with lamp strip','set',{'load':1},basis='One for each loading place',sure=DR,rec='One reported constructed by its designer; no cost in the records')
I('flow_panel','K Lifts, fridge and unloaders','FLOW light panel with 5 V converter','each',const={1:1},basis='One, at A',sure=DR,rec='State not recorded')
I('wall_lift','K Lifts, fridge and unloaders','Wall lift, mechanical parts','set',{'unload':1},basis='One for each unloading place',sure=DR,rec='Approved, no order recorded')
I('unloader','K Lifts, fridge and unloaders','Unloader, mechanical parts','set',{'unload':1},basis='One for each unloading place',sure=DR,rec='Approved, no order recorded. Return spring and magnet links are not on its list')
I('light_tower','K Lifts, fridge and unloaders','Light and sensor towers','set',{'unload':1},basis='One set for each unloading place',sure=DR,rec='Approved, no order recorded')
I('floor_frame','K Lifts, fridge and unloaders','Floor frame with restraint','each',{'load':1,'unload':1},basis='Lifts stand on their own frames, not on the shelf',sure=DR,rec='None')
I('guard','K Lifts, fridge and unloaders','Shaft or tray guard, clear','each',{'load':1,'unload':2},basis='Lift shaft; wall lift shaft and unloader cover',sure=DR,rec='None')
I('catch_tray','K Lifts, fridge and unloaders','Catch tray for a falling can','each',{'load':2,'unload':2},basis='Four transfer points at A and B',sure=DR,rec='None')
# ---- L hatches
I('wall_opening','L Wall openings and hatches','Framed wall opening with hatch','each',{'hatch':1},basis='Hatch 1 for one track, hatch 2 wide enough for two diverging tracks',sure=DR,rec='Not agreed yet')
I('wall_opening_plain','L Wall openings and hatches','Wall opening without hatch, west wall of the kitchen','each',const={2:1},basis='650 mm (26 in) wide in the supports draft; the map draws a gap of 0.8 m (2 ft 7 in) there. Cheapest while the wall is built',sure=MAP,rec='Accepted in principle')
I('hatch_mechanics','L Wall openings and hatches','Hatch: frame, sliding panel, spring, guide, damper, seal, magnet','set',{'hatch':1},basis='Hatch design',sure=DR,rec='None')
I('hatch_drive','L Wall openings and hatches','Hatch drive with slip clutch','set',{'hatch':1},basis='Motors from the start (D-795)',sure=DR,rec='None')
I('hatch_light_curtain','L Wall openings and hatches','Small light curtain','each',{'hatch':2},basis='One on each wall face',sure=DR,rec='None. That one this small exists is not proven')
I('hatch_contact_edge','L Wall openings and hatches','Contact edge with evaluation unit','each',{'hatch':1},basis='One at each closing edge',sure=DR,rec='None')
I('hatch_motor_safety','L Wall openings and hatches','Hatch motor safety parts: two motor relays, close timer, trip latch, lamp, terminals','set',{'hatch':1},basis='Hatch design',sure=DR,rec='None')
I('hatch_node','L Wall openings and hatches','Hatch controller: hut electronics without servo and track relays, in a box','each',{'hatch':(0,1,1)},basis='Reports the hatch on the network cable. Low: the machine board takes this over',sure=DR,rec='None')
I('cable_sleeve','L Wall openings and hatches','Cable sleeve through the wall','each',{'hatch':3},basis='Track, low voltage, data',sure=DR,rec='None')
# ---- N structure: counts of the supports draft (not approved); an option adds supports by its own shelf length (xshelf_m)
I('shelf_m','N Shelves and supports','Shelf board 250 mm (10 in) wide with a 100 mm (4 in) edge on both sides, painted','m',{'shelf_m':(1.0,1.05,1.1)},basis='Map length without the sidings, which lie on the same shelf. Nothing is measured',sure=MAP,rec='None',rnd=False,note='3.5 m (12 ft) of Phase 1 is the lounge triangle. If no train turns in Phase 1 it can wait for Phase 2')
I('shelf_widening_m','N Shelves and supports','Shelf 100 mm (4 in) wider, for a second track beside the first','m',{'wide_m':(1.0,1.05,1.1)},basis='Length of the sidings. Beside a machine 250 mm (10 in) wider, where the tracks stand 200 mm (8 in) apart',sure=MAP,rec='None',rnd=False)
I('carrier_m','N Shelves and supports','Two steel carrier rails under the shelf','m of shelf',{'shelf_m':1},basis='Supports draft: they carry the shelf over the 3 m (10 ft) between beams',sure=DR,rec='None. The steel carrier still needs approval',rnd=False)
I('support_hanger','N Shelves and supports','Support type H, hung under a beam, with braces and 8 anchors','each',{},{1:3,2:6,3:(10,11,12)},'Supports draft: H1 to H3, H4 to H9, then 10 to 12 wide ones',DR,'None')
I('support_cross','N Shelves and supports','Support type R, cross rail between two beams, with brace and 4 anchors','each',{'xshelf_m':(.3,.38,.5)},{1:8,2:4,3:(4,6,8)},'Supports draft: R1 to R8 for the loop of 14.5 m (48 ft), R9 to R12, then 4 to 8. For added track, and for the 3.5 m (12 ft) of lounge triangle in Phase 1 that the draft leaves out, one every 2.65 m (8 ft 8 in)',DR,'None')
I('anchor','N Shelves and supports','Anchor in a concrete beam, hole up to 60 mm (2 3/8 in) deep','each',{'xshelf_m':(1.2,1.52,2.0)},{1:52,2:64,3:(96,112,128)},'Supports draft: 52 and 64, and the lounge triangle. Phase 3: 8 for each H, 4 for each R',DR,'None',note='Already part of the two support types. Do not price twice')
I('module_joint','N Shelves and supports','Shelf piece with plugs and alignment at its end','each',{'xshelf_m':(.55,.67,.8)},{1:12,2:20,3:35},'Supports draft: 12, about 20 and about 35 pieces, up to 1.85 m (6 ft) long, and the lounge triangle',DR,'None')
I('steel_bonding','N Shelves and supports','Earth bonding of the steel','phase',const={1:1,2:1,3:1},basis='Supports draft',sure=DR,rec='None')
I('clear_edge_m','N Shelves and supports','Clear plastic edge in place of the wooden one, optional','m',{'shelf_m':(0,0,2)},basis='Both sides. The wooden edge hides the trains from below; the choice is open',sure=E,rec='None',rnd=False)
I('cable_support_m','N Shelves and supports','Cable duct or clips under the shelf','m',{'shelf_m':1},basis='Shelf length',sure=E,rec='None',rnd=False)
# ---- P cables
c3=lambda f:(round(.7*f,3),f,round(1.4*f,3))
C='P Cables (metres of cable, all estimates)'
def K(id,name,per,const=None,basis='',rec='None',note=''): I(id,C,name,'m',{k:c3(v) for k,v in per.items()},{p:c3(v) for p,v in (const or {}).items()},basis,E,rec,False,note)
K('cable_bus','Track bus, 2 x 2.1 mm² (14 AWG)',{'shelf_m':1.1},{1:2,2:10,3:15},'Along the shelf, plus the way from the enclosure. The records have about 110 m')
K('cable_block','Detected block wire, 2 x 1.3 mm² (16 AWG)',{'light':6},None,'6 m (20 ft) for each block (records)')
K('cable_24v','24 V machine feed, 2 x 1.3 mm² (16 AWG) near, 2 x 2.1 mm² (14 AWG) far',{'place_run':2},None,'Two machines at each place; 6 m (20 ft) in Phase 1, 20 m (66 ft) at D')
K('cable_12v','12 V feed, 2 x 0.82 mm² (18 AWG)',{'turnout_run':1,'place_run':1,'hatch':18},None,'One fused pair for each controller: 12, 17 and 25 m (39, 56 and 82 ft)',note='Shorter if supplies stand near the huts in Phase 3; then new receptacles are needed')
K('cable_tap','DCC tap, 2 x 0.33 mm² (22 AWG)',{'turnout_run':1,'place_run':1,'hatch':6},None,'One pair for each controller, same way as its 12 V')
K('cable_stop','Stop, reset and motor cable, 2 to 4 x 0.33 mm² (22 AWG)',{'load':8,'unload':38,'hatch':13},{1:45,2:20,3:30},'Wire table of the lift, stop and guard beam designs')
K('cable_control','Sensor and control cable, 2 to 6 x 0.20 mm² (24 AWG)',{'turnout':3,'load':50,'unload':75,'hatch':13},{1:5},'Wire table of the lift design')
K('cable_reader','Reader cable, shielded, 4 x 0.20 mm² (24 AWG)',{'reader':1,'load':1},{1:3},'1 m (3 ft) for each reader',note='The buying list has 20 m (66 ft) for all phases')
K('cable_light','Signal and lamp wire, 0.05 to 0.13 mm² (30 to 26 AWG)',{'turnout':3,'light':1,'load':4,'unload':4},None,'1 m (3 ft) for each mast, block light and arm')
K('cable_power_small','Brake, magnet and call lamp cable, 2 x 0.52 mm² (20 AWG)',{'load':4,'unload':2,'hatch':6},{1:14},'Wire table of the lift design','20 AWG wire bought, length not recorded')
K('cable_network','Network cable Cat5e with plugs',{'shelf_m':1.1},{1:5},'One chain past all controllers. The records have 65 to 75 m for all phases')
K('cable_lift_bus','Lift cable Cat5e with screw plugs',{'place_run':.83},None,'All machines in one line')
I('connector_lot','P Cables (metres of cable, all estimates)','Plugs, crimps, ferrules, sleeves, heat-shrink, cable labels','lot',const={1:1,2:1,3:1},basis='One lot for each phase; about 16 plugs in each hut alone',sure=E,rec='One lot of connectors and solder bought')
# ---- Q rolling stock
Q='Q Trains'
I('loco_beer',Q,'Locomotive for a beer train','each',const={1:1,2:1},basis='BEER-01 and BEER-02',sure=DR,rec='Both in hand')
I('loco_freight',Q,'Locomotive for FREIGHT-01, with decoder','each',const={1:2},basis='Two',sure=DR,rec='Both in hand, with 2 decoders')
I('flat_car',Q,'Flat car for a can','each',const={1:1,2:1},basis='One for each beer train',sure=DR,rec='3 in hand')
I('can_cradle',Q,'Can cradle on the flat car, printed','each',const={1:1,2:1},basis='One for each beer car',sure=E,rec='None')
I('box_car',Q,'Box car','each',const={1:6,2:(14,18,18)},basis='6, then 14 more (D-733). Sold in packs of 6, so 18 are bought and 4 are spare',sure=DR,rec='6 in hand')
I('loco_passenger',Q,'Locomotive for PASS-01','each',const={3:1},basis='One',sure=DR,rec='None')
I('passenger_car',Q,'Passenger car','each',const={3:16},basis='16 as planned. The shortest believable train has 5',sure=DR,rec='None')
I('resistor_axle',Q,'Axle with a detection resistor','axle',const={1:28,2:60,3:64},basis='4 axles for each car; 15 cars in Phase 2',sure=DR,rec='200 resistors and glue approved, no order recorded')
# ---- R material, tools, site
I('filament_kg','R Printing, tools and site work','Printing filament','kg',{'turnout':(.3,.46,.6),'light':(.02,.035,.05),'load':(2,3.5,5),'unload':(1.8,2.9,4),'hatch':(.3,.6,1.0)},{1:(.1,.2,1.5)},'Hut with brackets 0.35 kg, three masts 0.05 kg, 15 % waste; machine parts from the model weights in the records',E,'One lot bought, weight not recorded',False,'The list of 6 spools covers the machine covers and scenery only, no huts')
I('label_tool','R Printing, tools and site work','Label maker and embossed tape tool','set',const={1:1},basis='Records',sure=DR,rec='Label maker approved, model open')
I('crimp_tools','R Printing, tools and site work','Crimp tools for plugs, ferrules and network plugs','set',const={1:1},basis='Plug families of the wire table',sure=E,rec='Not recorded')
I('programmer','R Printing, tools and site work','Programmer for the controller settings','each',const={1:1},basis='Low-voltage setting of each controller (D-633)',sure=DR,rec='Not recorded')
I('test_tools','R Printing, tools and site work','Force gauge, 24 V bench supply; oscilloscope borrowed','set',const={1:1},basis='Needed by the stop, arm and hatch tests',sure=DR,rec='Not recorded')
I('hand_tools','R Printing, tools and site work','Multimeter and wire cutter','set',const={1:1},basis='Records',sure=DR,rec='In hand. The rail cutter and rerailer came with other invoices')
I('ceiling_test','R Printing, tools and site work','Asbestos test of the ceiling finish','each',const={1:1},basis='Before any drilling',sure=DR,rec='None')
I('drill_hire','R Printing, tools and site work','Hire of a hammer drill and a safe platform','phase',const={1:1,2:1,3:1},basis='Anchors in every phase',sure=E,rec='None')
I('concrete_scan','R Printing, tools and site work','Concrete scan before drilling','visit',const={1:1,2:1,3:1},basis='One for each phase',sure=E,rec='None')
# ==== evaluation
def ev(it,dr,const=True):
    out={}
    for p in PH:
        v=[0.,0.,0.]
        for k,c in it['per'].items():
            d=t3(dr.get(k,{}).get(p,0)); c=t3(c)
            for i in range(3): v[i]+=d[i]*c[i]
        if const and p in it['const']:
            c=t3(it['const'][p]); v=[a+b for a,b in zip(v,c)]
        out[p]=v
    return out
def fin(it,v): # whole pieces, except lengths and weights
    v=sorted(v) if v[1]>=0 else sorted(v,reverse=True)
    r=(lambda x:round(x,1)) if not it['rnd'] else (lambda x:int(math.copysign(math.ceil(abs(x)-1e-6),x)) if abs(x)>1e-6 else 0)
    a=[r(x) for x in v]; return a[0] if a[0]==a[1]==a[2] else dict(low=a[0],base=a[1],high=a[2])
B={i['id']:ev(i,BASE) for i in ITEMS}
# ==== options: only the drivers change
def siding(p,t,shelf=0,wide=None,block=1,turn=2,gap=0,joint=0,run=None,reader=1): return {'track_m':{p:t},'shelf_m':{p:shelf},'xshelf_m':{p:shelf},'wide_m':{p:t if wide is None else wide},'turnout':{p:turn},'block':{p:block},'reader':{p:reader},'light':{p:reader},'gap':{p:gap},'joint':{p:joint},'turnout_run':{p:turn*(run or {1:12,2:17,3:25}[p])}}
neg=lambda d:{k:{p:(tuple(-x for x in v) if isinstance(v,tuple) else -v) for p,v in e.items()} for k,e in d.items()}
def add(*ds):
    o={}
    for d in ds:
        for k,e in d.items():
            for p,v in e.items(): a=t3(o.setdefault(k,{}).get(p,0)); o[k][p]=tuple(x+y for x,y in zip(a,t3(v)))
    return o
sumv=lambda v:sum(g(v,k) for k in M[v]['sec'] if k not in('TC','WS'))
base_all=sumv('drawn'); tb=sumv('TB')-base_all; ts=sumv('TB_TS')-sumv('TB'); arr=g('new_track','ARRS')-m('ARRS')
CO=siding(2,g('CO','CO')); S3=siding(2,g('new_track','S3')); A2=siding(3,g('new_track','A2')+arr,shelf=g('new_track','A2')+arr,wide=0)
def place(kind,p,run): return {kind:{p:1},'far':{p:1},'place_run':{p:run}}
def out(p,k): d=neg(siding(p,m(k))); d['joint']={p:2}; return d
OPT=[
('no_passing_A','Without the passing track at A',1,'remove',out(1,'WQ'),'Phase 3 needs it for the beer. Its two turnouts are already paid for: without it they are used in Phase 2. A 1.16 m (3 ft 10 in) clear length is drawn; the dead rails at A need 2.00 m (79 in).'),
('no_siding_C','Without the siding at C',2,'remove',out(2,'WB'),''),
('no_office_north','Without the north office siding',3,'remove',out(3,'NS'),''),
('no_office_south','Without the south office siding',3,'remove',out(3,'SS'),'Place D stands on the main track beside it and stays. If both office sidings go, half of the direction mixes cannot run (layout study).'),
('siding_creston','With the Creston siding',2,'add',siding(2,m('CR'),block=(1,2,2)),'Base counts 2 detectors, because the main track beside it needs its own.'),
('siding_nelson','With the Nelson siding',2,'add',siding(2,m('NL'),block=(1,1,2)),'The main track beside it is a block of its own already.'),
('siding_kitchen_south','With the south kitchen siding (S2)',2,'add',siding(2,g('S2','S2')),'Shares the shelf of the Nelson Line, 0.25 m (10 in) away on the map. Room not measured.'),
('long_shortcut','With the long shortcut past the wellness room (CO)',2,'add',CO,'Crosses the short leg TB: one or the other. Counted beside the lounge track; part of it may need its own shelf.'),
('long_shortcut_own','As above, if it needs a shelf and steel of its own',2,'add',siding(2,g('CO','CO'),shelf=g('CO','CO'),wide=0),'The dearest case: the map draws it 0.33 m (13 in) from the lounge track, and its last curve runs beside no track.'),
('short_leg_TB','With the short new leg beside the wellness room (TB), for the option "both"',2,'add',siding(2,tb,shelf=tb,wide=0,block=(1,2,2)),'Used with the lounge triangle, which is in the layout already. It divides one block in two. It adds no reversing district and no polarity gap.'),
('short_leg_TS','With the short leg at the arrival (TS)',3,'add',siding(3,ts,shelf=ts,wide=0,gap=1),'The bend at the arrival is redrawn; that adds 0.16 m (6 in) of track, counted here.'),
('new_track','The whole "New track" proposal: shortcut, kitchen siding S3, straight track at the arrival',2,'add',add(CO,S3,A2),'Four turnouts in Phase 2, two in Phase 3. Redrawing the arrival bend adds %.1f m of track that the study left out.'%arr),
('new_track_own','The New track proposal, if the shortcut needs a shelf of its own',2,'add',add(siding(2,g('CO','CO'),shelf=g('CO','CO'),wide=0),S3,A2),'As above, dearest case.'),
('unload_C','Unloading at C as well',2,'add',place('unload',2,15),'Needs about 2.9 m (9 ft 6 in) clear between turnouts for the dead rails; 1.2 m (4 ft) is drawn.'),
('unload_Nelson','Unloading at Nelson as well',2,'add',place('unload',2,15),'Same length problem as at C. The siding is an option of its own.'),
('unload_D_out','Without unloading at D (it is in the layout as drawn)',3,'remove',{**neg(place('unload',3,20)),'block':{3:-1}},'Read it with the opposite sign for the price of D.'),
('load_creston_extra','Loading at Creston as well as at A',2,'add',place('load',2,15),'A second fridge and a second loading lift. The siding is an option of its own.'),
('load_creston_instead','Loading at Creston instead of A',2,'move',{'place_run':{2:9}},'Fridge, lift, arms and controls move, no new machine. Longer cables and work only. Phase 1 has only A, so the move comes with Phase 2.')]
res={}
for id,name,ph,kind,dr,note in OPT:
    ch={}
    for it in ITEMS:
        v=ev(it,dr,False); q={'phase_%d'%p:fin(it,v[p]) for p in PH if any(abs(x)>1e-6 for x in v[p])}
        if q: ch[it['id']]=q
    res[id]=dict(name=name,first_phase=ph,kind=kind,change=ch,assemblies=dr,note=note)
# ==== checks
tot=lambda id,j=1:sum(B[id][p][j] for p in PH)
allm=sum(L.values()); chk=[('track as drawn, m',allm,95.9),('turnouts',tot('turnout'),16),('safety relays, Phase 1',B['safety_relay'][1][1],8),('position switches, Phase 1',B['contact_switch'][1][1],43),('stop buttons, Phase 1',B['stop_button_4'][1][1]+B['stop_button_2'][1][1],10),('6-pole relays, Phase 1',B['relay_6pole'][1][1],6),('axles',tot('resistor_axle'),152)]
for n,a,b in chk: assert abs(a-b)<.06,(n,a,b)
assert abs(base_all-m('CR')-m('NL')-allm)<1e-6
PK=dict(flex_track_m='flex 1',turnout='turnout 1',rail_joiner_insulated='gap 0.5',roadbed_m='cork 1',track_fixing_m='trackfix 1',feeder_pair='feeder 1',buffer_stop='buffer 1',controller_set='controller 1',hut_box='hutbox 1',hut_clock='clock 1',street_lamp='street 1',rough_in_link='froglink 1',signal_mast='signals 0.3333',block_light='blocklight 1',detector='bd20 1, bdlead 1',reader='reader 1, readerkit 1',tag='tag 1',command_station='csb1 1',output_board='mshield 1',reversing_unit='reverser 1',track_output_hardware='trackparts 1',supply_12v='psu12set 1',fuse_2a='fuse12 1',supply_24v_machine='psu24 1, cord 1',supply_24v_hatch='psu24h 1, cord 1',supply_24v_stop='psu24loop 1',fuse_24v='fuse24 1',gfci='gfci 1',receptacle_circuit='circuit 1',power_strip='strip 1',usb_isolator='isolator 1, isocover 1',computer_set='pi 1, hat 1',storage_drive_cooler='ssd 1, cooler 1',screen='screen 1',lift_bus_adapter='rs485pi 1',enclosure='cupboard 1, cupparts 1',call_card='callcard 1',order_station='bos1 1',stop_button_4='estop4 1',stop_button_2='estop4 1',push_button='reset 1',safety_relay='safrelay 1',relay_6pole='g7sa6 1',relay_4pole='g7sa4 1',relay_small='kv 1',arm_set='armprint 0.5',arm_servo='servo 1',can_beam='beam 1',position_beam='irled 1, irrx 1',machine_board='revh 1',machine_board_modules='esp 1, tmc 1, revhfit 1',motor='motor 1',brake='brake 1',contact_switch='switch 1',fridge='fridgebox 1',fridge_dispenser='fridgecab 1, fridgemech 1',wall_lift='wallmech 1, walladd 1',unloader='unlmech 1, unladd 1',guard='guard 1',catch_tray='tray 1',wall_opening='opening 1',wall_opening_plain='openkit 1',hatch_mechanics='hpanel 1, hspring 1, hmagnet 1',hatch_drive='hdrive 1',hatch_light_curtain='hcurtain 1',hatch_contact_edge='hedge 1',cable_sleeve='sleeves 0.3333',shelf_m='deck 1',shelf_widening_m='deckwide 1',carrier_m='carrier 1',support_hanger='supH 1',support_cross='supR 1',module_joint='modjoint 1',steel_bonding='bond 1',clear_edge_m='edge 1',cable_bus='w14 1',cable_block='w16 1',cable_24v='w16 1',cable_12v='w18 1',cable_tap='w22 1',cable_stop='wstop 1',cable_control='w24 1',cable_network='cat5 1',cable_lift_bus='cat5 1',flat_car='flatcar 1',box_car='boxcars 0.1667',loco_passenger='vialoco 1',passenger_car='viacar 1',resistor_axle='axle 0.005',filament_kg='filament 1',concrete_scan='scan 1',ceiling_test='asbestos 1',drill_hire='drill 1',tap_supply_side='tapsup 1',hands_out_lamp='handsout 1',arm_timer='armtimer 1',safety_beam_24v='beam24 1',fridge_relay='fridgerelay 1',flow_panel='flow 1',loading_lift='loadrail 1, loadmech 1, loadstrip 1',floor_frame='floorframe 1',hut0='hut0 1, psu9 1',can_gateway='gateway 1, rjbreak 1, term 1',computer_small_parts='psupi 1, sd 1, keyb 1, hdmi 1, hub 1, usbleads 1',machine_card='opto 6, oki 1, rs485 1, softcharge 1, cardboard 1',cable_support_m='cabfix 1',label_tool='labelmaker 1, embosser 1',crimp_tools='xhkit 2, crimper 1',programmer='programmer 1',test_tools='benchsupply 1, testaids 1',light_tower='ledstrip 1',cable_power_small='w22 1')
AS={'turnout_complete':'turnout','block':'light','main_m':'main','siding_m':'wide_m','unload_place':'unload','load_place':'load','hatch':'hatch'}
def asm(dr):
    d=dict(dr); d['main']={p:t3(dr.get('track_m',{}).get(p,0))[1]-t3(dr.get('wide_m',{}).get(p,0))[1] for p in PH}
    return {a:{'phase_%d'%p:round(t3(d.get(k,{}).get(p,0))[1],2) for p in PH if abs(t3(d.get(k,{}).get(p,0))[1])>.005} for a,k in AS.items() if any(abs(t3(d.get(k,{}).get(p,0))[1])>.005 for p in PH)}
ONCE=['stop_once','cupboard_once','computer','network_once','tools','site_once']
base={}
for it in ITEMS:
    q={'phase_%d'%p:fin(it,B[it['id']][p]) for p in PH}; b=[(lambda x:x['base'] if isinstance(x,dict) else x)(q['phase_%d'%p]) for p in PH]
    base[it['id']]=dict(group=it['group'],name=it['name'],unit=it['unit'],**q,all_phases=round(sum(b),1),basis=it['basis'],how_sure=it['sure'],on_record=it['rec'],**({'price_from':PK[it['id']]} if it['id'] in PK else {}),**({'note':it['note']} if it['note'] else {}))
ft=lambda x:round(x/.3048,1)
SETIN=[('Controller board and sensor shield',1,'yes',''),('CAN controller, crystal, capacitors',1,'yes',''),('Isolated CAN chip, isolated 5 V supply, adapters',1,'yes',''),('Network sockets',2,'yes','the listed socket does not fit the board'),('5 V regulators',3,'yes',''),('Frog relays, 16 A',2,'yes',''),('Relays for keep-alive and servo supply',2,'one of two','the second is in "hut_extra_set"'),('Servo',1,'yes','8 already bought'),('Position switches',2,'yes','16 already bought'),('Light beam pairs',3,'yes',''),('Keep-alive timer parts',1,'yes',''),('Small transistors',6,'yes',''),('Lamp driver chips',2,'yes',''),('Signal and block light LEDs with resistors',16,'yes','so a hut allowance must not count lamps again'),('Board, terminals, standoffs',1,'yes',''),('DCC inputs with optocoupler',2,'no',''),('Coil transistors',2,'no',''),('Voltage monitor',1,'no',''),('Resettable fuses',6,'no',''),('Reverse-polarity diode',1,'no',''),('Coded plugs',16,'no',''),('Clock with coin cell',1,'no','"hut_clock"'),('Street lamps',3,'no','"street_lamp"'),('12 V supply, cord, adapter',.5,'no','"supply_12v"'),('2 A fuse and holder',1,'no','"fuse_2a"'),('Printed box and brackets',1,'no','"hut_box"')]
for o_ in res.values(): o_['track_m']={'phase_%d'%p:round(t3(o_['assemblies'].get('track_m',{}).get(p,0))[1],2) for p in PH if p in o_['assemblies'].get('track_m',{})}; o_['new_shelf_m'],o_['wider_shelf_m']=(round(sum(t3(v)[1] for v in o_['assemblies'].get(k,{}).values()),2) for k in('shelf_m','wide_m')); o_['assemblies']=asm(o_['assemblies'])
J=dict(title='KITT cost book: quantities',made_by='build_quantities.py; track lengths from measure_map.py',date='2026-12-25',
 how_to_read=['Each phase holds only what that phase ADDS.','A number is a count. Low, base and high are given where the records do not settle it. Use base for the middle price.','Lengths in metres. Whole pieces are rounded up in every phase.','"on_record" says what the records show as bought, ordered or approved. An approval is not a purchase.','Option changes are added to the layout as drawn. Minus means less. They are independent of each other unless the note says so.','This file has no prices.'],
 map=dict(scale='36.1 map units = 1 m, good to about 2 %; the drawing itself is not measured (tolerance about 15 %)',sections_m={k:round(m(k),2) for k in M['drawn']['sec']},phase_sections=SEC,
  track_m={**{'phase_%d'%p:round(L[p],1) for p in PH},'all':round(allm,1)},track_ft={**{'phase_%d'%p:ft(L[p]) for p in PH},'all':ft(allm)},shelf_m={'phase_%d'%p:round(L[p]-W[p],1) for p in PH},
  report_m=dict(phase_1=19.8,phase_2=26.9,phase_3=44.2,all=90.9),turnouts=dict(phase_1=6,phase_2=6,phase_3=4,all=16),turnouts_in_use=dict(phase_1=2,phase_2=8,phase_3=16),blocks=dict(phase_1=5,phase_2=5,phase_3=6,all=16),signals_drawn=30),
 inside_controller_set=[dict(part=a,per_turnout=b,in_the_set_price=c,**({'note':d} if d else {})) for a,b,c,d in SETIN],
 timing=dict(rule='Base: a controller for every turnout that is laid (6, 6, 4), as the report has it',alternative='Controllers only for turnouts in use: 2, 6, 8. Four sets move from Phase 1 to Phase 2 and four from Phase 2 to Phase 3. The total for all phases stays the same.',third_wye_turnout='The decision counts the third turnout of the wye in Phase 2. It joins two tracks that belong to Phase 3, so it can also wait for Phase 3: one turnout set moves, the total stays.'),
 price_join=dict(how=['Two ways to price; never mix them for the same part.','Way 1, by piece: "price_from" in each row names the item in unit_prices.json and how many of it one unit takes. A row without it has no single match there.','Way 2, by assembly: the counts below, times the assemblies of unit_prices.json. "once" is counted once for the layout, in Phase 1.','Both ways leave out what is only in the other list: see "gaps".'],
  assemblies_as_drawn=asm(BASE),once=ONCE,also_single_with_way_2=['command_station','output_board','detector: 3 more than the blocks (0, 1, 2)','reader: the entry reader is in load_place','section_soft_start','rail_joiner_insulated for polarity gaps and hatches','rough_in_link','hut_clock','street_lamp','order_station','usb_isolator: 4 more than network_once','wall_opening_plain','relay_6pole: 2 for the hatch section from Phase 2','receptacle_circuit','stop_button_2: 2 for the kitchen and the offices','all rows of group N','tag','all rows of group Q','cable from the enclosure to far places'],
  gaps=['unload_place has 8 four-pole relays; the count here is 13, because of the guard beams, and 2 more for supplies beyond the first six','load_place has 4 four-pole relays; the count here is 6 with the arm and timer relays of the newest arm design','Light beams: a lift place has 3 pairs in the assembly; 6 are needed at a loading and 7 at an unloading place, arms included','Way 1: hut_extra_set is inside the assembly "controller"; cable_reader is inside readerkit; cable_light is inside the masts and block lights; metal rail joiners are priced for each metre of track (item joiners); supply_12v already holds its cord and adapter','Way 1, no match: zone_node and hatch_node (use the assembly zonenode less its relays, reader and supply), arm_electronics (assembly arms), hatch_motor_safety, connector_lot, programming_track','Printed parts: filament_kg already holds all of them. With way 1 leave out hut_box, signal masts, arm prints, or leave out filament_kg']),
 quantities=base,options=res,checks=[dict(what=n,worked_out=round(a,1),records_or_map=b) for n,a,b in chk])
io.open(D+'quantities.json','w',encoding='utf-8',newline='\n').write(json.dumps(J,indent=1,ensure_ascii=False))
if __name__=='__main__':
    print(len(ITEMS),'items,',len(OPT),'options; track',{p:round(L[p],2) for p in PH},round(allm,2),'TB %.2f TS %.2f New %.2f'%(tb,ts,sum(add(CO,S3,A2)['track_m'][p][1] for p in(2,3))))
    for k,v in base.items(): print(k,[v['phase_%d'%p] if not isinstance(v['phase_%d'%p],dict) else tuple(v['phase_%d'%p].values()) for p in PH],v['all_phases'])
