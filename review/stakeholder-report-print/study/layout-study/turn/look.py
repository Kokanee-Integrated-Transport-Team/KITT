import json,sys,collections
R=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]; G=collections.defaultdict(list)
for r in R:
    k=r['id'].split('|')
    if r.get('exc'): print('EXC',r['id'],r['exc'][:300]); continue
    if r.get('red') or r.get('touch') or r.get('own') or r.get('late') or (r.get('dead') and r['dead'][:2] not in('no',)) or r.get('gone'): print('BAD',r['id'],'red',r['red'],'touch',r['touch'],'own',r.get('own'),'late',r.get('late'),r['dead'][:200],(r.get('log') or [''])[0][:260])
    if 'turnT' in r or r.get('dead','').startswith('turn'): print('TURN',r['id'],r.get('from'),r.get('now'),r.get('over'),r.get('turnT'),r['dead'][:150]); continue
    G[(k[0],k[1])].append(r)
for k,v in sorted(G.items()):
    d=[r for r in v if r.get('b') and r['b'].get('total')]; w=[max(0,r['b']['stand']-r['b']['by'].get('start',0)) for r in d]
    f=lambda t:round(3600*sum(r['dist'].get(t,0) for r in v if 'dist' in r)/max(1,sum(r['T'] for r in v if 'dist' in r)))
    print('%-34s P%s n %3d no way %2d nosafe %d | mean wait %5.1f, at 0 s %3d %%, delivery %5.1f min, m/h fr %3d pa %3d, ms/run %d, fallback %d'%(k[0],k[1],len(v),sum(r['dead']=='no way' for r in v),sum(r['dead'].startswith('no ') and r['dead']!='no way' for r in v),sum(w)/max(1,len(w)),100*sum(x<1 for x in w)/max(1,len(w)),sum(r['b']['total'] for r in d)/max(1,len(d))/60,f('fr'),f('pa'),sum(r['ms'] for r in v)/len(v),sum(1 for r in v if r.get('fb'))))
