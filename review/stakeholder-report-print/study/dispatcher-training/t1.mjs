import {run} from './h.mjs';import {MIX3} from './cases.mjs';
const ids=process.argv.slice(2);for(const id of ids){const r=run(id);console.log(JSON.stringify(r))}
