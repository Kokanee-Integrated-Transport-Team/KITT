const K=kittTest,on=()=>K.trains.filter(t=>t.on);K.setPhase(2);for(let k=0;k<1500;k++)for(const t of on())K.go(t,34);
const T=K.crew();OUT.push(T.map(t=>t.id).join());for(const D of [[true,true,true],[false,true,true],[true,false,true],[false,false,true],[true,true,false],[false,true,false],[false,false,false]]){const S=[...K.safeSet(T,D)];OUT.push(D.map(d=>d?'>':'<').join('')+' '+S.length+' '+S.slice(0,14).join(' | '))}
OUT.push(K.hops(T[0],'N2',true).filter(m=>m.w).map(m=>m.via.join('/')+'>'+m.to+m.d));OUT.push(K.hops(T[0],'N1',true).filter(m=>m.w).map(m=>m.via.join('/')+'>'+m.to+m.d));
