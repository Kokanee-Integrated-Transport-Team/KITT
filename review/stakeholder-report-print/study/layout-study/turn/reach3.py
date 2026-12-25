import sys,io,json,time,os
B='C:/Users/Matthew/Ron/out-2026-12-24/layout-study/'; sys.path[:0]=[B,B+'dev']
import variants; from probe import probe
from concurrent.futures import ThreadPoolExecutor
T0=time.time(); h=variants.patched(io.open(B+'base_today.html',encoding='utf-8',newline='').read()); js=io.open(B+'turn/reach3.js',encoding='utf-8').read(); i=h.index('<script>')
RED=[[],['WQ'],['WB'],['NS'],['SS'],['CR'],['NL'],['NS','SS'],['WQ','WB'],['CR','NL'],['WB','NS'],['WB','SS'],['WB','NS','SS'],['WQ','WB','NS'],['WQ','WB','NS','SS'],['WQ','WB','NS','SS','CR','NL']]
F=B+'turn/reach3.json'; R=json.load(open(F)) if os.path.exists(F) else {}
todo=[(g,a) for a in([],['S2'],['TB'],['TS'],['TB','TS'],['CO'],['CO','TS'],['S2','TB'],['S2','TS'],['S2','TB','TS'],['S2','CO'],['S2','CO','TS']) for g in RED if not {'CR','NL'}&set(g) or len(g)==6 or not a]
todo=[x for x in todo if json.dumps(x) not in R]
def go(x):
    if time.time()-T0>60: return
    try: r=json.loads(probe(h[:i]+'<script>window.KITT_VAR=%s;window.LOADS=["A"%s]</script>'%(json.dumps(dict(gone=x[0],add=x[1])),'' if x[1] and len(x[0])<6 and x[0] else ',"Creston"')+h[i:],js,35)); R[json.dumps(x)]=r
    except Exception as e: print(x,repr(e)[:120])
with ThreadPoolExecutor(4) as e: list(e.map(go,todo))
json.dump(R,open(F,'w')); print('done',len(R),'left',len([x for x in todo if json.dumps(x) not in R]),round(time.time()-T0))
