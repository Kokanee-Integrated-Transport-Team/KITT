import os, sys, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

s = Lad(960, 372)
# ---- end view along the track, 2.0 px per mm
k = 2.0; CX, RY = 122, 296
PX, PY = CX + 88 * k, RY - 16 * k
s.t(0, 14, 'End view along the track, to scale (proposed)', 13.5, INK, 600)
s.l(0, RY + 10, 440, RY + 10, INK, 1.2)
s.r(CX - 26 * k, RY + 4, 52 * k, 6, '#b9a38a', INK, 1)
for dx in (-8.25, 8.25): s.r(CX + dx * k - 3, RY - 2, 6, 8, '#8f9099', INK, 1)
x0, x1, yt = CX - 22.5 * k, CX + 22.5 * k, RY - 80 * k
s.p(f'M{x0} {RY}V{yt}H{x1}V{RY}', GR, 1.1, dash='5 3'); s.t(CX, yt - 8, 'train outline 45 x 80 mm', 12, GR, 400, 'middle')
s.l(CX, yt - 2, CX, RY + 16, GR, .9, '7 3 2 3')
for dx in (-30, 30): s.p(f'M{CX+dx*k-1.5} {RY}v{-12*k}h3v{12*k}z', INK, 1, '#fff')
s.l(CX - 40 * k, RY - 10 * k, CX + 30 * k, RY - 10 * k, RD, 1.3, '4 3')
s.p(f'M{PX-27} {RY}V{RY-36*k}H{PX+27}V{RY}z', INK, 1.2, '#e3e4e8')
s.t(PX + 34, RY - 50, 'bungalow', 12, INK); s.t(PX + 34, RY - 36, '34 x 30 x 36 mm,', 12, GR); s.t(PX + 34, RY - 22, 'servo AD002', 12, GR); s.t(PX + 34, RY - 8, 'inside', 12, GR)
s.add(f'<path d="M{PX-45*k:.1f} {PY:.1f}A{45*k:.1f} {45*k:.1f} 0 0 1 {PX:.1f} {PY-45*k:.1f}" fill="none" stroke="{BL}" stroke-width="1.2" stroke-dasharray="4 3"/>')
s.t(PX + 8, PY - 45 * k + 4, 'shield discs, r 45 mm', 12, BL)
L = 113 * k
s.l(PX, PY, PX - L, PY, RD, 3.4); s.l(PX - 61 * k, PY, PX - 46 * k, PY, '#fff', 1.4)
for d in (6, 22, 38): s.c(PX - L + d * k, PY, 3, RD, '#fff', 1)
a = math.radians(85); tx, ty = PX - L * math.cos(a), PY - L * math.sin(a)
s.l(PX, PY, tx, ty, RD, 2.2, '6 3'); s.c(PX, PY, 4, '#fff', INK, 1.4)
s.t(tx + 10, ty + 8, 'up: 85 degrees', 12, INK, 600); s.t(tx + 10, ty + 22, '"up" switch closed', 12, GR); s.t(tx + 10, ty + 36, 'from 75 degrees', 12, GR)
s.t(PX - L, PY - 12, 'down', 12, INK, 600)
s.tt(0, RY + 28, ['blade 113 mm, 3 red lamps; bending neck (white) 46 to 61 mm', 'from the pivot; down: 16 mm above the rail, "down" switch closed', 'below 3 degrees; beam (red dashed) 10 mm above the rail, under', 'the blade; tray edges 30 mm from the track centre; pivot 88 mm from it'], 12, GR, dy=14, head=0)
# ---- servo power and K-ARM, right
X0 = 578
s.t(460, 14, 'Servo power: only while the rails are dead', 13.5, INK, 600)
x, _ = s.row(62, 'Servo feed', '12 V node, 2 A fuse', [('K-ARM', 'servo relay', 1), ('K-R1', 'rest contact', 1), ('K-R2', 'rest contact', 1)], None, 1, x0=X0, pitch=78, tail=12)
s.box(x, 62, '5 V converters, servos', 134, 1, fill=1)
x, _ = s.row(140, 'K-ARM coil', 'from clear line 1', [('T1', 'photorelay', 1), ('SR-3', 'stop relay', 1)], ('K-ARM coil', 98, 'coil'), 1, x0=X0, pitch=78, tail=12)
s.tt(460, 192, ['Drawn HELD: rails dead, both K-R at rest, servo fed.', 'Stop button or frozen program drops K-ARM: arm stays where it is.', 'Rails live only with both "up" switches closed (clear lines, previous page).', 'Arm signals: two heads, red over red = stop, red over yellow = restricting.', 'Node A pins: 65 of 65 used, none spare; node B: 63, 2 spare.'], 12, GR, dy=15.5, hc=INK)

