from race import *
D=[d for d in designs(1) if d['way']=='opp']; save('runs/t4.json',jobs(D,0,24))
