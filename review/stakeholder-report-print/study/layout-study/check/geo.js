(()=>{const K=kittTest,o=[],W=window.CASES;const V=K.VAR;
const pt=(s,x)=>K.el[s].getPointAtLength(x),end=(s,f)=>f?pt(s,K.len[s]):pt(s,0),tan=(s,f,e)=>{const L=K.len[s],a=e?pt(s,L-.5):pt(s,0),b=e?pt(s,L):pt(s,.5);const g=f?1:-1;return[(b.x-a.x)*g,(b.y-a.y)*g]};
const G=Object.keys(K.GONE);let bad=[];
for(const c of W){K.setPhase(c.ph,1);Object.assign(K.act,{a:c.load!=='Creston',a2:c.load!=='A',b:c.un.includes('b'),c:c.un.includes('c'),d:c.un.includes('d'),n:c.un.includes('n')});K.graph();const L=K.LK(),lab=c.ph+c.load+c.un;
 for(const a in L)for(const b in L[a]){let p=a;const g=L[a][b];if(g[g.length-1]!==b)bad.push(lab+' last '+a+b);for(const q of [...g]){if(K.GONE[q]||K.GONE[p])bad.push(lab+' gone in link '+a+'>'+b);const e=end(p,1),s=end(q,0),d=Math.hypot(e.x-s.x,e.y-s.y);if(d>.05)bad.push(lab+' gap '+p+'>'+q+' '+d.toFixed(2));const t=tan(p,1,1),u=tan(q,1,0),k=(t[0]*u[0]+t[1]*u[1])/Math.hypot(...t)/Math.hypot(...u);if(k<.85)bad.push(lab+' kink '+p+'>'+q+' cos '+k.toFixed(2));p=q}}
 // all standing places reachable and leave-able, forwards
 for(const s in L){if(!Object.keys(L[s]).length)bad.push(lab+' dead end '+s);if(!Object.keys(L).some(a=>L[a][s]))bad.push(lab+' never reached '+s)}
 for(const u of c.un)if(c.ph>=(u==='b'?1:u==='d'?3:2)){const p={b:'WE',c:'WC',n:K.LN,d:'SM'}[u];if(!L[p])bad.push(lab+' place '+u+' missing '+p)}for(const l of K.LPS())if(!L[l])bad.push(lab+' loading missing '+l)}
for(const g of K.sigs)if(K.GONE[g.s])bad.push('signal on '+g.s);
const vis=G.filter(s=>K.el[s]&&K.el[s].style.display!=='none');if(vis.length)bad.push('drawn '+vis);
o.push(JSON.stringify(V)+' bad '+bad.length+' '+[...new Set(bad)].slice(0,12).join(' ; '));
o.push('signals '+K.sigs.map(s=>s.s+(s.f?'>':'<')).join(' '));
if(K.P.S2&&!K.GONE.S2){const L=K.len.S2,E=K.ends.S2,S=[];for(let x=0;x<=K.len.S1;x+=.5)S.push(pt('S1',x));const dist=x=>{const p=pt('S2',x);return Math.min(...S.map(q=>Math.hypot(q.x-p.x,q.y-p.y)))};
 let m=1e9;for(let x=E[1];x<=L-E[3];x+=1)m=Math.min(m,dist(x));o.push('S2 len '+L.toFixed(1)+' zones '+E+' sep at zone ends '+dist(E[1]).toFixed(1)+' '+dist(L-E[3]).toFixed(1)+' min inside '+m.toFixed(1)+' units; at x=601: '+(()=>{for(let x=0;x<L;x+=.25){const p=pt('S2',x);if(p.x<=601)return p.y.toFixed(1)}})());
 // S1 zone ends against S2
 const T=[];for(let x=0;x<=L;x+=.5)T.push(pt('S2',x));const d1=x=>{const p=pt('S1',x);return Math.min(...T.map(q=>Math.hypot(q.x-p.x,q.y-p.y)))};const e=K.ends.S1;o.push('S1 zones '+e+' sep '+d1(e[1]).toFixed(1)+' '+d1(K.len.S1-e[3]).toFixed(1));
 let far=[0,0];for(const p of T){far[0]=Math.max(far[0],p.x);far[1]=Math.max(far[1],p.y)}o.push('S2 max x,y '+far.map(x=>x.toFixed(1)))}
K.setPhase(3,1);K.graph();o.push('L '+K.trains.map(t=>t.id+' '+t.L.toFixed(1)+' fits '+K.SD.filter(s=>K.fits(t,s))).join(' | '));
o.push('len m '+['WQ','WT','WB','WC','NS','NM','SS','SM','CR','NL','S2'].filter(s=>K.P[s]).map(s=>s+' '+(K.len[s]/36.1).toFixed(2)).join(' '));
o.push('ends '+['WA','WT','WX','WLOW','WC','WJ','ARRS','SM','UT','NM','NB','E1','CM','E2','NW','S1'].map(s=>s+':'+K.ends[s][1]+'/'+K.ends[s][3]).join(' '));
document.body.innerHTML='<pre id=R>'+o.join('\n').replace(/</g,'&lt;')+'</pre>'})()
