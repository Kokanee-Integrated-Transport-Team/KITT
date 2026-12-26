// writes the lists of runs. mkplan.mjs <name>
import fs from 'fs';import {MIXES} from './cases.mjs';const seed=(s,i)=>(s==='choose'?2000001:1000001)+i,LAY=['drawn','noC','leg'];
// rounds: seed after seed, so that a list that is not finished is still balanced
function ids(set,layouts,phase,demands){const out=[],mx=Math.max(...Object.values(demands).map(d=>Array.isArray(d)?d[0]+d[1]:d));for(let i=0;i<mx;i++)for(const d in demands){const [from,n]=Array.isArray(demands[d])?demands[d]:[0,demands[d]];if(i<from||i>=from+n)continue;for(const l of layouts)for(const m of MIXES(phase))out.push([l,phase,d,m,seed(set,i)].join('|'))}return out}
const W=(f,o)=>{fs.mkdirSync('plans',{recursive:true});fs.writeFileSync('plans/'+f+'.json',JSON.stringify(o));console.log(f,Object.keys(o.sets).length,'settings,',(o.ids||[]).length,'cases')};
export const FIRST={flip:0,pre:0,slot:0,pick:0,rest:0,rb:0,rbo:0,beamo:0,fv:0,pw:0,roam:0,smx:0,pfar:0,resc:600,work:1e9};
const T={
 base3:()=>W('base3',{sets:{today:{}},ids:[...ids('choose',LAY,3,{one:4,two:3,four:3,h10:1,h20:1,h30:1,none:1}),...ids('choose',['drawn'],3,{all4:2,all10:1}),...ids('choose',LAY,3,{one:[4,6],two:[3,3],four:[3,3],h10:[1,2],h20:[1,1],h30:[1,1],none:[1,1]})]}),
 alonebig:()=>W('alonebig',{sets:{alonebig:{alone:1,par:{beamo:600,beam:60,depth:18,work:1e9,every:5000,cg:20,cl:14,det:240}}},ids:ids('choose',['drawn'],3,{four:1})}),
 base2:()=>W('base2',{sets:{today:{}},ids:ids('choose',LAY,2,{one:24,two:16,four:16,h10:6,h20:6,h30:6,none:4})}),
 // known dispatchers, on cases that base3 has too (they are no candidates, so the choose seeds stay clean)
 rank:()=>W('rank',{sets:{first:{par:FIRST},lottery:{hook:'lottery'},short:{par:{beam:2,beamo:2,depth:3,wide:1,vw:0}},nocan:{par:{pre:0}},norest:{par:{slot:0}}},ids:ids('choose',['drawn'],3,{one:2,two:1,four:1,h10:1})}),
 alone:()=>W('alone',{sets:{alone:{alone:1}},ids:[...ids('choose',LAY,3,{one:4,two:3,four:2,h10:1,h20:1,h30:1})]}),
 alone2:()=>W('alone2',{sets:{alone:{alone:1}},ids:ids('choose',LAY,2,{one:24,two:16,four:16,h10:6,h20:6,h30:6})}),
 // best possible: far wider search; every way to share out the orders
 gik:()=>W('gik',{sets:{gik:{par:{gik:1}}},ids:[...ids('choose',LAY,3,{h30:1}),...ids('choose',['drawn'],3,{one:1,two:1,four:1,h10:1,h20:1})]}),
 big:()=>W('big',{sets:{big:{par:{beamo:1200,beam:120,depth:18,work:1e9,every:5000,wide:2,cg:20,cl:14,det:240}}},ids:ids('choose',['drawn'],3,{four:2})}),
 hind:()=>W('hind',{sets:{hind:{hook:'hindsight',max:24,deep:4}},ids:ids('choose',['drawn'],3,{four:1})})};
if(process.argv[2])T[process.argv[2]]();
