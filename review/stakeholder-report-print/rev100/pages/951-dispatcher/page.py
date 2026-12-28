import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

s = S(720, 92)
chain(s, 0, 62, [(0, 156, ['1 traffic_planner', 'the plan: order, times,', 'speed, turnouts wanted']), (180, 166, ['2 right_of_way', 'may this train go into', 'this block now'])])
bx(s, 384, 0, 156, 62, ['3 dispatcher', 'checks and releases', 'one command'])
bx(s, 564, 0, 156, 62, ['4 EX-CSB1', 'track power and', 'motion'])
s.l(346, 31, 382, 31, RD, 1.6, '4 3'); s.ar(540, 31, 562, 31, BL, 1.6)
s.t(2, 84, 'Order of control. Red dashed: the planner is not connected to the dispatcher; that needs its own design and the host\'s approval.', 12, RD)
b = [s.html()]
b.append('<h2>Traffic Planner <span>code and tests; dry run: plans and prints, opens no port</span></h2>')
b.append(ul(['<b>Plans all trains together:</b> who goes where, in which order, when and how fast. Beer before laps; any mix of directions; no direction is the normal one.',
             '<b>In:</b> each train\'s length, last block and direction of its head, the detectors that show it, distance worked out from speed steps since then. The exact position is never an input and never lets a train go.',
             '<b>Out, per train:</b> go or hold with the reason; next reservations and times; speed in scale mph; speed step only from a measured speed table; turnouts wanted.',
             '<b>Every move is asked at step 2,</b> block by block. A refusal holds the train and causes a new plan. A turnout is passed only when confirmed set and its foul sensor clear.']))
b.append(table(['Beer-first rule', 'Setting'], [
    ('A standing beer train may leave either end first, car first at 20 scale mph at most', 'on, only for a loco tested for it; none is yet'),
    ('Long trains take turns; one lap begins at most every 15 min; none while a beer is on order unless they have stood 25 min', 'on; 900 s'),
    ('Long trains run at 30 scale mph where the track allows, to clear the way sooner', 'on'),
    ('One loaded beer train waits at delivery place D', 'off; for the owners')], (500, None)))
b.append(table(['Simulation, one order, four trains, 16 direction mixes', 'Beer delivery time, min: middle / 90 % / worst', 'Laps per hour, long trains'], [
    ('First rules', '6.1 / 12.1 / 20.1', '2.9 / 2.6'),
    ('New rules, default settings', '5.6 / 10.3 / 13.9', '2.0 / 1.8'),
    ('New rules, loaded train waits at D', '2.2 / 6.7 / 9.5', '2.1 / 2.0'),
    ('Plus right-of-way proposals 1 to 4 (tool only)', '2.0 / 2.2 / 2.2', '2.4 / 2.7')], (300, 280, None)))
s2 = S(720, 70)
st_ = [(0, 'requested'), (130, 'validated'), (260, 'sent'), (390, 'confirmed')]
for x, n in st_: s2.r(x, 4, 104, 28, '#fff', GN if n == 'confirmed' else GR, 1.4); s2.t(x+52, 23, n, 12.5, INK, 600, 'middle', 0)
for i in range(3): s2.ar(st_[i][0]+104, 18, st_[i+1][0]-2, 18, BL, 1.4)
s2.r(540, 4, 180, 28, RDF, RD, 1.4); s2.t(630, 23, 'failed, cancelled: final', 12.5, RD, 600, 'middle', 0)
s2.t(2, 52, 'Request states. Live mode starts HALTED. A halt clears only by a resume after a reply on the current link,', 12, GR)
s2.t(2, 66, 'and only while track power is known on. A partial write or timeout is never retried: a second START could run a route twice.', 12, GR)
b.append('<h2>Dispatcher <span>the command gate; code and 95 unit tests; dry run</span></h2>' + s2.html())
b.append(ul(['<b>Checks before a send:</b> request well formed, target known and enabled, occupancy sensor on every block; then not halted, link up, handshake done, no dispatch active, blocks clear and not claimed, track power on.',
             '<b>Commands used:</b> route or sequence START, sensor list Q and S only. Loco, turnout, power and emergency stop commands are refused and never written.',
             '<b>Live serve:</b> an armed serial transport, a store, and a yes typed at its console for each serve.',
             '<b class="rd">Not covered:</b> the simulation assumes a train stops exactly at the end of its last block. Without that stop, 7 of 8 runs with speeds wrong by 30 % ended unsafe.']))
foot = 'Status: both programs on main, dry run; unit tests and simulation only; nothing tried on a real layout. Sources: traffic planner and dispatch design documents on main; host decisions on planner and live serves.'
finish(__file__, port('Dispatcher and Traffic Planner', ''.join(b), foot=foot))
