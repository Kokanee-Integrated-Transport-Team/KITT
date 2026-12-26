// run.mjs <plan.json> <out.jsonl> [workers=6]: runs a list of cases, resumable, lowest priority. Plan: {"sets":{name:{par,alone,auto,hook}},"ids":[case ids] or per set "ids"}. Stops cleanly when a file STOP is in this folder. Progress: <out>.progress.txt
import {Worker,isMainThread,parentPort} from 'worker_threads';import fs from 'fs';import os from 'os';os.setPriority(19);
const D=new URL('./',import.meta.url);
if(!isMainThread){const {run}=await import('./h_tune.mjs');const hooks=fs.existsSync(new URL('hooks.mjs',D))?await import('./hooks.mjs'):{};parentPort.on('message',m=>{let r;try{const S=m.set;r=S.hook?hooks[S.hook](run,m.id,S):run(m.id,S)}catch(e){r={id:m.id,exc:String(e.stack).slice(0,600)}}r.s=m.name;parentPort.postMessage(r)});parentPort.postMessage(null)}
else{const [,,pf,of,nw='6']=process.argv,P=JSON.parse(fs.readFileSync(pf,'utf8'));
 // a sealed seed is refused unless the final run asks for it by name
 const sealed=new Set(JSON.parse(fs.readFileSync(new URL('seeds.json',D),'utf8')).sealed.map(String));
 const done=new Set;if(fs.existsSync(of))for(const l of fs.readFileSync(of,'utf8').split('\n'))if(l){try{const x=JSON.parse(l);if(!x.exc)done.add(x.s+' '+x.id)}catch(e){}}
 const names=Object.keys(P.sets),L=[],N=Math.max(...names.map(n=>(P.sets[n].ids||P.ids).length));for(let i=0;i<N;i++)for(const n of names){const ids=P.sets[n].ids||P.ids;if(i<ids.length&&!done.has(n+' '+ids[i])){if(sealed.has(ids[i].split('|')[4])&&P.openSealed!=='final')throw Error('sealed seed in the list: '+ids[i]);L.push([n,ids[i]])}}
 const total=names.reduce((a,n)=>a+(P.sets[n].ids||P.ids).length,0);let k=0,fin=total-L.length,bad=0,red=0;const t0=Date.now(),f0=fin;
 const prog=x=>fs.writeFileSync(of+'.progress.txt',`${new Date(Date.now()-252e5).toISOString().slice(0,16).replace('T',' ')} Vancouver: ${fin} of ${total} runs done, left: ${total-fin}. Errors ${bad}, runs with a red signal or a touch ${red}. ${fin>f0?'About '+Math.round((Date.now()-t0)/(fin-f0)*(total-fin)/6e4)+' min left at this pace.':''} ${x||''}\n`);prog('started');
 const stop=()=>fs.existsSync(new URL('STOP',D));let live=0;const next=w=>{if(k>=L.length||stop()){w.terminate();if(--live===0){prog(k>=L.length?'finished':'stopped by the file STOP');console.log('left:',total-fin,'errors',bad,'red or touch',red)}return}const [name,id]=L[k++];w.postMessage({name,id,set:P.sets[name]})};
 for(let i=0;i<Math.min(+nw,L.length);i++){const w=new Worker(new URL(import.meta.url),{resourceLimits:{maxOldGenerationSizeMb:1200}});live++;w.on('message',r=>{if(r){fs.appendFileSync(of,JSON.stringify(r)+'\n');fin++;if(r.exc)bad++;if(r.red||r.touch||r.own)red++;prog()}next(w)});w.on('error',e=>{console.log('worker error',e.message);bad++;live--})}
 if(!L.length){prog('finished');console.log('left: 0')}}
