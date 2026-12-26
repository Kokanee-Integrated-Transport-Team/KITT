// what do the waiting trains have on board before any order? node idle.js cars preK preA seed mix [minutes]
import fs from 'fs';import core from './core.js';import {run} from './h2.js';
const [c,k,a,seed,mix,min]=process.argv.slice(2),geom=JSON.parse(fs.readFileSync(new URL('geom.json',import.meta.url)));let K2,n=0;const c2=(...x)=>K2=core(...x);
const site=+c<3?'':+c===3?'S':'W';let W=+min*60;
run({phase:3,beers:2,cars:+c,siteA:site,lifts:'dump',opt:{preK:+k,preA:+a}},{id:'t',seed:+seed,to:'d',mix,demand:{kind:'burst',n:1},warm:[1,1]},{core:c2,geom,SH:{}});
const K=K2,on=()=>K.trains.filter(t=>t.on);for(let x=0;x<W;x+=.34){for(const t of [...on()].sort(K.first1))K.go(t,34);if(n++%350===0)console.log(Math.round(x),on().filter(t=>t.id[0]==='b').map(t=>t.id+' '+t.path.map(e=>e[0]).join('/')+'@'+Math.round(t.h)+' pkd'+(t.pkd||0)+' can'+(t.can||0)+' w'+Math.round((t.wait||0)/1000)+' '+(t.cars||[]).map(x=>x?1:'.').join('')).join(' | '))}
