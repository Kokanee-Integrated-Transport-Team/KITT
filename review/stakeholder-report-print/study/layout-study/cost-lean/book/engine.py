"""engine.py: the calculation of ../../cost-book/build_cost_book.py (its first 230 lines, copied), so that one set of parts can be priced three ways.
SCEN = 'old'   : the cost book as it was; must give exactly its totals (check_book.py)
SCEN = 'today' : the design of today, with the parts the old book forgot
SCEN = 'lean'  : the lean design, every condition accepted
All changes against the old book stand in lean_inputs.py. Prices only; no beer time is read here."""
import copy, csv, io, json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/inputs/'
SCEN = globals().get('SCEN', 'today')
rd = lambda f: json.load(io.open(D + f, encoding='utf-8'))
Q, U, A = rd('quantities.json'), rd('unit_prices.json'), rd('acquired.json')
LV = ('low', 'mid', 'high'); PH = (1, 2, 3); KN, ES = 'KNOWN PRICE', 'ESTIMATE'
IT = {i['id']: i for i in U['items']}; AS = {a['id']: a for a in U['assemblies']}
t3 = lambda v: [v['low'], v.get('base', v.get('mid')), v['high']] if isinstance(v, dict) else list(v) if isinstance(v, (list, tuple)) else [v] * 3

# ---------------------------------------------------------------- prices, down to single items of one class
price = {i: ([v['low'], v['mid'], v['high']], v['class'], v['source']) for i, v in IT.items()}
sv, sw = 4.15, 1.73                       # servo and one position switch inside the controller set of the records
price['pswitch'] = ([sw] * 3, KN, IT['ctl_known']['source'])
price['ctl_rest'] = ([x - sv - 2 * sw for x in price['ctl_known'][0]], KN, IT['ctl_known']['source'])
price['boxcar1'] = ([x / 6 for x in price['boxcars'][0]], KN, IT['boxcars']['source'])
MADE = {k: [[i, t3(n)] for i, n in v['made_from']] for k, v in U['price_for_quantity'].items()}
MADE['controller_set'] = [['servo', [1] * 3], ['pswitch', [2] * 3], ['ctl_rest', [1] * 3], ['ctl_est', [1] * 3]]
MADE['box_car'] = [['boxcar1', [1] * 3]]
def flat(made):
    out = []
    for i, n in made:
        if i in AS and i not in IT:
            out += flat([[p['item'], [a * b for a, b in zip(t3(p['quantity']), n)]] for p in AS[i]['parts']])
        else: out.append([i, n])
    return out

# ---------------------------------------------------------------- quantities, with the corrections of this step
C = {}
for k, r in Q['quantities'].items():
    C[k] = {'id': k, 'group': r['group'][2:], 'name': r['name'], 'unit': r['unit'], 'q': {p: t3(r[f'phase_{p}']) for p in PH}, 'made': MADE[k],
            'optional': U['price_for_quantity'][k]['optional'], 'note': U['price_for_quantity'][k]['note'], 'basis': r['basis']}
def add(id, group, name, unit, q, made, basis, note='', like=None, optional=False):
    C[id] = {'id': id, 'group': group, 'name': name, 'unit': unit, 'q': {p: t3(q.get(p, 0)) for p in PH}, 'made': [[i, t3(n)] for i, n in made], 'optional': optional, 'note': note, 'basis': basis}
    if like:
        for o in Q['options'].values():
            if like in o['change']: o['change'][id] = copy.deepcopy(o['change'][like])
