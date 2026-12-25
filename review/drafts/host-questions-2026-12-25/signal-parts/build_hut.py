# The two sheets of the turnout hut. Same drawing code as the other sheets. Layout and sizes of the hut are a proposal.
import io, os
D = os.path.dirname(os.path.abspath(__file__)); R = lambda n: io.open(os.path.join(D, n), encoding='utf-8').read()
t = R('sheet_template.html'); b = R('block_part.html')
def head(title, sub): return t[:t.index('<div class="card" id="A"')].replace('TURNOUT SIGNAL PARTS', title).replace('Example of the 3D-printed parts. Draft: nothing is printed or tested yet.', sub).replace('signal parts, mock-up', 'turnout hut')
l1 = t[t.index('const TAU='):t.index('const A=[],B=[];')]; l2 = t[t.index('function view('):t.index('try{\n')]; l2 = 'let GZ=0;\n' + l2.replace('V.push(p[0],p[1],0,', 'V.push(p[0],p[1],GZ,').replace('LR=grid?95:100', 'LR=210')
l3 = b[b.index('function box(A,a,b,c)'):b.index('function cutput(')] + b[b.index('function tube(A,pts'):b.index('const lampsAt=')] + "\nconst DARK2=hex('#34363c');"
ROWS = [('1', 'Controller', 'Runs every check and every move of this turnout. It has its own program and memory.', 'One fault in the main computer moving or freeing every turnout at once.', 'One small controller at each turnout keeps a fault small. It is planned as an Arduino Mega.'),
('2', 'Keep-alive relay, timer', 'Without a steady pulse from the program, servo, lights and frog lose power in 0.1 s.', 'A frozen program that leaves a signal green or the frog live.', 'A frozen program cannot switch itself off. A separate part must do it.'),
('3', 'Voltage watcher', 'Lets the keep-alive relay go when the 5 V falls too low.', 'Wrong moves by a controller that is half on.', 'A controller makes mistakes before it goes off. This chip acts first.'),
('4', 'Servo relay', 'Gives the servo power only during a move.', 'Rails that move by themselves, for example at power on.', 'A servo can jump when it gets power or a bad signal. Without power it cannot.'),
('5', 'Three 5 V supplies', 'One for the controller, one for servo and lights, one for the tag readers.', 'A blocked servo that pulls the voltage down and restarts the controller.', 'The part that checks must not share power with the part that can get stuck.'),
('6', '2 light drivers', 'Switch the signal lights and block lights.', 'Lights that stay on when the controller gives no order.', 'With no order their outputs are off. Some other light chips keep the last picture.'),
('7', '2 track signal inputs', 'Read the commands from the rails through light, not through a wire joint.', 'Track power getting into the controller, and moves on a dead track.', 'The rails carry about 15 V. The controller takes 5 V at most.'),
('8', 'Message link', 'Reports the state of the turnout to the main computer. It sends reports only, no commands.', 'A fault in one hut spreading to the others, and trains moving on old reports.', 'It is electrically apart from the hut, because the huts have different power supplies.'),
('9', '7 resettable fuses', 'One for each 5 V wire that leaves the hut. They cool down and work again.', 'A pinched wire that overheats or takes the whole hut down.', 'The supply alone would let 2.5 A or more through a thin wire.'),
('10', 'Clock and lamp driver', 'Switch the 3 street lamps at sunset and sunrise.', 'Nothing. They have no safety role.', 'Their own chip: a lamp fault cannot change a signal.')]
rows = ''.join('<tr><td><span class="n2">%s</span></td><td><b style="font-weight:600">%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in ROWS)
sheet = lambda name, part, title, sub: io.open(os.path.join(D, name), 'w', encoding='utf-8', newline='\n').write(head(title, sub) + part.replace('/*LIB1*/', l1).replace('/*LIB2*/', l2).replace('/*LIB3*/', l3))
sheet('hut.html', R('hut_part.html').replace('/*ROWS*/', rows), 'THE TURNOUT HUT', 'One hut stands at each turnout. It moves the rails, checks them and can stop by itself. Design on paper.')
if os.path.exists(os.path.join(D, 'hut2_part.html')): sheet('hut2.html', R('hut2_part.html').replace('/*WIRES*/', R('hut_wires.js')), 'THE TURNOUT HUT: WIRES AND OPEN CHOICES', 'Every wire that reaches the hut, how it gets its power, and what is not decided yet.')
