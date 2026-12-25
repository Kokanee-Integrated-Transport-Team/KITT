(()=>{const K=kittTest,o=[];const M=['>>','<<','><','<>'].flatMap(b=>['>>','<<','><','<>'].map(l=>b+l));
K.setPhase(3,1);K.trains.forEach(t=>{if(!t.on&&t.id!=='b3')K.power(t,true)});K.setRun(false);const T=['b1','b2','fr','pa'].map(i=>K.trains.find(t=>t.id===i));
for(const load of window.LOADS){Object.assign(K.act,{a:load!=='Creston',a2:load!=='A',b:true,c:true,d:true,n:true});K.graph();const lp=K.LPS()[0];const U={b:'WE',c:'WC',n:K.LN,d:'SM'};
 for(const m of M){const D=[...m].map(c=>c==='>'),S=K.safeSet(T,D),A=[...S];if(!A.length){o.push(load+' '+m+' NOT SAFE');continue}
  const R=new Map;for(const y of A){const P=y.split(',');for(let i=0;i<4;i++)for(const x of K.hops(T[i],P[i],D[i]))if(!x.w&&P.every((q,j)=>j===i||q!==x.to&&!x.via.includes(q))){const N=[...P];N[i]=x.to;const n=N.join();if(S.has(n)){if(!R.has(n))R.set(n,[]);R.get(n).push(y)}}}
  const back=(g,z)=>{const s=new Set,Q=[];for(const y of A)if(y.split(',')[g]===z){s.add(y);Q.push(y)}for(let i=0;i<Q.length;i++)for(const y of R.get(Q[i])||[])if(!s.has(y)){s.add(y);Q.push(y)}return s.size};
  const z=[];for(const g of[0,1]){for(const u in U){const n=back(g,U[u]);if(n<A.length)z.push('b'+(g+1)+'->'+u+' from '+Math.round(100*n/A.length)+' %')}const n=back(g,lp);if(n<A.length)z.push('b'+(g+1)+'->load from '+Math.round(100*n/A.length)+' %')}o.push(load+' '+m+(z.length?' LIMIT '+z.join(', '):' all'))}}
document.body.innerHTML='<pre id=R>'+o.join('\n').replace(/</g,'&lt;')+'</pre>'})()