CORR = []
add('turnout_link', 'Turnout control', 'Servo link, bracket screws, frog wire and rail bonds', 'set', {1: 6, 2: 6, 3: 4}, [['servolink', 1], ['frogwire', 1]], 'One for each turnout', like='controller_set')
CORR.append('Added: servo link, frog wire and rail bonds for each turnout. They were in the ready-made sums but not in the list of quantities.')
add('wall_cart', 'Lifts, fridge and unloaders', 'Cart plate with wheels for a wall lift', 'each', {1: 1, 3: 1}, [['wallcart', 1]], 'One for each wall lift. The first one is in hand', like='wall_lift')
CORR.append('Added: a cart for each wall lift after the first. The first cart is in hand.')
add('machine_box', 'Lifts, fridge and unloaders', 'Box for the machine cards at a lift place', 'each', {1: 2, 3: 1}, [['machbox', 1]], 'One for each lift place', like='floor_frame')
CORR.append('Added: a box for the machine cards at each lift place.')
add('hatch_open_switch', 'Wall openings and hatches', 'Switch that proves a hatch open', 'each', {1: 4}, [['hswitch', 1]], 'Two for each hatch; taken out of the simple position switches')
C['contact_switch']['q'][1] = [x - 4 for x in C['contact_switch']['q'][1]]
CORR.append('Changed: 4 of the 5 + 5 switches at the hatches are the better type that proves the hatch open ($12 to $50 instead of $2).')
C['box_car']['q'][2] = [18] * 3; C['box_car']['note'] = '14 cars are needed. They are sold in packs of six, so 18 are bought.'
CORR.append('Changed: the low figure for box cars. 14 are needed, but they are sold in packs of six, so it is 18 in every case.')
C['resistor_axle']['q'] = {1: [200] * 3, 2: [0] * 3, 3: [0] * 3}; C['resistor_axle']['note'] = 'Bought as one lot of 200; 152 are needed in all phases.'
add('decoder_lot', 'Trains', 'Two decoders for FREIGHT-01, with joiners, feeders, rerailer and figures from the same invoice', 'lot', {1: 1}, [['_declot', 1]], 'Paid; the invoice has no split')
add('steel_wire', 'Turnout control', 'Steel wire for the servo links', 'lot', {1: 1}, [['_wirelot', 1]], 'Paid; for all phases')
add('passenger_car_other', 'Trains', 'Passenger car, other types (dome, sleeper, diner, Park car)', 'each', {3: 13}, [['viacar_est', 1]], '16 cars as planned, less three with a price')
C['passenger_car']['q'][3] = [3] * 3; C['passenger_car']['name'] = 'Passenger car, two coaches and a baggage car'
CORR.append('Changed: only 3 of the 16 passenger cars have a price in the records. The other 13 are now an estimate, $140 each ($123 to $200).')
add('support_hanger_wide', 'Shelves and supports', 'Support type H, double and wide, with anchors', 'each', {3: C['support_hanger']['q'][3]}, [['supHW', 1]], 'Supports draft: 10 to 12 double ones in Phase 3')
C['support_hanger']['q'][3] = [0] * 3
C['support_hanger_wide']['group'] = C['support_hanger']['group']
CORR.append('Changed: the Phase 3 hangers are the double type of the supports draft, $260 instead of $175 each.')
add('output_board_supply', 'Track power and command', '15 V supply for the motor shield', 'each', {3: [0, 1, 1]}, [['mshieldpsu', 1]], 'The shield needs a supply of its own')
CORR.append('Added: a supply for the motor shield in Phase 3.')
C['cable_12v_far'] = {**copy.deepcopy(C['cable_12v']), 'id': 'cable_12v_far', 'name': '12 V feed to the offices, 2 x 1.3 mm² (16 AWG)', 'q': {1: [0] * 3, 2: [0] * 3, 3: C['cable_12v']['q'][3]}, 'made': [['w16', [1] * 3]]}
C['cable_12v']['q'][3] = [0] * 3
for _o in Q['options'].values():
    _c = _o['change'].get('cable_12v', {})
    if 'phase_3' in _c: _o['change']['cable_12v_far'] = {'phase_3': _c.pop('phase_3')}
