"""more.py: second part of the recount: lap kinds, medians, repeats, pieces, arrangements, stalls"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from recount import *
X=['laps','lp','main','wb','p2','p2b','end']; F=['nr','nr3','endA','nr2']; NO_=['nt3_own']; N=['nt3_std','nt2']
subs=lambda s:[''.join(x for i,x in enumerate(s) if n>>i&1) for n in range(1,1<<len(s))]
A2=[(l,a) for l in('A','Creston','both') for a in subs('bcn')]; A3=[(l,a) for l in('A','Creston','both') for a in subs('bcdn')]
print('--- laps: rates per hour, fr/pa. O offices, K kitchen, W wellness room (route string), WX = field laps; m per O pass; OO = offices twice without kitchen between')
def laps(l,files,ph,arr,seeds=None):
    o,miss=runs(l,ph,arr,files,seeds)
    if miss: print(l,'missing',miss); return
    v=[(w,r) for w,r in o.values() if 'rt' in r]; T=sum(w*r['T'] for w,r in v); out=[]
    if not v: print(l,'no rt'); return
    for t in('fr','pa'):
        s=[(w,r['rt'].get(t,''),r) for w,r in v]; c=lambda f:3600*sum(w*f(x) for w,x,_ in s)/T
        ok=lambda x:re.sub('[^OK]','',x)
        m=3600*sum(w*r['dist'].get(t,0) for w,_,r in s)/T
        cyc=c(lambda x:(sum(1 for a,b in zip(ok(x),ok(x)[1:]) if a!=b))/2)
        out.append('%s O%.2f K%.2f W%.2f WX%.2f OO%.2f KK%.2f halfswitch%.2f m%.0f m/O%.0f'%(t,c(lambda x:x.count('O')),c(lambda x:x.count('K')),c(lambda x:x.count('W')),3600*sum(w*r['laps'].get(t,0) for w,_,r in s)/T,c(lambda x:ok(x).count('OO')),c(lambda x:ok(x).count('KK')),cyc,m,m/max(.01,c(lambda x:x.count('O')))))
    print('%-20s %-6s rt %d of %d, mean T %.0f s | '%(l,files[0],len(v),len(o),sum(r['T'] for _,r in v)/len(v)),' | '.join(out))
laps('base',X,1,[('A','b')]); laps('no WQ',X,1,[('A','b')])
for l in('base','no WB','no WB plus TB','no WB plus CO','base plus S2'): laps(l,X,2,[('A','b')])
pl=[('A','bd')]
for l in('base','no WB','no WB+SS','base plus TS','base plus TB','base plus S2','base plus TB+TS'): laps(l,X,3,pl)
laps('NT',N,3,pl)
for l in('base','no WB','base plus TS','base plus S2','no WB plus S2+TB','no WB plus S2+CO'): laps(l,F,3,pl)
laps('NT',NO_,3,pl)
print(open(D+'laps/len_std.jsonl').read()[:1800]); print(open(D+'laps/len_trk.jsonl').read()[:1800])
print('--- the two middle delivery times')
def mid(l,files,ph,arr):
    o,_=runs(l,ph,arr,files); d=sorted(r['b']['total'] for _,r in o.values()); n=len(d); print(l,files[0],ph,[round(x/60,2) for x in(d[n//2-1],d[n//2])],'true median %.2f'%((d[n//2-1]+d[n//2])/120))
for l in('base','no WQ'): mid(l,X,1,[('A','b')])
for l in('base','no WB','no WB plus TB','no WB plus CO','base plus S2'): mid(l,X,2,[('A','b')])
for l in('base','no WB','no WB+SS','base plus TS','base plus TB','base plus S2','base plus TB+TS'): mid(l,X,3,pl)
mid('NT',N,3,pl); mid('NT',NO_,3,pl)
for l in('base','no WB','base plus TS','base plus S2','no WB plus S2+TB','no WB plus S2+CO'): mid(l,F,3,pl)
print('--- repeats main against laps'); a=b=0; dif=collections.Counter()
for f in('laps','lp','wb','p2'):
    for k,r in EX[f].items():
        if k in MAIN:
            q=MAIN[k]
            if 'b' not in q or 'b' not in r: continue
            a+=1
            if (q['b'].get('total'),q['b'].get('slong'),q['dead'][:9])!=(r['b'].get('total'),r['b'].get('slong'),r['dead'][:9]): b+=1; dif[k[0]]+=1
print(a,'repeated,',b,'differ',dict(dif)); print('extra runs',sum(len(v) for v in EX.values()),'red',sum(r['red'] for v in EX.values() for r in v.values()),'touch',sum(r['touch'] for v in EX.values() for r in v.values()))
print('--- stalls (not delivered)')
for n,R in [('main',MAIN),*EX.items()]:
    c=collections.Counter(); t=collections.Counter()
    for k,r in R.items():
        t[k[0],k[1],k[2]]+=1
        if 'b' in r and r['dead'] not in NO and not r['b'].get('total'): c[k[0],k[1],k[2]]+=1
    if c: print(n,{'|'.join(k):'%d of %d'%(v,t[k]) for k,v in c.items()})
print('NT ph3 Creston in use, over 60 min or dead:',collections.Counter((r['dead'][:9],bool(r['b'].get('total'))) for k,r in EX['nt3_own'].items() if k[2]!='A'))
print('cannot run',{l:sorted({k[5] for k,r in MAIN.items() if k[0]==l and k[1]=='3' and r['dead'] in NO}) for l in('no NS+SS','no NS','no SS','no NS+SS plus S2','no NS+SS plus CO','base')})
print('--- pieces: change when left out or added, seconds of delivery and wait')
def pc(l,ph,arr,seeds,files=X,rf=X,ref='base'):
    o,m=runs(l,ph,arr,files,seeds); r,_=runs(ref,ph,arr,rf,seeds)
    if m: print(l,ph,'missing',m); return
    d=pair(o,r,DEL); w=pair(o,r,wait); print('P%d %-22s arr%3d seeds%3d del %+.0f (%+.0f..%+.0f) wait %+.1f (%+.1f..%+.1f)'%(ph,l,len(arr),len(seeds),*d[:3],*w[:3]))
s8=range(1,9); nA=lambda A:[a for a in A if a[0]!='A']; nn=lambda A:[a for a in A if 'n' in a[1]]
for l in('no WQ','no NS','no SS'): pc(l,3,A3,[1]); pc(l,3,pl,[1])
pc('no CR',3,nA(A3),[1]); pc('no NL',3,nn(A3),[1]); pc('no CR',2,nA(A2),s8); pc('no NL',2,nn(A2),s8); pc('no WQ',2,A2,s8); pc('no WQ',2,[('A','b')],s8)
print('never rest, all arrangements'); pc('base',3,A3,[1],F)
print('--- arrangements as drawn')
for ph,A in((2,A2),(3,A3)):
    z=[]
    for a in A: o,_=runs('base',ph,[a],X); q=stat(o); z.append((round(q['mean'],2),round(q['nolong']),a,round(price([],[],ph,[a])['mid'])))
    z.sort(); print(ph,z[:4],z[-3:]); print([x for x in z if len(x[2][1])==1 or x[2]==('A','bd')])
