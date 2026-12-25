"""build_unit_prices.py: writes unit_prices.json and unit-prices.md. CAD, before tax and shipping.
Prices come from the project records. Where there is no record: an estimate with low, middle and high figures and the way it was made. Nothing was looked up at a seller."""
import io, json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
FX = 1.4347  # CAD per USD, KITT-coordination/review/drafts/meta-expenses-2026-12-23.json, "fx"
SRC = {
 'FIN': 'KITT-coordination/finances.md',
 'NODE': 'KITT-coordination/review/node-tc-bom-4-turnouts-2026-12-21.md',
 'NREV': 'KITT-coordination/review/node-tc-bom-review-2026-12-21.md',
 'ORDER': 'KITT-coordination/review/test-track-order-list-2026-12-21.md',
 'META': 'KITT-coordination/review/drafts/meta-expenses-2026-12-23.json',
 'SYS': 'KITT-coordination/system-review.md',
 'BD': 'KITT-coordination/review/bd20-build-vs-buy-2026-12-20.md',
 'WHEEL': 'KITT-coordination/review/resistive-wheelsets-2026-12-20.md',
 'RFID': 'KITT-coordination/review/rfid-13mhz-2026-12-20.md',
 'INTER': 'KITT-coordination/review/turnout-interlock-2026-12-21.md',
 'NOTES': 'KITT-coordination/review, the lift designer\'s notes of 2026-12-23 (item number given)',
 'LIFTBUY': 'KITT repository, branch of pull request 282, hardware/bdt1/wall_lift_v2/LIFT_BUY_LIST.md',
 'LIFTKIT': 'KITT repository, branch of pull request 282, hardware/bdt1/gondola_lift_test_kit/hardware_list.md',
 'UNLKIT': 'KITT repository, branch of pull request 282, hardware/bdt1/bdt1_bench_test_kit/hardware_list.md',
 'SUPP': 'KITT repository, track supports branch, docs/track-supports.md (draft, not approved)',
 'HUT': 'out-2026-12-24/hardware-check/hut.md',
 'HW': 'out-2026-12-24/hardware-check/hardware-check-2026-12-25.md',
 'CTRL': 'out-2026-12-24/hardware-check/control.md',
 'TRK': 'out-2026-12-24/hardware-check/track.md',
 'LIFT': 'out-2026-12-24/lift-design/lift-and-hatch-design.md, section 2',
 'STOP': 'out-2026-12-24/stop-design/emergency-stop-design.md',
 'ARMS': 'out-2026-12-24/arms-design/barrier-arms-design.md',
 'TURN': 'out-2026-12-24/turning/turning-design.md, section 4',
 'HATCH': 'KITT repository, wall hatch branch, docs/wall-hatches.md',
 'COST': 'out-2026-12-24/signal-parts/build_cost.py (the table behind report chapter 80)',
 'BUY': 'out-2026-12-24/report/draft/chapters/82-buying.html',
 'VIA': 'out-2026-12-24/VIA-CANADIAN-buy-list.md and VIA-CANADIAN-missing-cars.md',
 'TAGS': 'KITT repository, docs/equipment-tags-proposals.md',
 'EPI': 'KITT repository, docs/epicac.md',
 'OVAL': 'out-2026-12-24/test-oval-system.md, section 3',
}
GK = 'General knowledge of what this kind of part usually costs in Canada in small numbers; no seller page was read.'
ITEMS, G = {}, ['']
def g(name): G[0] = name
def I(k, name, unit, lo, mid, hi, cls, src, how='', paid='', note=''):
    assert k not in ITEMS, k
    assert lo <= mid <= hi, k
    assert cls in ('K', 'E')
    if cls == 'E' and not how: how = GK
    ITEMS[k] = dict(id=k, group=G[0], name=name, unit=unit, low=round(lo, 2), mid=round(mid, 2), high=round(hi, 2),
        **{'class': 'KNOWN PRICE' if cls == 'K' else 'ESTIMATE'}, source=src, how=how, already_paid=paid, note=note)
def K(k, name, unit, p, src, how='', paid='', note=''): I(k, name, unit, p, p, p, 'K', src, how, paid, note)
def E(k, name, unit, lo, mid, hi, src='', how='', paid='', note=''): I(k, name, unit, lo, mid, hi, 'E', src or 'no price in the records', how, paid, note)

g('Track')
I('turnout', 'Turnout, large, live frog, code 100', 'each', 39.99, 46.99, 54.95, 'K', 'META, category track',
  'Listings of $39.99 and $54.95 are for a sister type; $46.99 is the listing for the type the project uses. Not read on a seller page.',
  '6 bought', 'Check with the receipt: 4 turnouts, 4 detectors and 4 buffer stops cost $281.89 with tax. Less 5 % tax, the detectors at $23.99 and buffer stops at about $4, one turnout was about $39. The real price is near the low end.')
I('flex', 'Flex track, code 100, sold in 0.91 m (3 ft) lengths', 'metre', 8.99/.9144, (8.99+11.98)/2/.9144, 11.98/.9144, 'K', 'META, category track', '$8.99 to $11.98 per length.', 'about 23.8 m (78 ft) bought',
  'Check with the receipt: 22.9 m (75 ft) with joiners cost $267.62 with tax, about $10.20 per length before tax.')
E('joiners', 'Rail joiners, metal, two per joint', 'metre of track', .55, .75, 1.0, how='One joint per 0.91 m (3 ft), two joiners of about $0.25 to $0.45.', paid='some bought with the track, number not recorded')
E('gap', 'Insulated rail joiners, two per block limit', 'block limit', 1.0, 1.5, 2.5, how='Two joiners of $0.50 to $1.25.')
E('cork', 'Cork track bed', 'metre', 2.0, 2.8, 4.0)
E('trackfix', 'Track pins, glue, paint', 'metre', 1.0, 2.0, 3.5)
E('feeder', 'Feeder pair, one every 1.5 m (5 ft), with splices', 'pair', .5, 1.0, 1.6, paid='0.52 mm² (20 AWG) wire and connectors bought, length not recorded')
E('froglink', 'Wire link for the frog of a turnout that is laid but not in use', 'turnout', .5, 1.0, 2.0, 'HW, finding F13')
E('buffer', 'Buffer stop', 'each', 3, 4, 6, paid='4 bought')

g('Turnout controller, part by part')
K('mega', 'Controller board, Mega 2560 type (KS0002)', 'each', 35.63, 'NODE, Mega comparison; INTER, line 172', '24.70 USD, converted at the older rate of 1.4426 in the record; $35.44 at 1.4347.', note='A genuine board is $75.11 (SYS, line 2379).')
K('shield', 'Sensor shield (KS0006)', 'each', 12.12, 'NODE, Mega comparison; INTER, line 173', '8.40 USD, converted at 1.4426.')
K('mcp', 'Network controller chip, crystal, two capacitors', 'set', 5.64, 'NODE, line 26', '$4.35 + $0.51 + 2 x $0.39.')
K('iso1042', 'Isolated network driver chip', 'each', 9.84, 'NODE, line 4')
K('r1sx', 'Isolated 5 V converter for the network', 'each', 7.35, 'NODE, line 5', note='The hardware check asks for the version with 3 kV isolation (HW, S11). Its price is not in the records.')
E('smd', 'Adapter boards for the two small chips', 'set of 2', 2.0, 3.0, 5.0, 'NREV, finding 3', 'The record estimates $15.00 for five sets.')
E('rj45', 'Network socket on a small board', 'each', 2.0, 2.5, 4.0, 'HUT, H-P09', GK + ' The socket at $1.78 in the parts list does not fit the board.')
K('oki', '5 V regulator, 1.5 A (OKI-78SR)', 'each', 8.52, 'NODE, line 6')
I('g2r1', 'Frog relay, 16 A (G2R-1-E)', 'each', 10.12, 10.12, 11.36, 'K', 'NREV, frog relay', '$10.12 from ten pieces, $11.36 for one.')
K('g2r2', 'Keep-alive or servo relay, two poles (G2R-2)', 'each', 10.90, 'NODE, line 8')
K('n2n7000', 'Small transistor (2N7000)', 'each', .87, 'NODE, line 9')
E('coilfet', 'Transistor for a relay coil', 'each', 1.2, 2.0, 3.0, 'HW, finding F12')
I('tbd', 'Light driver, 8 channels (TBD62083APG)', 'each', 3.07, 4.41, 4.41, 'K', 'SYS, lines 1157 and 1177', '$3.07 from 20 pieces, $4.41 for one.')
E('keepalive', 'Keep-alive timer and small parts', 'set', 4.0, 6.0, 8.0, 'NODE, line 14', 'The record estimates $6.00.')
E('tapin', 'Track signal input in the box: opto, diode, resistor, capacitor', 'each', 1.5, 2.2, 3.5, 'HUT, H-P31')
E('tapsup', 'Track signal feed: two flameproof resistors, small fuse, holder', 'each', 2.5, 3.8, 5.5, 'HUT, H-P32 to H-P34')
E('vmon', 'Voltage monitor chip with capacitors', 'each', 1.5, 2.2, 3.0, 'HUT, H-P12')
E('diodes', 'Small diodes', 'set', 1.0, 1.5, 2.0, 'NODE, line 10', 'The record estimates $10.00 for five sets.')
E('ptc', 'Resettable fuse', 'each', .5, .8, 1.2, 'HUT, H-P26 to H-P30')
E('schottky', 'Diode against reversed 12 V', 'each', .5, .9, 1.5, 'HUT, H-P25')
E('fuse12', '12 V fuse, 2 A, with its place in a holder', 'each', 2.0, 3.0, 5.0, 'NREV, finding 4', 'The record estimates $3.00.')
K('irled', 'Light beam sender', 'each', .80, 'NODE, line 12')
E('irrx', 'Light beam receiver, 38 kHz', 'each', 1.0, 1.5, 2.2, 'NODE, line 13', 'The record estimates $1.00, before the type was chosen.')
E('resist', 'Small resistors, about 40', 'set', 2.0, 4.0, 8.0, 'NODE, line 16', 'The record puts $8.00 per set. About 40 resistors at $0.05 to $0.10 are $2 to $4.')
E('caps', 'Capacitors, about 11', 'set', 1.0, 2.0, 3.0, 'HUT, H-P57')
E('board', 'Circuit board, chip sockets, pins, spacers', 'set', 10.0, 12.0, 18.0, 'NODE, line 18', 'The record estimates $12.00.')
E('plugs', 'Plugs, sockets and contacts, about 16', 'set', 5.0, 8.0, 14.0, 'HUT, H-P58', 'Share of a crimp kit at $14.99 (LIFTKIT, section 7) and a few larger plugs.')
K('servo', 'Servo, small', 'each', 4.15, 'NODE, line 7', '$4.15 is a project figure, not read again.', '8 bought', 'If a test asks for a stronger type, it costs more.')
I('switch', 'Small lever switch', 'each', 1.39, 1.95, 1.95, 'K', 'LIFTBUY, section 4', paid='16 bought')
E('servolink', 'Servo bracket, screws, wire link', 'turnout', .5, 1.0, 2.0, paid='steel wire bought')
E('hutbox', 'Turnout box, printed', 'each', 6.4, 9.0, 13.0, 'HUT, H-P59', 'Box 48 x 236 x 97 mm (1.9 x 9.3 x 3.8 in), about 0.29 to 0.34 kg of filament with a floor, at the filament price below.')
E('frogwire', 'Frog wire and rail bonds', 'turnout', 1.0, 2.0, 3.0, 'TRK, T1-32')