CORR.append('Changed: the 12 V cable to the offices is one size thicker. The thinner one is allowed up to 17 m (56 ft); the runs there are about 25 m (82 ft).')
CORR += ['Changed: one new 120 V receptacle, not two. The circuit for the trains is already in the building drawings; only the one for the fridge is missing.',
 'Changed: three GFCI devices, not two.', 'Added: 2 cross rails and 3 shelf pieces for the lounge triangle, which the supports draft leaves out.',
 'Removed: two light beams of an older kit in the lift towers. The newer lift design already lists its own.', 'Changed: the shelf board is fire-retardant plywood, as the supports draft names it: $28 instead of $18 per metre.',
 'Changed: a hatch light curtain is $600 instead of $300 (now $250 to $1,000). The hatch design asks for types that check themselves.', 'Changed: the rail of the loading lift is an estimate. No record names its type.',
 'Changed: the option "the test table stays" now has two more rows, with controllers of its own and with everything of its own.', 'Changed: the long cut-off is shown as a range, because it may need a shelf and steel of its own.']
price['_declot'] = ([0] * 3, KN, 'FIN, section 4'); price['_wirelot'] = ([0] * 3, KN, 'FIN, section 4')

SHORT = {'turnout': 'Large turnout, code 100', 'feeder_pair': 'Track feeder, pair, 0.52 mm² (20 AWG)', 'controller_set': 'Turnout controller', 'hut_extra_set': 'Turnout controller, parts in no order list (relay, fuses, plugs, track signal inputs)',
         'computer_small_parts': 'Computer small parts (supply, card, hub, keyboard, leads)', 'arm_electronics': 'Barrier arm electronics', 'arm_set': 'Barrier arm, shields and sign', 'zone_node': 'Lift place controller', 'hatch_node': 'Hatch controller',
         'machine_board_modules': 'Modules for one machine board', 'machine_card': 'Machine card, hand-wired', 'wall_opening': 'Framed wall opening for a hatch', 'position_beam': 'Light beam pair, car position or hatch', 'contact_switch': 'Position switch, machines and hatches',
         'decoder_lot': 'Two decoders, with joiners, feeders and small parts from the same invoice', 'usb_isolator': 'USB isolator', 'detector': 'Occupancy detector (BD20)', 'reader': 'Tag reader (PN532)', 'output_board': 'Motor shield, second reversing section',
         'clear_edge_m': 'Clear plastic edge in place of the wooden one', 'hut_box': 'Turnout box, screws only (plastic is in the filament)', 'hatch_motor_safety': 'Hatch motor safety parts', 'cable_12v': '12 V feed, 2 x 0.82 mm² (18 AWG)', 'loco_freight': 'Locomotive for FREIGHT-01', 'light_tower': 'Light strip for the lift towers'}
for k, v in SHORT.items(): C[k]['name'] = v
SUB = {('controller_set', 'servo'): 'Turnout controller: servo', ('controller_set', 'pswitch'): 'Turnout controller: position switch', ('detector', 'bd20'): 'Occupancy detector (BD20)', ('detector', ES): 'Occupancy detector: lead and self-test wire', ('reader', 'reader'): 'Tag reader (PN532)', ('reader', ES): 'Tag reader: cover and pocket',
       ('usb_isolator', 'isolator'): 'USB isolator', ('usb_isolator', 'joinerk'): 'USB isolator: lead', ('usb_isolator', ES): 'USB isolator: cover', ('storage_drive_cooler', 'ssd'): 'Storage drive', ('storage_drive_cooler', 'cooler'): 'Computer fan', ('arm_electronics', 'switch'): 'Barrier arm electronics: position switch'}
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lean_inputs
if SCEN != 'old': lean_inputs.apply(SCEN, C, price, Q['options'], add, KN, ES)
ORDER = list(dict.fromkeys(c['group'] for c in C.values()))
ROW = {}
def rows(r, s):
    for k in s.split(): ROW[k] = r
