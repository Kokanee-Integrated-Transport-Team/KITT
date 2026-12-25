import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from recount import *
for f in('fix','fix2','fix3'): EX[f]=rd('laps/r_%s.jsonl'%f)
pl=[('A','bd')]; subs=lambda s:[''.join(x for i,x in enumerate(s) if n>>i&1) for n in range(1,1<<len(s))]; A3=[(l,a) for l in('A','Creston','both') for a in subs('bcdn')]; X=['main','laps','lp','wb']
print('11:16 version'); 
for f in('fix','fix2','fix3'): print(f,open(D+'laps/r_%s.jsonl.page'%f).read(),collections.Counter(k[0] for k in EX[f]))
for l,f in(('base','fix'),('no WB','fix'),('base','fix2'),('no WB plus S2+TB','fix2'),('NT','fix3')):
    o,m=runs(l,3,pl,[f]); q=stat(o); print(l,f,m,'nl %.1f del %.2f m %.0f/%.0f WE %.1f/%.1f O %.1f/%.1f K %.1f/%.1f'%(q['nolong'],q['mean'],q['m_fr'],q['m_pa'],q['W_fr'],q['W_pa'],q['O_fr'],q['O_pa'],q['K_fr'],q['K_pa']))
print('D orders, plan, as drawn: totals'); o,_=runs('base',3,pl,X); d=sorted(r['b']['total'] for k,(w,r) in o.items() if k[2]=='d'); print(d); print('B',sorted(r['b']['total'] for k,(w,r) in o.items() if k[2]=='b'))
o,_=runs('no WB+SS',3,pl,X); print('noWB+SS D',sorted(r['b']['total'] for k,(w,r) in o.items() if k[2]=='d'))
print('both office sidings out, against as drawn, 45 arrangements, seed 1')
for l in('no NS+SS','no NS+SS plus S2','no NS+SS plus CO','no NS+SS plus S2+CO','no WB+NS+SS plus S2','no WQ+WB+NS+SS plus S2','no WQ+WB+NS+SS plus CO','no WQ+WB+NS+SS plus S2+CO','all sidings out plus S2','all sidings out plus S2+CO'):
    o,m=runs(l,3,A3,['main','laps'],[1]); 
    if m: print(l,'missing',m); continue
    r,_=runs('base',3,A3,['main'],[1]); q=stat(o); print(l,'cannot',q['cannot'],'und',q['und'],'del %+.0f s (%+.0f..%+.0f)'%pair(o,r,DEL)[:3],'mean %.2f'%q['mean'])
