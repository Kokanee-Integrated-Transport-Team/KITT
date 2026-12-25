const T=K.trains,on=()=>T.filter(t=>t.on),DT=34;K.setRun(false);document.getElementById('speed').value=10;document.getElementById('speed').dispatchEvent(new Event('input'));K.setPhase(3);for(let k=0;k<30000&&!(K.mix()&&!K.want());k++)for(const t of on())K.go(t,DT);
const o=[];let q=0;for(let k=0;k<12000&&q<900;k++){let any=0;if(k===2000){document.getElementById('or-d').click();K.setRun(false)}for(const t of [...on()].sort(K.first1)){const m=K.go(t,DT);if(m>0||t.wait>0)any=1}q=any?0:q+1}
o.push('quiet '+q+' ps '+JSON.stringify(K.PS));const own=K.own();
for(const t of on()){o.push(t.id+' h'+Math.round(t.h)+' '+t.path.map(e=>e.join(':'))+' ~ '+t.q.map(e=>e.join(':')).join(' ')+' sp'+t.sp+' vc'+t.vc+' est'+t.est+' halt'+K.halt(t,t.path[t.path.length-1])+' own '+Object.keys(own).filter(r=>own[r]===t.id));const c=K.ahead(t,1e9).filter(c=>!c.body).slice(0,6);o.push('    '+c.map(c=>c.r+'#'+c.n+'@'+Math.round(c.a-K.headAt(t))+(c.t?'t':'')).join(' '))}
return o.join('\n')
