"""tab.py <results.jsonl>[,<more.jsonl>] [text in the id]: one line per set-up and demand. Times in minutes: middle / mean / 90 % / worst. --same: only the mixes and seeds that all set-ups of a phase and demand have"""
import json,sys,statistics as S
from collections import OrderedDict
def load(p,only=''):
    R={}
    for f in p.split(','):
        for l in open(f,encoding='utf-8'):
            r=json.loads(l)
            if only in r['id']: R.setdefault(r['id'],r)
    return list(R.values())
def q(v,p): v=sorted(v); return v[min(len(v)-1,max(0,-(-len(v)*p//100)-1))]
def summ(R):
    """R: runs of one set-up and one demand"""
    b=[x for r in R for x in r.get('b',[])]; o={'runs':len(R),'beers':len(b),'undel':sum(r.get('undel',0) for r in R),'norun':sum(r.get('dead','')[:2]=='no' for r in R),'locked':sum(r.get('dead','')[:3]=='all' for r in R),'late':sum(r.get('late',0) for r in R),'red':sum(r['red'] for r in R),'touch':sum(r['touch'] for r in R),'own':sum(r['own'] for r in R)}
    if b:
        t=[x[1]/60 for x in b]; o.update(med=S.median(t),mean=S.mean(t),p90=q(t,90),worst=max(t),free=100*sum(x[2]<3 for x in b)/len(b),anyfree=100*sum(x[5]<3 for x in b)/len(b),lhold=max(x[3] for x in b),lany=max(x[4] for x in b),forTrain=S.mean((x[6] or 0) for x in b))
    P=[r['perH'] for r in R if 'perH' in r]; o['perH']=S.mean(P) if P else None
    T=sum(r.get('T',0) for r in R)/3600; o['hours']=T
    for k in ('fr','pa','b1','b2','b3'):
        x=[(r['t'][k],r['T']) for r in R if k in r.get('t',{})]
        if x and T:
            h=sum(y for _,y in x)/3600; m=sum(a['m'] for a,_ in x)/h; o[k]={'m':m,'km':m*87/1000,'stand':100*sum(a['st'] for a,_ in x)/3600/h}
            if 'full' in x[0][0]: o[k].update(full=sum(a['full'] for a,_ in x)/h,w=sum(a['w'] for a,_ in x)/h,o=sum(a['o'] for a,_ in x)/h,k=sum(a['k'] for a,_ in x)/h,mx=max(a['mx'] for a,_ in x))
    return o
def groups(R):
    G=OrderedDict()
    for r in R: a=r['id'].split('|'); G.setdefault((r['s'],a[1],a[2]),[]).append(r)
    return G
if __name__=='__main__':
    if '--same' in sys.argv: sys.argv.remove('--same'); same=1
    else: same=0
    R=load(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else ''); print('set-up | demand | to | runs beers undel (cannot run, locked) | mid/mean/90/worst min | not held % | longest hold s | beers/h | FR full laps, km/h, stand % | PA | red touch own')
    if same:   # only mixes and seeds that every set-up of a phase and demand has
        K={}
        for r in R: a=r['id'].split('|'); K.setdefault((a[0][:2],a[1],a[2]),{}).setdefault(r['s'],set()).add(tuple(a[3:]))
        C={k:set.intersection(*v.values()) for k,v in K.items()}; R=[r for r in R for a in [r['id'].split('|')] if tuple(a[3:]) in C[a[0][:2],a[1],a[2]]]
    for k,g in sorted(groups(R).items(),key=lambda x:(x[0][0][:2],x[0][1],x[0][0])):
        s=summ(g); f=lambda k:'%.1f laps %.1f km %d%%'%(s[k]['full'],s[k]['km'],s[k]['stand']) if k in s else '-'
        print(' | '.join(k),'|',s['runs'],s['beers'],s['undel'],'(%d, %d)'%(s['norun'],s['locked']),'|','%.1f/%.1f/%.1f/%.1f | %.0f | %d'%(s['med'],s['mean'],s['p90'],s['worst'],s['free'],s['lhold']) if s['beers'] else '- | - | -','|','%.1f'%s['perH'] if s['perH'] is not None else '-','|',f('fr'),'|',f('pa'),'|',s['red'],s['touch'],s['own'])
