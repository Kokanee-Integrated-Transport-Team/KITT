"""build_cost_book.py: joins quantities.json, unit_prices.json and acquired.json to the cost book.
Writes cost-book.json, cost-book.md, cost-book.csv, cost-book-layouts.csv, cost-book-pieces.csv, cost-book-sidings.csv.
Money classes are never mixed: ACQUIRED (paid, at what was paid), KNOWN PRICE and ESTIMATE (both still to buy).
Bought parts go to the earliest phase that needs them. A piece left out frees its bought parts for the next use.
No price is looked up here; beer times come from ../pareto.json (the data behind ../result.md)."""
import copy, csv, io, json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
rd = lambda f: json.load(io.open(D + f, encoding='utf-8'))
Q, U, A, OLD, PAR = rd('quantities.json'), rd('unit_prices.json'), rd('acquired.json'), rd('../prices.json'), rd('../pareto.json')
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
assert set(ROW) | {k for k in C if C[k]['optional']} == set(C), set(C) ^ set(ROW)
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
            n = q[k][p]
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

# ---------------------------------------------------------------- layouts to compare
P0 = {(x['phase'], x['long_trains'], x['layout']): x for x in PAR['points'] if x['scope'] == 'plan'}
PL = {(x['phase'], x['load'], x['unload']): x for x in PAR['arrangements_as_drawn']}
LAY = {1: [('As drawn', (), 'base', ''), ('Without the passing track at A', ('no_passing_A',), 'no WQ', 'Later beers, a third fewer laps. Phase 3 needs this track')],
       2: [('As drawn', (), 'base', ''), ('Without the siding at C', ('no_siding_C',), 'no WB', 'Same beer times as drawn. Not possible if C becomes an unloading place'),
           ('Without the siding at C and the passing track at A', ('no_siding_C', 'no_passing_A'), 'no WQ+WB', 'Cheapest, but the beer is 33 s slower and Phase 3 needs the track at A'),
           ('Without the siding at C, with the short leg TB', ('no_siding_C', 'short_leg_TB'), 'no WB plus TB', 'Long trains no longer pass the wellness room'),
           ('Without the siding at C, with the long cut-off', ('no_siding_C', 'long_shortcut'), 'no WB plus CO', 'Fastest beer to B. Long trains no longer pass the wellness room. Room not measured. High end of the range: a shelf and steel of its own'),
           ('As drawn, with the kitchen south siding', ('siding_kitchen_south',), 'base plus S2', 'No gain for the beer in this phase. Room not measured'),
           ('Loading at Creston, unloading at Nelson, both with a siding', ('siding_creston', 'siding_nelson', 'load_creston_instead'), ('Creston', 'n'), 'Fridge, lifts and unloader move there; A and B are no longer served')],
       3: [('As drawn', (), 'base', ''), ('Without the siding at C', ('no_siding_C',), 'no WB', 'Same beer times if the long trains rest in turn'),
           ('Without the siding at C and the south office siding', ('no_siding_C', 'no_office_south'), 'no WB+SS', 'The beer is 1 min slower on average'),
           ('Without the siding at C, with the kitchen south siding', ('no_siding_C', 'siding_kitchen_south'), 'no WB plus S2', 'Most full laps for the money if the long trains never rest. Room not measured'),
           ('As drawn, with the short leg TS', ('short_leg_TS',), 'base plus TS', 'Turns trains, takes most full laps away'),
           ('As drawn, with the short leg TB', ('short_leg_TB',), 'base plus TB', 'Turns trains, takes the full laps away'),
           ('Without the siding at C, with the kitchen south siding and the long cut-off', ('no_siding_C', 'siding_kitchen_south', 'long_shortcut'), 'no WB plus S2+CO', 'Many laps, all past the wellness room. Room not measured. High end of the range: a shelf and steel of its own for the cut-off'),
           ('As drawn, with the whole New track proposal', ('new_track',), 'NT', 'Many laps, all past the wellness room. Loading at Creston locked up in the simulation. High end of the range: a shelf and steel of its own for the cut-off')]}
def beer(p, key):
    if isinstance(key, tuple): x = PL[(p, *key)]; return {'one': {'no_wait_pct': x['no_wait_long_pct'], 'mean_min': x['delivery_mean_min'], 'worst_min': x['delivery_worst_min'], 'laps': None}}
    out = {}
    for t, n in (('one long train', 'one'), ('rest in turn', 'rest'), ('never rest', 'never')):
        x = P0.get((p, t, key))
        if x: out[n] = {'no_wait_pct': x['no_wait_long_pct'], 'mean_min': x['delivery_mean_min'], 'worst_min': x['delivery_worst_min'], 'laps': [v for v in x['full_laps_per_hour'].values() if v is not None]}
    return out
COMP = {}; OWN = {'long_shortcut': 'long_shortcut_own', 'new_track': 'new_track_own'}
for p, L in LAY.items():
    COMP[p] = []; b0 = tot(book((), p))
    for name, o, key, note in L:
        t = tot(book(o, p)); old = PL[(p, *key)]['price'] if isinstance(key, tuple) else next(v['price'] for (a, _, k), v in P0.items() if a == p and k == key)
        COMP[p].append({'layout': name, 'options': list(o), **t, 'difference_total': [a - b for a, b in zip(t['total'], b0['total'])], 'difference_to_spend': [a - b for a, b in zip(t['to_spend'], b0['to_spend'])], 'old_price': old, 'beer': beer(p, key), 'note': note})
        if set(o) & set(OWN): x = tot(book([OWN.get(i, i) for i in o], p)); COMP[p][-1].update(own_shelf_to_spend=x['to_spend'][1], own_shelf_difference=x['to_spend'][1] - b0['to_spend'][1])
def choice(p, name, note, **k):
    e = k.pop('add_cost', [0] * 3); t = tot(book((), p, **k)); b = tot(book((), p)); to = [a + c for a, c in zip(t['to_spend'], e)]
    return {'phase': p, 'choice': name, 'total': [a + c for a, c in zip(t['total'], e)], 'acquired': t['acquired'], 'to_spend': to, 'difference_to_spend': [a - c for a, c in zip(to, b['to_spend'])], 'note': note}
CH = [choice(1, 'Controllers only for the 2 turnouts in use', 'Four controllers move to Phase 2, the total for all phases stays', extra=later([(1, 2)])),
      choice(2, 'Controllers only for the 8 turnouts in use', 'Four controllers move to Phase 3, the total for all phases stays', extra=later([(1, 2), (2, 3)]))]
