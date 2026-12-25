"""build_acquired.py: writes acquired.json and acquired.md. What is already paid for, from the project records only. CAD."""
import io, json, os, re
D = os.path.dirname(os.path.abspath(__file__)); FI = 'C:/Users/Matthew/Ron/KITT-coordination/finances.md'
S4 = 'finances.md section 4'
BASIS = {'invoice': 'as invoiced, tax and shipping included', 'total': 'order total, currency taken as CAD',
         'usd': '169.10 USD x 1.4347, BEFORE shipping, duty and tax: final total not on record',
         'readers': 'two 5-packs $88.12 on an order total, third 5-pack $44.06 computed as half of that, not read on an invoice'}
L = []
def line(key, item, group, paid, state, use, contents, use_text, spare, basis='invoice', proof=None, note='', confirm=None):
    """state: in_hand | ordered | destroyed. use: layout | tools | superseded | unclear | destroyed | ordered"""
    L.append(dict(id=key, item=item, group=group, paid_cad=paid, tax_basis=BASIS[basis], proof=proof or S4 + ' (paid, from the invoices)', state=state,
                  use_class=use, contents=[dict(zip(('what', 'quantity', 'phase_1', 'phase_2', 'phase_3', 'spare_after_phase_3'), c)) for c in contents],
                  used_where=use_text, spare=spare, note=note, to_confirm=confirm or []))
