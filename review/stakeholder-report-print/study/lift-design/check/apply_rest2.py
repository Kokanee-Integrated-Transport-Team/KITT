import io
def edit(p, reps):
    s=io.open(p,encoding='utf-8').read()
    for a,b in reps:
        assert s.count(a)==1,(p,s.count(a),a[:100]); s=s.replace(a,b)
    io.open(p,'w',encoding='utf-8',newline='\n').write(s); print(p,len(reps))
s=io.open('lift-design/lift-and-hatch-design.md',encoding='utf-8').read()
w=[l for l in s.split('\n') if l.startswith('| W108 ')][0]
edit('lift-design/lift-and-hatch-design.md',[
 ("**A: 37 of 68. B: 42 of 68.**","**A: 38 of 68 (with the beam \"opening empty\"; its sender comes with the arms, D46). B: 42 of 68.** With the barrier arms: A 65 of 65 usable, B 63 (`../arms-design/`)."),
 (w, w+"\n| W109 | node A: A6, D46 (through the sender's transistor) | beam \"opening empty\" in front of the shaft, hut type: receiver; sender | S; XH 6 | 3-core; 2-core 24 AWG | 5 V, 20 mA; signal 5 V, 0.25 mA | 1 to 1.5 m each (E) |"),
])
b=io.open('backing-design/backing-design.md',encoding='utf-8').read()
import re
edit('backing-design/backing-design.md',[
 ("guard beams at A as well (they take its last free pin)","guard beams at A as well (**no pin is left for them:** the last one now reads the beam \"opening empty\" of the lift)"),
 ("guard beams are needed at A too (not designed; they take its last free pin)","guard beams are needed at A too (not designed; zone controller A has no free pin left since the lift's beam \"opening empty\")"),
 ("Free afterwards: A 1, B 1.","Free afterwards: A 1, B 1. The one at A has since gone to the beam \"opening empty\" of the lift (waiting-with-can.md 10.1)."),
])
