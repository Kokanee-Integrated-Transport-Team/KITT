"""selftest.py <page.html> [planner settings as JSON]: is a new dispatcher page ready for the big run? Patches it, runs a small cut of everything (4 browsers, at most 85 s a call; call again until "left: 0") and says what is wrong."""
import sys,json,os,subprocess,hashlib
D=os.path.dirname(os.path.abspath(__file__))+'/'; page=os.path.abspath(sys.argv[1]); tag=hashlib.md5(open(page,'rb').read()).hexdigest()[:8]
G=[[],['WQ'],['WB'],['NS'],['SS'],['CR'],['NL'],['WQ','WB','NS','SS','CR','NL']]; L=[dict(id=('no '+'+'.join(g) if g else 'base')+(' plus S2' if a else ''),gone=g,add=['S2'] if a else []) for g in G for a in (0,1)]
A=['WQ','WB','NS','SS','CR','NL']; L+=[dict(id=('base' if not g else 'no '+'+'.join(g))+' plus '+'+'.join(a),gone=g,add=a) for g,a in [([],['TB']),([],['TB','TS']),([],['CO','TS']),([],['S2','TB','TS']),([],['S2','CO']),(['NS'],['TS']),(['WQ','WB'],['TB','TS']),(A,['S2','CO'])]]
C=[]
for l in L:
    i=l['id']; C+=[dict(layout=i,phase=1,load='A',act='b',to='b',mixes=['>','<'],seeds=[7])]
    for load in ('A','Creston','both'):
        C+=[dict(layout=i,phase=2,load=load,act='bcn',to=t,mixes=['>','<'],seeds=[7]) for t in 'bcn']; C+=[dict(layout=i,phase=3,load=load,act='bdn',to=t,mixes=['>>>>'] if t=='b' else ['<<<<'] if t=='d' else ['><>>'],seeds=[7]) for t in 'bdn']
C+=[dict(layout='base',phase=p,load='A',act='b',to='b',mixes=['>'],seeds=[7],cr=1) for p in (1,2)]
for a in (['TB'],['TS'],['TB','TS']): L.append(dict(id='base plus '+'+'.join(a)+' lt',gone=[],add=a,var=dict(lt=1))); C+=[dict(layout=L[-1]['id'],phase=3,load='A',act='bd',to='b',mixes=['>>>>','<<<<'],seeds=[7],turn=t) for t in ('b1','fr','pa')]
f=D+'st_%s.json'%tag; r=D+'st_%s.jsonl'%tag; json.dump(dict(layouts=L,rounds=dict(sample=dict(cells=C)),chunk=24,page=page,par=json.loads(sys.argv[2]) if len(sys.argv)>2 else None),open(f,'w'))
subprocess.run([sys.executable,D+'run.py',f,r,'4','72','--round','sample'])
R=[json.loads(x) for x in open(r,encoding='utf-8')]; bad=[x for x in R if x.get('exc') or x.get('red') or x.get('touch') or x.get('own') or x.get('late') or x.get('dead','').startswith(('all','turn'))]
ct=[(x['id'],x['b']['total']) for x in R if '|n|' in x['id'] and x.get('b') and x['b'].get('lp')=='CR' and x['b'].get('hist',[[9]])[0]==[1,0]]
print(len(R),'runs, problems',len(bad)); [print('  ',x['id'],(x.get('exc') or x.get('dead') or 'late')[:200],'red',x.get('red'),'touch',x.get('touch'),'shared track',x.get('own')) for x in bad[:12]]
print('turned round:',sum(x.get('turnT') is not None for x in R if '|turn=' in x['id']),'of',sum('|turn=' in x['id'] for x in R),'| longest',max([x['turnT'] for x in R if x.get('turnT')],default=None),'s'); print('Creston turn from the Creston siding:',sorted(t for _,t in ct),'| Windermere Turn',[x['b'].get('total') for x in R if x['id'].endswith('|cr')],'| no train can reach it:',[x['id'] for x in R if x.get('dead')=='no way'][:8],'| no safe places:',[x['id'] for x in R if x.get('dead')=='no safe places'][:8])
