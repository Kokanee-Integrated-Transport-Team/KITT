// one beer car per train: the new core against the old one, order by order, with the old harness
import fs from 'fs';import neu from './core.js';import old from './core_old.js';import {run} from './h.js';
const geom=JSON.parse(fs.readFileSync(new URL('geom.json',import.meta.url)));let n=0,bad=0;const T=Date.now();
const S=[[{phase:3},['>><>','<><<','><>>']],[{phase:3,beers:3,act:'bd'},['>><>>','<<><<']],[{phase:3,load:'both'},['><><']],[{phase:2},['>','<']],[{phase:1},['>','<']]];
const D=[{kind:'one',n:2},{kind:'burst',n:6}];
for(const [s,m] of S)for(const mix of m)for(const demand of D)for(const seed of [3,8]){const J={id:'x',mix,seed,demand,to:''},a=JSON.stringify(run(s,J,{core:old,geom,SH:{}})),b=JSON.stringify(run(s,J,{core:neu,geom,SH:{}}));n++;if(a!==b){bad++;console.log('DIFFERENT',JSON.stringify(s),mix,seed,demand.kind,a.slice(0,300),'\n',b.slice(0,300))}console.log(n,bad,Math.round((Date.now()-T)/1000))}
console.log(bad?'NOT EQUAL':'ALL EQUAL',n)
