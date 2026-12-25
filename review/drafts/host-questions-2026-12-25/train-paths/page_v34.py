# v34 (Phase 3): an idle beer train that finds the loading place taken waits at N2, next in line, off the way of the long trains, instead of driving around.
# Options for tests: argv 1 = how early long trains get the next permission (map units), 2 = output, 3 = longest wait first, 4 = minutes after which a waiting long train may go before the next beer move (0 = never)
import io,sys
A=sys.argv[1:]+['']*6; SL=A[4]=='1'; AH=A[0] or '200'; out=A[1] or 'train-paths/index.html'; RK=(A[2] or '1')=='1'; FM=float(A[3] or 0)
h=io.open('train-paths-v33.html',encoding='utf-8').read()
def r(a,c):
    global h
    assert h.count(a)==1,(h.count(a),a[:120]); h=h.replace(a,c)
if AH!='200':
    r("need=t=>!t.q.length&&!(t.wait>0)&&room(t)-headAt(t)<200&&","long=t=>t.L>150&&!t.job&&!t.turn,need=t=>(long(t)||!t.q.length)&&!(t.wait>0)&&room(t)-headAt(t)<(long(t)?%s:200)&&"%AH)
    r("g.forEach(e=>e[2]=GN);t.q=g;","g.forEach(e=>e[2]=GN);t.q=t.q.concat(g);")
if RK: r("rank=t=>t.job?1:t.id==='pa'?3:2","rank=t=>t.job?1:2")
r("function control(){","// next in line: an idle beer train that finds the loading place taken waits at N2, where no long train passes\nconst queue=t=>beer(t)&&!t.job&&!t.free&&!tour&&!t.turn&&!t.cr&&t.dir!==false&&!idle(t)&&!jam(t),held=t=>t.st==='N2'&&queue(t);\nfunction control(){")
r("need=t=>" if AH=='200' else "need=t=>(long(t)","need=t=>!held(t)&&" if AH=='200' else "need=t=>!held(t)&&(long(t)")
r("t.turn===1||t.stall>120000)","t.turn===1||t.stall>120000&&!held(t))")
r("i=ld==='WT'||b||","i=ld==='WT'||b||queue(t)||")
r("o:j?D:t.loop==='whole'","o:j?D:t.loop==='whole'&&!queue(t)")
if FM: r("if(okMove(P,i,m)&&after(i,m)<=d0&&good","if(okMove(P,i,m)&&(after(i,m)<=d0||t.L>150&&t.stall>%d)&&good"%int(FM*60000))
if SL:
    r("function grant(t,m){const g=m.g.map(e=>[...e]);GN++;g.forEach(e=>e[2]=GN);","function grant(t,m,n){const g=m.g.map(e=>[...e]);GN++;g.forEach(e=>e[2]=n||GN);")
    r("const room=t=>","// a delivery may go first where another train has booked the way but is still far behind: it gets an earlier number than that train.\n// Only if it touches nothing the others hold now, and does not stop on their way. Then the order stays: first the delivery, then the others\nconst CH={};function chains(t){const k=t.id+t.st+t.dir+KP();if(CH[k])return CH[k];const out=[];let L=hops(t,t.st,t.dir).filter(m=>!m.w);for(let n=0;n<4;n++){const N=[];for(const m of L){out.push(m);for(const x of hops(t,m.to,m.d))if(!x.w&&x.to!==t.st&&!x.via.includes(t.st)&&x.to!==m.to&&!m.via.includes(x.to))N.push({to:x.to,d:x.d,via:[...m.via,m.to,...x.via],g:[...m.g,...x.g],w:false})}L=N}return CH[k]=out}\nfunction slip(T,i,m){const t=T[i];if(!t.job||t.turn||crA())return 0;const B=T.filter((q,j)=>j!==i&&(q.st===m.to||m.via.includes(q.st)));if(!B.length||B.some(q=>q.st===m.to||!q.q.length||q.path.some(e=>e[0]===q.st)))return 0;const n=Math.min(...B.map(q=>Math.min(...q.q.map(e=>e[2]))))-1/(GN+3),R=new Set(m.g.flatMap(e=>chunks[e[0]].flatMap(c=>c.r)));for(const q of T)if(q!==t){const L=q.q.filter(e=>e[2]>n);if(!L.length)continue;for(const r of R)if(own[r]===q.id)return 0;if(L.some(e=>chunks[e[0]].some(c=>!c.t&&chunks[m.to].some(d=>!d.t&&d.r.some(r=>c.r.includes(r))))))return 0}return n}\nconst room=t=>")
    # first the delivery itself, then a second delivery
    r("C.sort((a,b)=>a[0]-b[0]);for(const [,t,i,m] of C)","if(need(J)){let b=null;for(const m of chains(J))if(!okMove(P,g,m)&&after(g,m)<d0){const n=slip(T,g,m);if(n&&(!b||after(g,m)<b[0]))b=[after(g,m),m,n]}if(b)return grant(J,b[1],b[2])}C.sort((a,b)=>a[0]-b[0]);for(const [,t,i,m] of C)")
    r("if(i===g&&!past)continue;","if(i===g&&!past)continue;if(t.job&&t!==J&&goalOf(t)){const M2=toGo(T,i,goalOf(t)),d2=M2.get(keyOf(P));let ok=0;for(const m of chains(t))if(!okMove(P,i,m)&&after(i,m)<=d0){const N=[...P];N[i]=m.to;const d=M2.get(keyOf(N));if(d!==undefined&&d<d2){const n=slip(T,i,m);if(n){grant(t,m,n);ok=1;break}}}if(ok)return}")
