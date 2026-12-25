"""Phase 3 times per unloading place, and when the can is loaded in Phase 1, counted from the study's own runs -> by_place.json.
Run in this folder without -I (it uses ../ana3.py):   python by_place.py   Then make_numbers.py, then draw.py."""
import io,json,os,statistics,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,'..')); sys.dont_write_bytecode=True
from ana3 import *
O={}
for name,l in (('p3','no WB'),('p3_with_C','base'),('p3_run','no WB ~full'),('p3_with_C_run','base ~full')):
    for u in 'bd':
        q=summ(metrics(L_(l),3,[('A',u)],S[3])); O[f'{name}_to_{u.upper()}_min']=round(q['mean'],2); O[f'{name}_to_{u.upper()}_beers']=q['n']; O[f'{name}_to_{u.upper()}_never_wait']=round(q['no_long'],1)
for name,l in (('p1','base'),('p1_no_passing_A','no WQ')):
    O[name+'_loaded_after_s']=round(statistics.mean(dict(map(tuple,r['b']['hist']))[2] for _,_,r,_ in metrics(L_(l),1,[('A','b')],S[1])),1)
io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'by_place.json'),'w',encoding='utf-8',newline='\n').write(json.dumps(O,indent=1)); print(O)
