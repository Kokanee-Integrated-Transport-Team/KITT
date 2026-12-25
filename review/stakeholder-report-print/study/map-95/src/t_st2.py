"""st2.py <results...>: short table of the runs made with m2.js."""
import json,sys,collections as C
def pct(a,p):
    a=sorted(a)
    if not a: return 0
    k=(len(a)-1)*p; i=int(k); return a[i]+(a[min(i+1,len(a)-1)]-a[i])*(k-i)
def row(n,R):
    B=[b for r in R for b in r['beers']]; D=[b for b in B if b.get('done')]; T=[b['total']/60 for b in D]; h=sum(r['T'] for r in R)/3600 or 1
    by=C.Counter()
    for b in B:
        for k,v in b['by'].items(): by[k]+=v/len(B)
    s='%-22s runs %d beers %d und %d dead %d red %d touch %d'%(n,len(R),len(B),len(B)-len(D),sum(bool(r['dead']) for r in R),sum(r['red'] for r in R),sum(r['touch'] for r in R))
    if B: s+=' | min %.1f/%.1f/%.1f | long-stand 0: %d%% <=60: %d%% max %d | stand %.0f s'%(pct(T,.5),pct(T,.9),max(T or [0]),100*sum(b['slong']<3 for b in B)/len(B),100*sum(b['slong']<=60 for b in B)/len(B),max(b['slong'] for b in B),sum(b['stand'] for b in B)/len(B))+' by '+' '.join('%s %.0f'%x for x in by.most_common(5))
    s+='\n      m/h '+' '.join('%s %.0f'%(k,sum(r['dist'].get(k,0) for r in R)/h) for k in('b1','b2','fr','pa'))+' | laps/h '+' '.join('%s %.1f'%(k,sum(r['laps'].get(k,0) for r in R)/h) for k in('b1','b2','fr','pa'))+' | opp %d%% two+two %d%% both moving %d%% turns/h %.2f'%tuple([100*sum(r[k] for r in R)/3600/h for k in('opp','two','oppm')]+[sum(r['turns'] for r in R)/h])
    P=[r['ps'] for r in R if 'ps' in r]
    if P: s+=' | plan %.1f ms max %d n %d none %d rej %d back %d chg/h %.1f'%(sum(p['ms'] for p in P)/max(1,sum(p['n'] for p in P)),max(p['max'] for p in P),sum(p['n'] for p in P),sum(p['none'] for p in P),sum(p['rej'] for p in P),sum(p['back'] for p in P),sum(r.get('chg',0) for r in R)/h)
    s+=' | maxstand fr %d pa %d'%tuple(max([r['maxst'].get(k,0) for r in R]) for k in('fr','pa')); return s
if __name__=='__main__':
    for f in sys.argv[1:]:
        if f[0]=='-': continue
        R=[json.loads(l) for l in open(f,encoding='utf-8')]; g=C.defaultdict(list)
        for r in R: g[(str(len(r['beers']))+' orders')].append(r)
        if '-d' in sys.argv:
            for r in R: g['  '+r['case'][3:8]+' '+str(len(r['beers']))].append(r)
        for k in sorted(g): print(f,row(k,g[k]))
        for r in R:
            if r['dead'] or r['red'] or r['touch']: print('   !!',r['case'],r['seed'],r['dead'][:300],r['log'][:2])
