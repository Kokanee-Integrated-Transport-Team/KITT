import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# One controller for two turnouts: decision in force, the study ordered, pin and port counts, what independence is lost. Facts: sources.md.
s = S(720, 196)
def arr(x0, title, col, shared):
    s.t(x0, 14, title, 13, col, 600)
    s.r(x0 + 90, 28, 150, 28, '#fff', INK, 1.4, 4); s.t(x0 + 165, 47, 'Pi and EX-RAIL', 12.5, INK, 600, 'middle', 0)
    ty = 160
    s.l(x0, ty, x0 + 330, ty, GR, 3)
    for tx in (x0 + 60, x0 + 270):
        s.l(tx - 22, ty + 8, tx + 22, ty - 8, INK, 3); s.c(tx, ty, 4, INK, INK, 0)
    if not shared:
        for cx in (x0 + 60, x0 + 270):
            s.r(cx - 48, 92, 96, 30, '#fff', GN, 1.6, 4); s.t(cx, 112, 'Mega', 12.5, INK, 600, 'middle', 0)
            s.l(cx, 122, cx, ty - 6, AMD, 2.4); s.l(cx, 92, x0 + 165, 56, GN, 1.6)
        s.t(x0 + 165, 186, 'two controllers, two confirmations', 12, GR, 400, 'middle')
    else:
        s.r(x0 + 117, 92, 96, 30, '#fff', RD, 1.6, 4); s.t(x0 + 165, 112, 'one Mega', 12.5, INK, 600, 'middle', 0)
        s.l(x0 + 160, 92, x0 + 160, 56, RD, 1.6); s.l(x0 + 170, 92, x0 + 170, 56, RD, 1.6)
        s.p(f'M{x0+125} 122L{x0+60} {ty-6}', AMD, 2.4); s.p(f'M{x0+205} 122L{x0+270} {ty-6}', AMD, 2.4)
        s.t(x0 + 165, 186, 'both confirmations from one controller', 12, GR, 400, 'middle')
arr(0, 'Decided: one controller per turnout', GN, 0)
arr(380, 'Under study: one Mega for a siding pair', RD, 1)
cmp = table(['Item', 'One controller per turnout', 'One Mega for both turnouts'], [
    ('Standing', 'decided, close pairs included; in force', 'study ordered; no result yet'),
    ('Mega pins needed', '54 of 68 (draft); 53, 56 or 58 in other drafts', 'over 80; about 83 of 68'),
    ('Reader serial ports', '3 readers on Serial 1 to 3', '6 readers, 3 hardware serial ports'),
    ('Confirmations that the points are set', 'two, from two controllers', 'two, both from one controller'),
    ('A stopped controller affects', 'one turnout', 'two turnouts; both UNKNOWN, signals at Stop'),
    ('Price comparison', 'not in the sources read', 'not in the sources read')], (188, 236, None))
notes = ul(['<b>Decision in force:</b> one controller per turnout, close pairs included, so each turnout of a pair keeps its own two confirmations.',
            '<b>Studies ordered:</b> one Mega for both turnouts of a siding, with design, failure analysis and price; and Mega against Nano, per turnout or per pair. The decision stays until the owners decide.',
            '<b>Hardware check:</b> one hut for two turnouts on one Mega is not possible as drawn: about 83 pins needed of 68, and 3 serial ports.',
            '<b>Earlier analysis</b> (before readers, with lamps on a PCA9685): one Mega could run 4 turnouts on direct pins; a shared pair loses the independence of the two confirmations.',
            '<b>Controller board:</b> the Mega per turnout is the working assumption until the Phase 5 evaluation.'])
P1 = [('DCC taps A, B', 'D3, A12', '2'), ('CAN controller', 'D2, D50 to D53', '5'), ('Servo power, signal', 'D6, D9', '2'), ('Keep-alive pulse', 'D7', '1'),
      ('Frog enable', 'D8', '1'), ('IR carrier, enables, receivers', 'D10, D25 to D27, D34 to D36', '7'), ('Contacts X, A, B; rail readback', 'D28, D30, D31; D29', '4')]
P2 = [('BD20 inputs, loop-backs', 'D32, D33; D11, D12', '4'), ('Signal lamps', 'D37 to D48', '12'), ('Block lights', 'D49, A0 to A2', '4'),
      ('RFID readers', 'D14 to D19', '6'), ('Clock (TC-01)', 'D20, D21', '2'), ('Node id straps', 'A8 to A11', '4'), ('Total, one turnout', '', '54 of 68')]
W2 = (150, None, 52)
pins = f'<div class="row" style="gap:18px"><div style="flex:1">{table(["Function", "Pins", "No."], P1, W2, num=(2,))}</div><div style="flex:1">{table(["Function", "Pins", "No."], P2, W2, num=(2,))}</div></div>'
body = f'{s.html()}<div style="margin-top:8px">{cmp}</div><h2>Basis</h2>{notes}<h2>Pin Budget of One Turnout Hut <span>(test-oval draft)</span></h2>{pins}<p style="margin-top:4px">A second turnout on the same Mega adds its own servo, frog, beams, contacts, lamps and readers; the hardware check counts about 83 pins in all.</p>'
finish(__file__, port('One Controller for Two Turnouts', body,
    foot='Study result, design of a shared board and prices: not known; the coordinator reports them to the owners. Nothing is built.<br>Sources: host decisions of 20, 21 and 25 December; test-oval system draft (marked do not build) and its backup; host-question sheets of 25 December; full-size connection check of 25 December; turnout interlock review of 21 December.'))
