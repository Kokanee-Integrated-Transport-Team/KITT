import json,sys,io
B='C:/Users/Matthew/Ron/out-2026-12-24/layout-study/'; sys.path[:0]=[B,B+'dev']
import variants; from probe import probe
from concurrent.futures import ThreadPoolExecutor
h=variants.patched(io.open(B+'base_today.html',encoding='utf-8',newline='').read()); i=h.index('<script>')
h=h.replace("window.kittTest={turns,","window.kittTest={coreOf,turns,")
js="""const K=kittTest,o=[];K.setPhase(3,1);Object.assign(K.act,{a2:window.A2,n:true,d:true});K.graph();const C=K.coreOf().C;for(const id of['b1','fr']){const t=K.trains.find(t=>t.id===id);let n=0,m=0,z='',lv=[];for(const s of Object.keys(K.LK()))for(const d of[true,false])if(K.fits(t,s)){const q=C.moves(t.L,s,d);n+=q.filter(x=>!x.w).length;for(const x of q)if(!x.w)lv[x.lv]=(lv[x.lv]||0)+1;const y=q.filter(x=>!x.w).length;if(y>m){m=y;z=s+d}}o.push(id+' moves '+n+' most '+m+' at '+z+' by lv '+lv.join())}document.body.innerHTML='<pre id=R>'+o.join('\\n')+'</pre>'"""
def go(a): return a,probe(h[:i]+'<script>window.KITT_VAR=%s;window.A2=%s</script>'%(json.dumps(dict(gone=[],add=a[0],**({'prune':a[2]} if a[2] is not None else {}))),'true' if a[1] else 'false')+h[i:],js,90)
with ThreadPoolExecutor(4) as e:
    for a,r in e.map(go,[(x,1,p) for x in([],['S2'],['TB'],['TB','TS'],['S2','TB','TS'],['S2','CO','TS']) for p in(None,)]): print(a,r)
