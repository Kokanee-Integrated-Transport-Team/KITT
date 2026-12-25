"""trace.py <page> <layout json> <job json> [from s] [n]: prints the plans of one order (time since order, wait, sequence)"""
import json,sys,io,re
B='C:/Users/Matthew/Ron/out-2026-12-24/layout-study/'; sys.path[:0]=[B,B+'dev']
import variants; from probe import probe
h=variants.patched(io.open(sys.argv[1],encoding='utf-8',newline='').read()); l=json.loads(sys.argv[2]); J=json.loads(sys.argv[3]); a0=float(sys.argv[4]) if len(sys.argv)>4 else 0; n=int(sys.argv[5]) if len(sys.argv)>5 else 25
a="PS.n++;const lost="; assert h.count(a)==1
h=h.replace(a,"""if(O&&window.TR){const j=T.map(t=>t.job).filter(Boolean)[0],q=j?(T0-j.t0)/1000:0;if(q>=window.TA&&TR.length<window.TN)TR.push(Math.round(q)+' s | '+T.map((t,i)=>t.id+(t.dir!==false?'>':'<')+I.trains[i].fix.map(e=>e[0]).join('/')+' h'+Math.round(I.trains[i].h)+(t.sp>0?'':' still')+(t.wait>0?' w':'')+' ['+(I.trains[i].goals.map(g=>g.s)+']')).join('  ')+'\\n     '+(R?'done '+R.done.map(x=>x&&Math.round(x))+' cost '+Math.round(R.cost)+': '+R.seq.map(m=>T[m.i].id+'>'+m.to+(m.d?'':'<')+'@'+Math.round(m.start)+(m.wait>1?'(+'+Math.round(m.wait)+' '+(m.by>=0?T[m.by].id:'')+')':'')).join(' '):'NO PLAN'))}"""+a)
js=io.open(B+'m3.js',encoding='utf-8').read().replace("document.body.innerHTML='<pre id=R>'+JSON.stringify(out)","document.body.innerHTML='<pre id=R>'+(TR.join('\\n')+'\\n'+JSON.stringify(out))")
i=h.index('<body'); drv='<script>window.KITT_VAR=%s;window.T00=Date.now();window.LIMIT=60000;window.CAP=%d;window.JOBS=[%s];window.TR=[];window.TA=%g;window.TN=%d;window.requestAnimationFrame=()=>0;</script>'%(json.dumps({'gone':l['gone'],'add':l['add'],**l.get('var',{})}),int(a0+1500),json.dumps(J),a0,n)
print(probe(h[:i]+drv+h[i:],js,95)[:14000])
