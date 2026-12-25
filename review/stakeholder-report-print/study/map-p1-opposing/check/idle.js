// 1 h without orders at speed 1 or 40, then live. SEED%4: direction and speed
if(SEED%2===0)click('way');click('opp');$('speed').value=SEED&2?40:1;$('speed').dispatchEvent(new Event('input'));let lap=0,was=0,st0=0,mx=0;const x0=b.h;let mv=0;
for(let i=0;i<3600/.34;i++){const r=f.run||0;tick(340);const w=f.path[f.path.length-1][0]==='WE';if(w&&!was)lap++;was=w;st0=(f.run||0)>r?0:st0+.34;mx=Math.max(mx,st0);if(b.h!==x0)mv=1}
const held=Object.entries(K.own()).filter(e=>e[1]==='b1').map(e=>e[0]);const mid={lap,mx,mv,held};const L=live();OUT={seed:SEED,sp:SP(),way:$('way').textContent,mid,F,L,bad:L.bad||mv||mx>30||F.touch||F.both||F.red||F.out||F.spot||held.join()!=='WT0,WT1'&&held.length>2?1:0};