# ---- plan at A, to scale along the track
PC, KM, YP = 712, 210, 318
s.t(460, 282, 'Plan at A, to scale: arms 0.45 m from the can (B: 0.48 m)', 13.5, INK, 600)
s.l(470, YP, 950, YP, GN, 3)
for m in (-1.0, 1.0): s.l(PC + m * KM, YP - 9, PC + m * KM, YP + 9, INK, 1.6)
s.t(PC - KM + 4, YP + 22, 'rail cut', 12, GR); s.t(PC + KM - 4, YP + 22, 'rail cut', 12, GR, 400, 'end')
s.r(PC - 7, YP - 16, 14, 12, AM, AMD, 1); s.l(PC, YP - 22, PC, YP + 12, INK, 1, '6 3 2 3')
for m, n in ((-0.45, 'A-1'), (0.45, 'A-2')):
    x = PC + m * KM; s.l(x, YP - 2, x + (14 if m < 0 else -14), YP - 2, RD, 3); s.c(x, YP - 2, 2.5, '#fff', INK, 1); s.t(x, YP - 12, n, 12, RD, 600, 'middle')
s.t(PC, YP + 22, 'can', 12, INK, 400, 'middle')
s.t(PC, YP + 36, 'cuts at 1.00 m each side in the backing design; length not decided', 12, GR, 400, 'middle')

heads = ['s', 'Loading at A, pulled, 45 s lift stop']
rows = [('0', 'arm lamps flash, both arms rise, 20 s before the train needs the signal'), ('6 to 7', 'both proven up'), ('16', 'RELEASE, relay test; rails live 16.5 to 19.5'),
        ('52.2', 'car in place, speed 0'), ('52.5', 'HOLD: red over red, blue on, amber flashes, arms start down'), ('88.2', 'arms rise; both clear switches seen open after HOLD'),
        ('97.2', 'machine clear, RELEASE, train leaves'), ('117.8', 'HOLD, arms down in 10 s')]
left = '<h2>Timing at A <span>(third version, all estimates)</span></h2>' + table(heads, rows, (52, None)) + '<p style="margin-top:3px">Decided 20 s lift stop: the arms are fully down for less than 2 s; shortest possible stop about 19.6 s.</p>'
right = '<h2>Status, faults and open rules</h2>' + ul([
    '<b>Decided:</b> four arms in Phase 1 (A-1, A-2, B-1, B-2), at both ends of the dead rails; servo only, an arm stays where it is on a power cut. Design ' + st('proposed') + '; 8 servos ' + st('bought') + '.',
    '<b>Faults:</b> stuck up: FAULT, no beer there; half way: FAULT after 8 s up or 14 s down; "down" with its beam clear: blade missing, FAULT.',
    '<b class="rd">Not covered by wire:</b> an "up" switch stuck closed; found by the program whenever that arm is down.',
    '<b class="rd">Power cut with the arms at B down:</b> they stay across the main track; the loop stands until an operator presses RESET B.',
    '<b>Not settled:</b> rest position at B (decided down by default; design rests up); time limit (decided 60 s up per raise; design 47 s of live rails).'])
body = s.html() + f'<div class="row" style="margin-top:4px;gap:22px"><div style="flex:1">{left}</div><div style="flex:1.18">{right}</div></div>'
foot = ('Arms 0.45 m (A) and 0.48 m (B) from the can\'s place; 6 s up, 10 s down, like a Canadian crossing gate. The dead rails remain the barrier; the arm shows it. Forces: at most 0.5 N down and 5 N up (decided). '
        'Sources: barrier arms design, third version of 25 December (sections 1, 3 to 7), proposed; host decisions of 23 and 25 December; spending and decision records for the servos.')
finish(__file__, land('Barrier Arms at the Lifts', body, foot=foot))
