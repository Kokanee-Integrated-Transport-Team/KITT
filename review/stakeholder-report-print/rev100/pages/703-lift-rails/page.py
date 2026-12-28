import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

s = Lad(960, 372); P = 104
def branch(y, i, lab, sub, on=0, dy=30, x0=118, ci=GN):
    """contact in parallel with element i of the row at y"""
    xa, xb = x0 + i * P + 3, x0 + (i + 1) * P - 3; g = (P - 34) / 2; c = ci if on else GR
    s.l(xa, y, xa, y + dy, ci, 2); s.l(xa, y + dy, x0 + i * P + g, y + dy, ci, 2)
    s.con(x0 + i * P + g, y + dy, on, ci, c); s.l(x0 + i * P + g + 34, y + dy, xb, y + dy, c, 2); s.l(xb, y + dy, xb, y, c, 2)
    s.t(xb + 8, y + dy + 4, lab, 12.5, INK, 600, 'start'); s.t(xb + 8 + len(lab) * 8 + 8, y + dy + 4, sub, 12, GR, 400, 'start')

s.row(24, 'Rails at A', '15 V DCC, both rails', [('K4a, K4b', 'both hatches', 1), ('K-R1', 'working contact', 1), ('K-R2', 'working contact', 1)], ('section A: live', 118, 'box'), pitch=P)
s.row(96, 'Coil K-R1', '12 V, 0.25 A fuse', [('T1', 'node, D37', 1), ('SR-3', 'stop relay', 1), ('S-WAIT', 'cart parked', 1), ('K-H pole 1', 'RELEASE', 1)], ('K-R1', 60, 'coil'), pitch=P)
branch(96, 2, 'S-CLR1', 'cart at bottom')
s.row(178, 'Coil K-R2', '12 V, 0.25 A fuse', [('T2', 'node, D38', 1), ('SR-4', 'stop relay', 1), ('S-CLR2', 'cart below Z2', 1), ('K-H pole 2', 'RELEASE', 1)], ('K-R2', 60, 'coil'), pitch=P)
s.row(252, 'Coil K-P', '24 V, machine', [('K-R1', 'rest contact', 0), ('K-R2', 'rest contact', 0), ('Z1, Z2', 'below the zone', 1), ('guard', 'shaft guard shut', 1), ('K-RUN', 'program alive', 0)], ('K-P', 50, 'coil'), pitch=P)
branch(252, 2, 'CS', 'car proven at its mark', 0, 30, 118, GR)
branch(252, 2, 'HOME A', 'held, rails dead', 0, 60, 118, GR)
s.row(354, 'Motor, brake', '24 V, J2 loop; brake', [('SR-1, SR-2', 'stop relay', 1), ('K-P', 'lift may move', 0), ('K-RUN', 'program alive', 0)], ('motor off, brake applied', 176, 'box'), pitch=P)

s.note(790, 14, ['Two relays, two clear lines', 'Each line has its own photo-', 'relay, stop pole, cart switch', 'and K-H pole. One open', 'element drops its relay, and', 'either relay cuts both rails.'])
s.note(790, 130, ['Force-guided contacts', 'K-R1 and K-R2 each hold a', 'working contact (rails) and', 'a rest contact (RD) on one', 'bar. A welded working', 'contact keeps RD open:', 'no motor feed, not even', 'for the way down.'])
s.note(790, 266, ['K-H: node relay', 'Closes only on RELEASE with', 'S1, S2 lit, both relays at', 'rest, no FAULT, opening', 'beam clear. RESET never', 'closes it.'])

heads = ['', 'Can waiting, train passes', 'Train stopped at the mark', 'Cart above Z2', 'Cart back at S-WAIT']
rows = [('Clear switches closed', 'S-WAIT, S-CLR2', 'S-WAIT, S-CLR2', 'none', 'S-WAIT, S-CLR2'),
        ('K-H; K-R1, K-R2; rails', 'in; in; live', 'out by HOLD; out; dead, tap 2 dark in 250 ms', 'out; cannot pull in; dead', 'out; out; live only after DONE and RELEASE'),
        ('RD; CS', 'open; off', 'closed; on after tag, beams, 0.5 s still', 'closed; on, removed 0.3 s at the top', 'closed; off'),
        ('K-P: motor, brake', 'out: off, applied', 'in after GO: brake released', 'in; drops at the top, brake holds', 'out: lift asleep')]
left = [('Program orders &ldquo;up&rdquo; while the rails are live:', 'both rest contacts are open, K-P has no supply, motor and brake stay off.'),
        ('Program or node makes the rails live with the cart up:', 'S-WAIT and S-CLR2 are open; neither coil can pull in, whatever K-H does.'),
        ('Cart leaves S-WAIT while a train passes:', 'S-WAIT opens, K-R1 drops, the rails at A are dead.')]
right = [('Welded K-R1 or K-R2:', 'the other relay cuts the rails; RD stays open: the lift is locked, also for the way down.'),
         ('Node frozen or its 12 V lost:', 'K-KA drops, T1, T2 and CS lose supply: rails dead, no permission.'),
         ('Not by wire:', 'CS (car at its mark) is the node program&rsquo;s decision; &ldquo;stay dead&rdquo; after a stop rests on the node program until a wired latch is drawn.')]
ub = lambda q: ul([f'<b>{a}</b> {b}' for a, b in q])
body = s.html() + f'<div style="margin-top:4px">{table(heads, rows, (138, 160, 236, 200, None))}</div><div class="row" style="margin-top:5px;gap:26px"><div style="flex:1">{ub(left)}</div><div style="flex:1">{ub(right)}</div></div>'
foot = (st('proposed') + ' Coordinator&rsquo;s paper design; not decided. Drawn with a can waiting at S-WAIT and a train passing; green has voltage. K4a, K4b: hatch relays for both hatches; either hatch not proven open drops both. '
        '<b>Conflicts:</b> the host decided one relay in the section feed driven by the cart-at-bottom switch; this design uses two relays and K-H, which changes that decision. '
        '12 V coil supply: buck converter on the 24 V main (host), rating not known. K-R1, K-R2: Omron G7SA-2A2B 12 V, 30 mA, or G7SA-3A3B 12 V, 41.7 mA with barrier arms: not settled. Wires: 2.08 mm2 (14 AWG) loop bus, 1.31 mm2 (16 AWG) to the relays, feeders 0.52 mm2 (20 AWG); clear lines and K-P chain 0.20 mm2 (24 AWG). Track trip 2.0 or 3.0 A: not settled. '
        'Sources: lift and hatch design (proposed); waiting-with-can design (proposed); barrier arm changes (proposed); host decisions of 21 to 27 December.')
finish(__file__, land('Rails at A and the Lift Lock', body, foot=foot))