rows('track', 'flex_track_m turnout rail_joiner_metal rail_joiner_insulated roadbed_m track_fixing_m feeder_pair buffer_stop programming_track polarity_gap')
rows('huts', 'controller_set hut_extra_set turnout_link steel_wire detector reader tag command_station output_board reversing_unit usb_isolator computer_set computer_small_parts storage_drive_cooler screen hut0 can_gateway lift_bus_adapter zone_node order_station')
rows('huts', 'output_board_supply')
rows('rolling', 'passenger_car_other loco_beer loco_freight decoder_lot flat_car can_cradle box_car loco_passenger passenger_car')
rows('lift', 'wall_lift unloader light_tower wall_cart')
rows('protect', 'gfci fuse_2a')
rows('label', 'resistor_axle label_tool')
rows('allow', 'shelf_m shelf_widening_m cable_bus cable_block cable_24v cable_12v cable_12v_far cable_tap cable_stop cable_control cable_reader cable_light cable_power_small cable_network cable_lift_bus cable_support_m connector_lot hut_box signal_mast block_light supply_12v stop_button_4 stop_button_2 loading_lift filament_kg rough_in_link tap_supply_side')
rows('x_hatch', 'wall_opening wall_opening_plain hatch_mechanics hatch_drive hatch_light_curtain hatch_contact_edge hatch_motor_safety hatch_node hatch_open_switch cable_sleeve supply_24v_hatch')
rows('x_lift', 'supply_24v_machine supply_24v_stop fuse_24v machine_board machine_board_modules machine_card machine_box catch_tray fridge fridge_dispenser fridge_relay')
rows('n_support', 'carrier_m support_hanger support_hanger_wide support_cross anchor module_joint steel_bonding')
rows('n_site', 'drill_hire concrete_scan ceiling_test receptacle_circuit')
rows('n_safety', 'push_button safety_relay relay_6pole relay_4pole relay_small arm_set arm_electronics arm_servo arm_timer hands_out_lamp position_beam can_beam safety_beam_24v motor brake contact_switch floor_frame guard call_card section_soft_start')
rows('n_cupboard', 'power_strip enclosure track_output_hardware')
rows('n_tools', 'crimp_tools programmer test_tools hand_tools')
assert SCEN != 'old' or set(ROW) | {k for k in C if C[k]['optional']} == set(C), set(C) ^ set(ROW)
CONTRACTOR = {'receptacle_circuit', 'wall_opening', 'wall_opening_plain', 'concrete_scan', 'ceiling_test'}

# ---------------------------------------------------------------- what is paid: every cent goes to a pool, or to "paid, not counted for a part"
paid = {l['id']: l['paid_cad'] for l in A['lines']}
ledger, POOL = {k: 0.0 for k in paid}, {}; NOPAY = 'in hand, no payment on record'
def pool(item, qty, money, line, state='in hand', levels=(1, 1, 1)):
    POOL.setdefault(item, []).append({'qty': qty, 'unit': money / qty, 'line': line, 'state': state, 'levels': levels}); ledger[line] = ledger.get(line, 0) + money
def split(line, parts, total=None):       # shares an invoice in proportion to the book prices
    total = paid[line] if total is None else total; s = sum(w for _, _, w in parts)
    return [(i, q, total * w / s) for i, q, w in parts]
