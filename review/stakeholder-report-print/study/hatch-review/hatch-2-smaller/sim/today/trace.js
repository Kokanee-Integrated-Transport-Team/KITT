// node sim/trace.js <list.json> <run id> <from s> <to s> <every s>: prints what the trains do in one run, seconds after the warm-up
import fs from 'fs';import core from './core.js';import track from './core_track.js';import next from './core_next.js';import {run} from './h_trace.js';
const [f,id,a,b,c]=process.argv.slice(2),L=JSON.parse(fs.readFileSync(f)),{s,cap,...J}=L.jobs.find(j=>j.id===id);globalThis.TRACE=[+a,+b,+c];const r=run(L.setups[s],J,{core,track,next,geom:JSON.parse(fs.readFileSync(new URL('geom.json',import.meta.url))),SH:{}});console.log(JSON.stringify(r).slice(0,900));
