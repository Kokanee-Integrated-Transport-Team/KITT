import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# One turnout move: the EX-RAIL request and the twelve steps in the hut, checks marked. Facts: sources.md.
s = S(960, 340)
s.t(0, 13, 'EX-RAIL on the CSB1: throw request', 13, INK, 600); s.t(282, 13, 'one request per command; nothing is sent twice', 12, GR)
E = [('Move lock', 'IFRESERVE(7); taken:', 'refuse, event 25'), ('Gate', 'STOPPED, power not proven or', 'throw-allowed latch clear: refuse'),
     ('Lined already', 'wanted lined latch set:', 'free the lock, done'), ('Send once', 'THROW or CLOSE on the rails', 'within 29.5 ms'), ('Wait for lined', 'up to 5 s; none: event 20,', 'no re-send; free the lock')]
x = 0
for i, (a, b, c) in enumerate(E):
    w = 184; s.r(x, 22, w, 52, BLF if i in (0, 1, 2, 4) else '#fff', BL if i in (0, 1, 2, 4) else GR, 1.5, 4)
    s.t(x + 8, 38, a, 12.5, BL if i in (0, 1, 2, 4) else INK, 600); s.t(x + 8, 52, b, 12, GR); s.t(x + 8, 66, c, 12, GR)
    if i: s.ar(x - 10, 48, x - 1, 48, GR, 1.4)
    x += w + 10
s.t(2, 98, 'Turnout hut: one move', 13, INK, 600); s.t(160, 98, 'blue: a check that must pass, or the move stops', 12, BL)
S_ = [('1', 'Hold check', ['no head above Stop now', 'or in the last 30 s;', 'no move under way'], 1),
      ('2', 'Beams clear', ['all three beams clear;', 'unknown counts as', 'fouled'], 1),
      ('3', 'Frog off', ['D8 low: K-FE opens,', 'frog dead'], 0),
      ('4', 'Wait', ['duration not', 'recorded'], 0),
      ('5', 'Hold position', ['D9 pulse at the', 'present end, before', 'power'], 0),
      ('6', 'Servo on', ['D6 high: K-SV', 'closes'], 0),
      ('7', 'Points move', ['slow ramp, about 1 s', '(assumed); beams read', 'every 50 ms'], 1),
      ('8', 'Far end proven', ['X high; A or B', 'matches the order'], 1),
      ('9', 'Servo off', ['D6 low within 2 s', 'whatever happens;', 'spring holds'], 0),
      ('10', 'Wait', ['duration not', 'recorded'], 0),
      ('11', 'Frog on', ['D8 high: K-FE closes;', 'K-RT already follows', 'wire B'], 0),
      ('12', 'Report', ['CAN state frame;', 'R.O.N.A.L.D. sets the', 'lined latch; train goes'], 1)]
W, Hb, G = 148, 88, 14
for i, (n, a, ls, chk) in enumerate(S_):
    r, c = divmod(i, 6); x = c * (W + G) + (0 if r == 0 else 0); y = 110 + r * (Hb + 30)
    col = BL if chk else GR; s.r(x, y, W, Hb, BLF if chk else '#fff', col, 1.8 if chk else 1.3, 5)
    s.t(x + 10, y + 21, n, 18, col, 600); s.t(x + 34, y + 21, a, 13, INK, 600)
    for j, l in enumerate(ls): s.t(x + 10, y + 42 + 14 * j, l, 12, GR)
    if c: s.ar(x - G + 2, y + Hb / 2, x - 1, y + Hb / 2, GR, 1.4)
s.p(f'M{5*(W+G)+W/2} {110+Hb}V{110+Hb+14}H{W/2}V{110+Hb+29}', GR, 1.4, ex='marker-end="url(#m6c6d6f)"')
s.t(0, 334, 'Timing in the draft: command to rails within 29.5 ms; servo travel about 1 s (assumed); command to lined latch about 1.16 s; EX-RAIL waits 5 s.', 12, INK)
def fail(h, items): return f'<h2 class="rd" style="margin:0 0 2px">{h}</h2>' + ul(items)
L = fail('Beam breaks during the move', ['D6 off at once; D8 stays low: frog dead.', 'Position UNKNOWN; "move aborted" on CAN.', 'No automatic resume; a fresh command only after all beams read clear.', 'Where the blades come to rest: not known.'])
M = fail('Servo stalls or the move times out', ['D6 off within 2 s; position UNKNOWN.', 'EX-RAIL gives event 20 after 5 s; no re-send.', 'An operator commands again.'])
R = fail('Command refused, or contacts never prove', ['Refused: discarded and reported once on CAN; never stored, never re-sent.', 'Open contact wire, stuck switch, unhooked link: X low, frog dead in hardware, route refused.'])
ST = table(['Element, normal to reverse', 'At rest, normal', 'Steps 3 to 6', 'Step 7, in travel', 'Step 8, proven', 'Step 11, done'], [
  ('D8, K-FE, frog', 'high, closed, live', 'low, open, dead', 'dead', 'dead', 'high, closed, live'),
  ('D6, K-SV, servo', 'low, open, off', 'on from step 6', 'on, ramping', 'on; off by step 9', 'off; spring holds'),
  ('Contact wires A, B, X', '1, 0, 1', '1, 0, 1', '0, 1, 0', '0, 1, 1', '0, 1, 1'),
  ('K-RT (coil from X, gate B)', 'off: frog to red', 'off', 'off: X is 0', 'on: frog to black', 'on'),
  ('Heads of this hut', 'Stop', 'Stop', 'Stop', 'Stop', 'Stop until EX-RAIL sends an aspect')], (210, 130, 130, 130, 130, None))
body = s.html() + f'<div style="margin-top:6px">{ST}</div><div class="row" style="margin-top:8px;gap:22px"><div style="flex:1.1">{L}</div><div style="flex:1">{M}</div><div style="flex:1.1">{R}</div></div>'
finish(__file__, land('Turnout Move: Steps and Checks', body,
    foot='Steps 1 to 12 and the throw request are from the test-oval system draft, marked do not build; the 30 s hold is proposed. Servo powered only during a move and the spring holding the points: host decision. Node program not written; nothing tested.<br>Sources: test-oval system draft of 24 December (sections 7.3, 7.7, 8.2, 11); host decisions of 20 to 24 December.'))
