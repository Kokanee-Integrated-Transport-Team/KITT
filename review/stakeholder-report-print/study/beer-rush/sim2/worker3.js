import {parentPort} from 'worker_threads';import fs from 'fs';import core from './core.js';import {run} from './h2.js';import {audit} from './audit.js';
const env={core,geom:JSON.parse(fs.readFileSync(new URL('geom.json',import.meta.url))),SH:{}};let key='';
parentPort.on('message',({S,sid,J})=>{if(sid!==key||Object.keys(env.SH.DM||{}).length>400){env.SH={};key=sid}const a=performance.now();let r;const A=audit(S);env.dbg=A.hook;try{r=run(S,J,env);r.audit=A.end()}catch(e){r={id:J.id,exc:String(e&&e.stack).slice(0,900)}}r.ms=Math.round(performance.now()-a);parentPort.postMessage(r)});
