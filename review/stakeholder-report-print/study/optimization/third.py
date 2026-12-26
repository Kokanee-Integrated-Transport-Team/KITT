"""third.py <two-train lists> <three-train lists>: third beer train against the same design with two, and against two trains loading at A only; same starts"""
import sys; A=sys.argv[1:]; sys.argv=['x']
from paired import *
G=load(','.join(A)); 
for k in sorted((k for k in G if ' 3T ' in k),key=lambda k:(BY[k]['act'],price(BY[k])[1])): print(line(k,stat(G[k]),BY[k]))
f=lambda act,l:(lambda d:d['beers']==2 and d['act']==act and d['load']==l and d['rule']=='next' and d['can']=='all')
for act in ACT[3]:
    diff(G,f(act,'A'),lambda d:ch(d,beers=3),f'{act} load A: 2 -> 3 trains')
    if act=='bdn': diff(G,f(act,'Creston'),lambda d:ch(d,beers=3),f'{act} load Creston: 2 -> 3 trains')
    diff(G,f(act,'both'),lambda d:ch(d,beers=3),f'{act} load both: 2 -> 3 trains')
    diff(G,f(act,'A'),lambda d:ch(d,load='both'),f'{act} 2 trains: A -> both')
    diff(G,f(act,'A'),lambda d:ch(d,beers=3,load='both'),f'{act}: 2 trains A -> 3 trains both')
    diff(G,f(act,'A'),lambda d:ch(d,beers=3,load='both',add=['S2']),f'{act}: 2 trains A -> 3 trains both + S2')
