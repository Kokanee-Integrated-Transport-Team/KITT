import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

def pts(p): return 'M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in p)
def lg(s, p, dash='', both=1): s.p(pts(p), BL, 1.3, dash=dash, ex=f'marker-end="url(#m{BL[1:]})"' + (f' marker-start="url(#m{BL[1:]})"' if both else ''))
s = S(720, 234)
bx(s, 0, 62, 170, 70, ['R.O.N.A.L.D.', 'Raspberry Pi 5 and hut 0', 'plans, checks, shows'], BL, BLF)
T = [(16, 'EX-CSB1 command station', 'USB serial: commands, replies', ''), (60, 'Lift boards Rev H, BOS-1', 'USB serial adapters, heartbeat', ''),
     (104, 'Turnout and zone nodes', 'CAN: reports; the Pi only listens', ''), (148, 'Station bus', 'RS-485: proposed', '5 3')]
for y, a, b2, d in T:
    s.r(420, y-14, 300, 36, '#fff', GR, 1.4, 0, d); s.t(430, y+2, a, 12.5, INK, 600, 'start', 0); s.t(430, y+16, b2, 12, GR, 400, 'start', 0)
    lg(s, [(170, 97), (300, y+4), (418, y+4)], d, 1 if y < 100 else 0) if y != 104 else lg(s, [(418, y+4), (300, y+4), (170, 97)], '', 0)
s.r(0, 168, 380, 40, RDF, RD, 1.4); s.t(10, 184, 'Stop buttons: wired to relays at the supplies.', 12.5, RD, 600, 'start', 0); s.t(10, 200, 'No stop path passes through the Pi.', 12, INK, 400, 'start', 0)
s.t(2, 229, 'Every link from the Pi is USB. Rev H boards isolate at J5; the other layout links pass a USB isolator.', 12, GR)
b = ['<p><b>R.O.N.A.L.D.</b> (Railway Operations Network for Automated Lager Delivery) is the central control system: the Pi, hut 0 and the control network they run. KITT is the whole railway.</p>', s.html()]
rows = [('Raspberry Pi 5, 16 GB, replacement', 'lost in the 120 V fault of 15 December; replacement ordered (host)', st('bought')),
        ('Pi supply, Raspberry Pi 27 W', 'approved unless the old one passes its check; replace anyway: open', st('unknown')),
        ('M.2 HAT+', 'approved; order not known: host', st('unknown')),
        ('NVMe 512 GB', 'in hand; reused after its check', st('bought')),
        ('Screen, EDID "AVC VTF-6510"', 'in hand; position not decided', st('bought')),
        ('Keyboard, wired, with touchpad', 'wired or wireless waits for this report', st('proposed')),
        ('Hut 0: Arduino Mega 2560', 'pin test 16 December: 67 of 68 pins pass', st('built')),
        ('USB isolators, Adafruit 2107, 4', 'ordered 23 December; not fitted', st('bought')),
        ('USB-to-CAN adapter, DSD TECH SH-C30G', 'listen only; decided, not ordered', st('designed')),
        ('USB-to-serial adapters', 'FTDI or CP2102N class with serial number; model not chosen', st('designed')),
        ('EX-CSB1, 2, with 15 V 5 A supplies', 'command station and booster; delivery estimated 4 to 12 January 2027', st('bought')),
        ('Control enclosure, Columbia Brewery', 'proposed on top of the fridge (host); model drawn for the test table', st('proposed'))]
b.append('<h2>Parts</h2>' + table(['Part', 'State', 'Status'], rows, (236, 370, None)))
b.append('<h2>Rules Decided by the Host</h2>')
b.append(ul(['<b>USB only:</b> nothing of the layout on the Pi\'s 40-pin header.',
             '<b>Own supply</b> for every Arduino; USB is data only. No common ground point: the 0 V of the EX-CSB1 boards, the Pi and hut 0 are joined by no wire.',
             '<b>Booster:</b> no USB link to any computer; linked to the command station by RailSync.',
             '<b>Fixed device names</b> keyed on serial number or labelled port; identity checked before the first write. Rules not written yet.',
             '<b>Radios off</b> on every layout board, checked at commissioning.',
             '<b>Network:</b> Wi-Fi client only; no SSH; firewall blocks every incoming connection; no screen sharing. Outbound only: code fetch, network time, assistant sessions.',
             '<b>Ordering:</b> KITT LINK in person or the order station. Web or mobile ordering: to be explored later.',
             '<b class="rd">Power ban:</b> no power until isolators are fitted, post-fault checks and the code audit are passed, and all are recorded. None is met.']))
foot = 'Sources: host decisions on the Pi, USB, supplies, network and ordering; hardware reference, inventory and safety rules on main; purchase record; control and safety fact sheet with corrections.'
finish(__file__, port('Control Hardware and Communications', ''.join(b), foot=foot))
