"""pictures of the new track: pic_TB_TS.png, pic_CO.png, ... and a sheet"""
import io,sys; sys.path.insert(0,'C:/Users/Matthew/Ron/out-2026-12-24/layout-study')
import shot,variants
s=io.open('base_today.html',encoding='utf-8',newline='').read()
V=[('TB_phase2',dict(gone=[],add=['TB'],load='A',unload='b',phase=2),"go(3000)"),('TB_TS',dict(gone=[],add=['TB','TS'],load='A',unload='bd',phase=3),"go(2500)"),
('S2_TB_TS_all',dict(gone=[],add=['S2','TB','TS'],lt=1,load='both',unload='bcdn',phase=3),"go(2500);$('or-d').click();K.setRun(false);go(900)"),('S2_CO_TS',dict(gone=[],add=['S2','CO','TS'],load='A',unload='bd',phase=3),"go(3500)")]
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as e: list(e.map(lambda v:shot.shot(variants.variant(s,v[1]),'pic_%s.png'%v[0],v[2],1500,800),V))