m = lambda i: price[i][0][1]
UNM = []                                  # paid, not counted for a part
def rest(line, what, money, why, kind): UNM.append({'line': line, 'what': what, 'paid': round(money, 2), 'why': why, 'kind': kind}); ledger[line] += money
pool('flatcar', 2, paid['ROLL-1'], 'ROLL-1')
r2 = split('ROLL-2', [('car', 1, m('flatcar')), ('flex', .91, .91 * m('flex'))])
rest('ROLL-2', 'Flat car, 60 ft type', r2[0][2], 'no train uses it', 'spare'); pool('flex', .91, r2[1][2], 'ROLL-2')
for i, q, v in split('ROLL-3', [('beerloco', 2, 2 * m('beerloco')), ('frloco', 2, 2 * m('frloco'))]): pool(i, q, v, 'ROLL-3')
pool('boxcar1', 6, paid['ROLL-4'], 'ROLL-4')
rest('ROLL-5', 'More rolling stock and rail cutters', paid['ROLL-5'], 'contents not recorded, no train uses it', 'unclear')
t1 = split('TRK-1', [('flex', 22.86, 22.86 * m('flex')), ('joiners', 1, 22.86 * m('joiners'))])
pool('flex', 22.86, t1[0][2], 'TRK-1'); rest('TRK-1', 'Rail joiners', t1[1][2], 'number not recorded; not taken off the list', 'lots')
pool('turnout', 2, 2 * m('turnout') * 1.05, 'TRK-2'); pool('_declot', 1, paid['TRK-2'] - 2 * m('turnout') * 1.05, 'TRK-2')
for i, q, v in split('TRK-3', [('turnout', 4, 4 * m('turnout')), ('bd20', 4, 4 * m('bd20')), ('buffer', 4, 4 * m('buffer'))]): pool(i, q, v, 'TRK-3')
rest('CMP-1', 'First main computer', paid['CMP-1'], 'destroyed in the fault', 'destroyed'); rest('CMP-2', 'First command station', paid['CMP-2'], 'destroyed in the fault', 'destroyed')
pool('csb1', 2, paid['CMP-3'], 'CMP-3', 'ordered')
for i, q, v in split('CMP-4', [('isolator', 4, 4 * m('isolator')), ('joinerk', 4, 4 * m('joinerk')), ('clock', 1, m('clock'))]):
    pool(i, q, v, 'CMP-4', 'ordered') if i != 'clock' else rest('CMP-4', 'Clock module', v, 'optional part, for the street lamps', 'spare')
pool('reader', 15, paid['CMP-5'], 'CMP-5', 'ordered'); pool('tag', 50, paid['CMP-6'], 'CMP-6', 'ordered')
pool('servo', 8, 8 * sv, 'CMP-7'); pool('switch', 16, 16 * m('switch'), 'CMP-7')
rest('CMP-7', 'Servo controller, older tags and wire', paid['CMP-7'] - 8 * sv - 16 * m('switch'), 'bench use, not in the layout; the invoice has no split', 'spare')
rest('CMP-8', 'Infrared beam sensors', paid['CMP-8'], 'type and number not recorded', 'unclear')
pool('mshield', 1, paid['CMP-9'], 'CMP-9'); rest('CMP-10', 'USB cable', paid['CMP-10'], 'carries 5 V, no use in the design', 'spare')
pool('_wirelot', 1, paid['CMP-11'], 'CMP-11'); rest('FRG-1', 'Fridge controls and hardware', paid['FRG-1'], 'contents not recorded; may cover part of the fridge dispenser', 'unclear')
rest('TLS-1', 'Power cord for the command station', paid['TLS-1'], 'perhaps a 12 V supply, not confirmed', 'unclear')
for l, w in (('TLS-2', 'Printing filament'), ('TLS-3', 'Solder'), ('TLS-4', 'Wire, 0.52 mm² (20 AWG)'), ('TLS-7', 'Glue'), ('TLS-8', 'Wire connectors')): rest(l, w, paid[l], 'quantity left not recorded; not taken off the list', 'lots')
ledger['TLS-6'] = paid['TLS-6']; pool('handtools', 1, paid['TLS-5'] + paid['TLS-6'], 'TLS-5'); ledger['TLS-5'] -= paid['TLS-6']
for i in ('ssd', 'cooler', 'screen'): pool(i, 1, 0.0, 'no payment recorded', NOPAY, (1, 1, 0))
pool('wallcart', 1, 0.0, 'no payment recorded', NOPAY)
for k, v in paid.items(): assert abs(ledger[k] - v) < .005, (k, v, ledger[k])
PAID = round(sum(paid.values()), 2); SAME = {'pswitch': 'switch'}
KIND = {'destroyed': 'Destroyed in the fault', 'lots': 'Material with unknown quantity left', 'unclear': 'Use or contents not clear', 'spare': 'Not needed in the layout'}

