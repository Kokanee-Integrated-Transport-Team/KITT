"""mkh.py: h0.js (harness of layout-study/rest) -> h.js. Added: orders one after the other (J.every, or J.at list), laps past the room, two trains each way, Phase 2 with the planner, faults"""
import io
s=io.open('h0.js',encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
sub("const st={},lap={},dist={},mx={};const rt={};","const st={},lap={},ard={},dist={},mx={};let two=0,twom=0,shut=0,occ=[],oc='',o0=0;const rt={};K.trains.forEach(t=>{t.err=J.err?1+J.err*(R(201)-100)/100:0;t.hand=0});")
sub("lap[t.id]=(lap[t.id]||0)+(e2[0]==='WX'?1:0);","lap[t.id]=(lap[t.id]||0)+(e2[0]==='WX'?1:0);if(e2!==e&&t.rev===rv&&e2[0]==='TC')ard[t.id]=(ard[t.id]||0)+1;if((J.miss||J.late)&&LG(t)){if(e2!==e)t._e0=J.miss&&R(100)<J.miss?1e15:J.late?K.T0()+R(J.late*1000):0;if(t._e0>K.T0())t.est=-1}")
sub("if(ns%10===5){","{const D=on().map(t=>[last(t)[1],t._m>0]);if(D.length===4&&D.filter(d=>d[0]).length===2)two+=Q;if(D.some(d=>d[0]&&d[1])&&D.some(d=>!d[0]&&d[1]))twom+=Q;{const o=K.own(),c=o.WE0||o.FE||o.JA,g=c==='fr'||c==='pa'?c:'';if(g!==oc){if(oc&&T0()-o0>1)occ.push(+(T0()-o0).toFixed(1));oc=g;o0=T0()}}if(on().some(t=>LG(t)&&t.path.some(e=>/^(WE|WX)$/.test(e[0]))))shut+=Q}if(ns%10===5){")
sub("r.lapw={...lap};","r.lapw={...lap};r.ardw={...ard};two=twom=shut=0;occ=[];const rtw={...rt};if(J.hand){const t=K.trains.find(t=>t.id===J.hand[0]);t.hand=K.T0()+J.hand[1]*1000}")
sub("for(const k in lap)lap[k]-=r.lapw[k]||0;","for(const k in lap)lap[k]-=r.lapw[k]||0;for(const k in ard)ard[k]-=r.ardw[k]||0;r.ard=ard;r.two=Math.round(two);r.twom=Math.round(twom);r.shut=Math.round(shut);r.T1=Math.round(T-W1);r.occ=occ;")
# orders in time
sub("quiet=0;\n for(const to of dest){const p0=performance.now();$('or-'+to).click();K.setRun(false);r.click=Math.max(r.click||0,+(performance.now()-p0).toFixed(1))}const jobs=","quiet=0;let ai=0;const AT=i=>J.at?J.at[i]:(J.every||0)*i,ask=()=>{while(ai<dest.length&&T0()-t00>=AT(ai)){if(K.state().wait>4)break;const p0=performance.now();$('or-'+dest[ai++]).click();K.setRun(false);r.click=Math.max(r.click||0,+(performance.now()-p0).toFixed(1))}};ask();const jobs=")
sub("for(;;){step();const seen={};","for(;;){ask();step();const seen={};")
sub("b={to:t.job.to,stand:0","b={to:t.job.to,t0:t.job.t0/1000,stand:0") if s.count("b={to:t.job.to,stand:0") else sub("(B[k]={to:t.job.to,stand:0","(B[k]={to:t.job.to,t0:t.job.t0/1000,stand:0")
sub("Math.round(T0()-t00)])}","Math.round(T0()-b.t0)])}"); sub("B[k].total=Math.round(T0()-t00);left--","B[k].total=Math.round(T0()-B[k].t0);left--")
sub("for(;;){ask();step();const seen={};","let tz=0;for(;;){ask();step();if(window.TRACE&&T0()-t00>=tz){(r.tr=r.tr||[]).push(Math.round(T0()-t00)+' '+on().map(t=>t.id+(last(t)[1]?'>':'<')+(t.rev?'R':'')+t.path.map(e=>e[0]).join('/')+':'+Math.round(t.h)+(t._m>0?'':t.wait>0?'(L)':'(s)')+'~'+t.q.map(e=>e[0]).slice(0,9).join('/')+(t.job?' J'+t.job.st+t.job.to:'')).join(' | ')+' need '+(K.roomNeed?K.roomNeed():'')+(window.TRACEP&&K.setup&&K.mix()?(()=>{const q=K.setup(),R=q.C.plan(q.I);return ' :: '+(R?R.seq.map(m=>q.T[m.i].id+(m.d?'>':'<')+m.to+(m.w?'W':'')+' '+Math.round(m.start)+'-'+Math.round(m.end)+(m.wait>1?'w'+Math.round(m.wait):'')).join(', ')+' '+R.cost.toFixed(1)+' s'+R.sims+' done '+R.done.map(x=>x&&Math.round(x)):'none')})():''));tz+=window.TRACE}const seen={};")
sub("if(quiet>400){","if(quiet>400&&(ai>=dest.length||jobs().length)){")
sub("const cap=(window.CAP||3600)*(J.burst?2:1)","const cap=J.cap||(window.CAP||3600)*(J.burst?2:1)")
sub("delete b.n1;delete b.nl;","delete b.n1;delete b.nl;b.t0=Math.round(b.t0-t00);")
sub("r.T=Math.round(T);r.laps=lap;r.dist={};","r.T=Math.round(T);r.T1=Math.round(T-W1);r.two=Math.round(two);r.twom=Math.round(twom);r.shut=Math.round(shut);r.laps=lap;r.ard=ard;for(const k in rt)rt[k]=rt[k].slice((rtw[k]||'').length);r.dist={};")
# Phase 2 with the planner: placed like Phase 3
sub("}else K.setPhase(p,1);K.setRun(false);now=p}","}else{K.setPhase(p,1);if(p===2&&K.P2&&K.P2()){for(let k=0;k<30000&&!(K.mix()&&!K.want());k++)for(const t of on())K.go(t,DT)}}K.setRun(false);now=p}")
sub("K.setRun(false);r.safe=on().length}else{","K.setRun(false);r.safe=on().length;if(J.phase===2&&K.P2&&K.P2()){for(let i=0;i<30000&&!(K.mix()&&!K.want());i++)for(const x of on())K.go(x,DT);const w=J.way<0?'<':'>';r.safe=place({b1:w,b2:w,fr:w});if(r.safe<=0){r.dead='no placing';return r}}}else{")
sub("const W=J.phase===3&&window.WARM||[300,420]","const W=J.phase===3?window.WARM:J.phase===2?[1500,3600]:[300,420]")
sub("};ask();const jobs=","};if(window.TRACE){K.PS.pk=[];K.PS.fl=[]}ask();if(window.TRACE){r.tr=[JSON.stringify(K.PS.pk),...K.PS.fl.map(x=>typeof x==='string'?x:JSON.stringify(x))];K.PS.pk=null;K.PS.fl=null}const jobs=")
sub("while(t.turn&&T0()-a<5400&&quiet<=1500){step();","let tq=0;while(t.turn&&T0()-a<5400&&quiet<=1500){step();if(window.TRACE&&T0()-a>=tq){tq+=window.TRACE;const q=K.setup(),R=q.C.plan(q.I);(r.tr=r.tr||[]).push(Math.round(T0()-a)+' '+S()+' :: '+q.I.trains.map(t=>t.id+' lap'+(t.lap?1:0)+' g'+t.goals.map(g=>g.s)+' t'+t.turn.toFixed(2)).join()+' :: '+(R?R.seq.map(m=>q.T[m.i].id+(m.d?'>':'<')+m.to+(m.w?'W':'')+' '+Math.round(m.start)+'-'+Math.round(m.end)).join(', ')+' '+R.cost.toFixed(1)+' s'+R.sims:'none'))}")
sub("if(K.setAuto)K.setAuto(true);","if(K.setAuto)K.setAuto(!J.fixed);")
io.open('h.js','w',encoding='utf-8').write(s); print('ok',len(s))
