// cases.mjs: what is asked of the dispatcher. A case is a text id: layout|phase|demand|directions|seed ; everything random in it comes from the seed
export const LAYOUT={drawn:{gone:[],add:[]},noC:{gone:['WB'],add:[]},leg:{gone:[],add:['TB']}};
export const LNAME={drawn:'As drawn',noC:'Without the siding at C',leg:'With the short leg beside the wellness room'};
// n: orders at once; rate: orders per hour for one hour; win: seconds that are always measured, so that laps can be compared; act: places in use
export const DEMAND={none:{n:0,win:3600},one:{n:1,win:1200},two:{n:2,win:1200},four:{n:4,win:1800},h10:{rate:10,win:3600},h20:{rate:20,win:3600},h30:{rate:30,win:3600},all4:{n:4,win:1800,act:'bcdn'},all10:{rate:10,win:3600,act:'bcdn'}};
export const MIX3=[];for(const a of '><')for(const b of '><')for(const c of '><')for(const d of '><')MIX3.push(a+b+c+d);   // BEER-01 BEER-02 FREIGHT-01 PASS-01; > clockwise
export const MIX2=['>','<'];
export const rng=s=>{let x=(s^0x9e3779b9)>>>0;return()=>{x=(x+0x6d2b79f5)>>>0;let t=Math.imul(x^x>>>15,1|x);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
const hash=t=>{let h=2166136261;for(const c of t){h=Math.imul(h^c.charCodeAt(0),16777619)}return h>>>0};
export function make(id){const [layout,phase,demand,mix,seed]=id.split('|'),D=DEMAND[demand],ph=+phase;if(!LAYOUT[layout]||!D)throw Error('unknown case '+id);
 // the demand depends on seed, demand and directions, not on the layout: so layouts are compared with the same orders
 const r=rng(hash([phase,demand,mix,seed].join('|'))),act=ph===2?'b':D.act||'bd',O=[];const warm=ph===2?300+Math.floor(r()*420):600+Math.floor(r()*900),place=Math.floor(r()*4294967296);
 const flip=r()<.5?0:1,to=i=>{if(D.act)return act[Math.floor(r()*act.length)];return act.length<2?act:D.n===1?act[(hash(mix)+ +seed+flip)%2]:act[Math.floor(r()*act.length)]};
 if(D.n)for(let i=0;i<D.n;i++)O.push({t:0,to:to(i)});if(D.rate){let t=0;for(;;){t+=-Math.log(1-r())*3600/D.rate;if(t>=3600)break;O.push({t:Math.round(t),to:to(0)})}}
 return{id,layout,phase:ph,demand,mix,seed:+seed,act,orders:O,warm,place,win:D.win}}
export const MIXES=ph=>+ph===2?MIX2:MIX3;