g('Signals and lights')
E('led', 'Signal light, 5 mm', 'each', .15, .30, .60, 'NODE, line 15', 'The record estimates $0.30.')
E('masts', 'Three printed signal masts with small boards and fine wire', 'turnout', 4.0, 6.0, 10.0, 'HUT, H-P51 and H-P53', 'About 0.10 kg of filament, three small boards, wire.')
E('blocklight', 'Block light: printed case, 6 lights, resistors, wire', 'block', 3.0, 5.0, 9.0, 'HUT, H-P46, H-P47, H-P52')
E('street', 'Street lamp, optional', 'each', 2.0, 4.0, 8.0, 'HUT, H-P48', GK + ' No type is chosen.')
K('clock', 'Clock for the street lamps, optional', 'each', 17.50*FX, 'FIN, F-12', '17.50 USD at 1.4347.', '1 bought', 'The hut check counts one per box.')

g('Train detection and tags')
K('bd20', 'Occupancy detector (BD20)', 'each', 23.99, 'BD, line 66; FIN, C-1', paid='4 bought')
E('bdlead', 'Detector lead, self-test wire, resistor', 'block', 1.5, 2.5, 4.0, 'TRK, T1-25')
K('reader', 'Tag reader (PN532)', 'each', 8.81, 'FIN, F-14', '$44.06 for five, with tax. The older estimate of $15.00 is out of date.', '15 bought')
E('readerkit', 'Reader cover, pocket, 1 m (3 ft) of shielded cable', 'reader', 1.8, 3.0, 5.0, 'BUY, reader cable has no price')
K('tag', 'Tag, 25 mm (1 in)', 'each', 28.22/50, 'FIN, F-13', '$28.22 for 50, with tax.', '50 bought')
K('tagmetal', 'Tag for a metal floor', 'each', 1.78, 'RFID, line 32')
I('axle', 'Resistors for the wheels, 200 with conductive glue: 50 cars', 'set', 26.30, 26.30, 35.63, 'K', 'FIN, F-6', 'High: a second jar of glue at $9.33 (META).')
K('wheels', 'Metal wheelsets, pack of 12: 3 cars', 'pack', 20.99, 'WHEEL, line 92', note='Only for cars that do not have metal wheels.')

g('Command stations and reversing')
K('csb1', 'Command station or booster (EX-CSB1) with 15 V 5 A supply', 'each', 194.00, 'FIN, F-1', '$388.00 for two before tax.', '2 bought')
E('mshieldpsu', '15 V supply for the motor shield', 'each', 30, 45, 70, 'TRK, G-06', 'The shield needs a supply of its own; no price in the records.')
K('mshield', 'Motor shield (EX-MotorShield8874), two more track outputs', 'each', 57.70, 'INTER, line 77; SYS, line 955', '$40.00 converted; currency not named on the page.', '1 motor shield bought for $56.54; type and state to be read on the part')
E('reverser', 'Separate reversing unit', 'each', 40, 60, 80, 'COST, allowance', 'Assumed rate in the report. The turning design needs none: an output of the command station or of the motor shield does it (TURN).')
E('trackparts', 'Track feed parts: strips, 5 A plug leads, resistors, surge limiters, taps', 'layout', 25, 45, 80, 'TRK, T1-10 to T1-16; HW, S3')

g('Power supplies and protection')
K('psu12', '12 V 40 W supply (GST40A12), serves two turnout boxes', 'each', 26.94, 'NODE, line 19')
E('cord', 'Mains cord for a supply', 'each', 4, 6, 10, 'TRK, T1-54')
E('barrel', 'Plug adapter to screws, 3.4 A or more', 'each', 2, 3, 5, 'TRK, T1-55')
E('psu24', '24 V supply for one machine, limited energy, 3.5 to 4.2 A', 'each', 45, 65, 95, 'LIFT', 'Scaled from the 12 V 40 W supply of the same maker family ($26.94) to 85 to 100 W.', note='An open-frame type is known at $15.89 (LIFTKIT, section 7), but it has bare mains terminals and is not the limited-energy type the design asks for.')
E('psu24h', '24 V supply for a hatch, 3 A with the motor', 'each', 35, 52, 80, 'LIFT', 'As above, 72 W.')
E('psu24loop', '24 V 1 A supply for the stop circuit', 'each', 18, 28, 40, 'LIFT', 'As above, 24 W.')
E('fuse24', '24 V fuse with holder', 'each', 3, 5, 8, 'TRK, T1-59')
E('psu9', '9 V 1 A supply for the central box', 'each', 10, 15, 22, 'CTRL, H25')
K('psupi', 'Computer supply, 27 W', 'each', 12.95*FX, 'FIN, F-2', '12.95 USD at 1.4347.')
I('gfci', 'GFCI plug adapter (cuts 120 V on a small leak to ground)', 'each', 26.99, 36.49, 45.98, 'K', 'SYS, lines 226 and 447', 'Two listings; the middle is their mean.')
E('strip', 'Outlet strip', 'each', 20, 32, 55, 'TRK, T1-50')
E('circuit', 'Separate 120 V circuit and receptacle for the fridge, installed', 'each', 250, 450, 900, 'TRK, T1-48', GK + ' Work by a contractor.')
I('isolator', 'USB isolator (2107)', 'each', 34.95*FX, 34.95*FX, 52.61, 'K', 'FIN, F-12; decisions.md, D-686', '34.95 USD at 1.4347; $52.61 at a Canadian seller.', '4 bought', 'The older $51.00 is a rounded project figure for the same part.')
E('isocover', 'Cover and spacers for an isolator', 'each', 2, 4, 7, 'CTRL, H12')

g('Computer and data network')
K('pi', 'Main computer, Raspberry Pi 5, 16 GB', 'each', 385*FX, 'FIN, F-2', '385.00 USD at 1.4347. The record\'s $576.97 for board and storage board used the older rate.', note='The first computer ($621.50 kit) was lost. No order for the new one is on record.')
K('hat', 'Storage board', 'each', 14.95*FX, 'FIN, F-2', '14.95 USD at 1.4347.')
E('ssd', 'Drive, 512 GB, only if the old one fails its check', 'each', 60, 80, 120, 'CTRL, H04', paid='old one in hand, not checked')
E('sd', 'Memory card as a fall-back', 'each', 12, 18, 28, 'CTRL, H05')
E('cooler', 'Computer fan, only if the old one fails its check', 'each', 8, 10, 15, 'CTRL, H06', paid='old one in hand, not checked')
E('screen', 'Screen, only if the old one fails its check', 'each', 120, 180, 300, 'CTRL, H07', paid='old one in hand, not checked')
E('keyb', 'Wired keyboard with touchpad', 'each', 20, 25, 30, 'META, controls (D-544)', 'The record estimates $20 to $30.')
E('hdmi', 'Screen cable', 'each', 8, 12, 18, 'CTRL, H08')
E('hub', 'USB hub with its own supply', 'each', 23, 30, 40, 'NODE, option (a2)', 'The record estimates $30.00.')
E('usbleads', 'USB leads: two without a 5 V wire, one to the central box', 'set', 12, 22, 35, 'OVAL, items 17 and 18', paid='4 other USB leads bought')
K('gateway', 'Network adapter at the computer (SH-C30G)', 'each', 28.84, 'NODE, line 23', '19.99 USD at 1.4426, from a listing summary.')
E('rjbreak', 'Network breakout at the adapter', 'each', 5, 8, 12, 'NODE, line 24', 'The record estimates $8.00.')
E('term', 'Network end plugs, two and spares', 'set', 1, 1, 3, 'NODE, line 21', 'The record estimates $1.00.')
E('rs485pi', 'Adapter for the machine data line at the computer', 'each', 18, 32, 55, 'CTRL, H19')
E('usbser', 'USB to serial adapter', 'each', 5, 6.5, 12, 'NOTES, orders-62', 'About $13.00 for two, not checked.')
E('hut0', 'Central box (hut 0) small parts; its controller and shield are in hand', 'set', 10, 20, 35, 'CTRL, H24 to H28', paid='controller and shield in hand')
E('epicac', 'Activity lights of the central enclosure, optional', 'set', 30, 60, 120, 'EPI, options A to D; META, controls', 'The record gives $30 to $120.')
E('tempbar', 'Temperature light bar with driver and supply, optional', 'set', 25, 38, 55, 'CTRL, H28 and H29', 'Driver board known at $22.45 (NODE, line 3); lights and supply estimated.')

