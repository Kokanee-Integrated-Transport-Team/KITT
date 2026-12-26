// node node/run.mjs <list.json> <results.jsonl> [workers=6] [seconds=0]: runs what is missing; stop and start as often as you like
import {Worker} from 'worker_threads';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const D=path.dirname(path.dirname(fileURLToPath(import.meta.url))).replace(/\\/g,'/')+'/',[LF,RF,N=6,SEC=0]=process.argv.slice(2),T0=Date.now();
const done=new Set;if(fs.existsSync(RF))for(const l of fs.readFileSync(RF,'utf8').split('\n'))try{if(l)done.add(JSON.parse(l).id)}catch(e){}
const J=JSON.parse(fs.readFileSync(LF)).filter(x=>!done.has(x.j.id)),G=new Map;for(const x of J){const k=[Math.floor(x.s/4),x.j.phase,x.page,JSON.stringify(x.var),JSON.stringify(x.par)].join('|');(G.get(k)||G.set(k,[]).get(k)).push(x)}
const P=[];for(const L of G.values()){L.sort((a,b)=>a.j.id.split('|')[2]<b.j.id.split('|')[2]?-1:1);for(let i=0;i<L.length;i+=8)P.push(L.slice(i,i+8))}P.sort((a,b)=>Math.floor(a[0].s/4)-Math.floor(b[0].s/4));
let n=0,left=J.length,exc=0;const out=fs.openSync(RF,'a');const mk=()=>{const w=new Worker(new URL('./worker.mjs',import.meta.url),{workerData:{dir:D},resourceLimits:{maxOldGenerationSizeMb:3000}});let c=0;const give=()=>{if(!P.length||+SEC&&(Date.now()-T0)/1000>+SEC){w.terminate();return}if(++c>25){w.terminate();mk();return}const L=P.shift();w.postMessage({x:{page:L[0].page,var:L[0].var,par:L[0].par,warm:L[0].warm},jobs:L.map(x=>x.j)})};
 w.on('message',o=>{for(const r of o){if(r.exc){exc++;console.log('EXC',r.id,r.exc.slice(0,700));continue}fs.writeSync(out,JSON.stringify(r)+'\n');n++;left--}give()});w.on('error',e=>{console.log('worker',e);mk()});give()};
for(let i=0;i<+N;i++)mk();process.on('exit',()=>console.log(path.basename(RF),'ran',n,'left',left,'errors',exc,((Date.now()-T0)/1000).toFixed(0)+' s'));
