import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

SC = {'built': (GN, 'BUILT, TESTED'), 'bought': (AMD, 'BOUGHT'), 'designed': (BL, 'DESIGNED'), 'proposed': (GR, 'PROPOSED'), 'unknown': (RD, 'NOT KNOWN')}
PW, LO, TR = INK, BL, GN
s = S(960, 598)

def dev(x, y, w, h, head, k, lines=(), dash='', tag=None):
    c, t = SC[k]
    s.r(x, y, w, h, '#fff', c, 1.6, 0, dash)
    s.t(x + 7, y + 16, head, 12.5, INK, 600, 'start', 0)
    s.t(x + 7, y + 30, tag or t, 12, c, 600, 'start', 0)
    for i, l in enumerate(lines):
        s.t(x + 7, y + 45 + 14 * i, l, 12, GR, 400, 'start', 0)

def pw(d, dash=''): s.p(d, PW, 2.6, dash=dash)
def lo(d, dash=''): s.p(d, LO, 1.4, dash=dash)

# ---- row 1: supply chain
dev(0, 6, 104, 66, '120 V outlet', 'proposed', ['GFCI group G3'])
dev(124, 6, 204, 80, '24 V main supply, one only', 'unknown', ['buck converters in place of', 'separate 12 V supplies (host);', 'feeds the lift too: intended'], tag='NOT KNOWN: model and rating')
dev(348, 6, 128, 82, 'Master stop', 'proposed', ['4 A fuse, K-S1, K-S2:', 'drawn for one supply', 'per machine'])
dev(612, 6, 162, 66, 'Terminal block at A', 'proposed', ['100 uF 50 V and clamp', 'below 38 V, plus to minus'])
dev(796, 6, 164, 96, 'FLOW panel, 18 LEDs', 'designed', ['own 24 to 5 V, 1.5 A+; 1 A fuse', 'W39: 0.52 mm2 (20 AWG)', '5 V side: 0.82 mm2 (18 AWG)', 'about 1.1 A at full white (est.)'])
pw('M104 39H124'); pw('M328 39H348'); pw('M476 39H612'); pw('M774 39H796')
s.t(544, 32, 'W17, 4 to 8 m', 12, INK, 600, 'middle'); s.t(544, 56, '1.31 mm2 (16 AWG) pair', 12, GR, 400, 'middle')
# bus to card and drop to J1
pw('M618 72V96H190V400H204')
s.t(212, 111, 'W18: 0.52 mm2 (20 AWG), 1 A fuses, to the machine card', 12, INK, 400, 'start')
pw('M646 72V106H600V122'); s.t(653, 117, 'W18: 1.31 mm2 (16 AWG), to J1', 12, INK, 400, 'start')

# ---- legend (left, row 2)
ly = 136; s.t(0, ly, 'Legend', 12.5, INK, 600)
s.l(0, ly + 18, 40, ly + 18, PW, 2.6); s.t(48, ly + 22, 'power, 24 V', 12, INK)
s.l(0, ly + 38, 40, ly + 38, LO, 1.4); s.t(48, ly + 42, 'logic', 12, INK)
s.l(0, ly + 56, 40, ly + 56, TR, 2.2); s.l(0, ly + 61, 40, ly + 61, TR, 2.2); s.t(48, ly + 63, 'track, DCC', 12, INK)
s.l(0, ly + 80, 40, ly + 80, GR, 1.4, '5 4'); s.t(48, ly + 84, 'not designed', 12, INK)
for i, k in enumerate(['built', 'bought', 'designed', 'proposed', 'unknown']):
    c, t = SC[k]; s.r(0, ly + 96 + 19 * i, 14, 12, '#fff', c, 1.8); s.t(22, ly + 107 + 19 * i, t, 12, c, 600)