g('Cables')
C = 'Copper size, two or more cores, usual price by the roll. ' + GK
E('w14', 'Track bus, 2.1 mm² (14 AWG) pair', 'metre', 2.2, 3.2, 4.5, 'TRK, T1-29', C)
E('w16', 'Detected track pair or 24 V pair, 1.3 mm² (16 AWG)', 'metre', 1.5, 2.2, 3.2, 'TRK, T1-30', C)
E('w18', '12 V pair, 0.82 mm² (18 AWG)', 'metre', 1.0, 1.5, 2.2, 'LIFT, wires W6 to W8', C)
E('w22', 'Small pair, 0.33 mm² (22 AWG)', 'metre', .6, .9, 1.4, 'LIFT, wires', C)
E('w24', 'Four-core signal cable, 0.20 mm² (24 AWG)', 'metre', .7, 1.1, 1.7, 'LIFT, wires', C)
E('cat5', 'Network cable with plugs', 'metre', .6, 1.0, 1.6, 'NODE, line 22', C + ' The record has $51.00 for a roll and four leads.')
E('wstop', 'Stop circuit cable, 4 x 0.33 mm² (22 AWG)', 'metre', 1.0, 1.6, 2.4, 'LIFT, wire W80', C)
E('cabfix', 'Clips, sleeves, labels', 'metre', .4, .7, 1.2)
E('modjoint', 'Connectors at a joint between two shelf modules', 'joint', 10, 18, 30, 'report chapter 76', GK + ' Track, 12 V, network and stop lines. Not designed.')

g('Enclosures')
E('cupboard', 'Control cupboard, ventilated', 'each', 120, 220, 400, 'LIFT')
E('cupparts', 'Rails, terminals, cable channels, glands in the cupboard', 'set', 45, 80, 140, 'LIFT')
E('machbox', 'Box for the machine cards at a lift', 'each', 25, 45, 80, 'LIFT')

g('Shelves and supports')
E('deck', 'Shelf board 250 mm (10 in) wide with two edges 100 mm (4 in) high, painted', 'metre', 19, 28, 38, 'SUPP, section 4', 'The supports draft names fire-retardant plywood. A 1.22 x 2.44 m (4 x 8 ft) sheet of 18 mm (3/4 in) at $110 to $220, middle $160, gives about 6.5 m (21 ft) of board and edges; paint and glue $2 to $4. Ordinary plywood would be about $18.', note='The report\'s $7 to $12 per metre covers little more than this board.')
E('deckwide', 'Shelf 100 mm (4 in) wider, for a second track beside the first', 'metre', 4.5, 7.0, 9.5, 'SUPP, type D', 'Same sheet price, fire-retardant.')
E('strut82', 'Steel carrier rail, 41 x 82 mm (1 5/8 x 3 1/4 in)', 'metre', 22, 30, 42, 'SUPP, section 5')
E('strut41', 'Steel rail, 41 x 41 mm (1 5/8 x 1 5/8 in)', 'metre', 11, 15, 21, 'SUPP, section 5')
E('carrier', 'Two steel carrier rails under the shelf, with splices', 'metre of shelf', 47, 65, 92, 'SUPP, section 5', '2 m of the 41 x 82 rail and $3 to $8 for splices.')
E('supH', 'Support type H, hung under a beam', 'each', 120, 175, 260, 'SUPP, sections 4 and 5', 'About 4.1 m of 41 x 41 rail, 8 anchors at $3 to $6, 8 brackets, nuts.')
E('supHW', 'Support type H, double and wide, Phase 3', 'each', 180, 260, 400, 'SUPP, section 5', 'The draft calls for 10 to 12 double supports in Phase 3 and gives no parts list. Taken as about one and a half times type H.')
E('supR', 'Support type R, cross rail between two beams', 'each', 120, 180, 270, 'SUPP, sections 4 and 5', '2.33 m of 41 x 82 rail, about 2.9 m of 41 x 41 rail, 4 anchors, brackets, nuts.')
E('bracket', 'Wall brackets every 0.4 m (16 in), cheaper alternative', 'metre of shelf', 11, 17, 26, 'out-2026-12-24/answers/supports.md, section 3', 'Two and a half brackets at $4 to $9 with screws. Only where a wall with backing is beside the track.')
E('edge', 'Clear edge strip against falls, one side', 'metre', 3, 6, 10, 'out-2026-12-24/BUY-LIST-phase-1-and-test-table.md')
E('bond', 'Earth bonding of the steel', 'phase', 15, 30, 60, 'SUPP, section 6')

g('Site work before mounting')
E('asbestos', 'Laboratory test of the ceiling finish', 'layout', 50, 100, 200, 'report chapter 76')
E('scan', 'Scan of the concrete beams before drilling', 'visit', 300, 600, 1000, 'report chapter 76')
E('drill', 'Hire of a hammer drill and a safe platform', 'phase', 80, 150, 260)

g('Guards and trays')
E('tray', 'Catch tray at a place where a can is handed over', 'each', 10, 20, 35, 'LIFT')
E('guard', 'Clear guard round one lift, about 2 m² (22 sq ft) with frame', 'each', 90, 170, 300, 'LIFT', 'Clear sheet at $30 to $80 per m², frame and hinges.')

g('Wall openings and motorized hatches')
E('opening', 'Framed opening for a hatch, made while the wall is built', 'each', 120, 250, 500, 'SUPP, section 5', GK + ' Work by a contractor. An opening in a finished wall costs more.')
E('openkit', 'Opening 650 mm (26 in) wide in the kitchen west wall, Phase 2', 'each', 150, 300, 600, 'SUPP, section 5', GK + ' Work by a contractor.')
E('sleeves', 'Three cable sleeves beside an opening', 'opening', 6, 12, 20, 'LIFT, section 4.3')
E('hpanel', 'Hatch panel, frame, slide, hard stop, brush seal, pocket guard', 'hatch', 70, 125, 220, 'HATCH')
E('hspring', 'Opening spring and damper', 'hatch', 15, 30, 55, 'HATCH')
E('hmagnet', 'Holding magnet, 24 V', 'hatch', 15, 28, 50, 'LIFT')
E('hdrive', 'Belt drive with slip clutch', 'hatch', 25, 45, 80, 'HATCH')
E('hswitch', 'Switch that proves the hatch open', 'each', 12, 25, 50, 'LIFT')
E('hedge', 'Contact edge with its monitor', 'hatch', 100, 200, 380, 'HATCH')
E('hcurtain', 'Light curtain, one wall face', 'each', 250, 600, 1000, 'HATCH', GK + ' The hatch design asks for self-checking safety outputs; types with them cost clearly more than simple ones. Widest guess on this list: the design itself does not know whether one this small exists.')

g('Emergency stop and locks')
K('estop2', 'Stop button, latching, two contacts (LA38 type)', 'each', 4.69, 'LIFTKIT, section 6', note='The records ask to confirm that it latches. Contacts of the type that opens by force are not confirmed.')
E('estop4', 'Stop button, latching, two to four forced contacts, with box', 'each', 18, 32, 55, 'LIFT')
E('reset', 'Reset or operating button', 'each', 4, 8, 15, 'LIFT')
E('safrelay', 'Safety relay, 24 V, two channels, four contacts', 'each', 90, 160, 280, 'LIFT', GK + ' Type not chosen.')
E('g7sa4', 'Relay with guided contacts, 4 poles (G7SA), with socket', 'each', 20, 32, 50, 'LIFT')
E('g7sa6', 'Relay with guided contacts, 6 poles, with socket', 'each', 27, 42, 64, 'LIFT; ARMS')
E('photorelay', 'Solid-state relay (TLP241A)', 'each', 3, 4.5, 7, 'LIFT')
E('kv', 'Relay "15 V present" with resistor', 'each', 6, 10, 16, 'LIFT')
E('opto', 'Opto for a status signal, with resistors', 'each', .6, 1.0, 1.8, 'LIFT')
E('callcard', 'Call card: battery, charger, lamps, sounder, key switch', 'set', 50, 85, 140, 'LIFT')

E('beam24', 'Light barrier 24 V, with sender test', 'each', 30, 60, 120, 'LIFT')
E('handsout', '"Hands out" lamp, sounder, label', 'place', 12, 22, 40, 'LIFT')
E('softstart', 'Soft start for the rails of a lift section', 'section', 2, 5, 10, 'out-2026-12-24/layout-study/prices.md, "Not priced"')

