import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

# four columns by status, one band per subject; communications and power in separate bands
COLS = [('Exists', GN), ('Ordered', AMD), ('Designed', BL), ('Not yet designed', RD)]
G = '<span style="color:#a3a4a8">'
bands = [
 ('Beer-handling equipment', [
   ['loading lift at A, without a brake (designer&rsquo;s statement, no test record)', 'order station: card reader and 24-LED ring work on the bench', 'wall lift cart and motor', 'fridge controls and hardware (paid)'],
   ['10 lift control boards (Rev H)'],
   ['unloader and wall lift at B (design files)', 'fridge cold box and can barrel (concept, parked)', 'order station board v1 and case (not made)', 'can restraint on the flat car (preliminary design done)'],
   ['fridge cooling unit (not chosen)', 'lift brakes (required, not chosen)', 'guards and floor frames']]),
 ('Track, trains, turnouts, signals, detection', [
   ['test table: oval with 4 turnouts laid', '4 locomotives, 3 flat cars, 6 box cars', '6 large turnouts; 8 servos, 16 position switches', '4 train detectors (BD20), one bench tested'],
   ['15 tag readers, 50 tags'],
   ['turnout hut electronics (draft)', 'signals: 12 lights per turnout (CAD draft)', 'block light fixture (fourth draft)', 'track supports; wall hatches (revision 10)'],
   ['final layout and phasing (options proposed)', 'signals at the triangles, the wye and kitchen sidings', 'reversing sections: polarity swap']]),
 ('Power', [
   ['wall receptacle 120 V, circuit N17 (building)'],
   ['2 command stations (EX-CSB1) with 15 V 5 A supplies (replacement for the board lost on 15 December)'],
   ['test oval track power: terminal strips, 1.31 mm2 (16 AWG) buses, trips 3.0 A and 2.0 A', '24 V main supply with buck converters (host decision)'],
   ['24 V main and bucks: ratings and models', 'full-size track outputs', 'ground-fault grouping']]),
 ('Communications and control', [
   ['hut 0 controller (pin test 67 of 68 passed)', 'R.O.N.A.L.D. software on the main branch: planner and dispatcher in dry run', 'KITT LINK operator screen: monitoring functions built, on the main branch; controls designed, not merged'],
   ['replacement main computer (host statement)', '4 USB isolators'],
   ['CAN network to the turnout huts (adapter not ordered)', 'order station link: serial 9600 baud'],
   ['link to the lift control boards: USB-serial or station bus', f'{G}web or mobile ordering: to be explored later</span>']]),
 ('Safety', [
   ['none'],
   ['none'],
   ['a stop at every station and a master stop, both by wire, none through software (decided)', 'latching track stop before the first run'],
   ['safety relays, force-guided relays, stop buttons (parts not chosen)', 'hand detection at the wall lift (sensor not chosen)']]),
]
head = ''.join(f'<th style="color:{c};border-bottom:2.4px solid {c};font-size:14px;width:25%">{t}</th>' for t, c in COLS)
rows = ''
for name, cells in bands:
    rows += f'<tr class="g"><td colspan="4">{name}</td></tr><tr>' + ''.join(
        '<td>' + ''.join(f'<div style="margin:0 0 4px;padding-left:9px;text-indent:-9px">&bull; {i}</div>' for i in c) + '</td>' for c in cells) + '</tr>'
body = (f'<style>.pp td{{padding:4px 10px 2px 0}}.pp td.k{{font-weight:400}}</style><table style="table-layout:fixed;font-size:12.4px;line-height:1.24">'
        f'<tr>{head}</tr>{rows}</table>')
lead = 'A test table with 4 turnouts and many Phase 1 parts exist. The full-size layout is a preliminary design.'
foot = ('Status as recorded at 27 December 2026. Exists: in hand or built; a test record is named on the subsystem pages. Ordered: host decision or expense record. '
        'Designed: drawn or decided, not built. Grey: not part of the present scope. Parts present at the fault of 15 December are rechecked before use. '
        'Sources: fact sheets A to H and their corrections; expense record; host marks of 27 December.')
finish(__file__, port('Status of Each Subsystem', body, lead=lead, foot=foot))
