import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': GN, 'bought': AMD, 'designed': BL, 'proposed': GR, 'unknown': RD}
SW = {'built': 'BUILT, TESTED', 'bought': 'BOUGHT', 'designed': 'DESIGNED', 'proposed': 'PROPOSED', 'unknown': 'NOT KNOWN'}
def pts(p): return 'M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in p)
def lg(s, p, dash='', c=BL, both=0): s.p(pts(p), c, 1.3, dash=dash, ex=f'marker-end="url(#m{c[1:]})"' + (f' marker-start="url(#m{c[1:]})"' if both else ''))
def pw(s, p, dash=''): s.p(pts(p), INK, 2.2, dash=dash)
def box(s, x, y, w, h, head, lines, stat, word=None):
    c = SC[stat]; s.r(x, y, w, h, '#fff', c, 1.5)
    s.t(x+6, y+15, head, 12.5, INK, 600, 'start', 0)
    for i, l in enumerate(lines): s.t(x+6, y+15+14*(i+1), l, 12, GR, 400, 'start', 0)
    if word != '': s.t(x+6, y+15+14*(len(lines)+1), word or SW[stat], 12, c, 600, 'start', 0)

s = S(700, 471)
MX, MW = 150, 150
s.r(MX, 6, MW, 468, '#fff', GN, 1.8)
for i, l in enumerate(['Hut 0', 'Arduino Mega', '2560 Rev3', '+ MEGA Sensor', 'Shield V1.3']): s.t(MX+10, 26+15*i, l, 12.5 if i < 3 else 12, INK if i < 3 else GR, 600 if i < 3 else 400, 'start', 0)
s.t(MX+10, 112, 'pin test 16 Dec:', 12, GR, 400, 'start', 0); s.t(MX+10, 126, '67 of 68 pass', 12, GR, 400, 'start', 0)
s.t(MX+10, 140, 'BUILT, TESTED', 12, GN, 600, 'start', 0)
s.t(MX+10, 420, 'old inputs still in', 12, GR, 400, 'start', 0); s.t(MX+10, 434, 'the sketch: D24 BD20,', 12, GR, 400, 'start', 0); s.t(MX+10, 448, 'D17 tag reader', 12, GR, 400, 'start', 0)
s.t(MX+10, 462, 'both to be removed', 12, RD, 600, 'start', 0)
# left side
box(s, 0, 10, 128, 62, 'USB to the Pi', ['isolator 3, not fitted;', '115200 baud; USB-B'], 'bought', 'ISOLATOR BOUGHT')
lg(s, [(128, 40), (MX-1, 40)], both=1)
box(s, 0, 96, 128, 104, 'Own supply', ['floating, 9 V', 'barrel; 0.10 A in all', 'with the call card;', 'regulator 0.32 W', 'of 0.77 W'], 'unknown', 'NOT DECIDED')
pw(s, [(128, 150), (MX, 150)])
box(s, 0, 222, 128, 90, 'Firmware', ['kitt_mega 2: merged,', 'not flashed; board', 'runs the pin-test', 'sketch'], 'designed', '')
box(s, 0, 330, 128, 76, 'AVR watchdog', ['2 s; open change,', 'not merged; bench', 'test first'], 'designed', '')
# right side pins
R = MX + MW
def pin(y, name, dash=''):
    s.t(R-6, y+4, name, 12, INK, 600, 'end', 0); s.l(R, y, R+18, y, BL, 1.3, dash)
def led(y, col, lab, sub):
    s.l(R+18, y, R+34, y, BL, 1.3); s.r(R+34, y-6, 30, 12, '#fff', INK, 1.1); s.t(R+49, y-9, '220 ohm', 12, GR, 400, 'middle')
    s.l(R+64, y, R+80, y, INK, 1.1); s.c(R+88, y, 7, col, INK, 1.1); s.l(R+95, y, R+110, y, INK, 1.1); s.t(R+114, y+4, 'GND', 12, GR)
    s.t(R+148, y+4, lab, 12.5, INK, 600); s.t(R+148, y+18, sub, 12, GR)
