import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

R = lambda t: f'<span class="rd">{t}</span>'
fail = [('No can on the cart 30 s after GO', 'NOBEER, back to BOTTOM', 'as coded'),
        ('Can not on train 10 s after TOP; can left on cart', 'FAULT', 'as coded'),
        ('Cart 50 mm past shaft; start switch on after 1.5 s', 'FAULT', 'as coded'),
        ('Limit wire broken; or shorted to 0 V', 'reads &ldquo;at limit&rdquo;; ' + R('shorted: &ldquo;not at limit&rdquo;, not detected'), 'board review'),
        ('STOP lead shorted wire to wire', R('reads RUN: single channel'), 'board review'),
        ('Controller hung, step pulses running', R('keeps stepping;') + ' only J2 or the supply stops it', 'board review'),
        ('24 V lost or controller reset', R('driver off: cart drops;') + ' homes by itself on return', 'board review'),
        ('Serial adapter lost', 'line idles high; heartbeat check not written', 'board review'),
        ('Proposed brake does not grip', 'cart falls to the foam foot, about 17 J', 'paper design'),
        ('Belt breaks', 'cart falls in the closed shaft; a latch keeps the guard shut', 'paper design'),
        ('Can stuck half way onto the car', 'opening beam blocked: no RELEASE, train held', 'paper design'),
        ('K-R1 or K-R2 welded', 'the other relay cuts the rails; lift locked, also downward', 'paper design'),
        ('K-P welded', 'K-RUN drops when permission ends: motor off, brake on', 'paper design')]
conf = [('Brake', 'host: required, not waived', 'lift designer: none, foam pads; asks for a waiver', 'decision stands'),
        ('Train release', 'protocol: restart on LOADED', 'host: held until BOTTOM, later S-WAIT', 'host governs'),
        ('Program on main', 'placeholder: 3 levels by time', 'order station branch, Rev G and Rev H', 'main is older'),
        ('STOP pull', 'program: internal pull-up', 'Rev H: 4.7 k pull-down, open = STOP', 'program to change'),
        ('Inputs', 'Rev H: 5 usable, lift needs 8', 'coordinator: 2 switches per input', 'not verified'),
        ('Input use', 'program: IN6 = reset button', 'coordinator: IN6 = feed live, permission', 'not decided'),
        ('Rail cut-out', 'host: one relay, cart at bottom', 'coordinator: K-R1, K-R2, K-H', 'not decided'),
        ('24 V supply', 'coordinator: per machine, 3.5 to 4.2 A', 'lift designer: LRS-75-24, 75 W, shared', 'not chosen'),
        ('Pi link', 'J5 of each board to an adapter', 'RS-485 station bus via the cards', 'host to decide'),
        ('Rail height', 'about 2.30 m (host)', '2.40 m models; 2.64 m rough note', 'not measured')]
nk = [('Motor type, current, coil data', 'lift designer'),
      ('Shaft travel, height as built', 'lift designer'),
      ('Brake part, rating, mounting', 'lift designer; host accepts'),
      ('24 V supply model', 'lift designer; host buys'),
      ('Rev H program, heartbeat time', 'lift designer; not started'),
      ('Board delivery date', 'lift designer'),
      ('Limit, zone, S-WAIT switches', 'lift designer, coordinator'),
      ('Stop button, safety relay', 'coordinator'),
      ('Hood over the upper opening', 'lift designer; host decides')]
nc = ul(['<b>Hand in the upper opening:</b> not solved; no unattended running at A before a fixed hood is drawn.',
         '<b>Derailment beside the lift:</b> a car or can could fall into the shaft opening.',
         '<b>Cart drop on the foot:</b> 14 mm gap gives about 150 g; no room today for the 50 mm foot.',
         '<b>HOME A held while the program orders up:</b> the wires allow it with the rails dead.',
         '<b>Can lost between A and B:</b> noticed only at B.'])
body = ('<h2 style="margin-top:2px">Failures</h2>'
        + table(['Failure', 'What happens', 'Basis'], fail, (290, 330, None))
        + '<h2 class="rd">Conflicts between sources, not settled</h2>'
        + table(['Topic', 'Source 1', 'Source 2', 'State'], conf, (104, 222, 262, None))
        + f'<div class="row" style="gap:20px"><div style="flex:1"><h2>Not covered by any design</h2>{nc}</div>'
        + f'<div style="flex:1.15"><h2>Not known</h2>{table(["Item", "Finds out"], nk, (210, None))}</div></div>')
foot = ('Basis: as coded = order station branch program; board review = coordinator, confirmed by the lift designer; paper design = proposed. Brake and shaft figures (17 J, 150 g, 14 mm, 50 mm) are the coordinator&rsquo;s estimates. Sources: order station branch firmware; coordinator&rsquo;s board review of 24 December; '
        'lift and hatch design and waiting-with-can design (proposed); lift designer&rsquo;s comments of 25 to 27 December; host decisions.')
finish(__file__, port('Loading Lift: Failures, Conflicts, Not Known', body, foot=foot))
