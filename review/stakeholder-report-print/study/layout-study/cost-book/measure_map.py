"""measure_map.py: reads the real length of every drawn track section from the map page (headless Edge) and writes map_sections.json. 36.1 map units = 1 m."""
import sys,io,json,re,os
sys.dont_write_bytecode=True
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace(os.sep,'/')+'/'; sys.path[:0]=[B,B+'dev']
import probe,variants
js=io.open(B+'cost-book/geometry.js').read(); h=io.open(B+'final_page.html',encoding='utf-8',newline='').read()
allp=dict(gone=[],load='both',unload='bcdn',phase=3)
V={'drawn':dict(allp,add=[]),'S2':dict(allp,add=['S2']),'TB_TS':dict(allp,add=['TB','TS']),'TB':dict(allp,add=['TB']),'CO':dict(allp,add=['CO'])}
out={}
for k,v in V.items():
    r=probe.probe(variants.variant(h,v),js)
    try: out[k]=json.loads(r)
    except Exception: print(k,r[:600]); continue
m=re.search(r'const PROP=(\{.*?\}),TXT=',h,re.S); P=json.loads(m.group(1).replace('<\\/','</')) if m else {}; print('proposals',list(P))
if 'track' in P:
    r=probe.probe(variants.variant(variants.flat(h,'track'),dict(allp,add=[])),js)
    try: out['new_track']=json.loads(r)
    except Exception: print('new_track',r[:600])
io.open(B+'cost-book/map_sections.json','w',encoding='utf-8',newline='\n').write(json.dumps(out,indent=0))
for k,o in out.items(): print(k,{s:(x['m'],x['plain'],x['rmm']) for s,x in o['sec'].items()}); print(o['sd'])