pin(30, 'D33'); led(30, '#5fbf6f', 'green: track power on', 'G steady; B blinking: a train runs')
pin(76, 'D32'); led(76, '#e05a6a', 'red: off (R) or unknown (F)', 'F: red flashing, also at power-up')
pin(122, 'D31'); led(122, '#f6c84c', 'yellow: short (Y)', 'nothing on the Pi sends it yet')
pin(176, 'D20, D21'); pin(204, 'D5')
s.l(R+18, 176, R+60, 176, BL, 1.3); s.l(R+18, 204, R+60, 204, BL, 1.3)
s.t(R+24, 172, 'I2C', 12, BL); s.t(R+24, 220, 'OE', 12, BL)
box(s, R+60, 164, 186, 60, 'PCA9685 at 0x43', ['10 LEDs, sourced, 470 ohm', 'to 1 kohm: Pi temperature'], 'designed', '')
s.t(R+252, 182, 'OE pull-up about 1 kohm', 12, GR); s.t(R+252, 196, 'at the board: dark when', 12, GR); s.t(R+252, 210, 'the Mega resets or dies', 12, GR)
pin(252, 'D30', '4 3'); pin(276, 'A6', '4 3'); pin(300, 'A7', '4 3')
lg(s, [(R+18, 252), (R+60, 252)], '4 3', GR); lg(s, [(R+60, 276), (R+18, 276)], '4 3', GR); lg(s, [(R+60, 300), (R+18, 300)], '4 3', GR)
box(s, R+60, 240, 186, 72, 'Call card, through optos', ['D30: pulses to K-CALL timer', 'A6: K-CALL pulled in', 'A7: IN USE key switch'], 'proposed', '')
s.t(R+252, 258, 'W67: 4-core 24 AWG, 1 m', 12, GR); s.t(R+252, 272, 'W68: 2-core 24 AWG, 1 m', 12, GR); s.t(R+252, 290, 'pulses stop: call lamps on', 12, GR)
pin(338, 'pin TBC', '4 3'); pin(362, 'pin TBC', '4 3')
lg(s, [(R+60, 338), (R+18, 338)], '4 3', GR); lg(s, [(R+60, 362), (R+18, 362)], '4 3', GR)
box(s, R+60, 326, 186, 48, 'Stop status optos', ['across K-S1 coils; K-T1 coil'], 'proposed', '')
s.t(R+252, 342, 'W87: 3 x 0.20 mm2 (24 AWG)', 12, GR); s.t(R+252, 356, 'dark or cut wire = stop', 12, GR)
pin(398, 'pin TBC', '4 3'); lg(s, [(R+18, 398), (R+60, 398)], '4 3', GR)
box(s, R+60, 386, 186, 36, 'LIVE TEST hold, opto', [], 'designed', '')
s.t(R+252, 402, 'toggling holds the Unknown', 12, GR); s.t(R+252, 416, 'LED dark; ribbon pin 10', 12, GR)
pin(446, 'A14', '4 3'); lg(s, [(R+18, 446), (R+60, 446)], '4 3', GR)
box(s, R+60, 434, 186, 36, 'Fan MOSFET gate', [], 'proposed', '')
s.t(R+252, 450, 'gate pull-up: fans run', 12, GR); s.t(R+252, 464, 'at power-up and reset', 12, GR)
h = s.html()
# right column: ribbon and enclosure
r = S(240, 214)
r.t(2, 12, 'Status panel ribbon, keyed 2 x 5', 12.5, INK, 600)
pins = ['5 V', 'SDA', 'GND', 'SCL', 'GND', 'OE, D5', 'lamp G, D33', 'lamp R, D32', 'lamp Y, D31', 'LIVE TEST']
for k in range(10):
    col, row = k % 2, k // 2
    x = 96 + col*24; y = 26 + row*24
    r.r(x, y, 24, 24, '#fff', INK, 1.1); r.t(x+12, y+16, str(k+1), 12, INK, 600, 'middle', 0)
    if col == 0: r.t(x-6, y+16, pins[k], 12, GR, 400, 'end')
    else: r.t(x+30, y+16, pins[k], 12, GR)
r.t(2, 160, 'Panel 114 x 114 mm: temperature bar,', 12, GR); r.t(2, 174, 'LIVE TEST, track power G R Y top', 12, GR)
r.t(2, 188, 'right, EPICAC 8 x 8, beer-order row', 12, GR); r.t(2, 206, 'PROPOSED', 12, GR, 600)
right = r.html() + '<div style="margin-top:6px">' + ul(['<b>Lamp watchdog:</b> no letter for 3 s: red flashing.', '<b>Bar watchdog:</b> no letter for 5 s: unknown.',
    '<b>Mega silent:</b> mega_feed resets it by DTR after 3 s; after 3 resets in 60 s the letters stay held.',
    '<b>Enclosure:</b> Columbia Brewery, proposed on top of the fridge; see Control Enclosure.']) + '</div>'
lt = table(['Pi sends', 'Panel shows', 'Pi sends', 'Panel shows'], [
    ('G', 'green steady: track power on', 'a to m', 'bar: 0 to 12 lit; positions 11 and 12 are spare channels, no LED fitted'),
    ('B', 'green blinking: on, a train known to run', 'n to y', 'bar: 1 to 12 lit, the top one blinking'),
    ('R', 'red steady: track power off', 'z', 'bar unknown: LED 1 slow blink; also at power-up'),
    ('F', 'red flashing: unknown; also at power-up', '?', 'Mega prints its READY line again'),
    ('Y', 'yellow: short; nothing sends it yet', 'O', 'lamp all dark')], (64, 300, 64, None))
note = ('<p style="margin:3px 0 0"><b class="rd">Not settled:</b> the test-oval draft sends only G and F, so that no lamp state means "off" or "safe to touch". '
        'LED values from the host&#39;s kit: not known. Reserved on hut 0: D0, D1 for USB; D18, D19 kept free.</p>')
body = f'<div class="row" style="gap:20px"><div>{h}</div><div style="width:240px">{right}</div></div><div style="margin-top:4px">{lt}</div>' + note
foot = ('Hut 0 is the Mega on the Pi side, not a turnout hut. I2C: a two-wire bus between chips on one board or cable. OE: output enable. Dashed: proposed, pin not chosen or not wired. '
        'Sources: kitt_mega firmware and README on main; lift and hatch design 3.6 (proposed); stop design 3.5 (proposed); LIVE TEST light design (open); enclosure concept of 12 December (not on main).')
finish(__file__, land('Hut 0 and Its Inputs', body, foot=foot))
