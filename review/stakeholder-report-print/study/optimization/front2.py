import sys; fs=sys.argv[1]; act=sys.argv[2]; sys.argv=['x']
from model import *
G={k:v for k,v in load(fs).items() if BY[k]['act']==act}
mn=8; Gs={k:v for k,v in G.items() if len(v)>=mn or 0}
E={k:stat(v) for k,v in Gs.items()}
F=set(front({k:e for k,e in E.items() if not e['undel']},.10,.2))
for k in sorted(E,key=lambda k:price(BY[k])[1]): 
    if k in F or E[k]['undel'] or (not BY[k]['gone'] and not BY[k]['add']): print('*' if k in F else ' ',line(k,E[k],BY[k]))