# overlaps, as the host drew: the arrival signal sits on the straight track, the signal at the lounge side of the wellness wall moves off the hatch,
# the names of trains at A stand outside the wall, two train names never lie on each other
r("[['a',ra,al+5,false],['b',rb,L-bl-5,true]]","[['a',ra,s==='ARRS'?16:s==='N2'?48:al+5,false],['b',rb,L-bl-5,true]]")
r("lamp('ARRS',35,false,1,'rough q3')","lamp('ARRS',16,false,1,'rough q3')")
r("flip=new Set(['N2a','WWa','E1a','WTb','CMb','NWb','N2b',","flip=new Set(['N2a','E1b','WWa','E1a','WTb','CMb','NWb',")
r("{WC:10.2,CM:9,NW:9,CR:9,NL:9,WT:9,WQ:9}[s]||14.5)","{WC:10.2,CM:9,NW:9,CR:11.8,NL:11.8,WT:9,WQ:9,N2a:12.2,N2b:12.2,E1b:9}[s+k]||{WC:10.2,CM:9,NW:9,CR:11.8,NL:11.8,WT:9,WQ:9}[s]||14.5)")
# Creston and Nelson move 8 units to the left together, so their signals have room
for a in ('<rect x="850.5" y="350"','<rect x="850.5" y="406"'): r(a,a.replace('850.5','842.5'))
for y in (355,366,411,422): r(f'<text x="846" y="{y}" text-anchor="end"',f'<text x="838" y="{y}" text-anchor="end"')
r("['a2',822,370.5],['n',822,426.5]","['a2',814,370.5],['n',814,426.5]")
r('<svg viewBox="70 102 890 460" role="img">','<svg viewBox="70 92 890 470" role="img">'); r("left:1.6%;top:5.3%;","left:1.6%;top:7.3%;")
r("E=false,l=","E=/^W[ATQX]$/.test(s)&&m[0]>770&&m[1]<165,l=")
r("X=nx*e+(E?891.4-m[0]:0),Y=ny*e;","X0=E?0:nx*e,Y=E?107.5-m[1]:ny*e;let X=X0,pu=0;for(const p of TG){const w=(t.w+p[2])/2+5,dx=m[0]+X-p[0];if(Math.abs(dx)<w&&Math.abs(m[1]+Y-p[1])<t.hh+p[3]+3){X=p[0]+(dx<0?-w:w)-m[0];pu=1}}TG.push([m[0]+X,m[1]+Y,t.w,t.hh]);")
r("function draw(){lights();blocks();clocks();","function draw(){lights();blocks();clocks();const TG=[];")
r("x=(X-t.off[0])*.1,y=(Y-t.off[1])*.1,c=Math.min(1,1.5*","x=(X-t.off[0])*(pu?.3:.1),y=(Y-t.off[1])*(pu?.3:.1),c=Math.min(1,(pu?7:1.5)*")
# the long trains say when they wait
r("t.id[0]==='b'?`<small class=\"st\" id=\"s-${t.id}\"></small>`:''","`<small class=\"st\" id=\"s-${t.id}\"></small>`")
r("const s=$('s-'+t.id);if(s)s.textContent=g?","const s=$('s-'+t.id);if(s&&beer(t))s.textContent=g?")
r("trains.forEach(t=>$('f-'+t.id).textContent='All time '+kmT(far[t.id]||0))","trains.forEach(t=>{$('f-'+t.id).textContent='All time '+kmT(far[t.id]||0);if(!beer(t))$('s-'+t.id).textContent=!t.on?'Not on the track':t.stall>15000?'Waiting until the way to its next long siding is free':'Running'})")
r("'Running until the loading place is free'","t.st==='N2'&&held(t)?'Next in line, waiting before ELEV-LOAD-01':'Going to its waiting place'")
io.open(out,'w',encoding='utf-8',newline='\n').write(h)
