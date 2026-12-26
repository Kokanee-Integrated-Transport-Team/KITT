// safe_all.mjs: number of safe placings for every mix of directions, Phase 3 as drawn
import fs from 'fs';import {pathToFileURL} from 'url';const SIM='C:/Users/Matthew/Ron/out-2026-12-24/optimization/sim/';
const core=(await import(pathToFileURL(SIM+'core.js').href)).default,{run}=await import(pathToFileURL(SIM+'h.js').href),geom=JSON.parse(fs.readFileSync(SIM+'geom.json','utf8'));let K;
run({phase:3,act:'bd',load:'A',fix:1},{id:'a',mix:'>>>>',seed:1,demand:{kind:'idle',hours:.01}},{core,track:core,next:core,geom,SH:{},sabotage:k=>{K=k}});
const T=K.trains.filter(t=>t.on);console.log(T.map(t=>t.id).join());for(let i=0;i<16;i++){const D=[0,1,2,3].map(b=>!(i>>b&1));console.log(D.map(d=>d?'>':'<').join(''),K.safeSet(T,D).size)}
const ch=K.chunks,R=new Set;for(const k in ch)for(const c of ch[k])c.r.forEach(r=>R.add(r));console.log('elements',R.size,[...R].join(' '));const ln=Object.fromEntries(Object.entries(K.len).map(([k,v])=>[k,+(v/36.1).toFixed(2)]));console.log(JSON.stringify(ln));
