"""build.py: builds index.html from base.html + core.js + page.js (patch_std.py) with the standard settings, and puts the two proposals into the same page.
A proposal is a list of text replacements on the page's own code. It is applied only when it is chosen (buttons under Proposals, or window.KITT_SHOW = 'blocks' | 'track'); without a choice the page's code runs unchanged."""
import io,sys,json,re,runpy
D='C:/Users/Matthew/Ron/out-2026-12-24/map-95/'
STD=dict(flip=1,rb=1.0,rbo=14,pw=3,fv=30,pick=1,beamo=120,roam=1,rest=1,smx=100,resc=1500,pre=2,lrest=0,slot=900,work=15000)
SHOW={'blocks':dict(),'track':dict(slot=0,beamo=40,vw=4)}
exec(io.open(D+'show_par.py').read()) if __import__('os').path.exists(D+'show_par.py') else None
BLK='{WE:[27,54],WW:2}'
h=runpy.run_path(D+'patch_std.py')['HTML']; N='\r\n'
def sub(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:100]); h=h.replace(a,b)
def par(s,p):
    m=re.search(r'PAR=\{[^}]*\}',s); d=m.group(0); L=[]
    for k,v in p.items(): d,c=re.subn(r'\b%s:[^,}]*'%k,'%s:%s'%(k,v),d); assert c==1,k
    return m.group(0),d
a,b=par(h,STD); sub(a,b)
# ---- the page starts again with other code when a proposal is chosen: the old run ends
sub("function tick(n){","const GEN=window.KITT_GEN||0;function tick(n){if(GEN!==(window.KITT_GEN||0))return;")
sub("addEventListener('resize',()=>{clkL='';clocks()});","addEventListener('resize',()=>{if(GEN!==(window.KITT_GEN||0))return;clkL='';clocks()});")
sub("document.addEventListener('click',e=>{const b=e.target.closest('button');if(b){","document.addEventListener('click',e=>{const b=e.target.closest('button');if(b&&GEN===(window.KITT_GEN||0)){")
# ---- buttons
sub('<p id="disp" class="say" aria-live="polite" style="margin:0 0 10px"></p>','<div class="route" style="margin-bottom:10px"><button type="button" id="precan" aria-pressed="true">A loaded train waits at D</button></div><p id="disp" class="say" aria-live="polite" style="margin:0 0 10px"></p><div id="props" style="margin:0 0 12px"><h3>Proposals, not decided</h3><div class="route"><div class="seg" role="group" aria-label="Proposals, not decided"><button type="button" data-show="" aria-pressed="true">Track as planned</button><button type="button" data-show="blocks" aria-pressed="false">More detection blocks</button><button type="button" data-show="track" aria-pressed="false">New track</button></div></div><p class="say" id="props-t" style="margin:6px 0 0">Only for showing. Nothing here is on the parts list.</p></div>')
sub("$('dm-a').addEventListener('click',()=>setAuto(true));","$('dm-a').addEventListener('click',()=>setAuto(true));$('precan').setAttribute('aria-pressed',!!PAR.pre);$('precan').addEventListener('click',()=>{PAR.pre=PAR.pre?0:2;$('precan').setAttribute('aria-pressed',!!PAR.pre);dirty=1;show();say(PAR.pre?'In Phase 3 one loaded beer train waits at D. Its can gets warm slowly.':'No can is loaded before it is ordered.')});")
sub("function show(){$('way').hidden=phase===3;","function show(){$('way').hidden=phase===3;$('precan').hidden=phase!==3||!act.d;")
# words: where a beer train stands by, a long train between two laps, and the mark of a proposal at the top of the page
sub("t.pkd?'Waiting at '+(idle(t)==='CR'?TAG.a2:'ELEV-LOAD-01')","t.pkd?idle(t)==='SM'?(t.can?'Loaded, waiting at ':'Waiting at ')+TAG.d:'Waiting at '+(idle(t)==='CR'?TAG.a2:'ELEV-LOAD-01')")
sub("Going to '+(idle(t)==='CR'?TAG.a2:'ELEV-LOAD-01')+' to wait'","Going to '+(idle(t)==='SM'?TAG.d:idle(t)==='CR'?TAG.a2:'ELEV-LOAD-01')+' to wait'")
sub("t.stall>15000?'Waiting until the way to its next long siding is free'","t.stall>15000?mix&&PAR.slot&&berthOf(t)&&t.path.every(e=>REST.test(e[0]))?'Resting between two laps, out of the way of the beer':'Waiting until the way to its next long siding is free'")
sub("Not measured on site.</p></header>",'Not measured on site. <strong id="props-h" style="color:#d0021b"></strong></p></header>')
sub("`${cur.nm} has turned at Fort Langley`","`${cur.nm} runs counter-clockwise`")
# script texts
i0=h.index('<script>'); i1=h.index('</script>',i0); j0=h.index('<script>',i1); j1=h.index('</script>',j0)
CODE=[h[i0+8:i1],h[j0+8:j1]]
class Rec:
    def __init__(s): s.t=list(CODE); s.L=[]
    def sub(s,a,b,n=1):
        c=[t.count(a) for t in s.t]; assert sum(c)==n and max(c)==n,(c,a[:110]); k=c.index(n); s.t[k]=s.t[k].replace(a,b); s.L.append([k,a,b])
    def all(s,a,b):
        k=1; assert s.t[k].count(a)>=1,a; s.t[k]=s.t[k].replace(a,b); s.L.append([k,a,b])
    def par(s,p):
        if p: a,b=par(s.t[1],p); s.sub(a,b)
