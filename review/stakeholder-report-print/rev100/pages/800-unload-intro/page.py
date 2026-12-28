import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

# ---- section through the wall at B, track seen end-on, with a break in the C-beam ----------
# heights above the floor from the lift designer's model (rail top 2400); q = 0.45 px per mm
s = S(372, 312)
q = 0.45
def Yh(h): return 12 + (2520 - h) * q if h >= 2250 else 156 + (1200 - h) * q
W = 112                                            # wall face
s.r(W - 12, 2, 12, 306, 'url(#ha)', GR, 1)
CB = 18                                            # C-beam depth, schematic
s.r(W, Yh(2473), CB, Yh(2250) - Yh(2473), '#fff', INK, 1.4); s.r(W, Yh(1200), CB, Yh(973) - Yh(1200), '#fff', INK, 1.4)
for y0 in (Yh(2250) + 4, Yh(1200) - 4):            # break marks
    s.p(f'M{W-4} {y0}l8 -4l8 8l8 -4', GR, 1.2)
# shelf, track, car, can (schematic widths)
yr = Yh(2400); xt = W + 193 * q
s.r(W + CB + 34, yr + 3, 190, 7, LG, GR, 1)
for dx in (-4, 4): s.r(xt + dx - 1.5, yr - 1, 3, 4, INK, INK, 0)
s.r(xt - 14, yr - 9, 28, 6, LG, GR, 1); s.c(xt, yr - 22, 13, AM, AMD, 1.2)
# unloader: plates, rods at 96 above the rail, room tower
s.p(f'M{xt-24} {yr-7}l10 -5', BL, 4); s.p(f'M{xt+25} {yr-8}l-10 -5', BL, 4)
s.l(W + CB + 22, yr - 96 * q, xt + 70, yr - 96 * q, GR, 2.4)
s.r(xt + 50, yr - 118 * q, 30, 118 * q - 2, '#fff', GR, 1.2)
# gondola at the top: floor 2411, can centre 2444 (pick-up values plus travel 1350)
def gond(h0, can=1):
    y = Yh(h0); s.p(f'M{W+CB+2} {y-24}V{y}H{W+CB+40}V{y-8}', INK, 1.6)
    if can: s.c(W + CB + 20, y - 14, 12, AM, AMD, 1.1)
gond(2411)
s.ar(xt - 16, yr - 34, W + CB + 32, yr - 30, AMD, 1.4)
# descent arrow, gondola at the pick-up, tray with the can
s.ar(W + CB + 50, Yh(2330), W + CB + 50, Yh(2255), BL, 1.4); s.ar(W + CB + 50, Yh(1195), W + CB + 50, Yh(1110), BL, 1.4)
gond(1061, 0)
yt = Yh(1061) + 10
s.p(f'M{W+CB} {yt}L{W+CB+12} {yt+4}L{W+93*q*2.2:.1f} {yt+9}l8 -10', INK, 1.8)
s.c(W + 93 * q * 2.2 - 8, yt - 4, 12, AM, AMD, 1.1)
for x in (W + CB + 14, W + CB + 24): s.l(x, yt + 3, x, Yh(1061) - 8, GR, 2)
# motor and cover, stop pod beside the lift
s.r(W + 1, Yh(963), CB - 2, 48 * q, LG, INK, 1.2)
s.r(W - 34, Yh(1100) - 9, 18, 18, '#fff', RD, 1.4, 0, '3 2'); s.c(W - 25, Yh(1100), 5, RD, RD)
# height labels on the left (end-anchored)
def hl(h, txt, y=None, x2=None):
    yy = Yh(h) if y is None else y
    s.t(W - 40 if x2 else W - 18, yy + 4, txt, 12, GR, 400, 'end');
hl(2473, 'C-beam top 2473'); hl(2400, 'rail top 2400'); hl(2411, '', None)
s.t(W - 40, Yh(1100) + 4, 'stop 1100 (est.)', 12, RD, 400, 'end')
s.t(W - 18, Yh(1061) + 18, 'pick-up floor 1061', 12, GR, 400, 'end')
s.t(W - 18, Yh(973) + 4, 'C-beam 973', 12, GR, 400, 'end')
s.t(W - 18, Yh(930) + 4, 'motor 915 to 963', 12, GR, 400, 'end')
# stage numbers
def n(x, y, i): s.c(x, y, 9, BL, BL, 0); s.t(x, y + 4.3, str(i), 12, '#fff', 600, 'middle', 0)
n(xt + 30, yr + 22, 1); n(xt + 44, yr - 24, 2); n(W + CB + 60, Yh(2411) - 30, 3); n(xt - 8, yr + 24, 4); n(W + CB + 66, Yh(1150), 5); n(W + 93 * q * 2.2 + 16, yt - 8, 6)
s.t(W + CB + 60, 306, 'mm above the floor, model', 12, GR)
s.t(xt + 50, yr - 118 * q - 6, 'room tower', 12, GR); s.lead(W + CB + 30, yr + 30, W + CB + 30, Yh(2411) + 1); s.t(W + CB + 4, yr + 44, 'gondola', 12, GR)
s.t(W + CB + 64, yt + 26, 'catch tray', 12, GR); s.t(W + CB + 4, Yh(2250) + 14, 'C-beam', 12, GR)

