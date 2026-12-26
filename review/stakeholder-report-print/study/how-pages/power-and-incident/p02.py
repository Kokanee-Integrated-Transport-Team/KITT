# page 1 B: GFCI principle, load, leakage, surge, faults, checks
from kit import *
def make():
    s = S(); t, l = s.t, s.l
    # --- GFCI principle
    t(0, 62, 'How a GFCI sees a leak of 5 mA beside a load of 5 A', 14, INK, 600)
    yl, yn, yg = 96, 126, 214
    l(f'M0 {yl}H70M92 {yl}H330', INK, 2.2); l(f'M0 {yn}H70M92 {yn}H330', INK, 2.2)
    for y in (yl, yn): s.no(81, y, RD, 1.9, 11)
    t(0, yl-7, 'line, 120 V', 12); t(0, yn+15, 'neutral', 12)
    s.a(f'<ellipse cx="156" cy="{(yl+yn)/2}" rx="11" ry="31" fill="none" stroke="{GR}" stroke-width="6"/>'); l(f'M150 {yl}H168M150 {yn}H168', INK, 2.2)
    t(172, yl-9, 'ring core', 12, GR)
    l('M156 142q-9 3 0 6q9 3 0 6M150 148H122V176H118', RD, 1.5); l('M156 154V176H118', RD, 1.5) if 0 else None
    s.r(52, 164, 66, 24, '#fff', RD, 1.5, 2); t(85, 180, 'trip', 12.5, INK, 600, 'middle', 0); l(f'M81 164V{yn+4}M81 {yn-6}V{yl+4}', RD, 1.1, '4 3')
    s.arrow(f'M196 {yl+9}H232', BL, 1.6); t(236, yl+13, '5.000 A', 12, BL); s.arrow(f'M232 {yn-7}H196', BL, 1.6); t(236, yn-3, '4.995 A', 12, BL)
    s.r(330, yl-14, 72, yn-yl+28, '#fff', INK, 1.5, 2); s.tt(366, yl+10, ['power', 'supply'], 12.5, INK, 400, 'middle', 14, 0)
    l(f'M306 {yl}V158M306 170V{yg}', RD, 1.5); s.l(f'M297 158H315M297 164H315', RD, 1.8); s.dot(306, yl, RD); l(f'M306 164V{yg}', RD, 1.5)
    s.arrow('M306 178V204', RD, 1.6); s.tt(318, 160, ['noise filter capacitor to', 'ground, or a damaged part,', 'or a person: 5 mA'], 12, RD)
    l(f'M0 {yg}H470', GN if 0 else GR, 2, '9 4'); t(0, yg-7, 'ground', 12, GR); s.gnd(20, yg, GR)
    svg1 = fig(s, 470, 188, 46)
    how = ul('<b>Sum of the currents:</b> both conductors run through one ring. Equal currents cancel. A leak returns through ground, outside the ring: the remainder induces a voltage in the red winding, which opens both contacts.',
        '<b>Not seen:</b> a person between line and neutral, and any fault behind a supply. There both currents pass the ring.')
    L = table(['Supplies, Phase 1', 'Volts x worst amperes', 'Out', 'In at 85 %', 'At 120 V'], [
      ['2 track', '15 x (3.40 + 4.15)', '113 W', '133 W', '1.11 A'], ['4 machines', '24 x (2.0 + 3.0 + 1.6 + 2.2)', '211 W', '248 W', '2.07 A'], ['2 hatches', '24 x (0.6 + 0.6)', '29 W', '34 W', '0.28 A'],
      ['4 for controllers', '12 x (2.68 + 1.2 + 3.4)', '87 W', '103 W', '0.86 A'], ['Computer', '5.1 x 5', '26 W', '30 W', '0.25 A'], ['Loops, panel, battery', '24 x 0.34 + 9 x 0.1 + 13.6 x 0.3', '13 W', '15 W', '0.13 A'],
      ['<b>Sum</b>', 'not in it: hatch motors, screen, USB hub', '<b>479 W</b>', '<b>564 W</b>', '<b>4.7 A</b>']], (118, 176, 50, 66, 52))
    # --- load scale
    q = S(); x0, k = 8, 26.4; Y = 90; X = lambda a: x0+a*k
    q.t(0, 14, 'Load of the 120 V circuit against its limit', 14, INK, 600)
    q.r(X(0), Y-9, 4.7*k, 18, BL, 'none', 0); q.r(X(4.7), Y-9, 4.3*k, 18, '#b9b9f3', 'none', 0); q.r(X(9), Y-9, 2.5*k, 18, LB, 'none', 0)
    q.l(f'M{X(0)} {Y+9}H{X(16)}', INK, 1.3)
    for a in range(0, 17, 2): q.l(f'M{X(a)} {Y+9}v5', INK, 1.2); q.t(X(a), Y+27, str(a)+(' A' if a == 16 else ''), 12, INK, 400, 'middle')
    q.l(f'M{X(12)} {Y-32}V{Y+9}', RD, 2); q.t(X(12)+5, Y-22, 'limit 12 A', 12, RD, 600); q.t(X(12)+5, Y-8, '80 % of 15 A', 12, RD)
    q.l(f'M{X(4.7)} {Y-9}V{Y-36}M{X(9)} {Y-9}V{Y-22}', GR, 1); q.t(X(4.7)-5, Y-28, '**4.7 A** worst sum', 12, INK, 400, 'end'); q.t(X(9)-5, Y-14, '**9.0 A** all at rating', 12, INK, 400, 'end'); q.t(X(11.5)-3, Y-38, '**11.5 A** pulsed current', 12, INK, 400, 'end'); q.l(f'M{X(11.5)} {Y-9}V{Y-48}', GR, 1)
    svg2 = fig(q, 470, 120)
    note = ul('<b>9.0 A:</b> 918 W, the ratings of all 16 supplies (Class 2 as 100 W, hatches 72 W), at 85 %.', '<b>11.5 A:</b> a small supply draws its current in short pulses. The 12 V unit takes 1.0 A at 115 V for 47 W, a power factor of 0.41. If all did so: 564 / (0.41 x 120).')
    LK = table(['GFCI group', 'Leakage known, at 120 V', 'Not known yet'], [
      ['G1 electronics', '4 x 0.375 = 1.5 mA in Phase 1; 11 x 0.375 = 4.1 mA in all phases', 'computer, loops, panel, battery'],
      ['G2 track', 'none', 'both 15 V supplies'], ['G3 machines', 'none', 'six 24 V supplies']], (92, 236, 142))
    lk = '<h2>Leakage of the supplies adds up</h2>' + LK + ul('<b>0.375 mA</b> is half of the 0.75 mA that the data sheet of the 12 V unit allows at 240 V: a capacitor passes current in proportion to voltage.', '<b>Rule:</b> measured sum of a group 2 mA or less, or the group is split. At 4.1 mA, G1 must be split before all phases are fitted.')
    F = table(['If this happens', 'Then', 'Found by'], [
      ['G1 trips', 'Stop loops lose their supply: machines, hatches and trains stop. Battery lamps and sounder call', 'at once'],
      ['Ground conductor of a cord breaks', 'Nothing shows it. The GFCI still works: it compares only line and neutral', 'continuity test'],
      ['All 16 supplies switch on at once', 'The four 12 V units alone may draw 4 x 35 A for a moment (cold, 115 V). Breaker size and curve not known yet', 'cold start test']], (150, 230, 90))
    C = table(['Before first use, per group', 'Accepted when'], [
      ['Leakage: clamp meter around line and neutral', '2 mA or less with everything on'], ['Test button of the GFCI, then monthly', 'group dead, nothing restarts alone'],
      ['Ground: cord pin to enclosure and supply case', 'reading of the meter leads only'], ['Current, all machines moving, true RMS meter', '12 A or less'], ['Cold start, all supplies together, 10 times', 'breaker and GFCI stay closed']], (280, 190))
    return page('How does 120 V become 15, 24, 12 and 5 V? In detail', 'Calculated: 4.7 A of the 12 A allowed. Two values must be measured before use: leakage to ground and pulsed current.',
        col(0, 48, 470, 602, svg1 + how, lk, F) + col(490, 48, 470, 602, L, svg2 + note, C, ul('<b>Ground:</b> the metal enclosure and every supply with a ground pin are bonded through the cord. It carries fault current only.', '<b>After the 120 V returns</b> all relays stay open until an operator presses RESET.')),
        'Efficiency 85 %: assumed for all supplies. Currents: worst case of the design. 0.75 mA, 35 A, 1.0 A: MEAN WELL GST40A data sheet. 12 A: continuous load rule for a 15 A breaker; its real size is not known yet.')