g('Barrier arms')
E('armtimer', 'Hardware timer, 47 s, loading place only', 'place', 5, 10, 18, 'ARMS')
E('armprint', 'Printed parts and clear shields for two arms', 'place', 6, 12, 22, 'ARMS')
E('armparts', 'Timer, gates, lights, wires for two arms', 'place', 12, 22, 38, 'ARMS')

g('Lift control boards')
I('revh', 'Machine control board (Rev H)', 'each', 97.19*FX/5, 97.19*FX/5, 128*FX/5, 'K', 'FIN, F-9; decisions.md, D-322', '97.19 USD for five at 1.4347. High: the earlier figure of 128 USD for five.', note='Ten are reported ordered, but no payment is on record, so they do not count as acquired. The price for ten was never quoted.')
E('revhship', 'Shipping of the board order', 'order', 25, 42, 60, 'NOTES, orders-16', 'The first quote showed 28.95 USD for shipping, with an equal discount.')
E('esp', 'Small controller for the board (ESP32-S3-Zero)', 'each', 8, 12, 16, 'LIFTKIT, section 7', paid='at least 1 in hand')
K('tmc', 'Motor driver (TMC2209)', 'each', 10.80, 'LIFTKIT, section 7')
E('revhfit', 'Sockets, capacitor, terminal and leads fitted by hand', 'board', 6, 10, 16, 'UNLKIT, section 5', 'Share of a crimp kit at $14.99, two socket strips, one capacitor, one terminal.')
E('rs485', 'Isolated data link on the machine card', 'each', 8, 15, 28, 'CTRL, H22')
E('softcharge', 'Soft charge, surge clamp, capacitor', 'machine', 4, 7, 12, 'LIFT')
E('cardboard', 'Hand-wired card with terminals and small parts', 'machine', 14, 22, 35, 'LIFT')

g('Lifts, unloader, fridge')
I('motor', 'Stepper motor, size 17', 'each', 6.49, 15.0, 24.0, 'K', 'LIFTBUY, section 3', '$6.49 and $24.00 at two sellers.', 'reported in hand: 4 by the audit; count not confirmed')
E('brake', 'Brake that holds without power, 0.5 Nm', 'each', 40, 75, 130, 'LIFT', GK + ' Type not chosen.')
I('wallmech', 'Wall lift, mechanical parts to buy', 'lift', 156, 163.45, 206.94, 'K', 'FIN, F-7; LIFTBUY, totals', 'Priced lines of the newest list: $163.45. With the screw from the other seller: $206.94.')
E('walladd', 'Wall lift, small parts without a price in the list: magnet, screws, rubber, wire', 'lift', 12, 20, 32, 'LIFTBUY, "not in the total"')
E('wallcart', 'Cart plate with wheels', 'each', 25, 36, 55, 'LIFTBUY, section 2', paid='1 in hand', note='The first lift uses the one in hand. A second lift needs one more, and one more motor.')
K('unlmech', 'Unloader: rods, bearings, collars, inserts', 'unloader', 48.80, 'UNLKIT, section 8', '$18.00 + $20.00 + $3.00 + $3.00 + $2.40 + $2.40.')
K('beam', 'Light beam pair for a can (2167 type)', 'each', 7.95, 'UNLKIT, section 4', paid='beam sensors bought for $55.17, type and number not recorded; 2 reported in hand')
E('unladd', 'Unloader: spring, magnet links, small collar, screws', 'unloader', 15, 27, 45, 'LIFT; UNLKIT')
E('unlprint', 'Unloader, printed parts, 0.87 kg', 'unloader', .87*22, .87*30, .87*38, 'NOTES, unloaders-82', '0.87 kg at the filament price.')
E('wallprint', 'Wall lift and its two light towers, printed parts, about 0.5 kg', 'lift', 10, 15, 21, 'LIFTKIT, sections 1 and 5; NOTES, unloaders-86', 'End mounts 0.11 kg, brackets 0.09 kg, towers 0.16 kg, gondola and hanger about 0.15 kg.')
E('ledstrip', 'Light strip for the towers of one lift', 'lift', 4, 7, 12, 'NOTES, unloaders-86', paid='some strip in hand')
I('loadrail', 'Loading lift: aluminum rail 2.3 to 2.5 m (7.5 to 8.2 ft)', 'lift', 100, 143, 200, 'E', 'LIFTBUY, section 2; NOTES, orders-64', 'Middle: the price of the wall lift rail, $141.70 to $143.95.', note='The loading lift has no price of its own in the records. Its rail type is an assumption, so this is an estimate.')
E('loadmech', 'Loading lift: belt, pulleys, cart, brackets, screws', 'lift', 65, 110, 180, 'LIFT, part 2 (belt drive)')
E('loadstrip', 'Loading lift: strip of 202 lights', 'lift', 25, 40, 65, 'CTRL, H46', paid='some strip in hand', note='For show, not needed for a delivery.')
E('flow', 'Loading lift: sign panel with 5 V converter', 'each', 35, 60, 105, 'CTRL, H48 and H49', note='For show, not needed for a delivery.')
E('loadprint', 'Loading lift, printed parts, about 0.6 kg', 'lift', 13, 18, 23, 'no weight in the records', '0.6 kg assumed.')
E('floorframe', 'Floor frame with restraint for a lift', 'each', 40, 80, 150, 'LIFT')
E('fridgebox', 'Small bought fridge for the cooling', 'each', 130, 220, 350, 'report chapter 22')
E('fridgecab', 'Can cabinet with insulation, clear door, 9 ramps', 'each', 80, 150, 260, 'report chapter 22')
E('fridgerelay', 'Certified relay box for the fridge, if wanted', 'each', 20, 35, 60, 'CTRL, H50')
E('fridgemech', 'Barrel, gear, flap, fan, temperature sensor', 'set', 25, 50, 90, 'report chapter 22; LIFT', paid='controls and hardware bought for $154.98, contents not recorded; may cover part of this')

g('Order station')
E('bos1', 'First order station: printed case 0.44 kg, 5 m (16 ft) lead, small parts', 'set', 18, 30, 50, 'CTRL, H51 to H53', paid='electronics built and in hand')
E('bosmore', 'One more order station, complete', 'each', 60, 95, 150, 'CTRL, H51', 'Reader $8.81, controller $12, ring of 24 lights $15 to $30, circuit board, 5 V supply, case.')

g('Rolling stock')
I('boxcars', 'Box cars, pack of 6', 'pack', 247, 288.50, 330, 'K', 'COST, last note', 'From the price paid to the regular price.', '1 pack bought', '14 more cars need 3 packs, which are 18 cars.')
I('viacar', 'Passenger car, two coaches and a baggage car, exact VIA models', 'each', 125.31, 125.31, 130.00, 'K', 'VIA', 'Two coaches at $122.99 and one baggage car at $129.95; high: $127.50 and $134.99.')
E('viacar_est', 'Passenger car, other types (dome, sleeper, diner, Park car)', 'each', 123, 140, 200, 'VIA', 'No price for these types except one sleeper at $139.99 on an older list; none was found in stock. High: second-hand rarity.')
K('vialoco', 'VIA locomotive F40PH-2D with sound, second-hand', 'each', 389.95, 'VIA', note='One piece in one shop when read.')
E('pass01', 'PASS-01, the report\'s allowance: 1 locomotive, 16 cars', 'train', 1900, 2300, 2700, 'COST, allowances', 'Assumed, no quotation.')
E('beerloco', 'One more beer locomotive with sound', 'each', 280, 345, 420, 'FIN, section 4', 'One third of $1,035.74 paid for three purchases of locomotives.', '4 locomotives bought')
K('flatcar', 'Flat car, 53 ft type', 'each', 102.94/2, 'FIN, section 4', '$102.94 for two, with tax.', '3 flat cars bought')

g('Filament, tools, test aids')
E('filament', '3D printing filament', 'kg', 22, 30, 38, 'NOTES, orders-75 (prices not read)', paid='$151.36 bought; weight not recorded')
I('labelmaker', 'Label maker', 'each', 34.19, 43.09, 51.99, 'K', 'TAGS, line 296; META, other', 'Two listings; the middle is their mean.')
I('labeltape', 'Label tape, 12 mm (1/2 in)', 'each', 11.99, 13.24, 14.49, 'K', 'TAGS, line 296')
E('embosser', 'Embossed tape tool with tape', 'each', 15, 25, 40, 'BUY, no price')
K('xhkit', 'Crimp plug kit', 'each', 14.99, 'LIFTKIT, section 7')
E('crimper', 'Crimp tool', 'each', 25, 40, 65)
E('programmer', 'Program loader for the controllers', 'each', 8, 12, 20, 'OVAL, item 69')
E('benchsupply', 'Adjustable bench supply', 'each', 60, 95, 150, 'OVAL, item 71', note='To buy or borrow.')
E('testaids', 'Load resistors, USB meter, signal analyzer, scales, gauge', 'set', 60, 110, 180, 'OVAL, items 73 to 80')
E('plysheet', 'Plywood sheet 1.22 x 2.44 m (4 x 8 ft) with legs, test table', 'each', 85, 140, 230, 'out-2026-12-24/BUY-LIST-phase-1-and-test-table.md')