# contents: what, quantity, new use in phase 1, 2, 3, left over (None = not recorded)
line('ROLL-1', 'Flat cars, 53 ft type', 'rolling stock', 102.94, 'in_hand', 'layout', [('flat car 53 ft', 2, 1, 1, 0, 0)], 'Can cars: BEER-01 (Phase 1), BEER-02 (Phase 2)', '0', confirm=[])
line('ROLL-2', 'Flat car, 60 ft type, and one 0.91 m (3 ft) length of flex track', 'rolling stock', 67.18, 'in_hand', 'layout', [('flat car 60 ft', 1, 0, 0, 0, 1), ('flex track, m', 0.91, 0.91, 0, 0, 0)], 'No train assigned to the car. Track: with TRK-1', '1 flat car')
line('ROLL-3', 'Locomotives: 6313, 3176, and the pair 645 with 688', 'rolling stock', 1035.74, 'in_hand', 'layout', [('locomotive', 4, 3, 1, 0, 0)], '6313 pulls BEER-01, 645 and 688 pull FREIGHT-01 (Phase 1); 3176 pulls BEER-02 (Phase 2). PASS-01 has no locomotive', '0', confirm=['6313 was on the track during the fault and has not been tested since'])
line('ROLL-4', 'Box cars, BC Rail', 'rolling stock', 288.45, 'in_hand', 'layout', [('box car', 6, 6, 0, 0, 0)], 'FREIGHT-01, Phase 1. Phase 2 plans 20 cars, 14 more to buy', '0')
line('ROLL-5', 'More rolling stock, and rail cutters', 'rolling stock', 92.34, 'in_hand', 'layout', [('cars, type and number not recorded', None, None, None, None, None), ('rail cutter', 1, 1, 0, 0, 0)], 'Cars: no train assigned', 'not recorded', confirm=['Which cars, and how many'])
line('TRK-1', 'Flex track, 75 ft (22.9 m), and rail joiners', 'track', 267.62, 'in_hand', 'layout', [('flex track, m', 22.86, 18.89, 3.97, 0, 0), ('metal rail joiners', None, None, None, None, None)], 'Test table approximately 10 m, approximately 14 m loose (estimate, not counted). The phase split assumes that the test table is taken apart', 'approximately 4 m beyond Phase 1, if every used piece can be laid again', note='At most $10.70 per 0.91 m (3 ft) length paid, tax and joiners included', confirm=['Count the loose lengths', 'Rail code 100 to be read on the table', 'Whether any insulated joiners are in hand'])
line('TRK-2', '2 large turnouts, 2 decoders, rail joiners, feeders, rerailer, figures', 'track', 291.70, 'in_hand', 'layout', [('large turnout', 2, 2, 0, 0, 0), ('decoder, LokPilot 5', 2, 2, 0, 0, 0)], 'Turnouts: see the turnout count. Decoders: locomotives 645 and 688', 'rerailer and figures', confirm=['Left or right hand of the 2 loose turnouts'])
line('TRK-3', '4 large turnouts, 4 occupancy detectors (BD20), 4 buffer stops', 'track', 281.89, 'in_hand', 'layout', [('large turnout', 4, 4, 0, 0, 0), ('occupancy detector BD20', 4, 4, 0, 0, 0), ('buffer stop', 4, None, None, None, None)], '4 of the 6 turnouts lie on the test table today. Detectors: Phase 1 needs 5 blocks', '0 turnouts, 0 detectors', confirm=['4 detectors are paid for; an earlier count by the host says 3 in hand', 'Model under each turnout: SL-E88 (right) or SL-E89 (left)'])
line('CMP-1', 'First main computer, Raspberry Pi 5 kit', 'computer and control', 621.50, 'destroyed', 'destroyed', [('computer kit', 1, 0, 0, 0, 0)], 'None. Destroyed in the December fault', '0', note='The solid-state drive, fan, case and 5 V supply from the old set may survive: not checked, not counted', confirm=['Condition of the drive, the fan and the 5 V supply'])
line('CMP-2', 'First command station (EX-CSB1)', 'computer and control', 162.75, 'destroyed', 'destroyed', [('command station', 1, 0, 0, 0, 0)], 'None. Destroyed in the December fault', '0')
line('CMP-3', '2 replacement command stations, each with a 15 V 5 A supply', 'computer and control', 407.38, 'ordered', 'ordered', [('command station', 2, 2, 0, 0, 0), ('15 V 5 A supply', 2, 2, 0, 0, 0)], 'Phase 1: one command station, one booster. The report adds a third in Phase 3; the hardware check says that the two reversing sections may need it earlier', '0', proof='finances.md F-1: order confirmation, $388.00 plus $19.38 tax, shipping $0.00', note='Due in the first half of January (supplier estimate)')
line('CMP-4', '4 USB isolators, 4 USB cables, 1 clock module', 'computer and control', 242.61, 'ordered', 'ordered', [('USB isolator', 4, 4, 0, 0, 0), ('USB-A to Micro-USB cable, 1 m', 4, 4, 0, 0, 0), ('clock module DS3231', 1, 1, 0, 0, 0)], 'Isolators in Phase 1: command station, turnout network, hut 0, and the order station or a spare', '0', basis='usd', proof='finances.md F-12: ordered, item list from the host', note='Shares: isolators $200.57, cables $16.93, clock $25.11', confirm=['Final total with shipping, duty and tax'])
line('CMP-5', '15 RFID readers (PN532 V3)', 'computer and control', 132.18, 'ordered', 'ordered', [('RFID reader', 15, 5, 5, 5, 0)], 'One per block: 5, 10 and 16 blocks after Phases 1, 2 and 3', '0; 1 short in Phase 3. If the test table stays: 12 go there, 3 are left', basis='readers', proof='finances.md F-14: order image for 10; the third pack on the word of the host', confirm=['Amount of the third pack'])
line('CMP-6', '50 RFID tags, 25 mm (1 in)', 'computer and control', 28.22, 'ordered', 'ordered', [('RFID tag', 50, None, None, None, None)], '1 per vehicle: 10 in Phase 1, 26 after Phase 2, 43 after Phase 3', '7 after Phase 3', basis='total', proof='finances.md F-13: order image')
line('CMP-7', '8 servos, 16 microswitches, tags, servo controller, wire', 'computer and control', 244.24, 'in_hand', 'layout', [('servo (turnout motor)', 8, 6, 2, 0, 0), ('microswitch', 16, 12, 4, 0, 0), ('servo controller', 1, 0, 0, 0, 1), ('tags, type not recorded', None, 0, 0, 0, None)], '1 servo and 2 microswitches per turnout: enough for 8 turnouts. The 4 proposed barrier arms of Phase 1 use the same servo and 2 switches each: with them, 2 servos and 4 switches are short in Phase 1', 'Servo controller: spare, bench tool. Tags: probably the older type, no use', note='No separate prices on record. The lifts and hatches need approximately 43 more switch contacts; none are left for them. The phase split leaves out the barrier arms', confirm=['The microswitches must pass a bench test before use at turnouts', 'Servo stall current is not published', 'Servo controller: probably the Pololu Mini Maestro 12 of the inventory'])
line('CMP-8', 'Infrared beam sensors', 'computer and control', 55.17, 'in_hand', 'unclear', [('beam sensor pair', None, None, None, None, None)], 'Unclear. The turnouts need the 38 kHz type, which reads "occupied" when a wire breaks', 'all, until the type is read', confirm=['Type and number of the beam sensors'])
line('CMP-9', 'Motor shield (EX-MotorShield8874)', 'computer and control', 56.54, 'in_hand', 'superseded', [('motor shield', 1, 0, 0, 0, 1)], 'None in the present design. One possible source of the extra track output for the reversing sections', '1', confirm=['Fit on the command station, and condition after the fault'])
line('CMP-10', 'USB cable, computer to command station', 'computer and control', 12.31, 'in_hand', 'superseded', [('USB-A to USB-C cable', 1, 0, 0, 0, 1)], 'None: it carries 5 V, which must not reach the command station behind its isolator', '1, bench only', confirm=['It lay in the fault path: check before any use'])
line('CMP-11', 'Piano wire for the turnout servos', 'computer and control', 15.88, 'in_hand', 'layout', [('piano wire, lot', 1, 1, 0, 0, 0)], 'Links from servo to turnout, all phases', 'length and diameter not recorded')
line('FRG-1', 'Fridge controls and hardware', 'fridge', 154.98, 'in_hand', 'layout', [('controls and hardware, lot', 1, 1, 0, 0, 0)], 'Fridge at A, Phase 1', 'not recorded', note='The fridge itself is not bought', confirm=['What the lot holds'])
line('TLS-1', 'Power cord for the command station', 'tools and consumables', 63.10, 'in_hand', 'unclear', [('cord or supply', 1, None, None, None, None)], 'Unclear. The amount suggests the old 12 V supply. The new command stations come with their own 15 V supplies', '1', confirm=['Read the label: cord or 12 V supply, and its rating'])
line('TLS-2', '3D printing filament', 'tools and consumables', 151.36, 'in_hand', 'tools', [('filament, lot', 1, None, None, None, None)], 'Printed parts, all phases', 'quantity left not recorded', confirm=['Spools left'])
line('TLS-3', 'Solder', 'tools and consumables', 55.35, 'in_hand', 'tools', [('solder, lot', 1, None, None, None, None)], 'All phases', 'not recorded')
line('TLS-4', 'Wire, 0.52 mm2 (20 AWG)', 'tools and consumables', 24.62, 'in_hand', 'tools', [('wire, lot', 1, None, None, None, None)], 'Track feeders, Phase 1 needs approximately 11 pairs. Too thin for the main track cable', 'length not recorded', confirm=['Length left, and the insulation rating'])
line('TLS-5', 'Multimeter', 'tools and consumables', 23.99, 'in_hand', 'tools', [('multimeter', 1, 1, 0, 0, 0)], 'Commissioning', '0')
line('TLS-6', 'Wire cutter', 'tools and consumables', 15.67, 'in_hand', 'tools', [('wire cutter', 1, 1, 0, 0, 0)], 'Construction', '0')
line('TLS-7', 'Glue', 'tools and consumables', 14.52, 'in_hand', 'tools', [('glue, lot', 1, None, None, None, None)], 'Construction', 'not recorded')
line('TLS-8', 'Wire connectors', 'tools and consumables', 11.27, 'in_hand', 'tools', [('connectors, lot', 1, None, None, None, None)], 'Unclear: rating for the main track cable not recorded', 'not recorded', confirm=['Type and rating'])
# checks against the record: every amount of section 4, once
t = io.open(FI, encoding='utf-8').read().split('## 4.')[1]
rec = sorted(float(x.replace(',', '')) for x in re.findall(r'\| \$([\d,]+\.\d\d) CAD \|', t)); mine = sorted(l['paid_cad'] for l in L)
assert rec == mine, (set(rec) ^ set(mine)); TOT = round(sum(mine), 2); assert TOT == 4921.50
by = lambda k, f=lambda l: True: {v: round(sum(l['paid_cad'] for l in L if l[k] == v and f(l)), 2) for v in dict.fromkeys(l[k] for l in L)}
G, ST, UC = by('group'), by('state'), by('use_class')
assert round(sum(UC.values()), 2) == TOT == round(sum(G.values()), 2)
for l in L:
    for c in l['contents']:
        q = [c[k] for k in ('phase_1', 'phase_2', 'phase_3', 'spare_after_phase_3')]
        if l['state'] != 'destroyed' and c['quantity'] is not None and None not in q: assert abs(sum(q) - c['quantity']) < .001, c
