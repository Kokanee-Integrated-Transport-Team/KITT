import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

heads = ['Item', 'Amount', 'Basis', 'Not in it']
rows = [
 'Spent: expense record, tax and shipping as paid',
 ('paid or on firm order, all items', '$4,921.50', 'host&rsquo;s expense list and invoices', 'isolator order: shipping, duty, tax'),
 ('of it, in hand for the layout', '$2,842.96', 'trains, track, servos, switches, fridge parts', 'lost, undelivered or tools'),
 ('of it, two command stations with supplies', '$407.38', 'order total; arrival 4 to 12 January (est.)', ''),
 ('of it, 15 tag readers; 50 tags', '$132.18; $28.22', 'order totals', ''),
 ('of it, 4 USB isolators, 4 cables, 1 clock', '$242.61', '$169.10 USD converted', 'shipping, duty, tax'),
 'Approved by the host, not bought: amount recorded at approval',
 ('replacement main computer, M.2 adapter', '$576.97', 'approval record', 'supply, shipping, duty, tax'),
 ('turnout controller parts, 5 sets', '$950.54', 'approval record, partly estimated', ''),
 ('3 BD20 detectors', '$71.97', 'unit price of the detector approval', 'purchase not recorded'),
 ('wheel resistors (200) and glue', '$26.30', 'approval record, with shipping', ''),
 ('wall lift mechanical parts', '$156 to $205', 'then the designer&rsquo;s judgement', 'no ceiling set'),
 ('unloader parts and light towers', '$133.70 or more', 'approval record, as corrected', 'tax, shipping'),
 ('second 12 V node supply', '$27.00', 'order list; currency not verified', 'adapter and mains cord'),
 ('18 more BD20', '$431.82', 'only after the loop-back bench check', ''),
 'Quoted',
 ('Rev H boards, 5 assembled', '$97.19 USD', 'supplier quotation', 'shipping; 10 on order, price for 10 not quoted'),
 'Lift designer&rsquo;s price list, 27 December: shop prices, before tax and shipping, nothing ordered except Rev H',
 ('24 V 75 W supply, Mean Well LRS-75-24', '$15.89', 'not checked against the load', 'other machine supplies'),
 ('unloader at B: rods and bearings', '$41.00', 'screws and small parts on hand', ''),
 ('wall lift at B: C-beam, lead screw, parts', '$164.04', 'lead screw price not confirmed', 'cart, motor (on hand); shipping'),
 ('sensors and screws; catch tray, at B', '$19.75; $9.81', 'tray: plus about 170 g filament (est.)', ''),
 ('order station', 'no further cost', 'designer: built and working; not tested with the main computer', ''),
 ('brake motor for one machine', 'about $47 USD', 'designer: about $150 USD for three (est.)', 'reprints of the top box'),
 'Read on shop pages: not quoted, no tax',
 ('track supports, Phase 1', '$4,929.26 to $9,219.06', 'back-to-back or deep rails', 'anchors, labour, drilling'),
 ('track supports, Phase 2, added', '$4,984.36 to $8,845.18', 'same', 'same; Phase 3 not priced'),
 ('wall hatches, both, candidate parts', '$2,659.47 and $3,288.00 USD', 'hatch design; currencies not added', 'mechanism, contact edges, motor boards, wiring, labour'),
]
body = '<style>.pp table{font-size:12px;line-height:1.2}</style>' + table(heads, rows, (236, 142, 186, None))
left = [('No price with a source:', 'fridge, cooling unit, relay box; brakes; guards; floor frames; stop relays and buttons; other 24 V supplies; layout track and turnouts; hut enclosures; anchors.')]
right = [('No total is printed:', 'the groups rest on different bases. Approved is not bought: nothing in the second group is on order by any record.')]
ub = lambda q: ul([f'<b>{a}</b> {b}' for a, b in q])
body += f'<div class="row" style="margin-top:6px;gap:24px"><div style="flex:1">{ub(left)}</div><div style="flex:1">{ub(right)}</div></div>'
foot = ('Canadian dollars unless marked USD. Sources: expense record (spending to date, approvals); cost book of 25 December (in hand); '
        'lift designer&rsquo;s price list of 27 December and comments of 27 December; track support prices of 26 December; hatch design prices. Fridge controls ($154.98) are paid; no fridge is bought.')
finish(__file__, port('Prices With a Source', body, foot=foot))
