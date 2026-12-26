// proof_node.js: the same runs with the same harness (m3_page.js, unchanged) in Node; compares result by result with sim/proof_page.jsonl
import fs from 'fs';import core from './core.js';import track from './core_track.js';import {boot} from './dom.js';
const D=new URL('./',import.meta.url),rd=f=>fs.readFileSync(new URL(f,D),'utf8'),geom=JSON.parse(rd('geom.json')),L=JSON.parse(rd('proof_list.json')),m3=rd('../m3_page.js'),fn=new Function('window','document',m3);
const page={};if(fs.existsSync(new URL('proof_page.jsonl',D)))for(const l of rd('proof_page.jsonl').trim().split('\n')){const x=JSON.parse(l);page[x.n]=x}
const strip=r=>{const q={...r};delete q.ms;delete q.pms;return JSON.stringify(q)};let same=0,diff=0,msN=0,msP=0;const only=process.argv[2];
for(const c of L){if(only&&+only!==c.n)continue;if(!only&&!page[c.n])continue;const o=boot(c.show?track:core,geom,{KITT_VAR:c.var,T00:Date.now(),LIMIT:1e12,JOBS:c.jobs,PARS:c.pars});let R=null;Object.defineProperty(o.document.body,'innerHTML',{set(v){R=JSON.parse(v.replace('<pre id=R>','').replace('</pre>','').replace(/&lt;/g,'<').replace(/&amp;/g,'&'))}});o.window.kittTest=o.K;fn(o.window,o.document);
 R.forEach((r,i)=>{msN+=r.ms;const p=page[c.n]&&page[c.n].r[i];if(!p)return console.log(r.id,r.ms,'ms',JSON.stringify(r).slice(0,300));msP+=p.ms;if(strip(p)===strip(r))same++;else{diff++;console.log('DIFFERENT',c.n,r.id,'\n page',strip(p).slice(0,400),'\n node',strip(r).slice(0,400))}})}
console.log(`identical ${same}, different ${diff}; time inside the runs: page ${Math.round(msP/1000)} s, Node ${Math.round(msN/1000)} s`);
