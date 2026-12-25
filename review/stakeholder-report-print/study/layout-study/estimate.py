"""estimate.py <page> [processes=8] [--par JSON] [--warm a,b] [--show x] [--n 300]: measures a random cut of the coarse round in runlist.json on this computer, now, with 4 browsers (at most 85 s) and works out how long the rounds take."""
import json,sys,os,random,subprocess,collections
D=os.path.dirname(os.path.abspath(__file__))+'/'; a=sys.argv[1:]; o={}
for f in ('--par','--warm','--show','--n'):
    if f in a: i=a.index(f); o[f[2:]]=a[i+1]; del a[i:i+2]
page=a[0]; N=int(a[1]) if len(a)>1 else 8; rl=json.load(open(D+'runlist.json')); random.seed(5); n=int(o.get('n',300))
G=collections.defaultdict(list)
for c in rl['rounds']['coarse']['cells']:
    for m in c['mixes']:
        for s in c['seeds']: G[c['layout'],c['phase']==3].append({**c,'mixes':[m],'seeds':[s]})
# real pages: 12 runs in a row of one layout, sorted as run.py sorts them, from layouts picked at random
key=lambda j:(j['load'],'n' in j['act'],'c' in j['act'],j['mixes'][0]); P3=[k for k in G if k[1]]; P2=[k for k in G if not k[1]]; c=[]
for q in range(n//16):
    k=random.choices(P3,[len(G[x]) for x in P3])[0]; L=sorted(G[k],key=key); i=random.randrange(max(1,len(L)-12)); c+=L[i:i+12]
    k=random.choices(P2,[len(G[x]) for x in P2])[0]; c+=random.sample(G[k],min(4,len(G[k])))
seen=set(); c=[x for x in c if (z:=json.dumps(x,sort_keys=True)) not in seen and not seen.add(z)]
warm=[int(x) for x in o['warm'].split(',')] if 'warm' in o else rl.get('warm'); f=D+'est.json'; r=D+'est.jsonl'
json.dump(dict(layouts=rl['layouts'],rounds=dict(a=dict(cells=c)),chunk=12,warm=warm,show=o.get('show')),open(f,'w'))
for x in (r,r+'.page'):
    if os.path.exists(x): os.remove(x)
subprocess.run([sys.executable,D+'run.py',f,r,'4','80','--page',page,'--round','a']+(['--par',o['par']] if 'par' in o else []))
M=collections.defaultdict(list); bad=0
for l in open(r,encoding='utf-8'):
    q=json.loads(l); k=q['id'].split('|'); bad+=bool(q.get('exc') or q.get('red') or q.get('touch') or q.get('own') or q.get('late')); M[k[1]+('t' if len(k)>7 else '')].append(q['ms']/1000)
av={k:sum(v)/len(v) for k,v in M.items()}; print('measured',{k:len(v) for k,v in M.items()},'mean seconds per run',{k:round(v,2) for k,v in av.items()},'runs with a problem',bad)
for name,rd in rl['rounds'].items():
    x=0; p=0; cnt=0; G=set()
    for q in rd['cells']:
        k=len(q['mixes'])*len(q['seeds']); t=str(q['phase'])+('t' if q.get('turn') else ''); x+=k*av.get(t,av.get(t[0],1))*(4 if q.get('burst') else 1); cnt+=k; p+=k*((4 if q.get('burst') or q.get('turn') else 1) if q['phase']==3 else 1/6)/rl['chunk']; G.add(q['layout'])
    p+=len(G)/2; print('%-8s %6d runs, %5.0f s of computing, about %d page starts at 4 s: with %d browsers about %.0f min'%(name,cnt,x,p,N,(x+p*4)/N/60*1.05))
