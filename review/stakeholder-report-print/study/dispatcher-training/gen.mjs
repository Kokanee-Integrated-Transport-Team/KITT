// gen.mjs <round> <configs> <first learn seed> [base.json] [share=0.35]: a round of the search. Every candidate = the centre with about a third of the settings changed at random; each group of cases (bundle) is used by 4 candidates and once by the reference
import fs from 'fs';import {S,NAMES,mulberry} from './space.mjs';import {MIX3} from './cases.mjs';
const [,,rd,nC,seed0,basef,share='.35']=process.argv,C=+nC,base=basef&&basef!=='-'?JSON.parse(fs.readFileSync(basef)):{},R=mulberry(+rd*7919+13),pick=a=>a[Math.floor(R()*a.length)];
const LAY=['drawn','noC','leg'],P=Math.ceil(C/4),bund=[];let sd=+seed0;for(let p=0;p<P;p++)bund.push(['four','two','h10','four','one','two'].map(d=>[pick(LAY),3,d,pick(MIX3),1000001+sd++].join('|')));
if(sd>4000)throw Error('too many learn seeds');
const sets={};for(let p=0;p<P;p++)sets['ref'+p]={par:{gik:1},ids:bund[p]};
// changes balanced: for every setting an own shuffled list over the candidates
const cf=Array.from({length:C},()=>({}));for(const n of NAMES){const o=S[n].filter(v=>v!==(base[n]??S[n][0])),k=Math.round(C*+share),L=Array.from({length:C},(_,i)=>i<k?o[i%o.length]:null);for(let i=C-1;i>0;i--){const j=Math.floor(R()*(i+1));[L[i],L[j]]=[L[j],L[i]]}L.forEach((v,i)=>{if(v!==null)cf[i][n]=v})}
cf.forEach((c,i)=>{sets['r'+rd+'c'+i]={par:{gik:1,...base,...c},ids:bund[i%P]}});
// order: refs and candidates mixed so that a round that is stopped is still of use
fs.writeFileSync('tune/round'+rd+'.json',JSON.stringify({sets}));console.log(Object.keys(sets).length,'sets, seeds up to',sd);
