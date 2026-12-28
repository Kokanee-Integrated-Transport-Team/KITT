import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Designed responses to the three turnout failures the host marked "DESIGN IT" (hut failure, network cable break, motor jam),
# the other failure cases a source states, and the open items (conflicts and not known, folded in from 409). Facts: sources.md.
s = S(720, 260)
COLS = [(0, 130, 'Failure'), (142, 188, 'In the hut, in hardware'), (342, 188, 'R.O.N.A.L.D. and EX-RAIL'), (542, 178, 'Trains, and recovery')]
for x, w, h in COLS: s.t(x, 12, h, 12.5, INK, 600)
ROWS = [
    (['Turnout hut fails', 'program hangs or', 'resets, or logic 5 V', 'under 4.46 V'],
     ['D7 pulses stop: K-KA opens', 'in about 100 ms; servo,', 'lamps, K-FE, K-RT dead;', 'signals dark = Stop'],
     ['no state frame for 250 ms:', 'turnout not lined; block', 'counts occupied; no route', 'is set over it'],
     ['route live over it: full stop', 'in about 0.45 s; hut restarts', 'with the throw hold on;', 'moves on a fresh command']),
    (['Network cable', 'breaks: CAN lead', 'cut or unplugged', 'between two huts'],
     ['each hut still checks, holds', 'and refuses throws on its', 'own; CAN only reports,', 'never commands'],
     ['frames from cut-off huts', 'stop: after 250 ms their', 'turnouts not lined, blocks', 'occupied'],
     ['trains on those routes stop', '(that train or all: owner', 'question); lined again only', 'on fresh frames']),
    (['Points jam', 'debris, link unhooked,', 'servo stalls'],
     ['D6 off within 2 s; position', 'UNKNOWN; frog stays dead', '(D8 low); servo on its own', '5 V supply'],
     ['no lined latch in 5 s:', 'event 20; the command is', 'never re-sent; block', 'counts occupied'],
     ['no train is routed over it;', 'an operator clears the', 'cause and commands the', 'turnout again'])]
for r, row in enumerate(ROWS):
    y = 22 + r * 76
    for c, ((x, w, _), lines) in enumerate(zip(COLS, row)):
        col = RD if c == 0 else (BL if c == 1 else GR)
        s.r(x, y, w, 68, RDF if c == 0 else '#fff', col, 1.5 if c < 2 else 1.2, 4)
        for i, l in enumerate(lines):
            hd = c == 0 and i == 0
            s.t(x + 7, y + 17 + 14 * i, l, 12.5 if hd else 12, INK if hd or c else GR, 600 if hd else 400)
        if c: s.ar(x - 11, y + 34, x - 2, y + 34, GR, 1.3)
s.t(0, 256, 'Blue: hardware acts with no program. All three responses: test-oval system draft; designed, not built or tested.', 12, GR)
W = (150, None, 82)
oth = table(['Other failure', 'Result', 'Basis'], [
    ('Logic rail low', 'TL7705A opens K-KA at 4.46 to 4.64 V, before the 4.3 V brown-out', 'draft'),
    ('K-KA contact welds', 'lamps and frog feed stay as they were; D29 readback shows it at start-up', 'draft'),
    ('Contact wire open', 'X low: position UNKNOWN, frog dead in hardware, route refused', 'draft'),
    ('Wires A and B shorted', 'K-RT may take the wrong rail; only the program protects (D8 low if A and B both high)', 'draft'),
    ('IR receiver wire cut', 'proposal: FOULED (input pull-up); draft: no pull-up; check: may float low = clear', 'conflict'),
    ('DCC tap A or B open', 'A: track output reported dead, all stopped; B: facing head stays at Stop', 'draft'),
    ('Supply for two huts fails', 'both huts dark, blocks occupied; one hut fault can drop both huts', 'draft'),
    ('TRACK POWER STOP', 'points stay; frog relays keep their state; huts stay powered and report', 'draft'),
    ('R.O.N.A.L.D. lost', 'all locos e-stopped in about 1.1 s; every lined latch clears', 'proposal'),
    ('Mains outage, return', 'huts restart: nothing moves; lamps dark, then Stop', 'draft')], W)
opn = table(['Open item', 'What is open', 'Why it matters', 'Settled by'], [
    ('Lined latch expiry', 'per-turnout task 1.0 s, or one loop 500 ms', 'no automated run before it expires', 'coordinator, host'),
    ('Lost proof stops', 'that train only, or all trains', 'trains stopped by one turnout', 'owners'),
    ('PASS state', 'host: none; the proposal still has it', 'proposal revised before use', 'coordinator'),
    ('Command decoding', 'copies per packet, 3 or 4; thrown bit', 'hut must read the order right', 'hut designer'),
    ('Frog relay rating', 'NO 16 A read; NC rating not verified', 'takes a 5 A short until the trip', 'coordinator'),
    ('Relays and board', 'no socket fits; board too big for hut', 'hut cannot be built as drawn', 'hut designer'),
    ('Servo data', 'AD002 sheet not found: stall, voltage', 'over 1.00 A stall: 2 A regulator', 'hut designer'),
    ('Spring, switches', 'forces; blade held at both ends', 'unpressed switch: end not proven', 'hut designer'),
    ('Hut supply', '24 V main, buck converters: ratings', 'sizes each hut feed and fuse', 'coordinator, host'),
    ('Huts, ids', 'roughed-in huts; 15 ids, about 20 needed', 'hut count and addressing', 'coordinator, host'),
    ('Polarity', 'red stock rail at each turnout not metered', 'wrong rail shorts at the first wheel', 'host'),
    ('Triangle and wye', 'polarity-swap section not designed', 'frogs cannot be fed as drawn', 'coordinator'),
    ('Node program', 'not written', 'nothing here is tested until then', 'hut designer')], (116, 262, 214, None))
body = f'{s.html()}<h2>Other Failure Cases</h2>{oth}<h2>Open Items: Conflicts and Not Known</h2>{opn}'
finish(__file__, port('Turnout: Failures, Conflicts, Not Known', body,
    foot='Draft = test-oval system draft, marked do not build; check = hardware check of 25 December; proposal = open repository proposal. Hut supply: one per two huts in the draft; one 24 V main with buck converters (host, 27 December).<br>Sources: test-oval system draft of 24 December (sections 7, 11); host decisions of 21 to 27 December; hardware check of 25 December; turnout confirmation proposal of 24 December.'))
