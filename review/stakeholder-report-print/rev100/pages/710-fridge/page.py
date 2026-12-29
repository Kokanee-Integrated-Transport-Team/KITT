import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN')}
PW, LO, MN = INK, BL, '#7a1fa2'
s = S(960, 600)

def dev(x, y, w, h, head, k, lines=(), dash='', tag=None):
    c, t = SC[k]
    s.r(x, y, w, h, '#fff', c, 1.6, 0, dash)
    s.t(x + 7, y + 16, head, 12.5, INK, 600, 'start', 0)
    s.t(x + 7, y + 30, tag or t, 12, c, 600, 'start', 0)
    for i, l in enumerate(lines): s.t(x + 7, y + 45 + 14 * i, l, 12, GR, 400, 'start', 0)
def pw(d, dash=''): s.p(d, PW, 2.6, dash=dash)
def mn(d, dash=''): s.p(d, MN, 2.6, dash=dash)
def lo(d, dash=''): s.p(d, LO, 1.4, dash=dash)

# row 1: 24 V chain
dev(0, 6, 190, 80, '24 V main supply, one only', 'unknown', ['buck converters (host); feeds', 'the fridge too: intended; stop,', 'fuse, 0 V: being explored'], tag='NOT KNOWN: model, rating')
dev(212, 6, 140, 82, 'Master stop', 'proposed', ['4 A fuse, K-S1, K-S2,', 'group a: drawn for one', 'supply per machine'])
dev(510, 6, 150, 66, 'Terminal block', 'proposed', ['24 V worst case 2.0 A', '(est.)'])
pw('M190 39H212'); pw('M352 39H510')
s.t(431, 32, 'W17, 4 to 8 m', 12, INK, 600, 'middle'); s.t(431, 56, '1.31 mm2 (16 AWG) pair', 12, GR, 400, 'middle')
pw('M530 72V96H170V400H190'); s.t(180, 112, 'to the fridge machine card', 12, INK)
pw('M600 72V122'); s.t(607, 108, 'to J1', 12, INK)

# legend
ly = 128; s.t(0, ly, 'Legend', 12.5, INK, 600)
s.l(0, ly + 18, 40, ly + 18, PW, 2.6); s.t(48, ly + 22, 'power, 24 V', 12, INK)
s.l(0, ly + 38, 40, ly + 38, MN, 2.6); s.t(48, ly + 42, 'power, 120 V', 12, INK)
s.l(0, ly + 58, 40, ly + 58, LO, 1.4); s.t(48, ly + 62, 'logic', 12, INK)
s.l(0, ly + 78, 40, ly + 78, GR, 1.4, '5 4'); s.t(48, ly + 82, 'not designed', 12, INK)
for i, k in enumerate(['built', 'bought', 'designed', 'proposed', 'unknown']):
    c, t = SC[k]; s.r(0, ly + 94 + 19 * i, 14, 12, '#fff', c, 1.8); s.t(22, ly + 105 + 19 * i, t, 12, c, 600)

# station link
dev(184, 270, 136, 64, 'Station link', 'unknown', ['J5 to an adapter, or', 'RS-485 via the card'], tag='NOT SETTLED')
lo('M320 304H352', '5 4')

# board
bx0, by0, bw, bh = 352, 122, 300, 214
s.r(bx0, by0, bw, bh, '#fff', BL, 2.2)
s.t(bx0 + 10, by0 + 18, 'Rev H control board, no. 2', 13, INK, 600, 'start', 0)
s.t(bx0 + 10, by0 + 33, 'DESIGNED; use for the fridge PROPOSED', 12, BL, 600, 'start', 0)
for i, l in enumerate(['F1 3 A slow, 5 V buck, ESP32-S3-Zero', 'TMC2209 driver for the barrel motor', 'Inputs: 5 usable (IN5 not connected)', 'Two switches per input by resistors:', '  proposed, not verified', 'Program: none for this machine;', '  main branch draft is a servo and', '  Peltier placeholder, never built']):
    s.t(bx0 + 10, by0 + 51 + 14 * i, l, 12, GR, 400, 'start', 0)
def stub(x, y, name, side):
    if side == 'top': s.t(x, y + 15, name, 12, INK, 600, 'middle', 0)
    if side == 'bot': s.t(x, y - 6, name, 12, INK, 600, 'middle', 0)
    if side == 'left': s.t(x + 6, y + 4, name, 12, INK, 600, 'start', 0)
    if side == 'right': s.t(x - 6, y + 4, name, 12, INK, 600, 'end', 0)
    s.c(x, y, 3, '#fff', INK, 1.4)
