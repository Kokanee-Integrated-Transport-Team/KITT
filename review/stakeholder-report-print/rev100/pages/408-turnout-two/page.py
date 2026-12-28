import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# One controller for two turnouts: the decision in force, the shared Mega under study, and the second reading by the next hut
# (the concept of sample page 140, which the host marked good). Facts: sources.md.
s = S(720, 214)
def arr(x0, title, col, kind):
    s.t(x0, 14, title, 13, col, 600)
    s.r(x0 + 56, 28, 120, 26, '#fff', INK, 1.4, 4); s.t(x0 + 116, 46, 'R.O.N.A.L.D.', 12.5, INK, 600, 'middle', 0)
    ty = 152; s.l(x0, ty, x0 + 232, ty, GR, 3)
    T = (x0 + 44, x0 + 188)
    for tx in T: s.l(tx - 18, ty + 7, tx + 18, ty - 7, INK, 3); s.c(tx, ty, 4, INK, INK, 0)
    if kind == 'two':
        for cx in T:
            s.r(cx - 40, 88, 80, 28, '#fff', GN, 1.6, 4); s.t(cx, 107, 'hut', 12.5, INK, 600, 'middle', 0)
            s.l(cx, 116, cx, ty - 5, AMD, 2.4); s.l(cx, 88, x0 + 116, 54, GN, 1.6)
        L = ['each hut reports its own turnout', 'a faulty hut cannot confirm', 'the whole route']
    elif kind == 'one':
        s.r(x0 + 76, 88, 80, 28, '#fff', RD, 1.6, 4); s.t(x0 + 116, 107, 'one hut', 12.5, INK, 600, 'middle', 0)
        s.l(x0 + 111, 88, x0 + 111, 54, RD, 1.6); s.l(x0 + 121, 88, x0 + 121, 54, RD, 1.6)
        s.p(f'M{x0+84} 116L{T[0]} {ty-5}', AMD, 2.4); s.p(f'M{x0+148} 116L{T[1]} {ty-5}', AMD, 2.4)
        L = ['both reports from one source', 'a faulty hut can confirm', 'both turnouts wrongly']
    else:
        s.r(x0, 88, 80, 28, '#fff', GN, 1.6, 4); s.t(x0 + 40, 107, 'hut', 12.5, INK, 600, 'middle', 0)
        s.r(x0 + 146, 88, 82, 28, '#fff', BL, 1.6, 4); s.t(x0 + 187, 107, 'next hut', 12.5, BL, 600, 'middle', 0)
        s.l(x0 + 40, 88, x0 + 116, 54, GN, 1.6); s.l(x0 + 190, 88, x0 + 116, 54, GN, 1.6)
        s.l(x0 + 40, 116, T[0], ty - 5, AMD, 2.4); s.l(x0 + 190, 116, T[1], ty - 5, AMD, 2.4)
        s.p(f'M{x0+170} 116L{T[0]+8} {ty-4}', BL, 1.4, dash='5 3')
        L = ['next hut reads the same switches', 'by its own two wires; both', 'answers must agree']
    for i, l in enumerate(L): s.t(x0, 176 + 15 * i, l, 12, GR)
arr(0, 'Decided: one hut per turnout', GN, 'two')
arr(244, 'Under study: one Mega for a pair', RD, 'one')
arr(488, 'Proposed: second reading', BL, 'second')
cmp = table(['Fault or item', 'One hut per turnout', 'One Mega for a pair', 'Second reading added'], [
    ('Standing', 'decided; in force', 'study ordered; no decision', 'proposed in the study'),
    ('Hut reports "proven" wrongly', '1 turnout at risk', '2 turnouts at risk', 'caught: both answers needed'),
    ('Hut moves points under a train', '1 turnout', '2 turnouts', 'not caught; seen afterwards'),
    ('Position switch stays pressed', 'not caught', 'not caught', 'not caught: same switch'),
    ('A stopped hut affects', '1 turnout', '2 turnouts', 'also the turnout it reads'),
    ('Mega pins', '54 of 68 (draft)', '83 or 84 of 68; 56 with registers', '2 spare pins per reading')], (178, 146, 176, None))
notes = ul(['<b>Decision in force:</b> one hut per turnout, close pairs included, so each turnout keeps its own two confirmations. The owners ordered the study of one Mega per siding pair; the decision stays until they decide.',
            '<b>Study result (paper study, 25 December):</b> keep one hut per turnout at every length. A shared Mega needs 83 or 84 pins (two counts), or 56 with four register chips for the lamps, and widens two faults: one hut can move either turnout, and the leads of both turnouts can be exchanged in one box. ' + st('proposed'),
            '<b>Second reading:</b> the next hut, never the pair\'s own, reads "main" and "proven" through its own two wires and reports in its own message; R.O.N.A.L.D. needs both answers. It checks a hut that lies, hangs or misreads, with or without a shared Mega. ' + st('proposed'),
            '<b>Not restored by any option:</b> points moved under a train by a faulty hut; a switch that stays pressed. Remedy proposed: at every move the old end must go off, and the new end must not come on sooner than the servo can travel; each switch checked with a gauge at commissioning.'])
P1 = [('DCC taps A, B', 'D3, A12', '2'), ('CAN controller', 'D2, D50 to D53', '5'), ('Servo power, signal', 'D6, D9', '2'), ('Keep-alive pulse', 'D7', '1'),
      ('Frog enable', 'D8', '1'), ('IR carrier, enables, receivers', 'D10, D25 to D27, D34 to D36', '7'), ('Contacts X, A, B; rail readback', 'D28, D30, D31; D29', '4')]
P2 = [('BD20 inputs, loop-backs', 'D32, D33; D11, D12', '4'), ('Signal lamps', 'D37 to D48', '12'), ('Block lights', 'D49, A0 to A2', '4'),
      ('RFID readers', 'D14 to D19', '6'), ('Clock (one hut only)', 'D20, D21', '2'), ('Node id straps', 'A8 to A11', '4'), ('Total, one turnout', '', '54 of 68')]
W2 = (176, None, 44)
pins = f'<div class="row" style="gap:18px"><div style="flex:1">{table(["Function", "Pins", "No."], P1, W2, num=(2,))}</div><div style="flex:1">{table(["Function", "Pins", "No."], P2, W2, num=(2,))}</div></div>'
body = (f'{s.html()}<div style="margin-top:6px">{cmp}</div><h2>Basis</h2>{notes}<h2>Pin Budget of One Turnout Hut <span>(test-oval draft)</span></h2>'
        f'<p style="margin:0 0 2px">Why it matters: a second turnout on the same Mega adds its own servo, frog, beams, contacts, lamps and readers, so six readers would share three serial ports.</p>{pins}')
finish(__file__, port('One Controller for Two Turnouts', body,
    foot='Prices in the study are estimates and are not shown. Nothing is built; no hut is bought, so the choice is still open.<br>Sources: host decisions of 20, 21 and 25 December; one-Mega paper study of 25 December; test-oval system draft (marked do not build); full-size connection check of 25 December.'))
