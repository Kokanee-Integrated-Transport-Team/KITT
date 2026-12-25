"""final.py <part 1..4 | join>: numbers of result.md and the points of pareto.json (parts keep every command under 100 s)"""
from ana3 import *
NM={'WQ':'bypass at A','WB':'siding at C','NS':'north office siding','SS':'south office siding','CR':'Creston siding','NL':'Nelson siding','S2':'kitchen south siding','TB':'TB','TS':'TS','CO':'long cut-off'}
def human(i):
    b=i.replace(' ~full','').replace('NT','base plus New track')
    if b=='all sidings out': b='no WQ+WB+NS+SS+CR+NL'
    b=b.replace('all sidings out','no WQ+WB+NS+SS+CR+NL'); g,_,a=b.partition(' plus '); s='As drawn' if g=='base' else 'Without '+', '.join(NM[x] for x in g[3:].split('+'))
    return s+(', with '+', '.join('the New track' if x=='New track' else NM[x] for x in a.split('+')) if a else '')
def pts(scope,ph,arr,seeds,ids,setting,ref='base'):
    o=[]
    for i in ids:
        q=row(i,ph,arr,seeds,ref)
        if not q: continue
        lim=[]
        if q['blk']: lim.append('cannot run %d of %d direction mixes'%(len(q['blk']),len(MX[ph])))
        if q['und']: lim.append('%d orders not delivered (trains stalled or over 60 min)'%q['und'])
        d=lambda t,k=1:[round(x,k) for x in t]; z=q.get('rt')
        w={t:0 if not z else (z[t+'O']+z[t+'K'])/2 if z.get(t+'OO',0)<.05 else min(z[t+'O'],z[t+'K']) for t in('fr','pa')}   # laps of offices and kitchen, through the wellness room or past it: mean of the passes at both; where a train also ran laps round the offices only, the smaller one
        o.append(dict(phase=ph,scope=scope,arrangements=len(arr),long_trains=setting,seeds=len(seeds),orders=q['n'],layout=i.replace(' ~full',''),name=human(i),price=round(q['price']),price_low=round(q['low']),price_high=round(q['high']),price_difference=round(q['dp']),
          no_wait_long_pct=round(q['no_long'],1),no_wait_any_pct=round(q['no_wait'],1),mean_wait_s=round(q['mw'],1),longest_wait_s=q['mx'],delivery_middle_min=round(q['med'],2),delivery_mean_min=round(q['mean'],2),delivery_90_min=round(q['p90'],2),delivery_worst_min=round(q['worst'],1),
          full_laps_per_hour=dict(FREIGHT_01=round(q['l_fr'],1),PASS_01=round(q['l_pa'],1) if ph==3 else None),metres_per_hour=dict(FREIGHT_01=round(q['m_fr']),PASS_01=round(q['m_pa']) if ph==3 else None),laps_per_hour=None if not z else ({'offices and kitchen, FREIGHT-01':round(w['fr'],1),'offices and kitchen, PASS-01':round(w['pa'],1),'offices only, FREIGHT-01':round(z['frO']-w['fr'],1) if z.get('frOO',0)>=.05 else 0.0,'offices only, PASS-01':round(z['paO']-w['pa'],1) if z.get('paOO',0)>=.05 else 0.0,'through the wellness room, FREIGHT-01':round(z['frW'],1),'through the wellness room, PASS-01':round(z['paW'],1),'runs':q['rtn']} if ph==3 else {'kitchen loop':round(z['frK'],1),'through the wellness room':round(z['frW'],1),'runs':q['rtn']} if ph==2 else {'wellness loop':round(q['l_fr'],1),'runs':q['n']}),
          against=ref.replace(' ~full',''),mean_wait_change_s=d(q['dw']),no_wait_long_change_points=d(q['dl']),delivery_change_s=d(q['dd']),limits=lim))
    for m,k in (('front_delivery','delivery_mean_min'),('front_wait','mean_wait_s')):
        b=1e9
        for p in sorted(o,key=lambda p:(p['price'],p[k])): p[m]=bool(not p['limits'] and p[k]<b-1e-9); b=p[k] if p[m] else b
    return o