# ---- Pi chain
dev(206, 122, 124, 50, 'Main computer', 'bought', [], tag='ORDERED (host)')
dev(206, 196, 124, 50, 'USB isolator, rated', 'unknown', [], tag='NOT CHOSEN')
dev(206, 270, 124, 64, 'USB-serial adapter', 'unknown', ['FTDI or CP2102N class'], tag='NOT CHOSEN')
lo('M268 196V172'); lo('M268 270V246'); s.t(274, 188, 'USB', 12, GR); s.t(274, 262, 'USB', 12, GR)
lo('M268 334V384', '5 4'); s.t(0, 344, 'Dashed: J5 to the card, then', 12, GR); s.t(0, 359, 'RS-485 to the main computer;', 12, GR); s.t(0, 374, 'link choice not settled', 12, GR)

# ---- Rev H board
bx0, by0, bw, bh = 352, 122, 300, 214
s.r(bx0, by0, bw, bh, '#fff', BL, 2.2)
s.t(bx0 + 10, by0 + 18, 'Rev H control board, 100 x 40 mm', 13, INK, 600, 'start', 0)
s.t(bx0 + 10, by0 + 33, 'DESIGNED: 10 ordered, not received', 12, BL, 600, 'start', 0)
for i, l in enumerate(['F1 3 A slow, D1, 5 V buck U1 (3 A)', 'ESP32-S3-Zero controller', 'TMC2209 stepper driver U2', 'ISO7742 isolator U4 on J5', 'Inputs: 10 k pull-up, 4.7 k, 100 nF', '**J5**: UART 115200 8N1, text lines', '  in: GO, STOP, RESET; out: STATE, BEER,', '  LOADED, DONE, HB once a second', '**J6** STOP: closed = run; open = STOP']):
    s.t(bx0 + 10, by0 + 51 + 14 * i, l, 12, GR if i < 5 else INK, 400, 'start', 0)
# connector stubs
def stub(x, y, name, side):
    if side == 'top': s.t(x, y + 15, name, 12, INK, 600, 'middle', 0)
    if side == 'bot': s.t(x, y - 6, name, 12, INK, 600, 'middle', 0)
    if side == 'left': s.t(x + 6, y + 4, name, 12, INK, 600, 'start', 0)
    if side == 'right': s.t(x - 6, y + 4, name, 12, INK, 600, 'end', 0)
    s.c(x, y, 3, '#fff', INK, 1.4)
stub(600, by0, 'J1', 'top')
stub(bx0, 304, 'J5 serial', 'left'); lo('M330 304H349'); s.t(338, 296, '', 12)
stub(bx0 + bw, 150, 'J3', 'right'); stub(bx0 + bw, 214, 'J8', 'right'); stub(bx0 + bw, 286, 'IN1 to IN6', 'right')
for x, n in [(380, 'J6'), (422, 'J7'), (464, 'J9'), (560, 'J2.2'), (612, 'J2.1')]:
    stub(x, by0 + bh, n, 'bot')

# ---- right devices, row 2
dev(690, 122, 270, 70, 'Stepper motor', 'unknown', ['stated: NEMA 17, 17HS19-2004S1 (label not read)', 'W21 4 x 0.33 mm2, 1 to 3 m; GT2, 80 steps/mm'], tag='MACHINE BUILT; TYPE NOT CONFIRMED')
pw('M655 150H690')
dev(690, 200, 270, 70, '202 WS2812 LEDs (6, 8, 90, 8, 90)', 'designed', ['W64: 3 x 0.33 mm2 (22 AWG), 5 V, data', 'code limits the chain to 1200 mA'], tag='AS CODED')
lo('M655 214H690')
dev(690, 278, 270, 94, 'Machine switches, as coded', 'unknown', ['IN1 bottom, IN3 top limit: NC', 'IN2 beer on cart: NO, held 1 s', 'IN4 beer on train: NO, held 300 ms', 'IN6 reset button: NO, held 1 s'], tag='TYPES NOT KNOWN')
lo('M655 286H690')

