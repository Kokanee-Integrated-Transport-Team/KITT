# ---- an order whose beer is not loaded yet goes to the other beer train when that one brings it clearly earlier (PAR.swap seconds of cost); looked at every 8 s
sub("arnd:0,nbs:4,","arnd:0,swap:20,nbs:4,")
sub("let b=null,bv=1e18;for(const t of B){const s={can:t.can,ld:t.ld};","PV={};let b=null,bv=1e18;for(const t of B){const s={can:t.can,ld:t.ld};")
sub("if(v<bv){bv=v;b=t}}return b}\nlet flips=0;function dispatch(){".replace('\n',NL if NL+"let flips=0;function dispatch(){" in h else '\n'),"""PV[t.id]=v;if(v<bv){bv=v;b=t}}return b}
let PV={},swT=-1e9;function swapJob(){swT=T0;for(const t of trains){const j=t.job;if(!j||j.st!==0||!t.on||t.crOn||t.cr||t.turn||!trains.some(q=>q!==t&&beer(q)&&q.on&&!q.job&&!q.crOn&&!q.free&&!q.turn&&q.st))continue;t.job=null;const J={n:j.n,to:j.to,t0:j.t0,d:j.d},b=pickT(J);t.job=j;if(b&&b!==t&&PV[b.id]<PV[t.id]-PAR.swap){t.job=null;assign(b,J);PS.swaps=(PS.swaps||0)+1;mark();return}}}
let flips=0;function dispatch(){if(PAR.swap&&PAR.pick&&mix&&!force&&T0-swT>8000)swapJob();""")
# which train, and which way round it leaves: the time of the delivery itself counts PAR.pdn times on top of the plan's cost
sub("swap:20,nbs:4,","swap:20,pdn:2,nbs:4,")
sub("if(goalOf(t)&&!R.first[i])v+=1e5});return v}","if(goalOf(t)&&!R.first[i])v+=1e5;else if(t.job&&R.done[i])v+=PAR.pdn*R.done[i]});return v}")
sub("pw:3,","pw:3,pw2:1,"); sub("pw:PAR.pw,","pw:phase===2?PAR.pw2:PAR.pw,"); sub("slot:900,","slot:600,")
sub("slot2:0,","slot2:1800,")