# ---- estimates that explain a difference
fx = 1.4347
E_ship = (30, 90); E_board = (round(97.19 * fx, -1), round(2 * 97.19 * fx, -1))
NOPRICE = [('Arduino Mega 2560 with sensor shield (hut 0)', '1', 'in hand, pin test passed except one pin', 'Track-power lamp and beer row at hut 0. Not one of the turnout controllers', 'The records price a new set at $47.75'),
 ('RFID reader, 125 kHz', '1', 'in hand', 'No use: it cannot read the tags that are ordered', 'probably part of an amount above'),
 ('Solid-state drive 512 GB, fan, case', '1 each', 'in hand, not checked since the fault', 'Replacement computer, Phase 1, only after the check', 'probably part of the first computer kit'),
 ('Display, wireless keyboard and mouse, HDMI cable', '1 each', 'in hand, not checked since the fault', 'Computer, Phase 1', 'not on the expense list'),
 ('USB hubs, 4 ports', '2', 'in hand, not checked since the fault', 'None: Phase 1 needs a hub with its own supply', 'not on the expense list'),
 ('LED kit', '1', 'in hand, size and colours not recorded', 'Lamps; unclear whether they fit the signals', 'not on the expense list'),
 ('Test table, 1.2 x 2.4 m (4 x 8 ft)', '1', 'in hand', 'Test track', 'not on the expense list'),
 ('Stepper motors NEMA 17', 'not recorded', 'in hand, reported by the lift designer', 'Fridge, lifts, unloader, hatches: 6 needed in Phase 1', 'not on the expense list'),
 ('Beer order station, hand-wired board with reader and light ring', '1', 'constructed, works on the bench', 'Phase 1', 'not on the expense list'),
 ('Lever microswitches, gantry cart, LED strip, 40 mm fan, small filament stock', 'not recorded', 'in hand, reported by the lift designer', 'Lifts and unloader, Phase 1', 'not on the expense list'),
 ('Lift control boards (Rev H), 10 assembled', '10', 'REPORTED ORDERED by the lift designer; no invoice or amount on record', 'Fridge, 2 lifts, unloader, 2 hatches in Phase 1: 6, or up to 9 with second boards', 'quotation for 5: 97.19 USD before shipping; 10 estimated at $%d to $%d' % E_board)]
