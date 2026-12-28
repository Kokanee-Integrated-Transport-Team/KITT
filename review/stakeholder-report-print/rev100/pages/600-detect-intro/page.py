import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

# ---- overview drawing: one block with its three kinds of sensor
s = S(720, 236); YR = 120
for y in (YR, YR + 14): s.l(0, y, 720, y, GN, 3)
for x in (70, 580):
    for y in (YR, YR + 14): s.l(x - 3, y - 6, x - 3, y + 6, RD, 1.6); s.l(x + 3, y - 6, x + 3, y + 6, RD, 1.6)
s.t(325, YR - 56, 'one block: both rails cut at each end', 12.5, INK, 600, 'middle')
# train: locomotive and a car with resistor axles
s.r(300, YR - 30, 120, 24, '#8f9099', INK, 1.2, 2); [s.c(x, YR - 3, 4, INK, INK) for x in (316, 336, 384, 404)]
s.r(190, YR - 18, 104, 10, LG, INK, 1.1); [s.c(x, YR - 3, 3.5, INK, INK) for x in (202, 218, 266, 282)]
s.r(228, YR - 7, 28, 3, BL, BL, 1)
s.t(242, YR - 26, 'car', 12, INK, 600, 'middle'); s.t(360, YR - 36, 'locomotive', 12, INK, 600, 'middle')
# BD20 on the feeder
s.l(440, YR + 14, 440, YR + 52, GN, 2.2); s.l(440, YR + 52, 612, YR + 52, GN, 2.2)
s.add(f'<ellipse cx="490" cy="{YR+52}" rx="7" ry="17" fill="none" stroke="{INK}" stroke-width="4.5"/>')
s.tt(470, YR + 78, ['BD20 detector', 'feeder passes its hole', 'trips at 8 mA'], 12, INK, dy=14)
s.t(618, YR + 56, 'bus', 12, GN)
# readers at the block ends
for x in (96, 554): s.r(x - 6, YR + 18, 12, 9, BL, BL, 1)
s.tt(20, YR + 44, ['tag readers under the track,', 'one at each end of the block'], 12, BL, dy=14)

s.tt(150, YR + 92, ['tag: 25 mm sticker under every', 'locomotive and car'], 12, BL, dy=14); s.lead(242, YR + 80, 242, YR - 4, BL)
s.t(196, YR + 14 + 0, '', 12)
# beam at a siding end
s.l(640, YR - 22, 640, YR + 24, AMD, 2.2); s.tt(648, YR - 40, ['light beam', 'at a line'], 12, AMD, dy=14)
s.t(2, 14, 'What each sensor proves', 13.5, INK, 600)
s.t(0, 30, 'detector: current flows somewhere in this block; reader: which vehicle passed, and with its partner, which way; beam: something is at this line', 12, GR)

heads = ['Sensor', 'Senses', 'Cannot tell', 'Status']
rows = [('Train detector, NCE BD20', 'current in one rail feeder of a block: 8 mA at one turn', 'where in the block; a car that draws no current; anything on dead rails', st('bought') + ' 4 in hand'),
        ('Resistor axles', 'make a car draw current: 3.3 kohm, four per car, 36 cars', '', st('designed') + ' 200 approved, order not recorded'),
        ('Tag reader, PN532 V3', 'number (UID) of a 13.56 MHz tag passing over it; direction from the pair', 'position; a train standing away from it', st('bought') + ' 15 ordered'),
        ('Tags', '25 mm stickers, S50 1K, under locomotives and cars', '', st('bought') + ' 50, due 29 Dec.'),
        ('Light beam, 38 kHz', 'an object at one line across the track', 'what it is; a gap between cars reads clear', st('unknown') + ' siding model not chosen'),
        ('Lift spot sensors', 'zone node, four beams, spot reader, BD20 at A and B', '', st('proposed')),
        ('Grove 125 kHz reader', 'in the merged firmware on hut 0', '', st('bought') + ' not connected; to be removed')]
body = s.html() + table(heads, rows, (142, 238, 192, None))
body += '<h2>Where each one reports</h2>' + ul([
    '<b>Test oval:</b> each turnout node (an Arduino Mega beside its turnout) reads up to two detectors and three readers and reports on CAN, one shared data cable, to the Pi.',
    '<b>Pi, main computer (R.O.N.A.L.D.):</b> the occupancy engine turns readings into "occupied", "clear" or "unknown" and pairs readers for direction; it runs dry today and sends nothing.',
    '<b>Command station:</b> runs the train scripts (EX-RAIL) and reads the oval stop beam on one of its own inputs, through a siding node that tests the beam; occupancy reaches it only as an expiring "block clear" latch from the Pi.',
    '<b>Full size, lifts A and B:</b> a zone node per beer siding reads its own beams, reader and detector, and cuts the rails itself.'])
body += '<h2>Rules for every sensor</h2>' + ul([
    '<b>Unknown counts as occupied:</b> unplugged sensor, silent node, restart, frame older than 250 ms.',
    '<b>Dead rails:</b> a current detector reads clear with a train standing on them; the block then counts as unknown.',
    '<b>Identity is not position:</b> a tag says which vehicle passed; the stop is made by beams, never by a tag.',
    '<b>Speed over a reader:</b> 30 scale mph until the reader time slice is measured (recorded limit, test oval draft).',
    '<b>Pin map:</b> the firmware is the source; a changed pin makes the sensor unknown until it is commissioned again.',
    '<b>Commissioned:</b> none. The unplugged-lead check, a presence wire in each detector plug, is not built; the merged hut 0 wiring reads a cut lead as clear.'])
foot = ('Nothing on these pages is wired to the track or powered, except the order station reader on its perfboard (tested); the B1 BD20 was wired to the rails in the 15 December fault and passed its bench test on 16 December. '
        'Sources: BD20 maker manual; test oval draft of 24 December; host decisions of 19 to 27 December; sensor pin rules, occupancy engine and commissioning notes on main; spending record.')
finish(__file__, port('Occupancy Detection and Train Identification', body, foot=foot))
