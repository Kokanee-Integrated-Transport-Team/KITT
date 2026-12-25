const K=kittTest,on=()=>K.trains.filter(t=>t.on),S=()=>on().map(t=>t.id+(t.path[t.path.length-1][1]?'>':'<')+t.path.map(e=>e[0]).join('/')+'~'+t.q.map(e=>e[0]).join('/')+' st'+t.st).join(' | ');
K.setPhase(2);for(let k=0;k<9000;k++){for(const t of on())K.go(t,34*20/20);if(k%1500===0)OUT.push(Math.round(K.T0()/1000)+' mix'+K.mix()+' want'+K.want()+' '+S()+' none'+K.PS.none+' rej'+K.PS.rej+' lost'+K.PS.lost+' back'+K.PS.back)}
const T=K.crew();OUT.push(K.PS.bad||'');OUT.push(K.hops(K.trains[2],'S1',true).map(m=>m.via.join('/')+'>'+m.to+(m.w?'w':'')));OUT.push([...K.safeSet(T,T.map(t=>t.dir))].length);OUT.push(K.fixed(K.trains[2]));
K.PS.fl=[];K.dispatch();OUT.push(K.PS.fl);OUT.push(T.map(t=>[t.id,t.stall,t.pkd]));OUT.push(K.sayOf(K.trains[2]))