APPR = [('Replacement Raspberry Pi 5 with storage board', '1 set', 576.97, 576.97, 'known', 'F-2'),
 ('Turnout controller parts', '5 sets and shared parts', 950.54, 950.54, 'known, partly estimate', 'F-3'),
 ('Occupancy detectors BD20, next 3', '3', 71.97, 71.97, 'known', 'F-15 not opened; decision D-697, unit price from C-1'),
 ('Wheel resistors and conductive glue', '200 and 1', 26.30, 26.30, 'known, before some shipping', 'F-6'),
 ('Wall lift parts for B', '1 set', 156, 205, 'known, partly estimate', 'F-7'),
 ('Unloader and light towers for B', '1 set', 92.30, 92.30, 'known, "or more"', 'F-8, as corrected; the lift parts in it are in F-7'),
 ('RFID bench test lot', '1 lot', 45.40, 45.40, 'known; possibly replaced by the 15 readers and 50 tags', 'F-4'),
 ('Second 12 V supply for huts', '1', 27, 27, 'known; adapter and cord have no price', 'F-11')]
APPR[2] = APPR[2][:5] + ('decision D-697, unit price from C-1',)
# ---- coverage. need: kept = test table stays, apart = test table is taken apart and laid again
COV = [('Turnouts', 6, '6 laid, 2 in use', 6, 4, 'All six covered', '2 free, 4 short'),
 ('Flex track, m', 23.8, 'approximately 17 to 20', 19.8, 10, 'covered, approximately 4 m left', 'approximately 14 m free, 3 to 6 m short (estimate)'),
 ('Servos', 8, '6 at turnouts', 6, 4, 'covered, 2 left; with 4 barrier arms 2 short', '4 free, 2 short; with 4 barrier arms 6 short'),
 ('Microswitches', 16, '12 at turnouts', 12, 8, 'covered, 4 left; with 4 barrier arms 4 short', '8 free, 4 short; with 4 barrier arms 12 short'),
 ('Turnout controllers', 0, 6, 6, 4, '6 short', '10 short'),
 ('Occupancy detectors', 4, '5, plus dead sections', 5, 6, '1 short', '7 short'),
 ('RFID readers (ordered)', 15, 5, 5, 12, 'covered, 10 left', '3 free, 2 short'),
 ('Command stations (ordered)', 2, 2, 2, 2, 'covered', '2 short'),
 ('USB isolators (ordered)', 4, 'at least 5', 5, 3, '1 short', '4 short'),
 ('Hut supplies, 12 V', 0, '1 per two huts: 3', 3, 2, '3 short', '5 short'),
 ('Lift and hatch supplies, 24 V', 0, 6, 6, 0, '6 short', '6 short'),
 ('Main computer', 0, 1, 1, 1, '1 short', '2 short, or shared'),
 ('Fridge', 0, 1, 1, 0, '1 short', '1 short')]