CH += [choice(p, 'Every shelf on wall brackets, no steel and no hangers', 'The lowest limit, not a plan: it needs a wall with backing beside every metre of track', extra=brackets(p), add_cost=bracket_cost(p)) for p in PH]
def buy(kit): return [sum(n * price[i][0][l] * f[l] for k, n in kit.items() for i, f in flat(C[k]['made'] if k != 'controller_set' else [['ctl_rest', [1] * 3], ['ctl_est', [1] * 3]])) for l in range(3)]
KIT1 = {'controller_set': 4, 'hut_extra_set': 4, 'turnout_link': 4, 'hut_box': 4, 'signal_mast': 12, 'supply_12v': 2, 'fuse_2a': 4, 'tap_supply_side': 8, 'detector': 2}
KIT2 = {**KIT1, 'command_station': 2, 'computer_set': 1, 'computer_small_parts': 1, 'can_gateway': 1, 'usb_isolator': 4}
NT = ('4 turnouts, about 10 m (33 ft) of track, 4 detectors, 4 servos, 8 switches and 12 readers stay on it. It has no controllers and no power of its own',
      'As above, and 4 controllers with boxes and signals, two 12 V supplies and 2 more detectors for the table. It has no command station and no computer of its own',
      'As above, and two command stations, a computer, a network adapter and 4 isolators for the table. The table works while Phase 1 is constructed')
CH.append(choice(1, 'The test table stays, without power', NT[0], table_stays=True))
CH.append(choice(1, 'One turnout and 3.5 m (12 ft) of the lounge triangle wait for Phase 2', 'Trains cannot turn in Phase 1. The total for all phases stays', extra=triangle()))
CH.append(choice(3, 'The test table stays, without power', 'The same parts, bought again over the three phases', table_stays=True))
CH += [choice(p, 'The test table stays, ' + n, w, table_stays=True, add_cost=buy(k)) for p in (1, 3) for n, w, k in (('with controllers of its own', NT[1], KIT1), ('with everything of its own', NT[2], KIT2))]
for i, n in ((0, 'As drawn, controllers only for the 2 turnouts in use'), (5, 'As drawn, the test table stays, without power'), (6, 'As drawn, 3.5 m (12 ft) of the lounge triangle waits for Phase 2')):
    x = CH[i]; COMP[1].append({'layout': n, 'options': [], 'total': x['total'], 'acquired': x['acquired'], 'to_spend': x['to_spend'], 'difference_total': [0, x['total'][1] - COMP[1][0]['total'][1], 0], 'difference_to_spend': x['difference_to_spend'], 'old_price': None, 'beer': COMP[1][0]['beer'] if i != 6 else {}, 'note': x['note']})

# ---------------------------------------------------------------- pieces and places, one by one
def piece(o, scale=1):
    """price of one option by itself, at the prices to buy, nothing taken off"""
    L = []
    for k, ch in OPT[o]['change'].items():
        c = C[k]
        if c['optional'] is None: continue
        n = [sum(t3(v)[l] for v in ch.values()) * scale for l in range(3)]; pr = {KN: [0] * 3, ES: [0] * 3}
        for i, f in flat(c['made']):
            for l in range(3): pr[price[i][1]][l] += price[i][0][l] * f[l]
        L.append({'component': k, 'group': c['group'], 'name': c['name'], 'unit': c['unit'], 'quantity': n, 'unit_price': [pr[KN][l] + pr[ES][l] for l in range(3)], 'known': n[1] * pr[KN][1], 'estimate': n[1] * pr[ES][1],
                  'money': [n[l] * (pr[KN][l] + pr[ES][l]) for l in range(3)], 'optional': c['optional']})
    return L
def psum(L, opt=False): return [sum(x['money'][l] for x in L if x['optional'] == opt) for l in range(3)]
OP = {'no_passing_A': ('passing_A', 'Passing track at A', 1), 'no_siding_C': ('double_C', 'Siding at C', 1), 'no_office_north': ('office_north', 'North office siding', 1), 'no_office_south': ('office_south', 'South office siding', 1),
      'siding_creston': ('siding_creston', 'Creston siding', 0), 'siding_nelson': ('siding_nelson', 'Nelson siding', 0), 'siding_kitchen_south': ('siding_kitchen_south', 'Kitchen south siding', 0), 'long_shortcut': (None, 'Long cut-off past the wellness room, on a wider shelf', 0), 'long_shortcut_own': (None, 'Long cut-off, on a shelf and steel of its own', 0),
      'short_leg_TB': (None, 'Short leg TB beside the wellness room', 0), 'short_leg_TS': (None, 'Short leg TS at the arrival', 0), 'new_track': (None, 'Whole New track proposal, wider shelf', 0), 'new_track_own': (None, 'Whole New track proposal, own shelf for the cut-off', 0),
      'unload_C': (None, 'Unloading place C', 0), 'unload_Nelson': (None, 'Unloading place Nelson', 0), 'unload_D_out': (None, 'Unloading place D', 1), 'load_creston_extra': (None, 'Second loading place at Creston, with fridge and lift', 0), 'load_creston_instead': (None, 'Loading at Creston in place of A, longer cables only', 0)}
OLDP = {'long_shortcut': 1070, 'long_shortcut_own': 1070, 'new_track_own': 3240, 'short_leg_TB': 910, 'short_leg_TS': 890, 'new_track': 3240, 'unload_C': 270, 'unload_Nelson': 270, 'unload_D_out': 270, 'load_creston_extra': 150, 'load_creston_instead': 0}
PIECE = []
b3 = tot(BASE)
for o, (key, name, inside) in OP.items():
    L = piece(o, -1 if inside else 1); t = tot(book((o,))); s = -1 if inside else 1
    PIECE.append({'option': o, 'piece': name, 'in_layout_as_drawn': bool(inside), 'first_phase': OPT[o]['first_phase'], 'track_m': abs(round(sum(OPT[o]['track_m'].values()), 2)) if OPT[o]['track_m'] else 0, 'price': psum(L), 'for_looks': psum(L, True)[1],
                  'known': sum(x['known'] for x in L if not x['optional']), 'old_price': OLD['pieces'][key]['total']['mid'] if key else OLDP[o], 'effect_on_money_to_spend_all_phases': s * (t['to_spend'][1] - b3['to_spend'][1])})

