import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

B, D, P = st('built'), st('designed'), st('proposed')
heads = ['', 'What happens', 'Who or what confirms it', 'Response if not confirmed']
rows = [
 ('0', '<b>No beer ordered.</b> Beer train stationary; lift cart at the bottom; long trains run', 'R.O.N.A.L.D.: order queue empty; lift reports STATE BOTTOM', 'not applicable'),
 ('1', f'<b>Order.</b> The recipient taps a card at the order station {B} or orders on the KITT LINK dashboard', 'order station tag reader; R.O.N.A.L.D. replies OK or QUEUED', 'no reply in 4 s: ring shows REJECTED, no order'),
 ('2', f'<b>Run planned.</b> R.O.N.A.L.D. queues the order, plans the route and clears long trains ahead of the beer {D}', 'R.O.N.A.L.D., from the train detectors (BD20) and the lift heartbeat', 'order stays in the queue; run does not start'),
 ('3', f'<b>Train to A.</b> The command station drives the beer train {D}', 'turnout huts: two end-of-travel contacts per turnout; detectors: blocks clear', 'no LINED in 5 s: train waits at the turnout'),
 ('4', f'<b>Train held at A.</b> Rails at A de-energized {P}', 'tag reader: own tag; light beams: car at the mark; zone node A', 'lift stays below the track'),
 ('5', f'<b>Can release.</b> The fridge releases one can onto the lift cart {D}', 'lift board: beer-on-cart switch held 1 s', 'no can in 30 s: NOBEER, lift waits for the next GO'),
 ('6', f'<b>Loading.</b> The lift raises the can and places it on the car {D}', 'lift board: top limit; beer-on-train sensor on 300 ms', 'no can in 10 s: FAULT; train held, rails at A dead'),
 ('7', f'<b>Train leaves A.</b> Only with the empty cart at the bottom, as on main {D}', 'lift board: DONE and STATE BOTTOM; never LOADED alone', 'train held'),
 ('8', f'<b>Travel to B.</b> As step 3 {D}', 'turnout huts; detectors', 'as step 3'),
 ('9', f'<b>Train held at B.</b> Rails at B de-energized {P}', 'block detector and car-in-position sensor (not designed), both', 'unloader does not start'),
 ('10', f'<b>Unloading.</b> The unloader plates lift the can into the wall lift cart {P}', 'unloader board: can-on-car sensor clears; wall lift top beam blocked 400 ms', 'unloader keeps the can; train held; alarm holds until reset'),
 ('11', f'<b>Train released.</b> Returns to wait for the next order {P}', 'unloader board: both plate HOME switches, can-on-car clear', 'train held'),
 ('12', f'<b>Lowering.</b> The wall lift lowers the can 1250 or 1350 mm to the tray (not chosen) {P}', 'wall lift board: cart-empty beam clear, tray beam blocked', 'motor stops, reports; one retry at most; no descent onto a full tray'),
 ('13', f'<b>Can taken.</b> The recipient takes the can {P}', 'tray beam clear 5 s; operator types TAKEN (testing)', 'order stays open; the next can waits in the cart'),
]
tab = '<style>.pp table{font-size:12px;line-height:1.2}.pp td.k{font-weight:400;color:#6c6d6f}</style>' + table(heads, rows, (24, 248, 216, None))
basis = ul([
 '<b>Ordering.</b> KITT LINK dashboard or order station; web or mobile ordering to be developed later.',
 '<b>R.O.N.A.L.D.</b> Railway Operations Network for Automated Lager Delivery: the central control system (main computer, hut 0 and the control network).',
 '<b>Locations.</b> Phase 1: loading at A and unloading at B, both in the wellness room. Phase 2: C, unloading in the kitchen at Creston (east wall, staff lockers), a proposed option. Loading only at A.',
 '<b>Attendance.</b> Operator at every run until acceptance; then deliveries unattended, each run started by an operator.',
 '<b>Cancelled order.</b> A beer once ordered is delivered; no can returns to the fridge.'])
wrong = ul([
 '<b>Run-on.</b> A locomotive with stored energy rolls past its stop over dead rail; run-on is not measured yet.',
 '<b>Pushed cars.</b> Cars pushed ahead of a locomotive are not stopped by dead rails.',
 '<b>Driven by hand.</b> An operator drives a train during testing.',
 'Detection: the tag reader names the train at the mark (step 4); the rails stay dead and the barrier arm stays down for any other train. The arm shows the state; the dead rails stop the train.'])
body = (tab + '<div class="row" style="gap:22px;margin-top:4px"><div style="flex:1.1"><h2>Operating basis</h2>' + basis +
        '</div><div style="flex:1"><h2>How a wrong train could reach a lift</h2>' + wrong + '<h2>Unattended operation: open point</h2>' + ul([
        '<b>Host&rsquo;s mark:</b> &ldquo;before integration into Phase 1 full layout&rdquo;.',
        'Proven before it, or allowed only after it: not known, host.']) + '</div></div>')
lead = 'Each step starts only after the device or person named confirms the step before it. Elapsed time is never a confirmation.'
foot = ('Status per step: see the marks. Times are limits after which the step fails. Step 7, decided for later: release with the empty cart below the track, after the second safety check. '
        'Step 12: pickup 1061 mm (travel 1250 mm) or 961 mm (travel 1350 mm); site measurement first. Step 4 and 9 to 13: proposed designs (coordinator, lift designer); step 5: the fridge is parked. '
        'Sources: order station firmware and protocol; delivery-run design on main; loading lift program; unloader sequence; barrier arms design; host marks of 27 December.')
finish(__file__, port('Beer Delivery Sequence', body, lead=lead, foot=foot))