def ids(ph): return [l['id'] for l in layouts(ph)]
if __name__=='__main__':
    p=sys.argv[1]; STD='rest in turn'; NR='never rest'
    if p=='1':
        o=pts('plan',1,[('A','b')],S[1],['base','no WQ'],'one long train'); I=['base','no WB','no WQ+WB','base plus S2','base plus TB','base plus CO','no WB plus S2','no WB plus TB','no WB plus CO','no WQ+WB plus S2','no WQ+WB plus TB','no WQ+WB plus CO','NT']
        o+=pts('plan',2,[('A','b')],S[2],I,'one long train')+pts('plan, with C',2,[('A','bc')],S[2],I,'one long train')+pts('all arrangements',2,arrs(2),S[2],I,'one long train')
    if p=='2':
        o=pts('plan',3,[('A','bd')],S[3],['base','no WB','no WB+SS','no WQ+WB+NS+SS plus S2','no WQ+WB+NS+SS plus CO','no WQ+WB+NS+SS plus S2+CO','base plus S2','base plus TB','base plus TS','base plus TB+TS','base plus S2+TB','base plus S2+CO','no WB plus S2+TB','no WB plus S2+CO','NT'],STD)
        o+=pts('plan',3,[('A','bd')],S[3],[x+' ~full' for x in('base','no WB','base plus S2','no WB plus S2','base plus TB','base plus CO','base plus TS','base plus S2+TB','base plus S2+CO','no WB plus S2+TB','no WB plus S2+CO','NT')],NR,'base ~full')
        o+=pts('loading at A only',3,[a for a in arrs(3) if a[0]=='A'],[1],[x+' ~full' for x in('base','base plus S2+TB','no WB plus S2+TB','no WB plus S2+CO','NT')],NR,'base ~full')+pts('loading at A only',3,[a for a in arrs(3) if a[0]=='A'],[1],['base','no WB','base plus S2+TB','base plus S2+CO','NT'],STD)
    if p=='2': o+=pts('all arrangements, one seed',3,arrs(3),[1],[x+' ~full' for x in('base','base plus S2+TB','no WB plus S2+CO','NT')],NR,'base ~full')
    if p=='3': o=pts('all arrangements',3,arrs(3),S[3],['base','no WB','no WB+SS','all sidings out plus S2+CO','no WQ+WB+NS+SS plus CO','base plus S2','base plus TB','base plus TS','base plus TB+TS'],STD)
    if p in('4a','4b'):
        I=ids(3); I=['base']+[i for i in I if i!='base']; h=len(I)//2; I=I if p=='4a' else I
        o=pts('all arrangements, one seed',3,arrs(3),[1],I[:h] if p=='4a' else ['base']+I[h:],STD)
    if p=='5':   # each arrangement, layout as drawn
        o=[]
        for ph in(2,3):
            for a in arrs(ph): q=row('base',ph,[a],S[ph]); o.append(dict(phase=ph,load=a[0],unload=a[1],price=round(q['price']),no_wait_long_pct=round(q['no_long'],1),mean_wait_s=round(q['mw'],1),longest_wait_s=q['mx'],delivery_middle_min=round(q['med'],2),delivery_mean_min=round(q['mean'],2),delivery_90_min=round(q['p90'],2),delivery_worst_min=round(q['worst'],1),orders=q['n']))
    if p!='join': json.dump(o,open(D+'laps/part%s.json'%p,'w')); print(p,len(o))
    else:
        g=lambda x:json.load(open(D+'laps/part%s.json'%x)); A=g('1')+g('2')+g('3'); a,b=g('4a'),[x for x in g('4b') if x['layout']!='base']; C_=a+b
        for m,k in (('front_delivery','delivery_mean_min'),('front_wait','mean_wait_s')):
            z=1e9
            for q in sorted(C_,key=lambda q:(q['price'],q[k])): q[m]=bool(not q['limits'] and q[k]<z-1e-9); z=q[k] if q[m] else z
        json.dump(dict(made_by='ana.py, ana2.py, ana3.py, lapcount.py, final.py',currency='CAD',notes=['Simulated. Compare points only inside one group: same phase, scope and long_trains.','Every arrangement counts the same, every place in it the same, every direction mix and seed the same.','Changes are [value, low, high]: paired with the layout named in "against", 95 percent range from a bootstrap over direction mix and seed.','no_wait_long: the beer stood less than 3 s behind FREIGHT-01, PASS-01 or a missing plan. mean_wait_s and longest_wait_s: behind any other train.','limits not empty: never on the front.','full_laps_per_hour: laps through the wellness room, from all runs of the row. offices and kitchen: laps of the long trains counted at both places, through the wellness room or past it. 0 full laps means that the long trains never enter the wellness room.','Two loading places: second fridge and lift are not priced. Reversing districts are not priced.'],points=A+C_,arrangements_as_drawn=g('5')),open(D+'pareto.json','w'),indent=1); print(len(A+C_),'points')
