import {parentPort} from 'worker_threads';import fs from 'fs';import core from './core.js';import track from './core_track.js';import next from './core_next.js';import {run} from './h.js';
const env={core,track,next,geom:JSON.parse(fs.readFileSync(new URL('geom.json',import.meta.url))),SH:{}};let key='';
parentPort.on('message',({S,sid,J})=>{if(sid!==key||Object.keys(env.SH.DM||{}).length>400){env.SH={};key=sid}const a=performance.now();let r;try{r=run(S,J,env)}catch(e){r={id:J.id,exc:String(e&&e.stack).slice(0,900)}}r.ms=Math.round(performance.now()-a);parentPort.postMessage(r)});
