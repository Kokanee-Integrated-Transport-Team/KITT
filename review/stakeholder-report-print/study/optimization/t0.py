from lists import *
L=List(); one={'kind':'one','n':3}
for p in (1,2,3):
    for m in ('','set','random','random0'): L.add(f'P{p} {m or "disp"}',dict(phase=p,mode=m,act='bd' if p==3 else 'b'),range(50001,50003 if p==3 else 50005),one)
L.save('runs/t0.json')
