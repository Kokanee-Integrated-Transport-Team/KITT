import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

# order of control
s = S(720, 78)
chain(s, 0, 56, [(0, 156, ['1 traffic_planner', 'order, times, speed,', 'turnouts wanted']), (180, 166, ['2 right_of_way', 'may this train go into', 'this block now'])])
bx(s, 384, 0, 156, 56, ['3 dispatcher', 'checks and releases', 'one command'])
bx(s, 564, 0, 156, 56, ['4 EX-CSB1', 'track power, motion;', 'replacement ordered'])
s.l(346, 28, 382, 28, RD, 1.6, '4 3'); s.ar(540, 28, 562, 28, BL, 1.6)
s.t(2, 74, 'Red dashed: the planner is not connected to the dispatcher; that needs its own design and the host\'s approval.', 12, RD)
b = [s.html()]

# pre-ordering schematic
g = S(720, 150)
x0, x1 = 96, 700
g.l(x0, 128, x1, 128, GR, 1); g.ar(x1-30, 128, x1, 128, GR, 1.2); g.t(x1, 144, 'time', 12, GR, 400, 'end')
g.l(150, 6, 150, 128, BL, 1.4, '4 3'); g.t(154, 142, 'order arrives: new plan for every train', 12, BL, 600)
rows = [(14, 'Beer train'), (54, 'Freight'), (94, 'Passenger')]
for y, n in rows: g.t(0, y+17, n, 12.5, INK, 600)
# beer: waits loaded or loads, then reserved blocks ahead, then delivery
g.r(x0, 14, 54, 24, GYF, GR, 1); g.t(x0+27, 30, 'stands', 12, GR, 400, 'middle', 0)
g.r(150, 14, 70, 24, BLF, BL, 1.2); g.t(185, 30, 'can on', 12, INK, 400, 'middle', 0)
for i in range(5):
    xx = 226 + i*62; g.r(xx, 14, 56, 24, '#fff', BL, 1.4); g.t(xx+28, 30, f'block {i+1}', 12, BL, 400, 'middle', 0)
g.r(538, 14, 80, 24, BLF, BL, 1.2); g.t(578, 30, 'delivery', 12, INK, 400, 'middle', 0)
# freight: lap, then holds in a siding while the beer passes, then lap
g.r(x0, 54, 54, 24, '#fff', GR, 1.2); g.t(x0+27, 70, 'lap', 12, GR, 400, 'middle', 0)
g.r(150, 54, 300, 24, 'url(#ha)', GR, 1); g.r(214, 58, 172, 16, '#fff', 'none'); g.t(300, 70, 'holds in a siding: no lap starts', 12, INK, 400, 'middle', 0)
g.r(456, 54, 162, 24, '#fff', GR, 1.2); g.t(537, 70, 'lap, behind the beer', 12, GR, 400, 'middle', 0)
# passenger: rests, takes its turn later
g.r(x0, 94, 522, 24, GYF, GR, 1); g.t(357, 110, 'rests in a siding: the long trains take turns, one lap at most every 15 min', 12, GR, 400, 'middle', 0)
g.t(626, 30, 'reserved ahead', 12, BL); g.t(626, 44, 'with times', 12, BL)
b.append('<h2>Pre-Ordering: How the Planner Controls Traffic <span>schematic: the order of moves, not simulated times</span></h2>' + g.html())
b.append(ul(['<b>Moves ordered ahead:</b> each plan gives every train go or hold with the reason, its next block reservations with times, its speed and the turnouts it wants. A new plan follows every order, delay and refusal. Later-time orders (scope added): not designed.',
             '<b>The order goes to the beer train that delivers first over a whole plan,</b> not to the nearest one. Each plan also names the beer train that gets a can before any order arrives.',
             '<b>Long trains clear the way:</b> no lap starts while a beer is on order unless they have stood 25 min; 30 scale mph where the track allows; track claimed only as far ahead as braking needs.',
             '<b>Right of way has the last word:</b> a refusal holds the train and causes a new plan; a turnout is passed only when confirmed set with its foul sensor clear.']))
