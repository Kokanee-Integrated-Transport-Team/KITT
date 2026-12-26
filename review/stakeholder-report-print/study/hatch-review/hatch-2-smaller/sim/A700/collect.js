// lists every track path of every layout, for geom.py
import core from './core.js';import track from './core_track.js';import {boot} from './dom.js';import fs from 'fs';
const miss=new Set,S=['WQ','WB','NS','SS','CR','NL'],A=[[],['S2'],['TB'],['TS'],['TB','TS'],['CO'],['CO','TS'],['S2','TB'],['S2','TS'],['S2','TB','TS'],['S2','CO'],['S2','CO','TS']];
for(const a of A)for(const g of [[],S])try{boot(core,{},{KITT_VAR:{gone:g,add:a}},miss)}catch(e){console.log(a,g,e.stack.slice(0,300))}
for(const a of [[],['S3','CO','A2'],['CO'],['S3'],['A2'],['S3','CO'],['S3','CO','A2','S2'],['S2'],['S2','CO','A2']])try{boot(track,{},{KITT_VAR:{gone:[],add:a}},miss)}catch(e){console.log('track',a,e.stack.slice(0,300))}
fs.writeFileSync(new URL('./paths.json',import.meta.url),JSON.stringify([...miss]));console.log(miss.size,'paths');
