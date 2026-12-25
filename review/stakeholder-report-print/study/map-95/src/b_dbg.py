"""dbg.py <variant> <dirs> <seed> <nth plan after the order> <js expression list run on (I,C)>: replays a run and shows plans for the same moment with other settings"""
import sys,os,json,subprocess
D='C:/Users/Matthew/Ron/out-2026-12-24/map-95-blocks/'
v,dirs,seed,nth=sys.argv[1:5]
V=dict((l.split('|')[0],l.rstrip('\n').split('|')[1:]) for l in open(D+'variants.txt',encoding='utf-8') if '|' in l)
c=[c for c in json.load(open(D+os.environ.get('CS','k1')+'.json')) if c['id'][3:8]==dirs][0]; sd=int(seed);cs=c['seeds'];k=cs.index(sd);n=int(os.environ.get('CHUNK','6'));c['seeds']=cs[k//n*n:k+1]; json.dump([c],open(D+'dbg.json','w'))
pre=V[v][1]+'''window.DBGN=0;window.DBGO=[];window.DBGI=(I,C,T)=>{if(!I.open||window.CUR!==%s)return;if(++window.DBGN!==%s)return;const out=[];const show=(n,J)=>{const a=performance.now(),R=C.plan(J),ms=Math.round(performance.now()-a);out.push(n+' '+ms+'ms '+(R?'cost '+R.cost.toFixed(1)+' done '+R.done.map(x=>x?Math.round(x):0)+' flip '+R.flip+' :: '+R.seq.map(m=>J.trains[m.i].id+(m.d?'>':'<')+m.to+'@'+Math.round(m.start)+'-'+Math.round(m.end)+(m.wait>1?'w'+Math.round(m.wait):'')).join(' '):'none'))};out.push(I.trains.map(t=>t.id+' '+t.fix.map(e=>e[0]+(e[1]?'>':'<')).join('/')+' h'+Math.round(t.h)+' goals '+t.goals.map(g=>g.s+'+'+g.dw+'x'+g.w.toFixed(1))+' flip'+t.flip+' lap'+t.lap+' held '+t.held.join(',')).join(' | '));%s;window.DBGO=out};'''%(seed,nth,sys.argv[5] if len(sys.argv)>5 else "for(const b of [14,50,200])show('beam'+b,{...I,beam:b,depth:14})")
s=open(D+'m2.js',encoding='utf-8').read().replace("const run = sd => { ","const run = sd => { window.CUR=sd; ").replace("const say = () => {","const say = () => { if(window.DBGO&&window.DBGO.length)out.push({exc:window.DBGO.join('\\n')});")
open(D+'m2dbg.js','w',encoding='utf-8').write(s)
m=open(D+'measure.py',encoding='utf-8').read().replace("m2.js","m2dbg.js").replace("[:900]","[:9000]"); open(D+'measure_dbg.py','w',encoding='utf-8').write(m)
if os.path.exists(D+'dbg.jsonl'): os.remove(D+'dbg.jsonl')
o=subprocess.run([sys.executable,D+'measure_dbg.py',D+'dbg.json',D+'dbg.jsonl','1',os.environ.get('LIM','90')],env=dict(os.environ,CHUNK='99',PRE=pre,PAGE=D+V[v][0]),capture_output=True,text=True);print(o.stdout[-9000:],o.stderr[-500:])