# ---------------------------------------------------------------- the book of one layout
OPT = Q['options']
def book(opts=(), upto=3, table_stays=False, extra=None):
    """Returns the lines of a layout: base quantities, plus options, less what is bought."""
    q = {k: {p: list(c['q'][p]) for p in PH} for k, c in C.items()}
    for o in opts:
        for k, ch in OPT[o]['change'].items():
            for p, v in ch.items(): q[k][int(p[-1])] = [a + b for a, b in zip(q[k][int(p[-1])], t3(v))]
    for k, ch in (extra or {}).items():
        for p, v in ch.items(): q[k][p] = [a + b for a, b in zip(q[k][p], t3(v))]
    take = {'turnout': 4, 'flex': 10, 'servo': 4, 'switch': 8, 'bd20': 4, 'reader': 12} if table_stays else {}
    left = {}
    for i, L in POOL.items():
        left[i] = [[x['qty'] * x['levels'][l], x] for l in range(3) for x in L]; n = len(L)
        left[i] = [left[i][l * n:(l + 1) * n] for l in range(3)]
        for l in range(3):
            t = take.get(i, 0)
            for x in left[i][l]: d = min(x[0], t); x[0] -= d; t -= d
    lines = []
    for p in PH[:upto]:
        for k, c in C.items():
            n = [max(0, x) for x in q[k][p]] if k == 'filament_kg' and SCEN != 'old' else q[k][p]   # what is left on the spools can cover more than a small phase needs
            if not any(abs(x) > 1e-9 for x in n): continue
            assert min(n) > -1e-6, (opts, k, p, n)
            parts = flat(c['made']); sub = {}
            for i, f in parts: sub.setdefault(i if SAME.get(i, i) in POOL else price[i][1], []).append((i, f))
            for key, L in (sub or {'none': []}).items():
                pooled = key not in (KN, ES, 'none'); cls = price[L[0][0]][1] if L else ES
                need = [n[l] * L[0][1][l] if pooled else n[l] for l in range(3)]
                up = price[L[0][0]][0] if pooled else [sum(price[i][0][l] * f[l] for i, f in L) for l in range(3)]
                got = [0, 0, 0]; pay = [0.0] * 3; st = set(); ln = set()
                if pooled and not c['optional']:
                    for l in range(3):
                        for x in left[SAME.get(key, key)][l]:
                            d = min(x[0], need[l] - got[l])
                            if d > 1e-9:
                                x[0] -= d; got[l] += d; pay[l] += d * x[1]['unit']
                                if l == 1: st.add(x[1]['state']); ln.add(x[1]['line'])
                buy = [max(0, need[l] - got[l]) for l in range(3)]; cost = [buy[l] * up[l] for l in range(3)]
                nm = c['name'] if len(sub) < 2 else SUB[k, key] if (k, key) in SUB else f"{c['name']}: {'parts with a price in the records' if key == KN else 'small parts, estimated'}"
                src = sorted({s.strip() for i, _ in L for s in price[i][2].split(';')}) or ['none']
                lines.append({'pool': SAME.get(key, key) if pooled else '', 'phase': p, 'component': k, 'group': c['group'], 'name': nm, 'unit': c['unit'] if not pooled or L[0][1] == [1] * 3 else 'each', 'quantity': [round(x, 3) for x in need],
                              'unit_price': [round(x, 4) for x in up], 'class_of_price': cls, 'acquired_quantity': 0 if NOPAY in st else round(got[1], 3), 'in_hand_no_payment': round(got[1], 3) if NOPAY in st else 0, 'acquired_money': pay, 'acquired_state': ', '.join(sorted(st)), 'acquired_lines': sorted(ln),
                              'to_buy_quantity': [round(x, 3) for x in buy], 'to_buy_money': cost, 'optional': c['optional'], 'contractor': k in CONTRACTOR, 'row': ROW.get(k, 'optional'), 'source': '; '.join(src), 'note': c['note']})
    lines.sort(key=lambda x: (x['phase'], ORDER.index(x['group'])))
    return lines