def blocks():
    R=Rec(); sub=R.sub
    sub("const pts={},chunks={},M=36.1,","const BLK=window.KITT_BLK||%s,CUTS={},blkOf=s=>chunks[s].filter(c=>!c.t).map(c=>c.r[0]),pts={},chunks={},M=36.1,"%BLK)
    sub("c.push({a:al,b:L-bl,r:[(k==='WX'?'WE':k)+0],t:0});","{const q=BLK[k],z=!q?[]:Array.isArray(q)?q:Array.from({length:q-1},(_,i)=>al+(L-bl-al)*(i+1)/q),e=[al,...z,L-bl];CUTS[k]=z;for(let i=0;i<e.length-1;i++)c.push({a:e[i],b:e[i+1],r:[(k==='WX'?'WE':k)+i],t:0})}")
    sub("const [a,al,b,bl]=ends[k],c=[];","const [a,al,b,bl]=ends[k],c=[];CUTS[k]=[];")
    sub("const may=c=>c.r.every(r=>own[r]===t.id||!own[r]&&!(first[r]<c.n));","const bar={},shut=c=>{if(c.i<=z)return false;const s=Q[c.i]&&Q[c.i][0];if(!s||!CUTS[s].length)return false;if(bar[s]===undefined)bar[s]=trains.some(q=>q!==t&&q.on&&!q.crOn&&blkOf(s).some(r=>own[r]===q.id)&&(f=>f[f.length-1][0]===s||!q.path.concat(q.q).some(e=>e[0]===s&&e[1]===Q[c.i][1]))(fixed(q)));return bar[s]};const may=c=>c.r.every(r=>own[r]===t.id||!own[r]&&!(first[r]<c.n))&&(own[c.r[0]]===t.id||!shut(c));")
    sub("const WR=['WT0','WT1','FE','WX0','JA','WE0','WE1'];","const WR=['WT0','WT1','FE','WX0','JA','WE0','WE1','WE2'];")
    sub("body.some(b=>b.includes(pp+0)||b.includes('P2'))","body.some(b=>blkOf(pp).some(r=>b.includes(r))||b.includes('P2'))")
    sub("at[k]=new Set([pick[k].to+0,pick[k].to+1])","at[k]=new Set([pick[k].to+0,pick[k].to+1,...blkOf(pick[k].to)])")
    sub("const W=len.N1;for(const [s,a,b,c] of","for(const s in CUTS)CUTS[s].forEach((x,i)=>{const R=blkOf(s);for(const f of [true,false]){const o=f?x-5:x+5;sig.push({s,f,r:R[f?i+1:i],cut:1,o:f?o:len[s]-o,e:lamp(s,o,f,1,XT[s]?XT[s]:KIT.test(s)?'x2':OFF.test(s)?'x3':'',9)})}});const W=len.N1;for(const [s,a,b,c] of")
    sub("let i=c.findIndex(c=>c.t&&!c.body&&c.r.includes(g.r));","if(g.cut){const i=c.findIndex(c=>!c.t&&!c.body&&c.r[0]===g.r);if(i<0||!c.slice(0,i+1).every(c=>c.body||pass(c)))return[i<0&&own[g.r]===v.id?1:0,false];let j=i+1;while(c[j]&&c[j].t)j++;return[c[j]&&c.slice(i+1,j+1).every(pass)?2:1,false]}let i=c.findIndex(c=>c.t&&!c.body&&c.r.includes(g.r));")
    sub("tr.forEach((s,i)=>s.f=est(i,s));","for(let i=0;i<T.length;i++){const t=T[i],p=px[i];let dl=0;for(const g of p.g)for(const r of g.r)for(let j=0;j<T.length;j++)if(j!==i&&hx[j].has(r)&&!hx[i].has(r)){const e=px[j].rel.find(a=>a[1]===r),v=e?e[0]+tr[j].w0:px[j].T+tr[j].w0+10;dl=Math.max(dl,v-tr[i].w0-g.o)}if(dl>0){tr[i].rdy+=dl;tr[i].lost+=dl;for(const [o,r] of p.rel)if(who0[r]===i)av0[r]+=dl}}tr.forEach((s,i)=>s.f=est(i,s));")
    sub("const tr=T.map((t,i)=>{const [s,d]=t.fix[t.fix.length-1],","const px=[],hx=T.map(t=>new Set(t.held.map(id)));const tr=T.map((t,i)=>{const [s,d]=t.fix[t.fix.length-1],")
    sub("p=prof(t,t.fix,Math.min(t.h,x+e0),e0),w=(t.wait||0);","p=px[i]=prof(t,t.fix,Math.min(t.h,x+e0),e0),w=(t.wait||0);")
    sub("for(const [o,r] of p.rel){av0[r]=o+w;who0[r]=i}","for(const [o,r] of p.rel)if(o+w>av0[r]){av0[r]=o+w;who0[r]=i}")
    sub("const S={s,d,h:e0,rdy:p.T+w,","const S={s,d,h:e0,w0:w,rdy:p.T+w,")
    sub("['Blocks, each with one tag reader',5,10,16]","['Blocks, each with one tag reader',8,13,19]")
    R.par(SHOW['blocks']); return R