def chk(n, h, need, kept, ap, kp):
    a, k = need - h, need + kept - h
    for d, s in ((a, ap), (k, kp)):
        if d > 0 and n != 'Flex track, m': assert '%d short' % d in s, (n, d, s)
for c in COV: chk(c[0], c[1], c[3], c[4], c[5], c[6])
# one passing track: what is already paid for, at the unit prices of the records
SD = [('2 turnouts', '2 of 6 in hand', 2 * 39.99, 2 * 54.95), ('2.1 m (7 ft) of flex track', 'in hand', 2.1 * 9.83, 2.1 * 13.10), ('2 servos', '2 of 8 in hand', 2 * 4.15, 2 * 4.15), ('4 microswitches', '4 of 16 in hand', 2 * 3.46, 2 * 3.46), ('1 occupancy detector', '1 of 4 in hand', 23.99, 23.99), ('1 RFID reader', '1 of 15 on order', 8.81, 8.81)]
SDT = [round(sum(r[i] for r in SD), 2) for i in (2, 3)]
SET = 193.69; dbl = 4.15 + 3.46; SETN = round(SET - dbl, 2)
assert round((922.34 - 166.78) / 5, 2) == 151.11 and round(151.11 + 5.64 + 9 + 27.94, 2) == SET
COVER = [('Passing track at A', 1, 'yes', 'yes', 'yes', 'yes', 'no'), ('Double track at C', 2, 'no', '2 of 2', '4 of 4', 'yes', 'no'), ('North office siding', 3, 'no', 'no', 'no', 'yes', 'no'), ('South office siding', 3, 'no', 'no', 'no', 'yes, 1 short overall', 'no'), ('Any added siding or leg (Creston, Nelson, S2, TB, TS, CO)', '2 or 3', 'no', 'no', 'no', 'no', 'no')]
FAULTS = [
 'Servos and point switches are counted twice. They are inside each controller set ($4.15 + $3.46 = $7.61), and 8 servos and 16 switches are already paid for. For the first 8 turnouts one more set costs $%.2f in place of $%.2f, provided that the switches pass their bench test. Count the 8 servos and 16 switches once only: the 4 proposed barrier arms of Phase 1 would use up what is left.' % (SETN, SET),
 'A USB isolator of $51 is in the shared part of the controller order. The four isolators on order include one for the same place. If it is used there, the shared part falls from $166.78 to $115.78. Phase 1 needs at least 5 isolators in all, so one more may still be needed elsewhere.',
 'prices.json credits the passing track at A with $109 to $146 of parts already bought. It leaves out 2 servos, 4 switches and 1 detector, all in hand. With them it is $%.0f to $%.0f.' % tuple(SDT),
 'The report reuses the test table in Phase 1, the buying list keeps it. Keeping it costs 4 more turnouts and 6 lengths of flex track ($210 to $290), and also 2 readers, controllers, detectors, a second computer or shared use, and command stations. These are not in the total of any layout.',
 'RFID readers are priced at $8.81 for every siding. 15 are paid for and Phase 2 needs 10, so with the test table taken apart no reader has to be bought before Phase 3 (1 more there).',
 'Price check from what was paid: the invoice for 4 turnouts, 4 detectors and 4 buffer stops ($281.89) leaves approximately $36 to $43 before tax per turnout (5 or 12 % tax, detectors at $23.99). The assumed range of $39.99 to $54.95 is probably high at its upper end.',
 'Forgotten in the expenses: the control boards for the lifts (reported ordered, no amount) and the shipping, duty and tax of the US order.',
 'The expense list has 24 lines and four orders. The note in build_cost.py says 22 lines; its total is right.']