# ---- row 3 left: buttons
dev(0, 392, 162, 54, 'Station stop ES1', 'unknown', ['latching, 4 NC blocks'], tag='NOT CHOSEN')
dev(0, 456, 162, 54, 'RESET A', 'unknown', ['3 NO blocks'], tag='NOT CHOSEN')
dev(0, 520, 162, 54, 'HOME A, hold to run', 'unknown', ['1 NO'], tag='NOT CHOSEN')
lo('M162 419H204'); lo('M162 483H204'); lo('M162 547H204')
s.t(166, 412, '2 ch.', 12, GR)

# ---- machine card
cx0, cy0, cw, ch = 204, 384, 448, 194
s.r(cx0, cy0, cw, ch, '#fff', GR, 1.8)
s.t(cx0 + 10, cy0 + 18, 'Machine card at A, about 100 x 80 mm', 13, INK, 600, 'start', 0)
s.t(cx0 + 10, cy0 + 33, 'PROPOSED (coordinator); relays below', 12, GR, 600, 'start', 0)
L = ['SR safety relay, not chosen: ES1 2 channels, reset by RESET A',
     '**SR-1** in J2 loop; **SR-2** brake; **SR-3, SR-4** rail clear lines',
     '**K-P** G7SA-2A2B 24 V: in = motor and brake may have power',
     '**K-RUN** G7SA-3A1B 24 V: out if J7 pulses stop about 0.1 s',
     '**J2 loop** W19 0.33 mm2 (22 AWG), under 0.3 m: SR-1, K-P,',
     '  K-RUN, 3 A diode, 22 ohm soft charge (bypassed)',
     '**J6** W61: opto lit = SR in = run; **J9** W63: brake transistor',
     '**K-P chain**: RD, then Z1 and Z2, or CS, or HOME A; guard']
for i, l in enumerate(L): s.t(cx0 + 10, cy0 + 52 + 17 * i, l, 12, INK, 400, 'start', 0)
# drops board -> card
for x in (380, 422, 464): lo(f'M{x} {by0 + bh}V{cy0}')
pw(f'M560 {by0 + bh}V{cy0}'); pw(f'M612 {by0 + bh}V{cy0}')

# ---- row 3 right: brake, node, rails
dev(690, 384, 270, 84, 'Power-off brake', 'unknown', ['24 V release, 0.5 Nm+, 0.5 A or less', 'W20: 2 x 0.52 mm2 (20 AWG), 2 m, 1 A'], tag='NOT FITTED; REQUIRED; PART NOT CHOSEN')
pw('M652 430H690')
dev(690, 478, 270, 70, 'Zone node A (Arduino Mega)', 'proposed', ['12 V by buck converter, 24 V main', 'W11: RD and CS lines to the card'])
lo('M652 512H690'); lo('M652 528H690')
s.t(671, 506, 'RD', 12, LO, 600, 'middle'); s.t(671, 543, 'CS', 12, LO, 600, 'middle')
s.l(690, 568, 960, 568, TR, 2.2); s.l(690, 574, 960, 574, TR, 2.2)
s.t(690, 592, 'Rails at A, DCC 15 V: K-R1, K-R2 working contacts', 12, INK, 400, 'start')
lo('M800 548V566')

foot = ('Machine: built and working by the lift designer&rsquo;s statement, no test record; Rev G program: motor 20 mm/s on the breadboard, full sequence not confirmed (4 December). '
        'Rev H: designed, not built or tested. Everything else: coordinator&rsquo;s paper design. Brake is required by the host and not waived. 24 V: one main with buck converters in place of separate supplies (host); lift worst case 3.0 A (est., coordinator). Machines on the main: host intent, not designed; stop, fusing, 0 V separation being explored (coordinator); master stop to be revised for it. Main computer runs R.O.N.A.L.D.; replacement ordered (host). '
        'Sources: lift control board files; order station branch firmware; lift and hatch design, stop design (proposed); host, 25 to 28 December; designer&rsquo;s comments.')
finish(__file__, land('Loading Lift: Hardware, Power and Logic', s.html(), foot=foot))
