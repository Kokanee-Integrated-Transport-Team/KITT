import {run} from './h_f.mjs';for(const id of process.argv.slice(2)){const r=run(id);console.log(r.ms,r.pms,r.pn)}
