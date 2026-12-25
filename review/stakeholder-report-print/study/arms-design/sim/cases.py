"""cases.py: writes the case files. New seeds 91001 and up, never used for the map page before."""
import json,itertools
M=list(itertools.product('><',repeat=4)); D=lambda d:dict(zip(('b1','b2','fr','pa'),d)); R=lambda a,b:list(range(a,b+1))
def mix(tag,n,seeds,V=(0,1,2),**x): return [{"id":"2b_%s%s_%s%s_A_%d#%s%d"%(*d,n,tag,v),"beers":2,"dirs":D(d),"act":["b","d"],"orders":n,"to":["b","d"],"seeds":seeds,"even":1,"warm":[1500,1800],"par":{'arms':v},**x} for v in V for d in M]
W=lambda f,L:json.dump(L,open('c_%s.json'%f,'w'))
W('strict',mix('arms',1,R(92001,92016),sw=1))                             # 256 single beers, every train in exactly the same place when the order comes, arms on from then
W('one',mix('arms',1,R(91001,91016)))                                   # 256 single beers, three ways
W('sfour',mix('arms',4,R(92101,92104),sw=1))
W('four',mix('arms',4,R(91101,91104)))                                  # four orders at once
W('short',mix('arms',1,R(91201,91208),dw=[20,26],sw=1))                      # with the shorter lift stops of the report
W('late',mix('arms',1,R(91301,91308),V=(0,2),err=15,hand=['b1',120],sw=1))   # speeds wrong by up to 15 %: the map page itself is not safe then, with or without arms; not used
W('held',mix('arms',1,R(91311,91318),V=(0,2),hand=['b1',120],sw=1))            # BEER-01 is held by hand for 2 min when the order comes
W('err5',mix('arms',1,R(91321,91328),V=(0,2),err=5,sw=1))                       # true speeds up to 5 % off the forecast
W('rnd',[dict(c,orders=6,gapr=[120,600]) for c in mix('arms',4,R(91401,91402))])   # six orders, 2 to 10 min apart
W('srnd',[dict(c,orders=6,gapr=[120,600],sw=1) for c in mix('arms',4,R(92401,92404),V=(0,2))])
# c_ph.json, c_sph.json: Phases 1 and 2, both ways round, made from map-95/check/c_ph.json