Q = ['Has the replacement Raspberry Pi been ordered? No record.', 'Have the 3 further occupancy detectors been bought? The decision says "now", no receipt is on record.', 'Occupancy detectors in hand: 3 or 4?',
 'Were the control boards for the lifts paid for, by whom, and how much?', 'Final amount of the US order (isolators, cables, clock) with shipping, duty and tax.', 'Amount paid for the third pack of readers.',
 'Which cars are in "more rolling stock", and what is in "fridge controls and hardware"?', 'Is the "power cord" of $63.10 a 12 V supply?', 'Left or right hand of the two loose turnouts.', 'Does the test table stay after Phase 1 starts? This decides whether 4 turnouts, approximately 10 m (33 ft) of track, 4 servos, 8 switches and 12 readers are free.', 'Does the expense list include parts bought by the lift designer (motors, switches, order station)?']
RECON = [('Report, cost page', 4920.00, 'rounded'), ('Rounding', 1.50, 'the exact sum of the 28 lines is $4,921.50')]
ADJ = [('Destroyed in the fault', -UC['destroyed'], 'first computer kit $621.50, first command station $162.75'), ('Ordered, not delivered', -UC['ordered'], 'command stations $407.38, isolators, cables and clock $242.61, readers $132.18, tags $28.22'),
 ('Tools and consumables', -UC['tools'], 'filament, solder, wire, meter, cutter, glue, connectors'), ('In hand, no use in the present design', -UC['superseded'], 'motor shield $56.54, USB cable $12.31'), ('In hand, use unclear', -UC['unclear'], 'beam sensors $55.17, "power cord" $63.10')]
REST = round(TOT + sum(a[1] for a in ADJ), 2); assert REST == UC['layout']
J = dict(title='What is already acquired', currency='CAD', as_of='2026-12-25', made_by='build_acquired.py', rule='ACQUIRED only with proof: a paid invoice line or an order confirmation. An approval to buy is not a purchase. Unclear is marked for the host to confirm. No seller was asked and no price was looked up.',
 states=dict(in_hand='paid and received', ordered='paid or ordered with proof, not delivered on 25 December 2026', destroyed='paid, lost in the December fault'),
 total_paid=TOT, by_group=G, by_state=ST, by_use=UC, lines=L,
 reconciliation=dict(report=4920.00, exact=TOT, difference=1.50, note='The five groups printed on the cost page are rounded and add up to $4,925.', from_paid_to_usable=[dict(step=a, amount=round(b, 2), why=c) for a, b, c in ADJ], left_for_the_layout_in_hand=REST,
   paid_but_not_in_the_total=[dict(what='Shipping, duty and tax of the US order', low=E_ship[0], high=E_ship[1], price_class='ESTIMATE', how='5 to 12 % tax on $242.61 ($12 to $29) plus $18 to $61 for shipping and handling'), dict(what='10 control boards for the lifts, reported ordered', low=E_board[0], high=E_board[1], price_class='ESTIMATE', how='quotation for 5 boards 97.19 USD x 1.4347; low: 10 cost the same as 5; high: twice; shipping not included')]),
 owned_or_reported_without_a_price=[dict(zip(('item', 'quantity', 'state', 'used_where', 'price_note'), x)) for x in NOPRICE],
 approved_not_bought=[dict(zip(('item', 'quantity', 'low', 'high', 'price_class', 'source'), x)) for x in APPR],
 phase_1_coverage=[dict(zip(('part', 'acquired', 'phase_1_needs', 'need_used_for_the_sum', 'test_table_uses', 'if_table_taken_apart', 'if_table_stays'), x)) for x in COV],
 one_passing_track=dict(already_paid_parts=[dict(part=a, state=b, low=round(c, 2), high=round(d, 2)) for a, b, c, d in SD], value_low=SDT[0], value_high=SDT[1], value_basis='replacement value at the unit prices of the records, before tax, not the amount paid',
   turnout_pairs_acquired=3, turnout_pairs_free_if_table_stays=1, complete_sidings_covered=0, why='No turnout controller has been bought'),
 siding_cover_if_table_taken_apart=[dict(zip(('piece', 'phase', 'turnouts', 'servos', 'microswitches', 'reader', 'controllers'), x)) for x in COVER],
 controller=dict(price_one_more_set=SET, of_which_already_in_hand=round(dbl, 2), to_buy_for_the_first_8_turnouts=SETN), faults_found=FAULTS, questions_for_the_host=Q)
