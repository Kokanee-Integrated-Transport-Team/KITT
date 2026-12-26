import sys; sys.path.insert(0,r'C:/Users/Matthew/Ron/out-2026-12-24/hatch-review/pr-290')
from sweep import *
A=4+5   # sway of the can, track position (assumed)
print('gap left (mm) after sway and track allowance. Joe rough 350 centred on the pair at the panel: -127.5..222.5; proposed rough -100..350')
for toe in (488,538,588):
  for PI in (100,140):
    for R in (559,700,813,914,1007):
        P=path(R,PI=PI); pl={'panel':toe-78.75,'far':toe+58.75,'trim':toe+78.75,'curt':toe+58.75+45}
        o=sweep(P,'can car 60 ft',list(pl.values())); m={k:o[v][1] for k,v in pl.items()}
        print(toe,PI,R,'can edge panel %.0f far %.0f trim %.0f curtain %.0f | Joe panel gap %.0f, Joe far gap %.0f | mine far %.0f trim %.0f'%(m['panel'],m['far'],m['trim'],m['curt'],172.5-A-m['panel'],222.5-A-m['far'],350-A-m['far'],350-A-m['trim']))
# bypass at hatch 1: length of an S of two equal arcs, offset d
d=14/36.1*1000; L=19/36.1*1000
print('bypass offset',round(d),'length each end',round(L),'R as drawn',round((L*L+d*d)/(4*d)),'length at 559',round(math.sqrt(4*559*d-d*d)),'toe to toe',round(64/36.1*1000))
print('toe hatch1 from wall centre',round(3.9/36.1*1000),'hatch2',round(13.3/36.1*1000),'track to east wall',round(15.8/36.1*1000), 'to N2 line from moved toe', round((296-264)/36.1*1000+170))
