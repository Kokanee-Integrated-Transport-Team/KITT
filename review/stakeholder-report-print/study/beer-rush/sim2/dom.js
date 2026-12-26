// stand-in for the parts of a browser page that the train logic touches. Nothing is drawn.
// geometry: the lengths and points of the track were measured once by the browser (geom.json, made by geom.py); a path that is not in it stops the run.
export function makeDom(geom,missing){
 class El{constructor(id){this.id=id;this.at={};this.style={setProperty(){}};this.dataset={};this.ev={};this.textContent='';this.innerHTML='';this.value='';this.checked=false;this.hidden=false;this.disabled=false;this.offsetHeight=0;this.clientHeight=1e6;const s=new Set;this.classList={add:k=>s.add(k),remove:k=>s.delete(k),toggle:(k,v)=>(v===undefined?!s.has(k):v)?(s.add(k),true):(s.delete(k),false),contains:k=>s.has(k)}}
  setAttribute(k,v){this.at[k]=String(v)} getAttribute(k){return k in this.at?this.at[k]:null} removeAttribute(k){delete this.at[k]} toggleAttribute(k,v){if(v)this.at[k]='';else delete this.at[k]}
  get parentNode(){return this.par||(this.par=new El('parent'))} append(){} appendChild(e){return e} remove(){} insertAdjacentHTML(){} closest(){return null} querySelector(){return null} querySelectorAll(){return[]}
  addEventListener(k,f){(this.ev[k]=this.ev[k]||[]).push(f)} dispatchEvent(e){for(const f of this.ev[e.type]||[])f({target:this,type:e.type,preventDefault(){}})} click(){for(const f of this.ev.click||[])f({target:this,preventDefault(){}})}
  geo(){const d=this.at.d,g=geom[d];if(!g){if(missing){missing.add(d);return{L:300,p:[],e:[0,0]}}throw Error('no geometry for path '+d)}return g}
  getTotalLength(){return this.geo().L}
  getPointAtLength(x){const g=this.geo();if(x===g.L)return{x:g.e[0],y:g.e[1]};const p=g.p&&Number.isInteger(x)?g.p[x]:null;return p?{x:p[0],y:p[1]}:{x:0,y:0}}}   // other lengths are asked for by the drawing only
 const ids={},document={getElementById:i=>ids[i]||(ids[i]=new El(i)),createElementNS:()=>new El(''),createElement:()=>new El(''),querySelectorAll:()=>[],querySelector:()=>null,addEventListener(){},body:new El('body')};
 const window={};return{window,document,location:{search:''},matchMedia:()=>({matches:false}),addEventListener(){},localStorage:{getItem:()=>null,setItem(){}},requestAnimationFrame:()=>0,innerWidth:1600}}
export function boot(core,geom,set={},missing){const d=makeDom(geom,missing);Object.assign(d.window,set);const K=core(d.window,d.document,d.location,d.matchMedia,d.addEventListener,d.localStorage,d.requestAnimationFrame,d.innerWidth,set.CTLOG);return{K,...d}}