io.open(os.path.join(D, 'acquired.json'), 'w', encoding='utf-8', newline='\n').write(json.dumps(J, indent=1, ensure_ascii=False))
# ---- page
m = lambda v: '$' + format(v, ',.2f'); rg = lambda a, b: m(a) if a == b else '$%s to $%s' % (format(a, ',.0f'), format(b, ',.0f'))
STN = dict(in_hand='in hand', ordered='**ordered**, not delivered', destroyed='**destroyed**'); o = []
def tab(h, rows): o.extend(['| ' + ' | '.join(h) + ' |', '|' + '---|' * len(h)] + ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in rows] + [''])
o += ['# What Is Already Acquired', '', '**%s is paid or on firm order, but no turnout controller, working computer, fridge or 24 V supply exists. No siding is complete.**' % m(TOT), '',
 '- Canadian dollars. State on 25 December 2026.', '- Acquired means: a paid invoice line or an order confirmation. An approval to buy is not a purchase.', '- Prices come from the project records. No seller was asked.', '- Everything here is also in `acquired.json`; made by `build_acquired.py`.', '',
 '## 1. Where the Money Is', '']
tab(['', 'Amount'], [('Report, cost page', m(4920)), ('Rounding on that page', '+' + m(1.5)), ('**Paid, exact**', '**' + m(TOT) + '**')] + [('%s: %s' % (a, c), '-' + m(-b)) for a, b, c in ADJ] + [('**In hand, for the layout:** trains %s, track %s, servos and switches %s, piano wire %s, fridge parts %s' % (m(G['rolling stock']), m(G['track']), m(244.24), m(15.88), m(G['fridge'])), '**' + m(REST) + '**')])
o += ['Not in the %s:' % m(TOT), '', '- Shipping, duty and tax of the US order: ESTIMATE $%d to $%d (5 to 12 %% tax, plus $18 to $61 shipping and handling).' % E_ship,
 '- 10 control boards for the lifts: reported ordered, no invoice. ESTIMATE $%d to $%d before shipping, from a quotation for 5.' % E_board, '- Parts in hand that are on no expense line: section 6.', '- The five groups on the cost page are rounded and add up to $4,925. The exact groups add up.', '',
 '## 2. What It Means for the Sidings', '', '**The parts in hand cover the track of three sidings. They complete none, because no turnout controller is bought.**', '',
 '- A siding needs 2 turnouts and 2 turnout controllers.', '- 6 turnouts are paid for: 3 pairs. 4 of them lie on the test table, so only 1 pair is free today.', '- Phase 1 needs all 6. The passing track at A takes one pair, the other two pairs are for the triangle and later connections.', '- Double track at C, both office sidings and every added siding or leg: turnouts still to buy.', '',
 'Already paid for in the passing track at A (value at the unit prices of the records, before tax):', '']
