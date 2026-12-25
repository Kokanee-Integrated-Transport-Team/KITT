import sys,io; B='C:/Users/Matthew/Ron/out-2026-12-24/layout-study/'; sys.path.insert(0,B)
import variants
for p in sys.argv[1:]:
    h=io.open(p,encoding='utf-8',newline='').read()
    for s in ('','blocks','track') if 'const PROP=' in h else ('',):
        try: q=variants.patched(h,s); print('ok',p,s or 'standard',len(q),q.count('<script'))
        except Exception as e: print('FAIL',p,s,repr(e)[:500])
