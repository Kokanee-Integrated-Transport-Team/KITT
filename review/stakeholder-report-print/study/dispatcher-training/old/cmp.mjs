import {run as A} from './h.mjs';import {run as B} from './h_f.mjs';const strip=r=>{const q={...r};for(const k of['ms','pms','pmax'])delete q[k];return JSON.stringify(q)};
for(const id of process.argv.slice(2)){const b=B(id),a=A(id),b2=B(id);console.log(id,strip(a)===strip(b)?'same':'DIFFERENT',a.ms,'->',b2.ms,'ms, planning',a.pms,'->',b2.pms)}