def track(F=('S3','CO','A2')):
    """kitchen siding S3, kitchen cut-off CO, straight track at Arrival A2: the best set of map-95-track (patch_track.py), only the parts for these three"""
    R=Rec(); sub=R.sub; F=list(F)
    PATH={'S3':'M891.4 330 C891.4 345 900.4 345 900.4 360 V449.6 A29.2 29.2 0 0 1 871.2 478.8 H616 C603 478.8 599 469.8 586 469.8','CO':'M608 296 H612 C627 296 637 308 652 308 H869.4 A22 22 0 0 1 891.4 330','A2':'M586 469.8 H529.7 A20.2 20.2 0 0 1 509.5 449.6 V414.8 A28.6 28.6 0 0 0 480.9 386.2 H452'}
    END={'S3':['K1',28,'TS',27],'CO':['WY',28,'K1',24],'A2':['TS',38,'P3',46]}; q=lambda L:','.join("'%s'"%k for k in L)
    sub("NA:'M528 296 H608'}","NA:'M528 296 H608',"+','.join("%s:'%s'"%(k,PATH[k]) for k in F)+"}")
    sub("NA:['WY',40,'WY',40]}","NA:['WY',40,'WY',40],"+','.join("%s:%s"%(k,json.dumps(END[k])) for k in F)+"}")
    sub("S1:['JC',2,'TS',15]","S1:['JC',2,'TS',27]"); sub("CM:['K1',11,","CM:['K1',28,"); sub("CR:['K1',14,","CR:['K1',18,")
    sub("N1:['WY',10,'TW',10]","N1:['WY',28,'TW',10]"); sub("E1:['TE',40,'K1',12]","E1:['TE',40,'K1',20]")
    sub("V501 Q546 527 522 527 Q496.5 527 496.5 501 V414.8","V510 Q546 536 522 536 Q496.5 536 496.5 510 V414.8"); sub("ARRS:['TS',30,'P3',10]","ARRS:['TS',42,'P3',34]")
    sub("OFF=/^(ARRS|","OFF=/^(%s|ARRS|"%'|'.join(F)); sub("for(const s of ['N1','N2','WE',","for(const s of [%s,'N1','N2','WE',"%q(F))
    J="const add=(a,b,...p)=>{(LK[a]=LK[a]||{})[b]=p};LK.S3={...LK.S1};add('WE','S3','E1','S3');for(const a of ['S1','S3'])add(a,'A2','A2');LK.A2={...LK.ARRS};const KX=Object.entries(LK.WE).filter(e=>e[0]!=='N2').map(([b,p])=>[b,p.slice(1)]);for(const a of ['NM','NS'])add(a,'CO','NB','NA','CO');for(const a of ['WC','WB'])add(a,'CO','WJ','WTOP','CO');for(const [b,p] of KX)add('CO',b,...p);"
    sub("SD=Object.keys(LK);RV={};",J+"SD=Object.keys(LK);RV={};")
    sub("return[f?{","return[f?{S3:K?'WLOW':'ARRS',CO:cs(),A2:ss(),"); sub(" :{N1:K?"," :{S3:'E1',CO:K?'WTOP':'NA',A2:'S1',N1:K?")
    sub("if(p==='S1'&&t.dir!==false","if(/^S[123]$/.test(p)&&t.dir!==false"); sub(":s==='ARRS')",":s==='ARRS'||s==='A2')"); R.all("kitchen:{N2:90,ARRS:90,","kitchen:{N2:90,A2:90,ARRS:90,"); R.all("kitchen:['N2','ARRS',","kitchen:['N2','ARRS','A2',")
    sub("||p==='N1'&&t.dir===false&&","||/^(N1|CO|WP)$/.test(p)&&t.dir===false&&")
    # long trains keep out of the wellness room while there is another way; the price is in seconds
    sub("if(s==='WQ')c+=a.A","if(t.L>60&&(s==='WT'||s==='WQ'))c+=4;if(s==='WQ')c+=a.A"); sub("av.SS=0}","av.SS=0}if(t.L>60&&auto){av.WT=1500;av.WQ=1500}")
    sub("never:t.job||b||auto&&O?null:NV[L]","never:t.L>60&&auto?(O?null:[...NV[L],'WT','WQ']):t.job||b||auto&&O?null:NV[L]")
    sub("FASTS=['N1',","FASTS=['CO','N1',"); sub("FAST2=['N1',","FAST2=[%s,'N1',"%q(F)); sub("PL={N1:'in the lounge',","PL={CO:'on the kitchen cut-off',S3:'in the kitchen siding',A2:'on the straight track at Arrival',N1:'in the lounge',")
    sub("['NM','NS','SM','SS','S1']:SD","['NM','NS','SM','SS','S1','S3','CO']:SD")
    R.all("if(t.path.some(e=>e[0]==='WE'))","if(t.path.some(e=>e[0]==='WE'||e[0]==='CO'))")
    sub("['Working turnouts',2,8,16]","['Working turnouts',2,8,22]"); sub("['Blocks, each with one tag reader',5,10,16]","['Blocks, each with one tag reader',5,10,19]")
    sub("window.kittTest={","window.kittTest={el,LK:()=>LK,") if 'let el' in R.t[1] or 'const el' in R.t[1] or 'el={' in R.t[1] else None
    # with the cut-off the turnout beyond NA has two ways on: the way is fixed as soon as the head is in the turnout zone
    sub("if(!c.t)k=Math.max(k,c.i)}return E.slice(0,k+1)}","if(!c.t)k=Math.max(k,c.i)}{const e=t.path[t.path.length-1];if(E[t.path.length]&&t.h>len[e[0]]-ends[e[0]][e[1]?3:1]-1)k=Math.max(k,t.path.length)}return E.slice(0,k+1)}")
    R.par(SHOW['track']); return R
