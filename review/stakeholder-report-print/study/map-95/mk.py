"""mk.py <out.json> <orders> <seed from> <seed to> <name=json par> ... : cases for all 16 direction mixes, once per variant"""
import sys,json,itertools
o,n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);L=[]
for v in sys.argv[5:]:
    nm,p=v.split('=',1);p=json.loads(p or '{}');x=p.pop('_',{})
    for d in itertools.product('><',repeat=4):
        L.append({"id":"2b_%s%s_%s%s_A_%d#%s"%(*d,n,nm),"beers":2,"dirs":dict(zip(('b1','b2','fr','pa'),d)),"act":["b","d"],"orders":n,"to":["b","d"],"seeds":list(range(a,b+1)),"par":p,**x})
json.dump(L,open(o,'w'))
