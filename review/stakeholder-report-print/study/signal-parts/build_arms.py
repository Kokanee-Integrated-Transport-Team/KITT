# The two pages of the barrier arms at the lifts. Same drawing code as the hut pages. Numbers: arms-design/barrier-arms-design.md
import base64, os, struct
D = os.path.dirname(os.path.abspath(__file__)); g = {'__file__': os.path.join(D, 'build_hut.py')}
exec(open(g['__file__'], encoding='utf-8').read().split("\nsheet('hut.html'")[0], g)   # the drawing code only; the hut pages are not written again
g['l2'] = g['l2'].replace('LR=210', 'LR=LRV'); assert 'LR=LRV' in g['l2']
s = []
for n in ('base', 'foot', 'mast_high', 'housing2', 'cover2', 'led'):
    b = open(os.path.join(D, 'stl', n + '.stl'), 'rb').read(); k = struct.unpack_from('<I', b, 80)[0]
    s.append("%s:'%s'" % (n, base64.b64encode(b''.join(b[84 + 50 * i + 12:84 + 50 * i + 48] for i in range(k))).decode()))
SEQ_A = [('Rest', 'Arms down, tip lamp lit. Track dead.'),
('0 s', '20 s before the train needs a clear signal: arm lamps flash, both arms rise in 6 to 7 s.'),
('16 s', 'Track energized, arm lamps dark. Signal: red over yellow.'),
('20 s', 'Train passes its braking point without slowing.'),
('52 or 55 s', 'Beer car in position, speed 0: car pulled, or pushed.'),
('At once', 'Track dead, signal red over red, blue and amber lamps on. Arms lower in 10 to 11 s while the lift works.'),
('88 or 91 s', '9 s before the lift is clear: both arms rise. Track stays dead.'),
('97 or 100 s', 'Lift clear, arms already up: track energized, blue lamp off, train departs.'),
('Empty for 3 s', 'Track dead, arms lower in 10 to 11 s.')]
FULL = [('Stripes', '406 mm (16 in), red and white', '4.7 mm (0.18 in)'),
('Mast to tip', '11.6 m (38 ft) at most', '113 mm (4.4 in)'),
('Height, lowered', '1.1 to 1.4 m (3.5 to 4.5 ft)', '16 mm (0.63 in) above the rail'),
('Arm lamps', 'three red: tip steady, others alternate', 'same pattern, light-emitting diodes 1.6 x 0.8 mm (0.06 x 0.03 in)'),
('Flash rate', '45 to 65 per minute', '55 per minute'),
('Time down; up', '10 to 15 s; 6 to 12 s', '10 s; 6 s, in real time'),
('Counterweight', 'steel plates, balance the arm', 'dummy, no function')]
SAFE = [('Dead track section', 'Two relays (electrically operated switches) feed the rails. They close only with both arms up and the lift clear.', 'Train enters the lift or strikes a lowered arm.', 'The actual barrier, hardwired. Expected margin before the arm, car pushed: 35 mm (1.4 in) at A, 100 mm (4 in) at B, simulated, to be proven by test.'),
('UP switch, one per arm', 'Closed from 75 degrees. Each is wired into one relay circuit.', 'Track energized under a lowered arm.', 'A displaced arm de-energizes the track at once. A switch stuck closed is found by the program only.'),
('DOWN switch, IR beam', 'Prove that the blade is down and present. A blocked infrared (IR) beam stops the lowering arm.', 'Arm lowers onto a train, or a missing blade goes unnoticed.', 'The switch senses the hub, not the blade. The beam senses the blade itself.'),
('Servo power relay', 'Feeds the servo (arm motor) only while the track is dead. A stop at the lift or a frozen program opens it.', 'Uncommanded movement in front of a train.', 'Without power the arm stays where it is. Holding is to be proven by bench test.'),
('Track timer, A only', 'De-energizes the track after 47 s of energized time (44.5 to 49.5 s), until reset.', 'Track left energized after a failed visit.', 'Independent of the program. Restarts only with both arms down. After a run-out: operator.'),
('Clear shield', 'Two fixed discs, radius 45 mm (1.8 in), enclose the blade root.', 'Finger caught near the pivot.', 'Rising force is 10 N (2.2 lbf) at 20 mm (0.8 in), but 4.5 N (1.0 lbf) at the shield edge. Limit: 5 N (1.1 lbf).'),
('Soft spring, bending neck', 'Spring lowers the arm with 0.16 N (0.03 lbf) at the tip. The neck lets the blade bend aside.', 'Injury, or a train derailed by the arm.', 'Lowering limit: 0.5 N (0.11 lbf). The servo does not push the arm down.'),
('Catch tray', 'Edges 12 mm (0.5 in) high on both sides of the track.', 'A knocked can falls from the shelf.', 'Below the blade, clear of the train. Retention of a full can is to be proven.'),
('Blue and amber lamps', 'Blue: train held, track dead. Flashing amber: lift moving, hands clear.', 'Hand in the lift or on a held train.', 'Information only. A dark lamp is no proof: press the <span style="white-space:nowrap">e-stop</span> before reaching in.')]
tr = lambda R: ''.join('<tr>' + ''.join('<td>%s</td>' % c for c in r) + '</tr>' for r in R)
R = g['R']; put = lambda n: R(n).replace('/*STL*/', ','.join(s)).replace('/*CAN*/', R('can.js'))
g['sheet']('arms.html', put('arms_part.html').replace('/*SEQ_A*/', tr(SEQ_A)), 'BARRIER ARMS AT THE LIFTS', 'Four arms modelled on a Canadian grade crossing gate, one at each end of lift sections A and B. Proposed, not constructed or tested.')
g['sheet']('arms2.html', R('arms2_part.html').replace('/*FULL*/', tr(FULL)).replace('/*SAFE*/', tr(SAFE)), 'BARRIER ARMS AT THE LIFTS: LAYOUT AND SAFETY FUNCTIONS', 'The dead track section stops the train. The arm shows that the section is closed. Proposed, not constructed or tested.')