# ---------------------------------------------------------------- assemblies: (item, quantity) or (item, low, middle, high)
A = {}
def T(name, scope, parts, note='', more=''):
    def q(p): return (p[1],)*3 if len(p) == 2 else p[1:]
    rows, tot, kn = [], [0, 0, 0], 0
    for p in parts:
        n = q(p); it = ITEMS.get(p[0]) or A[p[0]]
        v = [it['low']*n[0], it['mid']*n[1], it['high']*n[2]]; tot = [a+b for a, b in zip(tot, v)]
        kn += v[1] if it.get('class') == 'KNOWN PRICE' else v[1]*it['known_share_of_middle'] if 'known_share_of_middle' in it else 0
        rows.append(dict(item=p[0], name=it['name'], quantity=n[1] if n[0] == n[1] == n[2] else list(n), low=round(v[0], 2), mid=round(v[1], 2), high=round(v[2], 2), **{'class': it.get('class', 'ASSEMBLY')}))
    return dict(name=name, scope=scope, low=round(tot[0], 2), mid=round(tot[1], 2), high=round(tot[2], 2), known_share_of_middle=round(kn/tot[1], 3), known_part_of_middle=round(kn, 2), estimated_part_of_middle=round(tot[1]-kn, 2), parts=rows, note=note)
def S(k, *a, **kw): A[k] = dict(id=k, **T(*a, **kw))

S('psu12set', '12 V supply for two boxes, ready to connect', 'per 2 turnout boxes', [('psu12', 1), ('cord', 1), ('barrel', 1)])
S('node_net', 'Controller with network connection, bare', 'one of any box', [('mega', 1), ('shield', 1), ('mcp', 1), ('iso1042', 1), ('r1sx', 1), ('smd', 1), ('rj45', 2), ('board', 1), ('keepalive', 1), ('vmon', 1), ('resist', 1), ('caps', 1), ('schottky', 1)])
S('controller', 'Turnout controller electronics, design of today', 'one more turnout', [('node_net', 1), ('fuse12', 1), ('oki', 3), ('g2r1', 2), ('g2r2', 2), ('n2n7000', 4), ('coilfet', 4), ('tbd', 2), ('tapin', 2), ('tapsup', 2), ('diodes', 1), ('ptc', 6), ('irled', 3), ('irrx', 3), ('plugs', 1)])
S('drive', 'Servo, two position switches, link', 'one more turnout', [('servo', 1), ('switch', 2), ('servolink', 1), ('frogwire', 1)], note='Servos and switches for 8 turnouts are already bought.')
S('signals', 'Turnout signals', 'one more turnout', [('led', 12), ('masts', 1)])
S('connect', 'Power and data to one box', 'one more turnout', [('psu12set', .5), ('w18', 12, 17, 25), ('w22', 12, 17, 25), ('cat5', 2, 4, 8), ('cabfix', 2, 4, 6)], note='One 12 V pair and one track signal pair run from the cupboard to each box: 12, 17 and 25 m (39, 56 and 82 ft) in Phases 1, 2 and 3, from the quantity list. A supply serves two boxes, so half of it belongs to each turnout. A siding with two turnouts needs exactly one more supply.')
S('turnout_complete', 'ONE MORE TURNOUT, complete', 'one more turnout', [('turnout', 1), ('controller', 1), ('hutbox', 1), ('drive', 1), ('signals', 1), ('connect', 1)])
S('turnout_first8', 'The same with servo and switches in hand (first 8 turnouts)', 'one more turnout', [('turnout', 1), ('controller', 1), ('hutbox', 1), ('servolink', 1), ('frogwire', 1), ('signals', 1), ('connect', 1)])
S('turnout_later', 'Turnout laid now for a later phase, without controller', 'turnout', [('turnout', 1), ('froglink', 1)])
S('block', 'One more block', 'one more block', [('bd20', 1), ('bdlead', 1), ('reader', 1), ('readerkit', 1), ('blocklight', 1), ('gap', 2), ('w16', 3, 6, 9)])
S('siding_m', 'Second track beside the first, on a wider shelf', 'metre of siding', [('flex', 1.05), ('joiners', 1), ('cork', 1), ('trackfix', 1), ('feeder', .67), ('deckwide', 1), ('cabfix', 1)], note='No second shelf and no second set of supports: the shelf only gets wider.')
S('shelf_steel', 'Shelf with steel rails and hung supports, as in the supports draft', 'metre of shelf', [('deck', 1), ('carrier', 1), ('supR', .55), ('supH', .19)], note='Phase 1 of the draft: 8 supports of type R and 3 of type H for about 14.5 m of loop. The corner braces are not added.')
S('shelf_wall', 'Shelf on wall brackets, cheaper alternative', 'metre of shelf', [('deck', 1), ('bracket', 1)])
S('main_m', 'Main track without shelf', 'metre of main track', [('flex', 1.05), ('joiners', 1), ('cork', 1), ('trackfix', 1), ('feeder', .67), ('w14', 1), ('cat5', 1), ('cabfix', 1)])
S('siding_short', 'Siding of 2.1 m (7 ft), complete', 'one siding', [('turnout_complete', 2), ('block', 1), ('siding_m', 2.1)])
S('siding_long', 'Siding of 8.2 m (27 ft), complete', 'one siding', [('turnout_complete', 2), ('block', 1), ('siding_m', 8.2)])
S('network_once', 'Data network, once per layout', 'layout', [('gateway', 1), ('rjbreak', 1), ('term', 1), ('isolator', 1), ('isocover', 1)], note='The isolator is one of the four already bought.')
S('computer', 'Main computer set', 'layout', [('pi', 1), ('hat', 1), ('psupi', 1), ('sd', 1), ('keyb', 1), ('hdmi', 1), ('hub', 1), ('usbleads', 1), ('rs485pi', 1), ('hut0', 1), ('psu9', 1)], note='Screen, drive and fan are in hand but not checked after the fault. If all three fail, add $188 to $435.')
S('cupboard_once', 'Control cupboard with 120 V protection', 'layout', [('cupboard', 1), ('cupparts', 1), ('gfci', 3, 3, 4), ('strip', 2, 3, 3), ('trackparts', 1)])
S('revhset', 'Machine control board, ready to use', 'machine', [('revh', 1), ('esp', 1), ('tmc', 1), ('revhfit', 1)])
S('machinecard', 'Machine card with its locks and safety relay', 'machine', [('safrelay', 1), ('g7sa4', 2), ('opto', 6), ('oki', 1), ('rs485', 1), ('softcharge', 1), ('cardboard', 1)])
S('machinectl', 'Controls of one machine: board, card, 24 V supply', 'machine', [('revhset', 1), ('machinecard', 1), ('psu24', 1), ('cord', 1), ('fuse24', 1), ('w16', 4, 6, 8)])
S('zonenode', 'Lift place controller: cuts the rails, reads tag and beams', 'lift place', [('node_net', 1), ('fuse12', 1), ('oki', 3), ('g2r2', 2), ('n2n7000', 6), ('tapin', 2), ('tapsup', 2), ('ptc', 5), ('diodes', 1), ('irled', 3), ('irrx', 3), ('plugs', 1), ('hutbox', 1), ('photorelay', 3), ('g7sa6', 2), ('psu12set', 1), ('gap', 2), ('w24', 10, 15, 20)], note='The report\'s $94.66 for a box without a turnout has no relays, rail cut, supply or box.')
S('arms', 'Two barrier arms at a lift place', 'lift place', [('servo', 2), ('switch', 4), ('oki', 2), ('g2r2', 1), ('armprint', 1), ('armparts', 1)])
S('stationstop', 'Station stop at a lift place', 'lift place', [('estop4', 1), ('reset', 1, 1, 2), ('w22', 4, 8, 12)])
S('unloader', 'Unloader, machine only', 'unloading place', [('unlmech', 1), ('beam', 2), ('switch', 6), ('unladd', 1), ('unlprint', 1), ('motor', 1)])
S('walllift', 'Wall lift, machine only, the first one', 'unloading place', [('wallmech', 1), ('walladd', 1), ('switch', 7), ('beam', 2), ('brake', 1), ('wallprint', 1), ('ledstrip', 1), ('motor', 1)])
S('walllift2', 'Wall lift, machine only, each further one', 'unloading place', [('walllift', 1), ('wallcart', 1)], note='The first lift uses the cart in hand.')
S('unload_place', 'UNLOADING PLACE, complete', 'unloading place', [('unloader', 1), ('walllift2', 1), ('machinectl', 2), ('g7sa4', 9), ('zonenode', 1), ('arms', 1), ('stationstop', 2), ('tray', 2), ('guard', 2), ('machbox', 1), ('reader', 1), ('w24', 30, 50, 75), ('wstop', 25, 40, 60), ('irled', 4), ('irrx', 4), ('beam24', 4), ('handsout', 1), ('floorframe', 1)], note='Track, siding and detector are counted with the line.')
S('loadlift', 'Loading lift, machine only', 'loading place', [('loadrail', 1), ('loadmech', 1), ('switch', 10), ('beam', 1), ('brake', 1), ('motor', 1), ('loadprint', 1), ('loadstrip', 1), ('flow', 1), ('floorframe', 1)])
S('fridge', 'Fridge, machine only', 'loading place', [('fridgebox', 1), ('fridgecab', 1), ('fridgemech', 1), ('fridgerelay', 1), ('switch', 7), ('motor', 1), ('brake', 1)], note='$154.98 of controls and hardware is already paid. What it covers is not recorded, so it is not taken off here.')
S('load_place', 'LOADING PLACE, complete', 'loading place', [('fridge', 1), ('loadlift', 1), ('machinectl', 2), ('zonenode', 1), ('arms', 1), ('stationstop', 1), ('reset', 1), ('tray', 2), ('guard', 1), ('machbox', 1), ('reader', 1), ('g7sa4', 2), ('w24', 30, 50, 75), ('wstop', 25, 40, 60), ('irled', 3), ('irrx', 3), ('handsout', 1), ('armtimer', 1)], note='Without a separate 120 V circuit for the fridge: $250 to $900 more.')
S('hatch', 'MOTORIZED WALL HATCH, complete', 'hatch', [('opening', 1), ('sleeves', 1), ('hpanel', 1), ('hspring', 1), ('hmagnet', 1), ('hdrive', 1), ('motor', 1), ('hswitch', 2), ('switch', 1), ('hedge', 1), ('hcurtain', 2), ('node_net', 1), ('fuse12', 1), ('oki', 2), ('g2r2', 2), ('irled', 2), ('irrx', 2), ('tapin', 2), ('tapsup', 2), ('revhset', 1), ('machinecard', 1), ('g7sa4', 2), ('psu24h', 1), ('cord', 1), ('estop4', 1), ('reset', 2), ('w18', 12, 24, 30), ('wstop', 5, 8, 12)], note='The motor supply and one box are included. The rail relays for both hatches are in the stop set.')
S('stop_once', 'Master stop and track stop, once per layout', 'layout', [('safrelay', 2), ('g7sa4', 6), ('g7sa6', 2), ('kv', 2), ('opto', 6), ('psu24loop', 1), ('fuse24', 7), ('estop4', 5), ('reset', 2), ('wstop', 25, 35, 50), ('callcard', 1)])
S('tools', 'Tools and test aids still to buy', 'layout', [('labelmaker', 1), ('labeltape', 1, 2, 3), ('embosser', 1), ('xhkit', 1, 2, 2), ('crimper', 1), ('programmer', 1), ('benchsupply', 1), ('testaids', 1)])
S('site_once', 'Tests before drilling', 'first phase', [('asbestos', 1), ('scan', 1), ('drill', 1), ('bond', 1)])
S('pass01via', 'PASS-01 from exact VIA models: 1 locomotive, 16 cars', 'train', [('vialoco', 1), ('viacar', 3), ('viacar_est', 13)], note='Not all car types are in stock at the shops in the record.')