# ---------------------------------------------------------------- one siding item by item
CAT = [('Two turnouts', ['turnout'], ['turnout'], 'One listing for the type in use, in place of the mean of two others'),
       ('Two controllers, with servo, switches and lights', ['hut'], ['controller_set'], '$922.34 pays for five sets and the shared parts; it was divided by four'),
       ('Parts of the controllers in no order list', [], ['hut_extra_set', 'turnout_link'], 'Forgotten: relay, fuses, plugs, track signal inputs, link and frog wire'),
       ('Two boxes, six signal masts, one block light', ['hut_box'], ['hut_box', 'signal_mast', 'block_light', 'filament_kg'], 'The old allowance of $60 to $120 for each box also held lamps that are in the controller'),
       ('One 12 V supply for both boxes, two fuses', ['fuse'], ['supply_12v', 'fuse_2a'], 'The supply was hidden in the box allowance; it is now shown'),
       ('Track with joiners, cork, glue and feeders', ['flex'], ['flex_track_m', 'rail_joiner_metal', 'rail_joiner_insulated', 'roadbed_m', 'track_fixing_m', 'feeder_pair'], 'Only the bare track was counted. The turnouts themselves replace about 1 m (3 ft) of it'),
       ('Shelf', ['shelf'], ['shelf_widening_m'], 'Assumed: the siding lies close beside the main track on the same shelf, which gets 100 mm (4 in) wider'),
       ('Cables', ['cable'], ['cable_block', 'cable_12v', 'cable_12v_far', 'cable_tap', 'cable_control', 'cable_reader', 'cable_light', 'tap_supply_side'], 'Forgotten: the 12 V and track signal cables from the cupboard to each box'),
       ('One occupancy detector', ['detector'], ['detector'], 'With its lead and self-test wire'), ('One tag reader', ['reader'], ['reader'], 'With its cover')]
SID = {}
for o in ('no_office_north', 'no_siding_C', 'no_passing_A'):
    key, name, _ = OP[o]; L = piece(o, -1); it = {x['item']: x for x in OLD['pieces'][key]['items']}; cats = []; seen = set()
    for n, a, b, why in CAT:
        ol = [sum(it[x]['total'][l] for x in a) for l in (0, 1)]; S = [x for x in L if x['component'] in b]; seen |= {x['component'] for x in S}
        if o == 'no_passing_A' and n == 'Cables': pass
        cats.append({'what': n, 'old': sum(ol) / 2, 'new': [sum(x['money'][l] for x in S) for l in range(3)], 'known': sum(x['known'] for x in S), 'estimate': sum(x['estimate'] for x in S), 'why': why})
    assert all(x['component'] in seen or x['optional'] for x in L), [x['component'] for x in L if x['component'] not in seen]
    p = OPT[o]['first_phase']; full, wo = book((), p), book((o,), p); a, b = tot(full), tot(wo); a3, b3_ = tot(book()), tot(book((o,)))
    own = {}
    if o != 'no_office_north':
        for x in L:
            for i, f in flat(C[x['component']]['made']):
                k = SAME.get(i, i)
                if k in ('turnout', 'flex', 'servo', 'switch', 'bd20', 'reader'): own[k] = own.get(k, 0) + x['quantity'][1] * f[1]
    SID[o] = {'siding': name, 'first_phase': p, 'track_m': PIECE[list(OP).index(o)]['track_m'], 'categories': cats, 'items': L, 'price': psum(L), 'for_looks': psum(L, True)[1], 'old_price': OLD['pieces'][key]['total'],
              'known': sum(x['known'] for x in L if not x['optional']), 'saved_in_its_phase': {'total': a['total'][1] - b['total'][1], 'to_spend': a['to_spend'][1] - b['to_spend'][1]}, 'saved_in_all_phases': {'to_spend': a3['to_spend'][1] - b3_['to_spend'][1]}}

# ---------------------------------------------------------------- bridge from the report to the book, all by what is still to buy
REP = {'paid': (4920, 0, 0), 'track': (0, 625, 705), 'huts': (2670, 2145, 1685), 'rolling': (0, 865, 2300), 'lift': (270, 0, 270), 'protect': (95, 30, 20), 'label': (200, 0, 0), 'allow': (1365, 1050, 1095)}
RN = {'paid': ('Paid so far', 'The report rounds $4,921.50'), 'track': ('Track and turnouts', 'Joiners, cork, glue and feeders were not counted; more track on the map in Phase 3'),
      'huts': ('Controllers, computer, detectors, readers', 'Lower: $72 less for each controller, no third command station. Higher: box parts forgotten, computer small parts, lift place controllers'),
      'rolling': ('Trains', 'Exact passenger car models: 3 cars at recorded prices, 13 estimated'), 'lift': ('Wall lift and unloader', 'Small parts without a price in the list, and a cart for the second lift'),
      'protect': ('Electrical protection and fuses', 'Three protected outlets in place of the older allowance'), 'label': ('Wheel resistors and label maker', 'Tape and the embossed tape tool added; no spare metal wheels'),
      'allow': ('Shelf board, cables, boxes, 12 V supplies, stop buttons, loading lift, filament', 'Fire-retardant shelf board, cable lengths to every box, one supply for each two boxes, a priced loading lift, filament by weight'),
      'x_hatch': ('Wall openings and motorized hatches', 'The report leaves them out and says so'), 'x_lift': ('Fridge, 24 V supplies, machine controls, catch trays', 'The report leaves them out and says so'),
      'n_support': ('Steel rails, hung supports, shelf joints', 'Not in the report. Its $7 to $12 per metre pays for the board only'), 'n_site': ('Concrete scan, drill hire, ceiling test, new 120 V outlets', 'Not in the report'),
      'n_safety': ('Safety relays, brakes, guards, barrier arms, beams, motors', 'Not in the report'), 'n_cupboard': ('Control enclosure and outlet strips', 'Not in the report'), 'n_tools': ('Tools and test aids', 'Not in the report')}
BR = []
for r, (n, why) in RN.items():
    new = [PAID if r == 'paid' and p == 1 else 0 if r == 'paid' else tot(BASE, f=lambda x: x['row'] == r and x['phase'] == p)['to_spend'][1] for p in PH]
    BR.append({'row': r, 'name': n, 'report': list(REP.get(r, (0, 0, 0))), 'book': new, 'why': why, 'scope': 'in the report' if r in REP else 'left out and named by the report' if r[0] == 'x' else 'not in the report'})

