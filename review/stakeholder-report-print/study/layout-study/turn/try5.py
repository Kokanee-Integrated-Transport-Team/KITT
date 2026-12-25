import sys,io; sys.path.insert(0,'C:/Users/Matthew/Ron/out-2026-12-24/layout-study')
import variants
for p in ['base_today.html','../map-95-rules/index.html','../map-95-track/index_Reg.html','../map-95-blocks/index_best.html','../map-95-blocks/index_best_6blocks.html','check/rules.html']:
    try: h=variants.patched(io.open('C:/Users/Matthew/Ron/out-2026-12-24/layout-study/'+p,encoding='utf-8',newline='').read()); print('ok',p,len(h))
    except Exception as e: print('FAIL',p,repr(e)[:300])