def apart(L):                            # a line that is partly bought becomes two: the acquired part and the part to buy
    for x in L:
        if x['acquired_quantity'] and x['to_buy_quantity'][1] > 0:
            a, b, z = dict(x), dict(x), [0, 0, 0]
            a.update(name=x['name'] + ', acquired', quantity=[x['acquired_quantity']] * 3, to_buy_quantity=z, to_buy_money=z)
            b.update(name=x['name'] + ', to buy', quantity=x['to_buy_quantity'], acquired_quantity=0, acquired_money=z, acquired_state='', acquired_lines=[])
            yield a; yield b
        else: yield x
def tot(lines, optional=False, f=lambda x: True):
    L = [x for x in lines if x['optional'] == optional and f(x)]
    acq = [sum(x['acquired_money'][l] for x in L) for l in range(3)]; buy = [sum(x['to_buy_money'][l] for x in L) for l in range(3)]
    k = sum(x['to_buy_money'][1] for x in L if x['class_of_price'] == KN)
    return {'total': [a + b for a, b in zip(acq, buy)], 'acquired': acq[1], 'to_spend': buy, 'known': k, 'estimate': buy[1] - k}
BASE = book()
used = sum(x['acquired_money'][1] for x in BASE); spare = PAID - used - sum(u['paid'] for u in UNM)
matched = {i: sum(x['qty'] for x in L) for i, L in POOL.items()}

# ---------------------------------------------------------------- build choices that are not track options
A_ch = OPT['no_passing_A']['change']; hut = 'controller_set hut_extra_set hut_box turnout_link signal_mast tap_supply_side supply_12v fuse_2a cable_12v cable_tap cable_light'.split()
def later(ps):                            # four turnout controllers move from phase a to phase b
    e = {}
    for a, b in ps:
        for k in hut:
            v = [2 * x for x in t3(A_ch[k]['phase_1'])]
            if a == 2 and k in ('cable_12v', 'cable_tap'): v = [x * 17 / 12 for x in v]
            for p, s in ((a, 1), (b, -1)): e.setdefault(k, {}).setdefault(p, [0] * 3); e[k][p] = [u + s * w for u, w in zip(e[k][p], v)]
        fil = {a: [-1.0, -1.6, -2.0], b: [1.0, 1.6, 2.0]}
        for p, v in fil.items(): e.setdefault('filament_kg', {}).setdefault(p, [0] * 3); e['filament_kg'][p] = [u + w for u, w in zip(e['filament_kg'][p], v)]
    return e
def triangle():                           # one turnout and 3.5 m of the lounge triangle wait for Phase 2
    n = 3.53; e = {'turnout': [1] * 3, 'flex_track_m': [(n - .52) * f for f in (1.05, 1.1, 1.15)], 'roadbed_m': [n, n * 1.05, n * 1.1], 'track_fixing_m': [n] * 3, 'rail_joiner_metal': [10, 12, 14], 'feeder_pair': [2, 3, 3], 'support_cross': [2, 2, 2], 'anchor': [5, 6, 8], 'shelf_m': [n, n * 1.05, n * 1.1], 'carrier_m': [n] * 3, 'cable_support_m': [n] * 3, 'module_joint': [2, 3, 3], 'filament_kg': [.25, .4, .5]}
    for k in hut:
        if k != 'supply_12v': e[k] = [-x / 2 for x in t3(A_ch[k]['phase_1'])]
    return {k: {1: [-x for x in v], 2: v} for k, v in e.items()}
def brackets(upto):                       # wall brackets in place of steel and hangers
    return {k: {p: [-x for x in C[k]['q'][p]] for p in PH[:upto]} for k in ('carrier_m', 'support_hanger', 'support_hanger_wide', 'support_cross', 'steel_bonding', 'drill_hire', 'concrete_scan', 'ceiling_test')}
def bracket_cost(upto): return [sum(C['shelf_m']['q'][p][l] for p in PH[:upto]) * price['bracket'][0][l] for l in range(3)]