PR={'blocks':blocks(),'track':track()}
TXT={'':'Only for showing. Nothing here is on the parts list.','blocks':'Proposal, not decided: 3 more detected blocks, two in the wellness room and one west of loading, with 3 detectors, 3 rail cuts and 6 signal heads.','track':'Proposal, not decided: about 27 m (89 ft) of new track in Phase 3. Kitchen cut-off, kitchen siding and a straight track at Arrival, with 6 turnouts, 3 detectors and 6 signals.'}
js=json.dumps({k:r.L for k,r in PR.items()},ensure_ascii=False).replace('</','<\\/')
BOOT='<script>window.KITT0=document.body.innerHTML</script>'+N
END='''<script>
// proposals: the same page with changed code. Nothing of this runs until a proposal is chosen
{const PROP=%s,TXT=%s,S=[...document.querySelectorAll('script')].map(s=>s.textContent),core=S.find(t=>t.includes('const KittDispatch=')),main=S.find(t=>t.includes('window.kittTest={')&&t.includes('function tick(')),HTML0=window.KITT0;
const wire=k=>{document.querySelectorAll('[data-show]').forEach(b=>{b.setAttribute('aria-pressed',b.dataset.show===k);b.addEventListener('click',()=>{if(b.dataset.show!==k)go(b.dataset.show)})});document.getElementById('props-t').textContent=TXT[k];document.getElementById('props-h').textContent=k?'The map shows a proposal, not decided: '+(k==='track'?'new track.':'more detection blocks.'):''};
const go=k=>{const p=window.kittTest,ph=p?p.phase():1;let t=[core,main];for(const [i,a,b] of PROP[k]||[]){if(!t[i].includes(a))throw Error('proposal does not fit the page: '+a.slice(0,60));t[i]=t[i].split(a).join(b)}window.KITT_GEN=(window.KITT_GEN||0)+1;document.body.innerHTML=HTML0;const s=document.createElement('script');s.textContent='{'+t[0]+'\\n'+t[1]+'\\n}';document.body.append(s);wire(k);if(!window.KITT_SHOW||ph!==1)window.kittTest.setPhase(k==='track'&&ph<3?3:ph)};
window.kittShow=go;wire('');if(window.KITT_SHOW)go(window.KITT_SHOW)}
</script>'''.replace('\n',N)%(js,json.dumps(TXT))
k=h.index('<script>'); h=h[:k]+BOOT+h[k:]; k=h.index('</body>'); h=h[:k]+END+N+h[k:]
io.open(D+'index.html','w',encoding='utf-8',newline='').write(h); print('ok',len(h),{k:len(r.L) for k,r in PR.items()})
