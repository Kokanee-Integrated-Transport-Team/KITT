# Servo page: the same drawing code as the other sheets; the turnout, motor and box are simple shapes, not to scale.
import io, os
D = os.path.dirname(os.path.abspath(__file__)); R = lambda n: io.open(os.path.join(D, n), encoding='utf-8').read()
t = R('sheet_template.html'); b = R('block_part.html')
head = t[:t.index('<div class="card" id="A"')].replace('TURNOUT SIGNAL PARTS', 'HOW A TURNOUT IS MOVED').replace('Example of the 3D-printed parts. Draft: nothing is printed or tested yet.', 'A small motor, called a servo, moves the rails through a steel wire. How it is now, and how it will be. Not to scale.').replace('signal parts, mock-up', 'turnout motor')
l1 = t[t.index('const TAU='):t.index('const A=[],B=[];')]; l2 = t[t.index('function view('):t.index('try{\n')]; l2 = 'let GZ=0;\n' + l2.replace('V.push(p[0],p[1],0,', 'V.push(p[0],p[1],GZ,').replace('LR=grid?95:100', 'LR=170')
l3 = b[b.index('function box(A,a,b,c)'):b.index('function cutput(')] + b[b.index('function tube(A,pts'):b.index('const lampsAt=')]
io.open(os.path.join(D, 'servo_top_page.html'), 'w', encoding='utf-8', newline='\n').write(head + R('servo_top.html').replace('/*LIB1*/', l1).replace('/*LIB2*/', l2).replace('/*LIB3*/', l3))