# ---------------------------------------------------------------- prices under the keys of quantities.json, without double counting
g('Rest prices for the quantity list')
I('ctl_known', 'Turnout controller set by the records, lines with a price', 'set', 151.53, 154.89, 157.81, 'K', 'NODE; ORDER; META', 'Boards, chips, three regulators, three relays, transistors, light senders and drivers, sockets, servo, position contacts.', 'servos and switches for 8 sets bought')
E('ctl_est', 'Turnout controller set by the records, estimated lines', 'set', 24.40, 38.80, 57.20, 'NODE; ORDER', 'Resistors $8.00, circuit board and terminals $12.00, keep-alive parts $6.00, light receivers $3.00, 16 lights $4.80, diodes $2.00, chip adapters $3.00.')
E('smallfix', 'Screws and brackets of a printed box; the filament is counted by weight', 'each', .5, 1.0, 2.0)
E('mastfit', 'Foot board and fine wire of a printed signal mast or light', 'each', .8, 1.5, 2.5, 'HUT, H-P51 to H-P53')
E('shieldfit', 'Clear shields, sign, screws of one arm', 'arm', 2, 5, 9, 'ARMS')
E('armelec', 'Two-head signal, lamps, beam, small parts of one arm', 'arm', 4, 8, 14, 'ARMS')
E('duct', 'Cable duct or clips', 'metre', 1, 2.2, 5)
E('beamhut', 'Light beam pair, 38 kHz, in a holder', 'pair', 2.5, 4, 7, 'LIFT')
E('lightwire', 'Signal and lamp wire', 'metre', .3, .5, .9, 'HUT', C)
E('shielded', 'Reader cable, shielded, four cores', 'metre', 1.0, 1.6, 2.5, 'BUY, no price', C)
E('w20', 'Brake or magnet cable, 0.52 mm² (20 AWG) pair', 'metre', .8, 1.2, 1.8, 'LIFT', C)
E('readercover', 'Tag reader cover and pocket', 'reader', .8, 1.4, 2.5)
E('connlot', 'Plugs, crimps, sleeves, labels beside those of the turnout boxes', 'phase', 40, 70, 120)
E('stop2', 'Stop button, latching, two contacts, with box', 'each', 4.69, 18, 40, 'LIFTKIT, section 6', 'Low: the LA38 type in the records, if it proves suitable.')
E('hmotorsafe', 'Two motor relays, close timer, trip latch, lamp for a hatch', 'hatch', 55, 90, 145, 'HATCH')
E('progsw', 'Changeover switch and terminals for the programming track', 'each', 3, 8, 15)
E('polgap', 'Polarity gap, both rails cut and filled', 'each', 1, 2, 4, 'TURN')
E('frloco', 'Freight locomotive, older or unpowered type', 'each', 200, 259, 320, 'FIN, section 4', '$1,035.74 for four units, with tax.', '2 bought')
E('handtools', 'Meter, cutters, rerailer', 'set', 45, 60, 90, 'FIN, section 4', 'Meter $23.99 and wire cutter $15.67 are receipts; the rest was in a mixed purchase.', 'all bought')
K('joinerk', 'USB lead, USB-A to Micro-B', 'each', 2.95*FX, 'FIN, F-12', '2.95 USD at 1.4347.', '4 bought')
S('zone_q', 'Lift place or hatch controller without supply, rail relays and feed side', 'one box', [('node_net', 1), ('oki', 3), ('g2r2', 2), ('n2n7000', 4), ('coilfet', 2), ('photorelay', 2), ('tapin', 2), ('ptc', 5), ('diodes', 1), ('plugs', 1), ('smallfix', 1)], note='For the quantity list only. Supply, fuse, light beams, filament and six-pole relays have their own lines there.')
QP = {}
def Q(k, *parts, note='', optional=False):
    t = T('', '', [p if isinstance(p, tuple) else (p, 1) for p in parts])
    QP[k] = dict(low=t['low'], mid=t['mid'], high=t['high'], known_share_of_middle=t['known_share_of_middle'], known_part_of_middle=t['known_part_of_middle'], estimated_part_of_middle=t['estimated_part_of_middle'], **{'class': 'KNOWN PRICE' if t['known_share_of_middle'] == 1 else 'ESTIMATE' if t['known_share_of_middle'] == 0 else 'MIXED'}, made_from=[[r['item'], r['quantity']] for r in t['parts']], optional=optional, note=note)