# ---------------------------------------------------------------- phases and checks
PHT = {p: tot(BASE, f=lambda x: x['phase'] == p) for p in PH}; CUM = {p: tot(BASE, f=lambda x: x['phase'] <= p) for p in PH}
LOOK = {p: tot(BASE, True, lambda x: x['phase'] == p)['total'] for p in PH}
GR = []
for g in dict.fromkeys(x['group'] for x in BASE): GR.append({'group': g, **{f'phase_{p}': tot(BASE, f=lambda x: x['group'] == g and x['phase'] == p)['total'][1] for p in PH}, 'acquired': tot(BASE, f=lambda x: x['group'] == g)['acquired'], 'to_spend': tot(BASE, f=lambda x: x['group'] == g)['to_spend']})
check = {}
check['paid money: used + spare + not counted'] = (round(used + spare + sum(u['paid'] for u in UNM), 2), PAID)
check['sum of phases = all phases'] = (round(sum(PHT[p]['total'][1] for p in PH), 2), round(tot(BASE)['total'][1], 2))
check['report rows add up'] = (sum(sum(v) for v in REP.values()), 20310)
check['bridge = paid + still to spend'] = (round(sum(sum(b['book']) for b in BR), 2), round(PAID + tot(BASE)['to_spend'][1], 2))
check['one controller set'] = (round(sv + 2 * sw + price['ctl_rest'][0][1] + price['ctl_est'][0][1], 2), 193.69)
check['no bought part used twice'] = (max(sum(x['acquired_quantity'] for x in BASE if (i in x['acquired_lines'])) for i in ['CMP-3']), 2)
check['Phase 2 row of the comparison = drawn layout'] = (round(COMP[2][0]['total'][1], 2), round(CUM[2]['total'][1], 2))
for k, (a, b) in check.items(): assert abs(a - b) < .02, (k, a, b)
left_over = []
for i, L in POOL.items():
    n = sum(x['acquired_quantity'] for x in BASE if x['pool'] == i)
    if matched[i] - n > .01 and sum(x['unit'] for x in L): left_over.append({'part': IT[i]['name'] if i in IT else i, 'number': round(matched[i] - n, 2), 'paid': round(L[-1]['unit'] * (matched[i] - n), 2)})
assert abs(sum(x['paid'] for x in left_over) - spare) < .05, (left_over, spare)

r2 = lambda v: [round(x, 2) for x in v] if isinstance(v, (list, tuple)) else round(v, 2) if isinstance(v, float) else {k: r2(x) for k, x in v.items()} if isinstance(v, dict) else v
clean = lambda o: {k: clean(v) for k, v in o.items()} if isinstance(o, dict) else [clean(v) for v in o] if isinstance(o, list) else round(o, 2) if isinstance(o, float) else o
SRC = {k: ('KITT-coordination/review, notes on the lifts and orders' if k == 'NOTES' else v) for k, v in U['sources'].items()}
out = {'title': 'KITT cost book', 'currency': 'CAD', 'as_of': A['as_of'], 'made_by': 'build_cost_book.py', 'levels': ['low', 'middle', 'high'],
       'classes': {'ACQUIRED': 'Paid for and in hand or ordered, with proof in the records. Counted at what was paid. An approval to buy is not a purchase.', KN: 'Still to buy, price read or quoted in the project records.', ES: 'Still to buy, no price in the records: low, middle and high figure from general knowledge.'},
       'not_included': ['tax and shipping of what is still to buy (allow 5 to 12 % for tax)', 'labour, except where a line is marked as contractor work', 'spare parts and contingency', 'the test table expansion', 'parts for looks only, which are listed apart'],
       'phases_as_drawn': {str(p): {'added': PHT[p], 'with_earlier_phases': CUM[p], 'parts_for_looks_only': LOOK[p]} for p in PH}, 'groups': GR, 'lines': list(apart(BASE)),
       'paid': {'total': PAID, 'counted_for_the_layout': used, 'spare_parts': spare, 'left_over': left_over, 'not_counted': UNM}, 'layouts': {str(p): v for p, v in COMP.items()}, 'choices': CH, 'pieces': PIECE, 'sidings': SID,
       'report_bridge': BR, 'corrections_in_this_step': CORR, 'checks': {k: list(v) for k, v in check.items()}, 'sources': SRC}
