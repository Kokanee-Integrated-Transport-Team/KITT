import fs from 'fs';import core from '../core.js';import {boot} from '../dom.js';
const rd=f=>fs.readFileSync(new URL('../'+f,import.meta.url),'utf8'),geom=JSON.parse(rd('geom.json')),L=JSON.parse(rd('proof_list.json')),fn=new Function('window','document',rd('../m3_page.js'));
let x=0,a=performance.now();for(let i=0;i<3e8;i++)x+=i%7;console.log('plain loop',Math.round(performance.now()-a),'ms');
for(let k=0;k<4;k++){const c=L[+process.argv[2]||10],t=performance.now(),o=boot(core,geom,{KITT_VAR:c.var,T00:Date.now(),LIMIT:1e12,JOBS:c.jobs,PARS:c.pars}),b=performance.now()-t;fn(o.window,o.document);console.log('boot',Math.round(b),'all',Math.round(performance.now()-t))}