b.append(table(['Simulation, one order, four trains, 16 direction mixes', 'Beer delivery time, min: middle / 90 % / worst', 'Laps per hour'], [
    ('Planner before the beer-first rules', '6.1 / 12.1 / 20.1', '2.9 / 2.6'),
    ('Beer-first rules, default settings', '5.6 / 10.3 / 13.9', '2.0 / 1.8'),
    ('Same, a loaded beer train waits at E, offices (off; host decides)', '2.2 / 6.7 / 9.5', '2.1 / 2.0'),
    ('Plus right-of-way proposals 1 to 4 (measuring tool only)', '2.0 / 2.2 / 2.2', '2.4 / 2.7')], (330, 270, None)))
b.append('<p style="font-size:12px;color:#6c6d6f;margin:-2px 0 4px">Why it matters: the rule settings, not the track alone, set how long a beer waits behind a long train. Laps: freight / passenger.</p>')

# Phase 1
p = S(300, 132)
p.p('M30 30H210Q230 30 230 50V108Q230 122 216 122H44Q30 122 30 108V50Q30 30 50 30', '#9a9ba0', 2.4)
p.p('M70 30L84 46H156L170 30', '#9a9ba0', 2)
p.r(104, 23, 30, 14, '#fff', INK, 1.2); p.t(119, 34, 'A', 12, INK, 600, 'middle', 0)
p.p('M210 30Q260 30 262 70V116', BL, 3)
p.c(262, 116, 4, BL, BL); p.r(270, 108, 22, 16, '#fff', INK, 1.2); p.t(281, 120, 'B', 12, INK, 600, 'middle', 0)
p.p('M262 62Q282 72 284 92V104', BL, 1.8, dash='5 3')
p.t(130, 66, 'freight: laps', 12, GR, 400, 'middle'); p.t(130, 80, 'without a break', 12, GR, 400, 'middle')
p.t(122, 100, 'trains pass only at A', 12, GR, 400, 'middle'); p.t(246, 12, 'one train at a time', 12, BL, 400, 'middle')
b.append('<h2>Phase 1: Freight Against Beer <span>one beer train; simulation of the map logic</span></h2>')
b.append('<div class="row" style="gap:14px;align-items:flex-start">' + p.html() + '<div style="flex:1">' + ul([
    '<b>1.9 min middle, 5.2 min slow tenth:</b> freight with no rest between passes; 1.7 and 5.3 min with 600 s rest, but freight average speed 6 in place of 19 scale km/h.',
    '<b>Delivery siding at B</b> (dashed; host note of 27 December): to explore. Reading of the note: a beer train stands at B off the line; to be confirmed. Purpose: not known yet (host). Not simulated yet.',
    '<b>Real planner:</b> its Phase 1 track description has no safe place for the freight train, so it is tested with beer trains only.']) + '</div></div>')

# dispatcher
s2 = S(720, 34)
st_ = [(0, 'requested'), (130, 'validated'), (260, 'sent'), (390, 'confirmed')]
for x, n in st_: s2.r(x, 2, 104, 26, '#fff', GN if n == 'confirmed' else GR, 1.4); s2.t(x+52, 20, n, 12.5, INK, 600, 'middle', 0)
for i in range(3): s2.ar(st_[i][0]+104, 15, st_[i+1][0]-2, 15, BL, 1.4)
s2.r(540, 2, 180, 26, RDF, RD, 1.4); s2.t(630, 20, 'failed, cancelled: final', 12.5, RD, 600, 'middle', 0)
b.append('<h2>Dispatcher <span>the command gate; code and 101 unit tests (97, plus 4 on a simulated serial link); dry run</span></h2>' + s2.html())
b.append(ul(['<b>Checks before a send:</b> request well formed, target known, sensor on every block, not halted, link up, blocks clear and not claimed, track power on. Live mode starts halted; a partial write is never retried, as a second START could run a route twice.',
             '<b>Commands used:</b> route START, sensor lists Q and S only; loco, turnout, power and stop commands are refused. Live: a yes typed at its console for each serve.']))
foot = 'Status: both programs on main, dry run; unit tests and simulation only; the simulation assumes a train stops at the end of its last block. Sources: planner and dispatch design on main; night shift, 27 December; host marks.'
finish(__file__, port('Dispatcher, Pre-Ordering and Traffic', ''.join(b), foot=foot))
