import io,variants,importlib
for f in ('map-dispatch/index.html','map-95-rules/index.html','map-95-blocks/index_b.html','map-95-track/index_a.html','map-95-track/index_eg.html','map-95-track/index_adg.html'):
    try: h=variants.patched(io.open('../'+f,encoding='utf-8',newline='').read()); print('ok',f,len(h))
    except AssertionError as e: print('NO',f,str(e)[:300])