json.dump(clean(out), io.open(D + 'cost-book.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- csv
def wcsv(f, head, rs):
    with io.open(D + f, 'w', encoding='utf-8-sig', newline='') as h: w = csv.writer(h); w.writerow(head); w.writerows(rs)
g = lambda x: f'{x:.2f}'.rstrip('0').rstrip('.') if isinstance(x, float) else x
def cls(x): return 'IN HAND, NO PAYMENT ON RECORD' if x['in_hand_no_payment'] else 'ACQUIRED' if x['to_buy_quantity'][1] == 0 and x['acquired_quantity'] else x['class_of_price']
wcsv('cost-book.csv', ['phase', 'group', 'component', 'unit', 'quantity', 'class', 'acquired quantity', 'acquired money (CAD)', 'acquired state', 'left to buy', 'unit price low', 'unit price middle', 'unit price high', 'class of the unit price', 'left to buy low (CAD)', 'left to buy middle (CAD)', 'left to buy high (CAD)', 'total middle (CAD)', 'in the total', 'contractor work', 'source', 'note'],
     [[x['phase'], x['group'], x['name'], x['unit'], g(float(x['quantity'][1])), cls(x), g(float(x['acquired_quantity'])), g(x['acquired_money'][1]), x['acquired_state'], g(float(x['to_buy_quantity'][1])), *(g(float(v)) for v in x['unit_price']), x['class_of_price'], *(g(float(v)) for v in x['to_buy_money']), g(x['acquired_money'][1] + x['to_buy_money'][1]), 'no, for looks only' if x['optional'] else 'yes', 'yes' if x['contractor'] else '', x['source'], x['note']] for x in apart(BASE)])
wcsv('cost-book-layouts.csv', ['phase', 'layout', 'total low', 'total middle', 'total high', 'already acquired', 'still to spend low', 'still to spend middle', 'still to spend high', 'difference to drawn, still to spend', 'old price', 'beers not held % (one train or resting in turn)', 'mean delivery min', 'worst delivery min', 'full laps per hour', 'never rest: not held %', 'never rest: mean min', 'never rest: full laps', 'note'],
     [[p, x['layout'], *(round(v) for v in x['total']), round(x['acquired']), *(round(v) for v in x['to_spend']), round(x['difference_to_spend'][1]), x['old_price'] or '', *(lambda b: (b['no_wait_pct'], b['mean_min'], b['worst_min'], ' / '.join(map(str, b['laps'])) if b['laps'] else '') if b else ('', '', '', ''))(x['beer'].get('one') or x['beer'].get('rest')), *(lambda b: (b['no_wait_pct'], b['mean_min'], ' / '.join(map(str, b['laps']))) if b else ('', '', ''))(x['beer'].get('never')), x['note']] for p, L in COMP.items() for x in L])
wcsv('cost-book-pieces.csv', ['piece', 'in the layout as drawn', 'first phase', 'track m', 'price low', 'price middle', 'price high', 'share with a known price', 'old price', 'for looks only', 'change of the money to spend, all phases'],
     [[x['piece'], 'yes' if x['in_layout_as_drawn'] else 'no', x['first_phase'], x['track_m'], *(round(v) for v in x['price']), f"{x['known'] / x['price'][1]:.0%}" if x['price'][1] else '', round(x['old_price']), round(x['for_looks']), round(x['effect_on_money_to_spend_all_phases'])] for x in PIECE])
wcsv('cost-book-sidings.csv', ['siding', 'component', 'quantity', 'unit', 'unit price middle', 'low', 'middle', 'high', 'known price part', 'estimate part', 'in the price'],
     [[s['siding'], x['name'], g(float(x['quantity'][1])), x['unit'], g(float(x['unit_price'][1])), *(g(float(v)) for v in x['money']), g(float(x['known'])), g(float(x['estimate'])), 'no, for looks only' if x['optional'] else 'yes'] for s in SID.values() for x in s['items']])

wcsv('cost-book-options.csv', ['piece', 'in the layout as drawn', 'group', 'component', 'quantity', 'unit', 'unit price middle', 'low', 'middle', 'high', 'known price part', 'estimate part', 'in the price'],
     [[OP[o][1], 'yes' if OP[o][2] else 'no', x['group'], x['name'], g(float(x['quantity'][1])), x['unit'], g(float(x['unit_price'][1])), *(g(float(v)) for v in x['money']), g(float(x['known'])), g(float(x['estimate'])), 'no, for looks only' if x['optional'] else 'yes'] for o in OP for x in piece(o, -1 if OP[o][2] else 1)])

# ---------------------------------------------------------------- page
r10 = lambda v: f'${round(v / 10) * 10:,.0f}' if v >= 0 else f'−${round(-v / 10) * 10:,.0f}'
sg = lambda v: 'same' if abs(v) < 5 else ('+' if v > 0 else '') + r10(v)
rng = lambda v: f'{r10(v[0])} to {r10(v[2])}'
d0 = lambda v: f'${v:,.0f}' if v >= 0 else f'−${-v:,.0f}'
pc = lambda v: f'{v:.1f} %' if v > 97 and abs(v - 97.5) < .01 else f'{int(v + .5)} %'
share = lambda v: f'{v * 100:.0f} %'
o = []; P = o.append
def T(head, rs, al=None): P('| ' + ' | '.join(head) + ' |'); P('|' + '|'.join(['---'] + ['---:' if (al or 'r' * 99)[i] == 'r' else '---' for i in range(len(head) - 1)]) + '|'); [P('| ' + ' | '.join(str(c) for c in r) + ' |') for r in rs]; P('')
full = tot(BASE); sn, sc, sa = SID['no_office_north'], SID['no_siding_C'], SID['no_passing_A']
like = [sum(b['book'][i] for b in BR if b['scope'] == 'in the report') for i in range(3)]; named = [sum(b['book'][i] for b in BR if b['row'][0] == 'x') for i in range(3)]; miss = [sum(b['book'][i] for b in BR if b['row'][0] == 'n') for i in range(3)]
sup = sum(x['total'][1] for x in [tot(BASE, f=lambda x: x['row'] == 'n_support')])
P('# KITT cost book\n')
P(f"**The layout as drawn costs about {r10(full['total'][1])} for all three phases ({rng(full['total'])}). {r10(full['acquired'])} of it is already acquired, {r10(full['to_spend'][1])} is still to spend.** The report's $20,310 leaves out large parts of the build; section 6 shows each one.\n")
_s = [c['new'][1] for c in sn['categories']]
P(f"**A siding does cost close to $1,000: {r10(sc['price'][1])} at C and {r10(sn['price'][1])} at the north office.** One counting mistake made each siding $144 too high. Parts that were forgotten take much or all of that back.\n")
P(f"- North office siding, {r10(sn['price'][1])}: two complete turnouts {r10(sum(_s[:5]))}, cables {r10(_s[7])}, track {r10(_s[5])}, wider shelf {r10(_s[6])}, detector and tag reader {r10(_s[8] + _s[9])}.\n- Leaving out the siding at C saves {r10(-COMP[3][1]['difference_to_spend'][1])} and costs the beer nothing measurable, if the long trains may rest in turn.\n- The big money is elsewhere: shelves and supports {r10(next(x for x in GR if x['group'].startswith('Shelves'))['to_spend'][1])}, almost all estimate.\n")
P('- Canadian dollars, state of 25 December 2026.\n- Before tax and shipping for what is still to buy. No labour, no spares, no contingency, no expansion of the test table.\n- No seller was looked up. Nothing on site is measured.\n- Low to high adds every low figure and every high figure, so the real total will very likely lie well inside.\n')
P('Three classes, never mixed:\n')
P('- **Acquired:** paid for and in hand or ordered, with proof in the records. Counted at what was paid. An approval to buy is not a purchase.\n- **Known price:** still to buy, price read or quoted in the records. Some are web listings that nobody confirmed with the seller (turnouts, flex track), and where the records hold two prices the middle is their mean (motors, GFCI devices, label maker, box cars). Low and high show it.\n- **Estimate:** still to buy, no price in the records. Low, middle and high figure from general knowledge.\n')
P('## 1. Each phase, as drawn\n')
T(['', 'Added by Phase 1', 'Added by Phase 2', 'Added by Phase 3', 'All phases'], [[n, *(f(PHT[p]) for p in PH), f(full)] for n, f in (('**Total, middle**', lambda t: f"**{r10(t['total'][1])}**"), ('Low to high', lambda t: rng(t['total'])), ('Already acquired', lambda t: r10(t['acquired'])), ('**Still to spend, middle**', lambda t: f"**{r10(t['to_spend'][1])}**"), ('of that, known price', lambda t: r10(t['known'])), ('of that, estimate', lambda t: r10(t['estimate'])))])
T(['Group', 'Phase 1', 'Phase 2', 'Phase 3', 'Already acquired', 'Still to spend', 'Low to high, still to spend'], [[x['group'].split(' (')[0], *(r10(x[f'phase_{p}']) for p in PH), r10(x['acquired']), r10(x['to_spend'][1]), rng(x['to_spend'])] for x in GR if x['to_spend'][2] or x['acquired']])
P(f"- Parts for looks only are not in any total: clocks, street lamps, light panel. Together {r10(sum(LOOK[p][1] for p in PH))} for all phases.\n- About {share(full['estimate'] / full['to_spend'][1])} of what is still to spend is an estimate.\n- Shelves, supports and their site work are the largest open choice. See the wall brackets in section 3.\n")
P('## 2. Layout comparison\n')
P('- Totals include the earlier phases.\n- Beer figures are simulated (`../result.md`): loading at A, unloading at B, and at D from Phase 3.\n- **Not held** = share of beers that did not wait behind a long train. **Full lap** = through the wellness room, FREIGHT-01 / PASS-01 per hour.\n- The difference between two layouts is much surer than their totals.\n')
dif = lambda x: sg(x['difference_to_spend'][1]) + (f" to {sg(x['own_shelf_difference'])}" if 'own_shelf_difference' in x else '')
def bf(b): return [pc(b['no_wait_pct']), f"{b['mean_min']:.1f} / {b['worst_min']:.1f} min", ' / '.join(f'{x:.1f}' for x in b['laps']) if b['laps'] else 'not in the study'] if b else ['not run'] * 3
for p in PH:
    P(f'### Phase {p}\n'); h = ['Layout', 'Total', 'Already acquired', 'Still to spend', 'Against drawn, to spend']
    if p < 3: T(h + ['Not held', 'Beer, mean / worst', 'Full laps', 'Note'], [[('**' + x['layout'] + '**') if i == 0 else x['layout'], r10(x['total'][1]), r10(x['acquired']), r10(x['to_spend'][1]), 'drawn' if i == 0 else dif(x), *bf(x['beer'].get('one')), x['note']] for i, x in enumerate(COMP[p])], 'rrrrrrrl')
    else:
        T(h + ['Rest in turn: not held', 'Beer, mean / worst', 'Full laps', 'Never rest: not held', 'Beer, mean / worst', 'Full laps'], [[('**' + x['layout'] + '**') if i == 0 else x['layout'], r10(x['total'][1]), r10(x['acquired']), r10(x['to_spend'][1]), 'drawn' if i == 0 else dif(x), *bf(x['beer'].get('rest')), *bf(x['beer'].get('never'))] for i, x in enumerate(COMP[p])])
        for x in COMP[p][1:]: P(f"- {x['layout']}: {x['note'][0].lower() if not x['note'].startswith(('The ', 'Same', 'Most', 'Many', 'Turns')) else x['note'][0].lower()}{x['note'][1:]}.")
        P('')
    P(f"- Low to high for the layout as drawn: {rng(COMP[p][0]['total'])}. All options move with it.")
    if p == 1: P('- **Newer than this table:** Phase 1 now runs the freight train without a break, against the beer train. Simulated with 30 s stops, 72 to 80 % of the beers are not held, at about 17 laps an hour. The options were not simulated that way. The table compares them on the older footing, all trains the same way round.')
    if p == 1: P('- As drawn the passing track is too short for its lift place: 2.00 m (79 in) of track that can be switched off is needed, 1.16 m (46 in) is drawn. Each metre more of siding costs only about $30 in track and shelf; the room is the question. It is the only loading place of this phase.')
    if p == 1: P(f"- Leaving out the passing track at A frees two bought turnouts and some track. They wait for Phase 2, so only {r10(-COMP[1][1]['difference_to_spend'][1])} is saved now.")
    if p == 2: P('- The last row is priced with the machines moved, not doubled.\n- The long cut-off: the low figure is a wider shelf, the high one a shelf and steel of its own. Only a measurement on site can settle it.')
    if p == 3: P('- Both office sidings left out: not listed, because half of the direction mixes cannot run then.')
    P('')
P('**What this says about the choice:**\n')
c2, c3 = COMP[2], COMP[3]
P(f"- **Leave out the siding at C** if the long trains may rest in turn: {r10(-c3[1]['difference_to_spend'][1])} less to spend, no measurable loss for the beer. **Condition: C does not become an unloading place.** Unloading at C needs that siding as its bypass, and about 2.9 m (9 ft 6 in) between its turnouts, where 1.2 m (4 ft) is drawn.\n- **Keep the passing track at A and both office sidings.** Over all places and directions in Phase 3 they save the average beer 79 s (A), 90 s (north) and 34 s (south).\n- If the long trains must never rest, the siding at C or the kitchen south siding is needed.\n- The choice of sidings moves the total by about 2 % for each siding. The support method moves it far more.\n")
P('## 3. Other choices that change the price\n')
P('Some are in the Phase 1 table above too.\n')
CHS = sorted(CH, key=lambda x: ('test table' in x['choice'], 'brackets' in x['choice'], x['phase'] if 'test table' in x['choice'] else 0))
T(['Choice', 'Phases', 'Still to spend', 'Against drawn', 'Note'], [[x['choice'], f"1 to {x['phase']}" if x['phase'] > 1 else '1', r10(x['to_spend'][1]), sg(x['difference_to_spend'][1]), x['note']] for x in CHS], 'lrrl')
P('- None of these choices was simulated by itself. Controllers and the test table do not change the track that the trains use, so the Phase 1 table shows the beer times of the layout as drawn.\n- Every other table here takes the test table apart for Phase 1, as the report does. The buying list keeps it.\n- A table with everything of its own still shares the storage drive and the screen.\n')
P('**One controller for both turnouts of a siding**, by the study in `../one-mega/one-mega.md` (estimates):\n')
T(['Where', 'Against one controller each', 'Works'], [['Passing track at A, 2.1 m (7 ft)', 'saves about $100', 'after a bench test'], ['Siding at C, 2.9 m (10 ft)', 'saves about $70', 'after a bench test'], ['Office sidings, about 8 m (26 ft)', 'costs about $60 to $80 more', 'no, not without extra parts'], ['The two pairs of turnouts side by side at C', 'saves about $240 for both', 'after a bench test; the pairs exist only with the siding at C']], 'rl')
P('- It gives up a safety rule: two confirmations from two controllers. The study advises to keep one controller for each turnout. It is not used in any total here.\n')
P('## 4. Each piece and each place by itself\n')
P('Price to buy, nothing taken off for parts in hand. Every part of every piece: `cost-book-options.csv`.\n')
T(['Piece', 'In the layout as drawn', 'From phase', 'Track', 'Price', 'Low to high', 'Known price', 'Before'], [[x['piece'], 'yes' if x['in_layout_as_drawn'] else 'no', x['first_phase'], f"{x['track_m']:.1f} m ({x['track_m'] / .3048:.0f} ft)" if x['track_m'] else 'none', r10(x['price'][1]), rng(x['price']), share(x['known'] / x['price'][1]), r10(x['old_price'])] for x in PIECE], 'lrrrrrr')
P('- A place for loading or unloading costs far more than before, because its controls, locks, brake, guards and stop buttons were not in the old price.\n- The two short legs bring their own shelf and steel; the sidings only widen a shelf.\n- Unloading at C also needs the siding at C, which is a line of its own here.\n')
P('## 5. One siding item by item\n')
P('**The two turnouts with their controllers are the price, not the track.** The north office siding is almost four times as long as the track at A and costs about a third more.\n')
for s in (sn, sc, sa):
    P(f"### {s['siding']}, {s['track_m']:.1f} m ({s['track_m'] / .3048:.0f} ft), Phase {s['first_phase']}\n")
    T(['What', 'Before', 'Now', 'of that, known price', 'of that, estimate', 'Difference', 'Why'], [[c['what'], d0(c['old']) if c['old'] else 'none', d0(c['new'][1]), d0(c['known']), d0(c['estimate']), ('+' if c['new'][1] - c['old'] >= .5 else '') + d0(c['new'][1] - c['old']), c['why']] for c in s['categories']] + [['**Total**', f"**{d0(s['old_price']['mid'])}**", f"**{d0(s['price'][1])}**", d0(s['known']), d0(s['price'][1] - s['known']), f"**{'+' if s['price'][1] > s['old_price']['mid'] else ''}{d0(s['price'][1] - s['old_price']['mid'])}**", f"now {rng(s['price'])}, before {r10(s['old_price']['low'])} to {r10(s['old_price']['high'])}"]], 'rrrrrl')
apaid = [('2 turnouts', 2 * sum(x['qty'] * x['unit'] for x in POOL['turnout']) / 6), ('about 1.2 m (4 ft) of track', 1.2 * POOL['flex'][1]['unit']), ('2 servos and 4 switches', 2 * sv + 4 * m('switch')), ('1 detector', POOL['bd20'][0]['unit']), ('1 tag reader', POOL['reader'][0]['unit'])]
P(f"**Already paid at A:** " + ', '.join(f'{a} ({d0(b)})' for a, b in apaid) + f", together about {d0(sum(b for _, b in apaid))} at what was paid. Without the siding these parts go to the next use.\n")
P(f"- Nothing for the north office siding is already paid. At C only the tag reader is: the 8 servos and 16 switches in hand are all used in Phase 1, by the turnouts and the barrier arms.\n- Clocks and street lamps for looks would add {d0(sn['for_looks'])} to each siding.\n- One controller for both turnouts: see section 3. It does not help an office siding.\n- **The shelf is the weak point of these sums.** They assume the siding close beside the main track. The map draws the office sidings 0.50 m (20 in) away. Built like that, the shelf of one would cost about {r10(sn['categories'][6]['new'][1] * 5)} instead of {r10(sn['categories'][6]['new'][1])}.\n- **No supports are in a siding price.** The Phase 3 hangers are double ones, $935 dearer in all than single ones. If only the two office sidings make that necessary, each of them carries up to $470 more. The supports draft does not say.\n- **Too short as drawn:** at A 1.16 m (46 in) for 2.00 m (79 in) of track that can be switched off, at C 1.2 m (4 ft) for about 2.9 m (9 ft 6 in) if C becomes an unloading place.\n")
P('Every single part of the three sidings, with its unit price: `cost-book-sidings.csv`.\n')
P('## 6. Why the totals differ from the report\n')
P('Middle figures. "Book" is everything paid so far plus what is still to buy, so the two can be compared.\n')
rw = []
cum = lambda v: [v[0], v[0] + v[1], sum(v)]
for b in BR: rw.append([b['name'], *(f"{d0(b['report'][i]) if b['report'][i] else 'none'} → {r10(b['book'][i]) if b['book'][i] else 'none'}" if b['report'][i] or b['book'][i] else '' for i in range(3)), sg(sum(b['book']) - sum(b['report'])), b['why']])
T(['Line: report → book', 'Phase 1', 'Phase 2', 'Phase 3', 'Difference, all phases', 'Why'], rw, 'rrrrl')
cr = cum([sum(v[i] for v in REP.values()) for i in range(3)]); cl, cn, cm = cum(like), cum(named), cum(miss); al = [a + b + c for a, b, c in zip(cl, cn, cm)]
T(['With the earlier phases', 'Phase 1', 'Phases 1 and 2', 'All phases'], [['Report', *map(r10, cr)], ['Book, same lines as the report', *map(r10, cl)], ['Added: the report names it as left out', *map(r10, cn)], ['Added: missing in the report', *map(r10, cm)], ['**Book, everything**', *(f'**{r10(x)}**' for x in al)]])
P(f"- For the same lines the report is {r10(cl[2] - cr[2])} too low over all phases. Its method holds; cables, 12 V supplies, box parts and the passenger cars were too low.\n- The larger part of the gap is work the report leaves out.\n- \"Book, everything\" is {r10(al[2] - full['total'][1])} above the total in section 1, because it also holds money paid for things that are not in the layout (section 7).\n")
P('## 7. What is already acquired\n')
P(f"**${PAID:,.2f} is paid or on firm order. ${used:,.0f} of it is counted for parts of the layout as drawn.**\n")
byk = {k: sum(u['paid'] for u in UNM if u['kind'] == k) for k in KIND}
T(['', 'Amount'], [['Counted for the layout as drawn', d0(used)]] + [[KIND[k], d0(v + (spare if k == 'spare' else 0))] for k, v in byk.items()] + [['**Paid in all**', f'**{d0(PAID)}**']])
P('Parts counted as acquired, in the phase that needs them first:\n')
acq = [x for x in BASE if x['acquired_quantity']]; inh = [x for x in BASE if x['in_hand_no_payment']]
T(['Phase', 'Part', 'Acquired', 'Needed in this phase', 'Paid', 'State'], [[x['phase'], x['name'], f"{x['acquired_quantity']:g}{' m' if x['unit'] == 'm' else ''}", f"{x['quantity'][1]:g}{' m' if x['unit'] == 'm' else ''}", d0(x['acquired_money'][1]), x['acquired_state']] for x in acq], 'lrrrl')
P('In hand by the inventory or by report, but no payment on record. Counted neither as acquired nor as money to spend: ' + ', '.join(x['name'][0].lower() + x['name'][1:] for x in inh) + '.\n')
P('Paid, but not counted for a part:\n')
T(['What', 'Paid', 'Why'], [[u['what'], d0(u['paid']), u['why']] for u in UNM], 'rl')
ordd = sum(x['acquired_money'][1] for x in BASE if 'ordered' in x['acquired_state']); mb = sum(x['to_buy_money'][1] for x in BASE if x['component'] == 'machine_board'); mo = sum(x['to_buy_money'][1] for x in BASE if x['component'] == 'motor'); ll = sum(x['to_buy_money'][1] for x in BASE if x['component'] == 'loading_lift')
P(f"- **Still to spend may be lower.** Reported in hand or ordered, but without a payment on record, so counted as still to buy: control boards for the machines ({r10(mb)}), motors ({r10(mo)}), the loading lift ({r10(ll)}), and three more occupancy detectors that were released for purchase ($72).\n- **Not final:** the US order for the command stations and isolators is before shipping, duty and tax. $" + f"{ordd:,.0f} of the acquired money is ordered and not delivered.\n- **BEER-01's locomotive** is counted as acquired, but has not been tested since the fault.\n- The two decoders share their invoice line with a rerailer and figures; the line cannot be split.\n- Where one invoice held several things, it was shared in proportion to today's prices.\n- **No turnout controller, computer, fridge, 12 V or 24 V supply is acquired.** They are approved at most.\n- The motor shield in hand is counted for Phase 3. Its type must be read on the part; if it is another one, add $58.\n")
P('## 8. Every component\n')
P('- Middle figures. Low and high, class and source of every line: `cost-book.csv` and `cost-book.json`.\n- Acquired, known and estimated money never share a line: a part with several kinds has several lines.\n- E = estimate, K = known price, A = acquired. H = in hand, but no payment on record, so counted neither as acquired nor as money to spend (high figure: it must be bought again). C = work by a contractor.\n')
for p in PH:
    P(f'### Phase {p}, added parts\n'); gp = None; rs = []
    for x in [x for x in apart(BASE) if x['phase'] == p and (x['quantity'][1] or x['to_buy_quantity'][2]) and x['component'] != 'anchor']:
        if x['group'] != gp: gp = x['group']; rs.append([f"**{gp.split(' (')[0]}**"] + [''] * 6)
        kc = 'K' if x['class_of_price'] == KN else 'E'; c = 'H' if x['in_hand_no_payment'] else 'A' if x['to_buy_quantity'][1] == 0 and x['acquired_quantity'] else 'A and ' + kc if x['acquired_quantity'] else kc
        rs.append([x['name'] + (' (for looks, not in the total)' if x['optional'] else ''), f"{x['quantity'][1]:g} {'m' if x['unit'].startswith('m') else 'kg' if x['unit'] == 'kg' else ''}".strip(), f"${x['unit_price'][1]:,.2f}" if c not in 'AH' else '', d0(x['acquired_money'][1]) if x['acquired_money'][1] else '', d0(x['to_buy_money'][1]) if x['to_buy_money'][1] else '0', c + (' C' if x['contractor'] else ''), x['source'].split(';')[0].replace('|', '/') if c not in 'AH' else 'expense record' if c == 'A' else 'inventory'])
    rs.append(['**Total of the phase**', '', '', f"**{d0(PHT[p]['acquired'])}**", f"**{d0(PHT[p]['to_spend'][1])}**", '', '']); T(['Component', 'Quantity', 'Unit price', 'Acquired', 'To buy', 'Class', 'Source'], rs, 'rrrrll')
P('Anchors in the concrete are inside the price of the supports. Source codes are explained at the end.\n')
P('## 9. Corrected in this step\n'); [P('- ' + c) for c in CORR]; P('')
P('## 10. Weak points\n')
P('- **Supports and shelves:** the steel and hung supports come from a draft that nobody has approved. It gives no parts list for the double hangers of Phase 3.\n- **Hatches:** the light curtains ($250 to $1,000 each) are the widest guess. It is not proven that one this small exists.\n- **Safety relays, brakes, guards, 24 V supplies, fridge:** no type is chosen, so all are estimates.\n- **Cable lengths** are estimates from the drawing. They are the widest doubt in the price of a siding.\n- **Passenger cars:** 13 of 16 have no price in the records, and none of those types was found in stock.\n- **Power for the trains:** the building drawings contain the circuit. No record says who pays for it.\n- **Prices in US dollars** use 1.4347 from the records.\n- **Beer times** are simulated with single orders, never tried on real track.\n')
P('## 11. Source codes\n'); [P(f'- **{k}:** {v}') for k, v in SRC.items()]
P('')
io.open(D + 'cost-book.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(o))
if __name__ == '__main__':
    for p in PH: print(p, r2(PHT[p]))
    print('all', r2(full)); print('used', round(used, 2), 'spare', round(spare, 2), left_over, byk)
    for s in SID.values(): print(s['siding'], r2(s['price']), 'old', s['old_price'], s['saved_in_its_phase'], s['saved_in_all_phases'])
    print('like', like, named, miss, cr, cl, al)
    for k, v in check.items(): print('check', k, v)