tab(['Part', 'State', 'Value'], [(a, b, rg(round(c, 2), round(d, 2)) if c == d else m(c) + ' to ' + m(d)) for a, b, c, d in SD] + [('**Total**', '', '**%s to %s**' % (m(SDT[0]), m(SDT[1])))])
o += ['Cover for each piece, if the test table is taken apart and laid again:', '']; tab(['Piece', 'Phase', 'Turnouts', 'Servos', 'Switches', 'Reader', 'Controllers'], COVER)
o += ['- Detectors: 4 in hand for the 5 blocks of Phase 1. None is left for later phases.', '- Servos and switches for C are free only if the 4 proposed barrier arms are not built or are priced with their own.', '', '## 3. Phase 1: Acquired Against Needed', '']
tab(['Part', 'Acquired', 'Phase 1 needs', 'Test table taken apart', 'Test table stays'], [(a, b, c, f, g) for a, b, c, d, e, f, g in COV])
o += ['- The last two columns are a decision, not a detail: the report takes the table apart, the buying list keeps it.', '- "Short" with the table staying counts a complete test table (6 detectors, 12 readers, 4 controllers).', '- The owners decided that the command stations move from the test table to Phase 1 when its tests are passed. A table that stays needs its own set, or it stands without power.', '- Track taken up from the table is cut to its shape. How much can be laid again is not measured.', '', '## 4. The Direct Answers', '']
tab(['Question', 'Answer'], [('Turnouts', '6 large, paid. 4 on the test table, 2 loose, hand not recorded'), ('Track', '23.8 m (78 ft) of flex track, paid. Approximately 14 m (46 ft) loose, estimate'),
 ('Turnout controllers', '**None.** The parts are approved, no order is on record. In hand: 8 servos and 16 switches only'), ('Occupancy detectors', '4 paid. 3 more approved, no receipt on record'), ('RFID readers and tags', '15 readers and 50 tags, ordered'),
 ('Command stations', '2 ordered, each with its supply. The first one is destroyed'), ('Supplies', 'Two 15 V supplies come with the command stations. **No 12 V hut supply, no 24 V lift supply**'), ('Computer', '**None working.** The first kit ($621.50) is destroyed. Replacement approved, no order on record'),
 ('Fridge', 'Controls and hardware, $154.98, contents not recorded. **No fridge**'), ('Lifts and unloader', 'Motors and small parts reported in hand; 10 control boards reported ordered. Rail, lead screw and the other bought parts: nothing on record as bought'),
 ('Trains', '4 locomotives, 3 flat cars, 6 box cars, and some cars not listed. Enough for Phase 1 and for BEER-02 in Phase 2. 14 box cars and PASS-01 are missing')])
o += ['## 5. Every Item Paid For', '']
qf = lambda l: '; '.join(('%s %s' % (c['quantity'], c['what'])) if c['quantity'] is not None else c['what'] for c in l['contents'])
for g in G:
    o += ['### %s, %s' % (g[0].upper() + g[1:], m(G[g])), '']
    tab(['No.', 'Item', 'Paid', 'State', 'Used where', 'Spare'], [(l['id'], l['item'], m(l['paid_cad']) + ('' if l['tax_basis'] == BASIS['invoice'] else ' *'), STN[l['state']], l['used_where'], l['spare']) for l in L if l['group'] == g])
o += ['Tax and shipping are included, except where marked:', '', '- \\* US order (CMP-4): 169.10 USD at 1.4347, **before** shipping, duty and tax.', '- \\* Readers (CMP-5): third pack computed at half the price of the first two.', '- \\* Tags (CMP-6): order total, currency taken as Canadian dollars.', '',
 '## 6. In Hand or Reported, Without a Price', '', '- These are on no expense line, or it is not clear in which one. They are not in the %s.' % m(TOT), '']
tab(['Item', 'Number', 'State', 'Used where', 'Price note'], NOPRICE)
o += ['## 7. Approved, Not Bought', '', '- No order or receipt on record. These are costs still to come.', '']
tab(['Item', 'Number', 'Amount before tax', 'How sure', 'Source'], [(a, b, rg(c, d), e, f) for a, b, c, d, e, f in APPR])
o += ['## 8. Faults Found in the Earlier Figures', ''] + ['- ' + f for f in FAULTS] + ['', '## 9. To Be Confirmed by the Host', ''] + ['- ' + q for q in Q] + ['- %s: %s.' % (l['id'], c) for l in L for c in l['to_confirm'] if l['id'] in ('ROLL-3', 'CMP-7', 'CMP-8', 'TRK-1')] + ['']
s = '\n'.join(o); assert not re.search('[!\u2014]', s); io.open(os.path.join(D, 'acquired.md'), 'w', encoding='utf-8', newline='\n').write(s)
print(TOT, G, ST, UC, REST, SDT, SETN, E_board, len(L))
