"""python patch_opposing.py [in.html] [out.html]: puts "FREIGHT-01 against BEER-01" into the page (Phase 1 only). Every text must be there exactly once, else nothing is written."""
import io,os,sys
D=os.path.dirname(os.path.abspath(__file__))+'/'
R=[
# state
("let phase=1,mix=false,","let phase=1,opp=0,cr0=false,mix=false,"),
# the freight train that waits is no jam here
("jam=t=>!mix&&trains.some(","jam=t=>!mix&&!opp&&trains.some("),
# WT belongs to the beer train
("wq=()=>t.byp&&!plain?'WQ':'WT'","wq=()=>t.byp&&!plain||opp&&t.id==='fr'?'WQ':'WT'"),
# quick through the shared track
("t.job||orders()?TOP:beer(t)?20:PAR.lcap","t.job||orders()||opp&&inAB(t)?TOP:beer(t)?20:PAR.lcap"),
("function yields(t){t.holdBy='';if(beer(t))return false;","""// Phase 1 with FREIGHT-01 against BEER-01: they can pass only at A, with the beer train in WT. The beer train moves only between A and B (Windermere Turn). The freight train enters the track between them only when no beer is ordered, and takes it as late as it can still stop
const inAB=t=>WR.some(r=>own[r]===t.id);function oppStop(t,g,H){if(beer(t))return true;if(!g.some(c=>c.r.some(r=>/^WE[0-9]/.test(r)))||inAB(t))return false;const b=trains.find(b=>b.on&&b.job);if(b)t.holdBy=b.id;return !!b||g[0].a>H+((t.sp||0)+UPS(t)*400)**2/(2*DNS(t))+14}
function yields(t){t.holdBy='';if(beer(t)||opp)return false;"""),
# the Turn starts for an order only; between orders the track ahead is free
("&&(t.pkd||t.at===0&&t.wait>0&&t.job&&t.job.to==='b')&&","&&(opp?t.job:t.pkd||t.at===0&&t.wait>0&&t.job&&t.job.to==='b')&&"),
("||yl&&!g.every(c=>own1(c,t))||full(t,g)||!g.every(c=>own1(c,t))&&firstRight(t,g,cs))break;","||opp&&oppStop(t,g,H)||yl&&!g.every(c=>own1(c,t))||full(t,g)||!opp&&!g.every(c=>own1(c,t))&&firstRight(t,g,cs))break;"),
("Math.max(0,D);const w=","Math.max(0,opp&&beer(t)?0:D);const w="),
("t.job.to!=='b':!t.cr||t.turn||jam(t)){","t.job.to!=='b':!t.cr||t.turn||jam(t)||opp){"),
("t.crOn=0;t.pkd=0;for(const r of WR.slice(2))","t.crOn=0;t.pkd=opp;for(const r of WR.slice(2))"),
# putting trains on the track
("function standby(t){if(!beer(t)||t.job||","function standby(t){if(!beer(t)||t.job&&!opp||"),
("if(standby(t))return true;if(mix)return berth(t);","if(opp)t.dir=way>0===beer(t);if(standby(t))return true;if(opp&&beer(t))return false;if(mix)return berth(t);"),
("phase=n;const fr=trains[2]","phase=n;if(n!==1&&opp){opp=0;trains[0].cr=cr0}const fr=trains[2]"),
# a cancelled beer: the beer train finishes the movement it is in, else it would stand across the turnout for ever
("t.job=null;t.at=-1;t.wait=0;t.go=0;give()","t.job=null;t.at=-1;t.wait=0;if(!opp)t.go=0;give()"),
# words and buttons
("function sayOf(t){if(!t.on)return'';","function sayOf(t){if(!t.on)return'';if(opp)return beer(t)?t.job&&t.job.st===2&&!t.crOn?'Waits until FREIGHT-01 has left the track between loading and unloading':'':t.holdBy&&!(t.sp>0)?'Waits until BEER-01 is back at loading':'';"),
("t.stall>15000?mix&&","t.stall>15000?opp?'Waiting for BEER-01':mix&&"),
('<button type="button" id="way">Run all trains counter-clockwise</button>','<button type="button" id="way">Run all trains counter-clockwise</button><button type="button" id="opp" aria-pressed="false">Run FREIGHT-01 against BEER-01</button>'),
("function show(){$('way').hidden=phase===3;","function show(){$('way').hidden=phase===3;$('way').textContent=opp?`Swap: BEER-01 ${way>0?'counter-clockwise':'clockwise'}, FREIGHT-01 ${way>0?'clockwise':'counter-clockwise'}`:way>0?'Run all trains counter-clockwise':'Run all trains clockwise';$('opp').hidden=phase!==1;$('opp').setAttribute('aria-pressed',!!opp);$('m-free').disabled=!!opp;document.querySelector('[data-r=w]').disabled=!!opp&&beer(cur);"),
("$('way').addEventListener('click',()=>setWay(-way));","const oppSay=()=>say(`BEER-01 faces ${way>0?'clockwise':'counter-clockwise'}, FREIGHT-01 runs ${way>0?'counter-clockwise':'clockwise'}. They can pass only at loading (A), so BEER-01 goes from A to B and backs up to A, and only FREIGHT-01 runs laps. On the real layout one train is turned by hand for this.`),setOpp=v=>{const b=trains[0];if(v){cr0=b.cr;b.cr=true;b.free=false}else b.cr=cr0;opp=v;setPhase(1,1);if(v)oppSay();else say(`Both trains now run ${way>0?'clockwise':'counter-clockwise'}.`)};$('opp').addEventListener('click',()=>setOpp(opp?0:1));$('way').addEventListener('click',()=>{setWay(-way);if(opp)oppSay()});"),
("\nwindow.kittTest={","\nwindow.kittTest={opp:()=>opp,setOpp,"),
]
if __name__=='__main__':
    a=sys.argv[1:]; src=a[0] if a else D+'base.html'; out=a[1] if len(a)>1 else D+'index.html'
    h=io.open(src,encoding='utf-8',newline='').read(); bad=[(h.count(x),x[:90]) for x,_ in R if h.count(x)!=1]
    if bad: print('NOT PATCHED',*bad,sep='\n'); sys.exit(1)
    for x,y in R:
        if h.count(x)!=1: print('NOT PATCHED, second time',x[:90]); sys.exit(1)
        h=h.replace(x,y)
    io.open(out,'w',encoding='utf-8',newline='').write(h); print('ok',len(R),out)
