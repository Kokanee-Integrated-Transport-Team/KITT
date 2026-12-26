const K=kittTest,g={};for(const k in K.P){const e=K.el[k],L=e.getTotalLength(),p=[];for(let i=0;i<=Math.ceil(L);i++){const q=e.getPointAtLength(Math.min(i,L));p.push([q.x,q.y])}const z=e.getPointAtLength(L);g[K.P[k]]={L,p,e:[z.x,z.y]}}
OUT.push(JSON.stringify(g))
