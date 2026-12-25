(()=>{const K=kittTest,o=[];const M=['>>','<<','><','<>'].flatMap(b=>['>>','<<','><','<>'].map(l=>b+l));
K.setPhase(3,1);K.trains.forEach(t=>{if(!t.on&&t.id!=='b3')K.power(t,true)});K.setRun(false);const T=['b1','b2','fr','pa'].map(i=>K.trains.find(t=>t.id===i));
for(const load of window.LOADS)for(const un of ['bcdn']){Object.assign(K.act,{a:load!=='Creston',a2:load!=='A',b:true,c:true,d:true,n:true});K.graph();const lp=K.LPS();
 const U={b:'WE',c:'WC',n:K.LN,d:'SM'};
 for(const m of M){const D=[...m].map(c=>c==='>'),S=[...K.safeSet(T,D)];const r={};for(const u in U)for(const g of[0,1]){const A=S.filter(k=>k.split(',')[g]===U[u]).length;r[u+(g+1)]=A}for(const l of lp)for(const g of[0,1])r[l+(g+1)]=S.filter(k=>k.split(',')[g]===l).length;
  if(!S.length)o.push(load+' '+m+' NOT SAFE');else{const z=Object.keys(r).filter(k=>!r[k]);o.push(load+' '+m+' '+S.length+(z.length?' NEVER: '+z.join(' '):''))}}}
document.body.innerHTML='<pre id=R>'+o.join('\n').replace(/</g,'&lt;')+'</pre>'})()