steps = ul(['<b>1 Train stops</b> with the car at the plates. Light beam 1 (an infrared pair the can breaks) sees the can. The car-in-position sensor is not designed.',
            '<b>2 Plates close:</b> 8.5 mm at low force, then on to 29.5 mm at lift force. Both edges meet the can at 11.0 mm; at 27.2 mm it rolls over the wall plate edge.',
            '<b>3 Can rolls</b> down the wall plate into the gondola at the top. The top beam must see it within 3 s.',
            '<b>4 Plates open</b> to HOME; the train may leave. Message to the Pi and rail cut at B not designed.',
            '<b>5 Gondola runs down</b> 1350 mm at 30 mm/s. Over the last 15 mm two screw pegs roll the can over the lip into the tray.',
            '<b>6 Recipient takes the can</b>; the tray beam clears. The gondola returns to the top switch and the magnet catch.'])
note = '<p style="color:#6c6d6f;font-size:12px;line-height:1.3;margin-top:4px">Heights from the lift designer&rsquo;s model, rail top 2400 mm. Planning value for the rail: about 2300 mm; the lift designer drafted two ways to lower the lift. Site measurement before the C-beam is cut.</p>'
top = f'<div class="row" style="gap:16px">{s.html()}<div style="flex:1;margin-top:2px">{steps}{note}</div></div>'

rows = [
    ('Unloader (two-plate lifter)', 'Gantry on two 8 mm rods; one NEMA 17, one pinion between two racks; two plates', st('designed') + ' motor, switches ' + st('bought')),
    ('Wall lift', 'C-beam 40 x 80 x 1500; T8 screw, 8 mm lead; cart; gondola; magnet catch', st('designed') + ' cart, motor ' + st('bought')),
    ('Catch tray, option E', 'Slim printed tray on the C-beam; two M5 x 60 screw pegs; light bar', st('proposed') + ' draft, host&rsquo;s choice'),
    ('Controls and power', 'Rev H board A (unloader) and B (wall lift); 24 V supply LRS-75-24', 'Rev H ' + st('bought') + ' supply ' + st('designed')),
    ('Station firmware', 'Two bench scripts only, one mechanism each', st('unknown') + ' not written'),
    ('Stop button', 'Type and contacts set by the stop design; 4 NC proposed at B', st('proposed'))]
t1 = table(['Assembly', 'Main parts', 'Status'], rows, (156, 340, None))
rules = [
    ('Plates open without power', 'A spring opens the plates', 'No spring; waiver asked for again (a request)'),
    ('Wall lift holds without power', 'Brake, or all three: fixed tray, drop test with a full can and 24 V off, platform lifts off by hand', 'Tray fixed (designer); drop test not run; third condition to be explained; no brake output on Rev H'),
    ('Stop removes motor power', 'Each station stop removes its motor power directly, not through the Pi', 'Firmware input only; stop design proposes a relay contact in J2'),
    ('Safe state', 'On link loss, stop or power loss: plates open, can lowered', 'Bench script: driver off, no opening move'),
    ('Hand-over', 'Plates let go only onto a gondola proven at the top and empty', 'The two wall lift switches not designed'),
    ('Train release', 'When the unloader is proven clear and the rails are live; TAKEN typed at the Pi only closes the order', 'Unloader-clear switch, rail cut at B not designed'),
    ('Full tray', 'Wall lift&rsquo;s own board holds it at the top until the tray reads empty', 'Firmware not written; tray beam not chosen')]
t2 = table(['Rule', 'Required by the host', 'State of the design'], rules, (156, 282, None))
body = top + '<h2>Assemblies</h2>' + t1 + '<h2>Rules in Force and State of the Design</h2>' + t2
foot = ("Design files only: nothing is printed, built, wired or tested; no force, current, speed or time is measured. Rev H: the project&rsquo;s 24 V controller board, one ESP32-S3-Zero microcontroller and one TMC2209 stepper driver. "
        "Sources: lift designer's unloader, wall lift, catch tray and electronics files (draft, 26 December); lift designer's statements of 27 December; host decisions of 22 to 25 December.")
finish(__file__, port('Unloader and Wall Lift at B', body, foot=foot))