Q('flex_track_m', 'flex'); Q('turnout', 'turnout'); Q('rail_joiner_metal', ('joiners', .45)); Q('rail_joiner_insulated', ('gap', .5)); Q('roadbed_m', 'cork'); Q('track_fixing_m', 'trackfix'); Q('feeder_pair', 'feeder'); Q('buffer_stop', 'buffer'); Q('programming_track', 'progsw')
Q('controller_set', 'ctl_known', 'ctl_est', note='Goes with hut_extra_set. The sum "controller" holds both, without servo, switches and lights.'); Q('hut_extra_set', ('tapin', 2), 'g2r2', ('coilfet', 2), 'vmon', ('ptc', 6), 'schottky', 'plugs'); Q('hut_box', 'smallfix', note='Filament is in filament_kg.'); Q('hut_clock', 'clock', optional=True, note='Only switches the street lamps.'); Q('street_lamp', 'street', optional=True); Q('rough_in_link', 'froglink'); Q('signal_mast', 'mastfit'); Q('block_light', 'mastfit', note='Lights are in the controller set, filament in filament_kg.')
Q('detector', 'bd20', 'bdlead'); Q('reader', 'reader', 'readercover'); Q('tag', 'tag'); Q('command_station', 'csb1'); Q('output_board', 'mshield', note='A motor shield is already paid for. If it is this type, the price is zero.'); Q('reversing_unit', 'reverser'); Q('polarity_gap', 'polgap'); Q('section_soft_start', 'softstart'); Q('track_output_hardware', 'trackparts'); Q('tap_supply_side', 'tapsup')
Q('supply_12v', 'psu12set'); Q('fuse_2a', 'fuse12'); Q('supply_24v_machine', 'psu24', 'cord'); Q('supply_24v_hatch', 'psu24h', 'cord'); Q('supply_24v_stop', 'psu24loop'); Q('fuse_24v', 'fuse24'); Q('gfci', 'gfci'); Q('receptacle_circuit', 'circuit', note='Work by a contractor.'); Q('power_strip', 'strip'); Q('usb_isolator', 'isolator', 'joinerk', 'isocover')
Q('computer_set', 'pi', 'hat'); Q('computer_small_parts', 'psupi', 'sd', 'hdmi', 'hub', 'keyb', 'usbleads'); Q('storage_drive_cooler', 'ssd', 'cooler', note='In hand. Only if the old parts fail their check.'); Q('screen', 'screen', note='In hand. Only if the old one fails its check.'); Q('hut0', 'hut0', 'psu9'); Q('can_gateway', 'gateway', 'rjbreak', 'term'); Q('lift_bus_adapter', 'rs485pi'); Q('enclosure', 'cupboard', 'cupparts'); Q('call_card', 'callcard'); Q('order_station', 'bos1', note='The electronics are in hand.')
Q('stop_button_4', 'estop4'); Q('stop_button_2', 'stop2'); Q('push_button', 'reset'); Q('safety_relay', 'safrelay'); Q('relay_6pole', 'g7sa6'); Q('relay_4pole', 'g7sa4'); Q('relay_small', 'kv')
Q('arm_set', 'shieldfit', note='Filament is in filament_kg.'); Q('arm_electronics', 'oki', ('switch', 2), 'armelec'); Q('arm_servo', 'servo'); Q('arm_timer', 'armtimer'); Q('hands_out_lamp', 'handsout'); Q('zone_node', 'zone_q'); Q('hatch_node', 'zone_q'); Q('position_beam', 'beamhut'); Q('can_beam', 'beam'); Q('safety_beam_24v', 'beam24')
Q('machine_board', 'revh', ('revhship', .1)); Q('machine_board_modules', 'esp', 'tmc', 'revhfit'); Q('machine_card', ('opto', 6), 'oki', 'rs485', 'softcharge', 'cardboard', note='Safety relay and guided relays have their own lines.'); Q('motor', 'motor'); Q('brake', 'brake'); Q('contact_switch', 'switch')
Q('fridge', 'fridgebox'); Q('fridge_dispenser', 'fridgecab', 'fridgemech', note='$154.98 of controls and hardware is paid; it may cover part.'); Q('fridge_relay', 'fridgerelay'); Q('loading_lift', 'loadrail', 'loadmech', 'loadstrip'); Q('flow_panel', 'flow', optional=True); Q('wall_lift', 'wallmech', 'walladd', note='Add wallcart ($25 to $55) for each lift after the first.'); Q('unloader', 'unlmech', 'unladd', note='Switches, beams and filament have their own lines, so this is less than the $72.40 to $76.40 of the records.'); Q('light_tower', 'ledstrip', note='Light strip only. The light beams of the older kit are counted under can_beam.'); Q('floor_frame', 'floorframe'); Q('guard', 'guard'); Q('catch_tray', 'tray')
Q('wall_opening', 'opening', note='Work by a contractor, while the wall is built.'); Q('wall_opening_plain', 'openkit', note='Work by a contractor.'); Q('hatch_mechanics', 'hpanel', 'hspring', 'hmagnet'); Q('hatch_drive', 'hdrive'); Q('hatch_light_curtain', 'hcurtain'); Q('hatch_contact_edge', 'hedge'); Q('hatch_motor_safety', 'hmotorsafe'); Q('cable_sleeve', ('sleeves', 1/3))
Q('shelf_m', 'deck'); Q('carrier_m', 'carrier', note='Not needed for a shelf on wall brackets.'); Q('support_hanger', 'supH'); Q('support_cross', 'supR'); Q('steel_bonding', 'bond'); Q('clear_edge_m', 'edge', optional=True); Q('drill_hire', 'drill'); Q('shelf_widening_m', 'deckwide'); QP['anchor'] = dict(low=0, mid=0, high=0, known_share_of_middle=0, known_part_of_middle=0, estimated_part_of_middle=0, made_from=[], optional=False, note='Already in the two support types.', **{'class': 'ESTIMATE'}); Q('module_joint', 'modjoint'); Q('cable_support_m', 'duct')
Q('cable_bus', 'w14'); Q('cable_block', 'w16'); Q('cable_24v', 'w16', note='For the 2.1 mm² (14 AWG) runs take w14.'); Q('cable_12v', 'w18'); Q('cable_tap', 'w22'); Q('cable_stop', 'wstop'); Q('cable_control', 'w24'); Q('cable_reader', 'shielded'); Q('cable_light', 'lightwire'); Q('cable_power_small', 'w20'); Q('cable_network', 'cat5'); Q('cable_lift_bus', 'cat5'); Q('connector_lot', 'connlot', note='The 16 plugs of each turnout box are in hut_extra_set.')
Q('loco_beer', 'beerloco'); Q('loco_freight', 'frloco'); Q('flat_car', 'flatcar'); Q('can_cradle', 'smallfix'); Q('box_car', ('boxcars', 1/6)); Q('loco_passenger', 'vialoco'); Q('passenger_car', 'viacar'); Q('resistor_axle', ('axle', 1/200)); Q('filament_kg', 'filament')
Q('label_tool', 'labelmaker', ('labeltape', 1, 2, 3), 'embosser'); Q('crimp_tools', 'crimper', 'xhkit'); Q('programmer', 'programmer'); Q('test_tools', 'benchsupply', 'testaids'); Q('hand_tools', 'handtools', note='All bought.'); Q('ceiling_test', 'asbestos'); Q('concrete_scan', 'scan')

# ---------------------------------------------------------------- the old controller price, line by line
OLD5 = [('Controller board', 178.15), ('Sensor shield', 60.60), ('Network driver chip', 49.20), ('Isolated converter', 36.75), ('5 V regulator, one per set', 42.60), ('Servo', 20.75), ('Frog relays, two per set', 101.21), ('Small transistors', 26.10),
 ('Diodes', 10.00), ('Position contacts', 17.30), ('Light beam senders', 12.00), ('Signal and block lights, 16 per set', 24.00), ('Light resistors', 40.00), ('Network sockets', 17.80), ('Circuit board and terminals', 60.00), ('Chip adapters', 15.00), ('Light drivers', 44.10)]
ONCE = [('12 V supply', 26.94), ('Network end resistors', 1.00), ('Network cable', 51.00), ('Network adapter', 28.84), ('Network breakout', 8.00), ('USB isolator', 51.00)]
s5, so = round(sum(v for _, v in OLD5), 2), round(sum(v for _, v in ONCE), 2)
assert (s5, so, round(s5+so, 2)) == (755.56, 166.78, 922.34), (s5, so)
ADD = [('Network controller chip, crystal, capacitors', 5.64), ('Light beam receivers and keep-alive parts, held back in the order', 9.00), ('Two more 5 V regulators and the keep-alive relay (later change)', 27.94)]
one = round(s5/5, 2); per = round(one + sum(v for _, v in ADD), 2); assert (one, per) == (151.11, 193.69)
oldhut = round((922.34+28.20)/4+27.94, 2); assert oldhut in (265.57, 265.58)
ctl = A['controller']; tc = A['turnout_complete']
OLDSID = {'2.1 m (7 ft)': (900, 'siding_short'), '8.2 m (27 ft)': (1070, 'siding_long')}
def r0(v): return f'{round(v, -1):,.0f}'
def rng(a): return f"${r0(a['low'])} to ${r0(a['high'])}"
FAULTS = [
 dict(n=1, direction='too high', what='Controller order divided by four instead of five, with parts needed once', effect=f'$265.58 against $193.69 per turnout: $72 per turnout, $144 per siding'),
 dict(n=2, direction='too high', what='Lights and 12 V supply counted twice: in the controller and in the allowance of $60 to $120 per box', effect='The box itself is about $9 of filament. The supply and cords cost $16 to $21 per turnout, the masts and lights about $10'),
 dict(n=3, direction='too high', what='A siding was charged a full shelf at $7 to $12 per metre', effect='A track beside another track only needs a wider shelf, about $3 to $7 per metre'),
 dict(n=4, direction='too high', what='Servos and position switches for 8 turnouts are paid for, but were still in the price to buy', effect=f"about ${ITEMS['servo']['mid']+2*ITEMS['switch']['mid']:.0f} per turnout for the first 8"),
 dict(n=5, direction='too high', what='The USB isolator of the controller order ($51.00) is among the four isolators already bought', effect='$51 once'),
 dict(n=6, direction='too high', what='Two separate reversing units ($40 to $80 each) and a third command station ($164 to $189) are in the report or its reconstruction', effect='The turning design needs no reversing unit in Phases 1 and 2, and one motor shield ($57.70) in Phase 3. A motor shield is already paid for; its type must be read'),
 dict(n=7, direction='too low', what='The servo relay is on no price: the later change added one two-pole relay, the design has two', effect='$10.90 per turnout'),
 dict(n=8, direction='too low', what='Parts of the box that no order list prices: track signal inputs, resettable fuses, plugs, coil transistors, reverse-polarity diode, small capacitors', effect='about $24 to $59 per turnout, middle about $38'),
 dict(n=9, direction='too low', what='The 12 V pair and the track signal pair from the cupboard to every box: only the cable beside the siding itself was priced', effect='about $19 to $90 per turnout, middle about $41'),
 dict(n=10, direction='too low', what='Shelving at $7 to $12 per metre pays for little more than the painted board', effect=f"With the steel rails and hung supports of the supports draft: ${A['shelf_steel']['low']:.0f} to ${A['shelf_steel']['high']:.0f} per metre. It hits every layout, because the main track needs it, not the sidings"),
 dict(n=11, direction='too low', what='A lift place in the report is only its mechanical parts and light beams ($240 to $300)', effect=f"With controls, locks, brake, stop, arms, guard and trays: {rng(A['unload_place'])}. Most of the difference is estimate"),
 dict(n=12, direction='too low', what='A second wall lift needs a cart and a motor. The first one uses those in hand', effect='$31 to $79 for each further unloading place'),
 dict(n=13, direction='too low', what='PASS-01 at $1,900 to $2,700', effect=f"With the exact VIA models that were asked for, at prices in the record: ${A['pass01via']['low']:,.0f} to ${A['pass01via']['high']:,.0f}, with a second-hand locomotive. So the low end is too low"),
]
J = dict(title='KITT unit prices', currency='CAD', basis='Before tax and shipping, except prices taken from receipts, which include tax. No seller was looked up. No labour.',
 exchange=dict(CAD_per_USD=FX, source=SRC['META'], note='Amounts that the records already give in CAD are kept as recorded; some used 1.4426.'),
 tax='The one receipt that shows tax has 5 %. Allow 5 to 12 % on what is still to buy (12 % is an assumption).',
 classes={'ACQUIRED': 'Not a price class. The field already_paid says what the expense record shows. An approval or a reported order without payment is not an acquisition.', 'KNOWN PRICE': 'Read or quoted in the project records. Many were not read again.', 'ESTIMATE': 'Reasoned low, middle and high figure; the field how says how.'},
 sources=SRC, items=list(ITEMS.values()), assemblies=list(A.values()), price_for_quantity=QP,
 old_controller_price=dict(order_total=922.34, for_five_sets=[dict(part=n, five_sets=v, one_set=round(v/5, 2)) for n, v in OLD5], five_sets_total=s5, needed_once=[dict(part=n, amount=v) for n, v in ONCE], needed_once_total=so, one_set=one, added=[dict(part=n, amount=v) for n, v in ADD], one_more_set=per, price_used_before=265.58,
   note='The 12 V supply is not really a part needed once: each two boxes need one.'),
 faults_found=FAULTS,
 use=['Multiply turnout_complete by the turnouts in use, turnout_later by those laid for later.', 'Add block, siding_m and main_m by the measured map, shelf once per metre of shelf, not per metre of track.', 'Add the sets marked "layout" once.', 'Take off what the field already_paid shows, in the phase that uses it first.', 'Do not add an assembly and its own parts.', 'price_for_quantity holds one price for each key of quantities.json, cut so that nothing is counted twice there: filament, supplies, relays and cables have their own keys.'],
 not_priced=['labour and contractor work, except where a line says so', 'scenery', 'permits and fees of a reviewer', 'the version of the isolated converter with 3 kV isolation', 'drive-on programming track and hand throttle, both later'])
