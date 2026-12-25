# v33: labels aligned as the host drew: rooms on one line, line names on common edges, Creston and Nelson centred on their boxes, buttons below the wall
import io
p='train-paths/index.html';h=io.open('train-paths-v32.html',encoding='utf-8').read()
def r(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,c)
r('<text x="280" y="262" class="rm"','<text x="280" y="250" class="rm"')
r('<text x="836" y="253" class="rm"','<text x="836" y="250" class="rm"'); r('<text x="836" y="266" class="rm"','<text x="836" y="263" class="rm"')
r('<text x="712" y="200" text-anchor="end"','<text x="735" y="200" text-anchor="end"'); r('<text x="640" y="463" style','<text x="735" y="463" text-anchor="end" style')
r('<text x="330" y="288" text-anchor="middle" style="font-size:9.5px">BC Rail','<text x="269.5" y="288" style="font-size:9.5px">BC Rail')
r('<text x="302" y="430" text-anchor="middle" style="font-size:9px">Port','<text x="269.5" y="430" style="font-size:9px">Port'); r('<text x="302" y="419" text-anchor="middle" style','<text x="269.5" y="419" style')
for a,c in ((341,355),(352,366)): r(f'<text x="846" y="{a}" text-anchor="end"',f'<text x="846" y="{c}" text-anchor="end"')
for a,c in ((405,411),(416,422)): r(f'<text x="846" y="{a}" text-anchor="end"',f'<text x="846" y="{c}" text-anchor="end"')
r("['d',290,436],['a2',822,357],['n',822,421]","['d',269.5,436],['a2',822,370.5],['n',822,426.5]")
r(".ctl{position:absolute;z-index:1;left:1.6%;top:2.6%;",".ctl{position:absolute;z-index:1;left:1.6%;top:5.3%;")
io.open(p,'w',encoding='utf-8',newline='\n').write(h)