stub(600, by0, 'J1', 'top'); stub(bx0, 304, 'J5', 'left')
stub(bx0 + bw, 150, 'J3', 'right'); stub(bx0 + bw, 222, 'IN1 to IN6', 'right'); stub(bx0 + bw, 290, 'J7', 'right'); stub(bx0 + bw, 318, 'J8', 'right')
for x, n in [(420, 'J6'), (490, 'J9'), (566, 'J2.2'), (618, 'J2.1')]:
    stub(x, by0 + bh, n, 'bot')

# right, row 2
dev(690, 122, 270, 70, 'Barrel motor, NEMA 17', 'designed', ['0.59 N.m holding, direct on the shaft', 'motor lead: not designed'])
pw('M655 150H690')
dev(690, 200, 270, 108, 'Switches and probe, 2 per input', 'proposed', ['IN1 barrel HOME; LOAD (designed)', 'IN2 door closed; can waiting', 'IN3 outlet jammed; cart at bottom', 'IN4 HOME copy; feed live (optos)', 'IN6 10 k thermistor, alone'])
lo('M655 222H690')
dev(690, 316, 270, 56, 'Fan in the cold box, 5 V', 'proposed', ['J7 is also the alive pulse: not settled'])
lo('M655 290H678V340H690')

# row 3 left
dev(0, 388, 162, 54, 'Station stop ES1', 'unknown', ['shared with the lift; W25'], tag='NOT CHOSEN')
dev(0, 450, 162, 70, 'Loading lift contacts', 'proposed', ['cart at bottom, guard shut', 'W22: 0.20 mm2 (24 AWG)'])
dev(0, 528, 162, 70, 'Barrel hold', 'unknown', ['brake, self-locking stage', 'or counterweight'], tag='NOT CHOSEN')
lo('M162 415H190'); lo('M162 485H190'); lo('M162 563H190', '5 4')

# card
cx0, cy0, cw, ch = 190, 384, 462, 214
s.r(cx0, cy0, cw, ch, '#fff', GR, 1.8)
s.t(cx0 + 10, cy0 + 18, 'Fridge machine card', 13, INK, 600, 'start', 0)
s.t(cx0 + 10, cy0 + 33, 'PROPOSED (coordinator)', 12, GR, 600, 'start', 0)
L = ['SR safety relay, not chosen: ES1 channels on W25',
     '**J2 loop**: SR-1, K-P, K-RUN in the motor feed',
     '**K-P chain**: barrel HOME, or lift cart at bottom and',
     '  lift guard shut (W22, 34 mA); then fridge door shut',
     '**Effect**: the barrel leaves HOME only with the cart',
     '  at the bottom, guard and door shut',
     '**K-RUN**: drops when the J7 alive pulses stop',
     '**J9**: transistor for a brake; brake not chosen',
     '**J6**: opto, SR in = run']
for i, l in enumerate(L): s.t(cx0 + 10, cy0 + 52 + 17 * i, l, 12, INK, 400, 'start', 0)
for x in (420, 490): lo(f'M{x} {by0 + bh}V{cy0}')
pw(f'M566 {by0 + bh}V{cy0}'); pw(f'M618 {by0 + bh}V{cy0}')

# row 3 right: 120 V
dev(690, 392, 270, 66, 'Plug-in relay box, 120 V', 'unknown', ['trigger: J8, 5 V via 330 ohm, low at start', 'required: off when the trigger is dark'], tag='NOT CHOSEN')
lo('M655 318H666V425H690')
dev(690, 466, 270, 56, 'Cooling unit', 'unknown', ['donor compressor loop, or a small fridge on top'], tag='NOT CHOSEN; FRIDGE PARKED')
dev(690, 530, 270, 68, '120 V outlet, own circuit, GFCI', 'unknown', ['not in the fit-out scope yet', 'stays on in a master stop'], tag='NOT KNOWN')
mn('M690 566H682V446H690'); mn('M944 466V458')

foot = ('Whole fridge: concept designed, parked until a cooling unit is chosen; nothing printed or built. Barrel, motor and the HOME and LOAD switches: lift designer&rsquo;s design. '
        'Card, chain and input use: coordinator&rsquo;s paper design. Machines from the 24 V main: host intent, not designed; stop, fusing, 0 V separation being explored (coordinator); master stop to be revised for it. Release sequence: see Fridge: One Can per Order. Control enclosure (Columbia Brewery) proposed on top of the fridge (host); the small-fridge cooling option also sits on top: to be coordinated. '
        'Sources: fridge issue comments of 20 to 27 December; lift control board order comments of 21 December; lift and hatch design (proposed); stop design (proposed); host decisions; host answer of 28 December.')
finish(__file__, land('Fridge: Hardware, Power and Logic', s.html(), foot=foot))