io.open(D+'unit_prices.json', 'w', encoding='utf-8', newline='\n').write(json.dumps(J, indent=1, ensure_ascii=False))

# ---------------------------------------------------------------- page
p2 = lambda v: f'{v:,.2f}'
o = ['# KITT unit prices: what one piece costs', '', '- Canadian dollars, before tax and shipping. Prices from receipts include tax. No labour.', '- **KNOWN PRICE** = read or quoted in the project records. **ESTIMATE** = no record, a reasoned guess with a low and a high figure.',
 '- "Paid" = what the expense record shows. An approval, or an order without a payment on record, does not count.', f'- US prices at {FX} CAD per USD, the newest rate in the records. No seller was looked up.', '- Made by `build_unit_prices.py`. Machine-readable: `unit_prices.json`.', '',
 '**Working file: prices of single parts only.** The complete price of a siding, a place, a phase or a layout is in `cost-book.md`. Its lengths and counts are newer than the ready-made sums below.', '']
c = {x['item']: x for x in tc['parts']}
o += ['## One more turnout', '', '| Part | Low | Middle | High |', '|---|---|---|---|']
for r in tc['parts']: o.append(f"| {r['name']}{'' if r['quantity'] == 1 else ' x '+str(r['quantity'])} | ${p2(r['low'])} | ${p2(r['mid'])} | ${p2(r['high'])} |")
o += [f"| **Together** | **${p2(tc['low'])}** | **${p2(tc['mid'])}** | **${p2(tc['high'])}** |", '', f"- First 8 turnouts: servo and switches are in hand, so ${A['turnout_first8']['mid']:,.0f}. Six turnouts are also bought; four of them lie on the test table.", f"- A turnout laid now for a later phase, without controller: ${A['turnout_later']['low']:.0f} to ${A['turnout_later']['high']:.0f}.", '',
 '### The controller electronics, part by part', '', '| Part | Number | Low | Middle | High | Class |', '|---|---|---|---|---|---|']
cl = {'KNOWN PRICE': 'known', 'ESTIMATE': 'estimate'}
for r in A['node_net']['parts'] + ctl['parts'][1:]: o.append(f"| {r['name']} | {r['quantity']} | ${p2(r['low'])} | ${p2(r['mid'])} | ${p2(r['high'])} | {cl[r['class']]} |")
o += [f"| **Controller electronics** | | **${p2(ctl['low'])}** | **${p2(ctl['mid'])}** | **${p2(ctl['high'])}** | {100*ctl['known_share_of_middle']:.0f} % known |", '',
 '### The old controller price, taken apart', '', '| Step | Amount |', '|---|---|', f'| The order: five sets | ${p2(s5)} |', f'| The order: parts needed once | ${p2(so)} |', '| The order, together | $922.34 |', f'| One set: ${p2(s5)} / 5 | ${p2(one)} |']
o += [f'| + {n} | ${p2(v)} |' for n, v in ADD] + [f'| **One more set, by the records** | **${p2(per)}** |', '| Used before | $265.58 |', '',
 f"- My figure for the design of today is ${ctl['mid']:,.0f}, because it adds the second two-pole relay ($10.90) and small parts that no list priced.", '- Parts needed once: network adapter, breakout, end plugs, USB isolator (already bought). The 12 V supply is needed again for each two boxes.', '',
 '## Faults found in the old prices', '', '| # | Was | What | Effect |', '|---|---|---|---|'] + [f"| {f['n']} | {f['direction']} | {f['what']} | {f['effect']} |" for f in FAULTS]
o += ['', '## Ready-made sums (working figures, replaced by cost-book.md)', '', '- Do not quote a complete siding, place or hatch from here: typical lengths and older counts.', '- Each sum lists its parts in `unit_prices.json`. Do not add a sum and its own parts.', '- "Known" = share of the middle figure that has a price in the records.', '', '| What | Counted per | Low | Middle | High | Known |', '|---|---|---|---|---|---|']
for a in A.values(): o.append(f"| {a['name']} | {a['scope']} | ${p2(a['low'])} | ${p2(a['mid'])} | ${p2(a['high'])} | {100*a['known_share_of_middle']:.0f} % |")
o += ['', 'Notes on the sums:', ''] + [f"- **{a['name']}:** {a['note']}" for a in A.values() if a['note']]
o += ['', '## Prices under the names of the quantity list', '', '- For multiplying with `quantities.json`. Cut so that nothing is counted twice there: filament, supplies, relays, switches and cables have lines of their own.', '- Optional = for looks only. A delivery works without it.', '', '| Key | Low | Middle | High | Class | Note |', '|---|---|---|---|---|---|']
for k, v in QP.items(): o.append(f"| {k} | ${p2(v['low'])} | ${p2(v['mid'])} | ${p2(v['high'])} | {'$'+p2(v['known_part_of_middle'])+' known, $'+p2(v['estimated_part_of_middle'])+' estimate' if v['class'] == 'MIXED' else v['class'].replace('KNOWN PRICE', 'known').lower()} | {('Optional. ' if v['optional'] else '')+v['note']} |")
o += ['', '## All unit prices', '']
last = None
for it in ITEMS.values():
    if it['group'] != last:
        last = it['group']; o += ['', f'### {last}', '', '| Item | Unit | Low | Middle | High | Class | Paid | Source and method |', '|---|---|---|---|---|---|---|---|']
    how = '. '.join(x.rstrip('.') for x in (it['source'], 'General knowledge, no seller read' if it['how'] == GK else it['how'].replace(GK, 'General knowledge, no seller read.'), it['note']) if x)
    o.append(f"| {it['name']} | {it['unit']} | ${p2(it['low'])} | ${p2(it['mid'])} | ${p2(it['high'])} | {cl[it['class']]} | {it['already_paid'] or 'no'} | {how} |")
o += ['', '## Source keys', '', '| Key | File |', '|---|---|'] + [f'| {k} | {v} |' for k, v in SRC.items()]
o += ['', '## How sure', '', '- **Most certain:** detector, tag reader, tags, isolators, command station: from receipts.', '- **Fair:** chips and relays: read on one seller page in December 2026. Turnouts and flex track: listings, checked against the receipts.', '- **Weak:** shelves, hatches, safety relays, brakes, guards, fridge. No part is chosen. Light curtains are the widest guess.', '- Site measurements will change every length.', '', '## Not priced', ''] + [f'- {x[0].upper()+x[1:]}.' for x in J['not_priced']] + ['']
io.open(D+'unit-prices.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(o))
for a in A.values(): print(f"{a['id']:18}{a['low']:>10.2f}{a['mid']:>10.2f}{a['high']:>10.2f}  {a['known_share_of_middle']}")
print(len(ITEMS), 'items')

try:
    q = json.load(io.open(D+'quantities.json', encoding='utf-8'))['quantities']
    print('keys without a price:', sorted(set(q)-set(QP)), 'prices without a key:', sorted(set(QP)-set(q)))
    for ph in ('phase_1', 'phase_2', 'phase_3'):
        tot = [0]*3; big = []
        for k, v in q.items():
            if k not in QP: continue
            n = v[ph]; n = [n[x] for x in ('low', 'base', 'high')] if isinstance(n, dict) else [n]*3
            c = [n[i]*QP[k][x] for i, x in enumerate(('low', 'mid', 'high'))]; tot = [a+b for a, b in zip(tot, c)]; big.append((round(c[1]), k))
        print(ph, 'needed, nothing taken off for parts in hand:', [round(x) for x in tot], sorted(big, reverse=True)[:14])
except FileNotFoundError: pass
