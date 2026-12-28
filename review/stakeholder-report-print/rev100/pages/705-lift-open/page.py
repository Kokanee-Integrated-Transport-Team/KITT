import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

R = lambda t: f'<span class="rd">{t}</span>'
fail = [('Cart 50 mm past the shaft; start switch on after 1.5 s', 'FAULT; waits for RESET', 'as coded'),
        ('Limit wire broken; or shorted to 0 V', 'reads &ldquo;at limit&rdquo;; ' + R('shorted: &ldquo;not at limit&rdquo;, not detected'), 'board review'),
        ('STOP lead shorted wire to wire', R('reads RUN: single channel'), 'board review'),
        ('Controller hung, step pulses running', R('keeps stepping;') + ' only J2 or the supply stops it', 'board review'),
        ('24 V lost or controller reset', R('driver off: cart drops;') + ' homes by itself on return', 'board review'),
        ('Serial adapter lost', 'line idles high; heartbeat check not written', 'board review'),
        ('No heartbeat from the lift for 3 s (est.)', 'R.O.N.A.L.D. holds the train; the run never sends RESET', 'run document'),
        ('Proposed brake does not grip', 'cart falls to the foam foot, about 17 J', 'paper design'),
        ('Belt breaks', 'cart falls in the closed shaft; a latch keeps the guard shut', 'paper design')]
conf = [('Brake', 'host: required, not waived', 'lift designer: none, foam pads; asks for a waiver', 'decision stands'),
        ('Train release', 'protocol: restart on LOADED', 'host: held until BOTTOM, later S-WAIT', 'host governs'),
        ('Program on main', 'placeholder: 3 levels by time', 'order station branch, Rev G and Rev H', 'main is older'),
        ('STOP pull', 'program: internal pull-up', 'Rev H: 4.7 k pull-down, open = STOP', 'program to change'),
        ('Inputs', 'Rev H: 5 usable, lift needs 8', 'coordinator: 2 switches per input', 'not verified'),
        ('Input use', 'program: IN6 = reset button', 'coordinator: IN6 = feed live, permission', 'not decided'),
        ('Track cut-out at A', 'host: one relay, cart at bottom', 'coordinator: K-R1, K-R2, K-H', 'not decided'),
        ('Station link', 'J5 of each board to an adapter', 'RS-485 station bus via the cards', 'host to decide'),
        ('Rail height', 'about 2.30 m (host)', '2.40 m models; 2.64 m rough note', 'not measured')]
nk = [('Motor type, current, coil data', 'lift designer'),
      ('Shaft travel, height as built', 'lift designer'),
      ('Brake part, rating, mounting', 'lift designer; host accepts'),
      ('24 V main supply, buck converters', 'coordinator, lift designer; host buys'),
      ('Rev H program, heartbeat time', 'lift designer; not started'),
      ('Board delivery date', 'lift designer'),
      ('Limit, zone, S-WAIT switches', 'lift designer, coordinator'),
      ('Stop button, safety relay', 'coordinator'),
      ('Hood over the upper opening', 'lift designer; host decides')]
s = S(132, 262)
s.r(40, 40, 50, 200, '#fff', INK, 1.6); s.r(46, 196, 38, 12, '#fff', BL, 1.5); s.r(34, 240, 62, 12, '#f3f4f7', GR, 1.2)
s.l(90, 40, 132, 40, INK, 2.2); s.l(90, 44, 132, 44, INK, 1.2); s.r(96, 22, 34, 16, '#fff', INK, 1.3)
s.r(34, 28, 62, 12, '#fff', INK, 1.4); s.r(8, 150, 22, 14, '#fff', GR, 1.3); s.t(19, 178, 'HOME', 12, GR, 400, 'middle'); s.t(19, 192, 'A', 12, GR, 400, 'middle')
def mk(x, y, n): s.c(x, y, 9, RD, RD, 0); s.t(x, y + 4.5, n, 12, '#fff', 600, 'middle', 0)
mk(100, 58, '1'); mk(118, 12, '2'); mk(65, 226, '3'); mk(19, 136, '4'); s.ar(108, 72, 130, 72, RD, 1.4); mk(118, 90, '5')
keys = ul(['<b>1 Hand in the upper opening:</b> not solved; no unattended running at A before a fixed hood is drawn.',
           '<b>2 Derailment beside the lift:</b> a car or can could fall into the shaft opening.',
           '<b>3 Cart drop on the foot:</b> 14 mm gap, about 150 g; no room today for a 50 mm foot.',
           '<b>4 HOME A held while the program orders up:</b> the wires allow it with the rails dead.',
           '<b>5 Can lost between A and B:</b> noticed only at B.'])
nc = f'<div class="row" style="gap:12px"><div>{s.html()}</div><div style="flex:1">{keys}</div></div>'
body = ('<h2 style="margin-top:2px">Failures</h2>'
        + table(['Failure', 'What happens', 'Basis'], fail, (290, 330, None))
        + '<h2 class="rd">Conflicts between sources, not settled</h2>'
        + table(['Topic', 'Source 1', 'Source 2', 'State'], conf, (104, 222, 262, None))
        + f'<div class="row" style="gap:20px"><div style="flex:1"><h2>Not covered by any design</h2>{nc}</div>'
        + f'<div style="flex:1.15"><h2>Not known</h2>{table(["Item", "Finds out"], nk, (210, None))}</div></div>')
foot = ('Basis: as coded = order station branch program; board review = coordinator, confirmed by the lift designer; run document = delivery run document on main; paper design = proposed. Steps with a proof are on Sequence and Proofs. Brake and shaft figures (17 J, 150 g, 14 mm, 50 mm) are the coordinator&rsquo;s estimates. Sources: order station branch firmware; coordinator&rsquo;s board review of 24 December; '
        'lift and hatch design and waiting-with-can design (proposed); lift designer&rsquo;s comments of 25 to 27 December; host decisions.')
finish(__file__, port('Loading Lift: Failures, Conflicts, Not Known', body, foot=foot))
