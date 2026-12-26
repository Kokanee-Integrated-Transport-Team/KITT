// gen2.mjs <round> <configs> <first learn seed> <file with {"base":{},"try":[["name",value],...]}> [demands] : each listed change is switched on in half of the candidates (balanced, drawn by lot), so every run tells something about every change
import fs from 'fs';import {mulberry} from './space.mjs';import {MIX3} from './cases.mjs';
const [,,rd,nC,seed0,f,dem='four,h10,two,four,one,two']=process.argv,C=+nC,{base,try:T}=JSON.parse(fs.readFileSync(f,'utf8')),R=mulberry(+rd*7919+13),pick=a=>a[Math.floor(R()*a.length)],LAY=['drawn','noC','leg'];
const P=Math.ceil(C/4),B=[];let sd=+seed0;for(let p=0;p<P;p++)B.push(dem.split(',').map(d=>[pick(LAY),3,d,pick(MIX3),1000001+sd++].join('|')));if(sd>4000)throw Error('too many learn seeds');
const cf=Array.from({length:C},()=>({}));
// several values of one setting share the half between them
const by={};for(const [n,v] of T)(by[n]=by[n]||[]).push(v);for(const n in by){const V=by[n],k=V.length;const L=Array.from({length:C},(_,i)=>i<C*(k===1?.5:k/(k+1))?V[i%k]:null);for(let i=C-1;i>0;i--){const j=Math.floor(R()*(i+1));[L[i],L[j]]=[L[j],L[i]]}L.forEach((v,i)=>{if(v!==null)cf[i][n]=v})}
const sets={};for(let p=0;p<P;p++)sets[`ref${rd}_${p}`]={par:{gik:1},ids:B[p]};cf.forEach((c,i)=>sets['r'+rd+'c'+i]={par:{gik:1,...base,...c},ids:B[i%P]});
fs.writeFileSync('tune/round'+rd+'.json',JSON.stringify({sets}));console.log(Object.keys(sets).length,'sets, runs',Object.keys(sets).length*dem.split(',').length,'seeds up to',sd);
