import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Conflicts between sources and facts not known, with the role that settles each. Facts: sources.md.
cf = table(['Topic', 'Older or other source', 'Newer source', 'Standing'], [
    ('PASS state', 'proposal: latch PASS for own train', 'host: no separate PASS state', 'decision; proposal not revised'),
    ('Lined latch ids', 'proposal: 200 to 219, 5 per turnout', 'draft: 211 to 224, 215 to 218', 'neither decided'),
    ('Lined expiry', 'proposal: task per turnout, 1.0 s', 'draft: one guard loop, 500 ms', 'neither decided'),
    ('Lost proof stops', 'proposal: that train only', 'draft: full stop, all off', 'owner question open'),
    ('Accessory addresses', 'board 200 + hut number', 'draft: 101 to 104', 'neither decided'),
    ('Copies per packet', 'draft: 3', 'signal proposal: 4 on the CSB1', 'not settled'),
    ('Frog relay rating', 'review: G5V-1, 1 A, too small', 'draft: G2R-1-E, 16 A', 'acceptance open'),
    ('Relay mounting', 'draft: P2RF screw sockets', 'host: relays do not fit them', 'mounting not designed'),
    ('Node board', 'draft: one 100 x 160 mm board', 'check: does not fit the hut', 'split not designed'),
    ('IR plug', 'draft: 6 pins', 'hut sheet: 8 conductors', '8 by count; not redrawn'),
    ('Mega pins used', 'draft 54; backup 53 or 56', 'later drafts: 58', 'not settled'),
    ('DCC tap parts', 'review: 1 kohm 1 W', 'draft: 2 x 510 ohm, fuse', 'draft for the oval only'),
    ('12 V feed, full size', 'draft: 18 AWG to 3 m', 'proposal: 18 AWG to 17 m, 16 AWG to 27 m', 'not decided'),
    ('Lamp driver', 'one PCA9685 per controller', 'TBD62083APG on Mega pins', 'working; choice open'),
    ('IR wire broken', 'draft: reads FOULED', 'check: may float low = clear', 'not settled')], (118, 190, 214, None))
NK = [
    ('AD002 datasheet: voltage range, stall and running current, twitch at power-on', 'hut designer, bench'),
    ('Servo travel time; the two waits around D8; where blades rest after an abort', 'hut designer, bench'),
    ('Microswitch maker and force; Peco spring force, tie-bar throw; blade held at both ends', 'hut designer, bench; host'),
    ('Turnout length (258 or 259 mm on maker pages); beam positions; blind-spot size', 'coordinator; hut designer'),
    ('Servo bracket, switch bracket, link and hut drawings; hut place against the tie bar', 'hut designer; host'),
    ('Peco model under each oval turnout; frog polarity of each, metered unpowered', 'host'),
    ('Coil MOSFET, resettable fuses, reverse diode, plug part numbers, tap fuse', 'hut designer'),
    ('Timer resistor and capacitor; supervisor capacitors; pull-ups on D34 to D36', 'hut designer'),
    ('Hut fit: Mega, shield and plugs in 44 mm; plug grip in the 10 mm slot', 'hut designer, mock-up'),
    ('Direction bit read as thrown; two DCC inputs, three serial ports in a 5 ms loop', 'hut designer, bench'),
    ('Final latch ids and accessory addresses', 'coordinator, then host'),
    ('Huts for roughed-in turnouts at full size', 'coordinator, then host'),
    ('Node ids: four straps give 15, full size needs about 20; fifth strap on A13 proposed', 'hut designer; coordinator'),
    ('Full-size 12 V supplies, their place and wire size per hut', 'coordinator; host'),
    ('Polarity-swap section of the triangle and wye; their frog feeds', 'coordinator'),
    ('Street lamp type, supply, fuse, pins and plug', 'hut designer; host'),
    ('"Servo controller" in the expense list: model not named', 'host'),
    ('"Infrared beam sensors" in the expense list ($55.17 CAD): model not recorded', 'host'),
    ('Node program: not written', 'hut designer')]
nk = table(['', 'Not known', 'Who finds out'], [(str(i + 1),) + r for i, r in enumerate(NK)], (22, 498, None))
body = f'<h2 style="margin-top:2px">Conflicts Between Sources</h2>{cf}<h2>Not Known</h2>{nk}'
finish(__file__, port('Turnout: Conflicts and Not Known', body,
    foot='Draft = test-oval system draft, marked do not build; proposal = open repository proposal; review and check = coordination reviews of 21 and 25 December. Where two sources disagree, neither value is used as settled.<br>Sources: host decisions of 21 to 25 December; test-oval system draft and backup; turnout confirmation and signal proposals; hardware checks of 25 December; purchase record.'))
