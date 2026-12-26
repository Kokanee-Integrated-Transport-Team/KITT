import sys; sys.path.insert(0,'C:/Users/Matthew/Ron/out-2026-12-24/how-examples/dispatcher')
from lib import *
import time, copy
MIX,SEED='<<><',102
track,signals,of=sim.planned('bd'); N=['BEER-01','BEER-02','FREIGHT-01','PASS-01']
LOG.clear()
cars=sim.cars(track,dict(zip(N,(c=='>' for c in MIX))),SEED,signals=None,tested=N[:2],lines={'FREIGHT-01':'whole'})
r=sim.Railway(track,signals,of,cars,tp.Settings(dwell=30),gate=AnyFreeWay(track,signals))
for _ in range(700): LOG['all']=[]; r.step()
names={v:k for k,v in r.planner.movements.ids.items()}
keep=(copy.deepcopy(r.cars),r.last,r.now,dict(r.points))
out=dict(start=[dict(n=c.name,path=c.path,head=c.head,v=c.v,seen=c.seen,off=c.offset,since=c.since,stand=c.standing,car_first=c.car_first,covers=sorted(c.covers),length=c.length) for c in r.cars])
r.order(1,'D'); t0=r.now; LOG['all']=[]; LOG['full']=1; T=time.time(); r.step(); out['ms']=round(1000*(time.time()-T)); LOG['full']=0
def loc(st,y):
    x=0
    for s,f in st:
        n=track.length[s]
        if y<=x+n or (s,f)==st[-1]: return s,f,(y-x if f else n-(y-x))
        x+=n
def chain(n):
    a=[]
    while n.up is not None: a.append(n); n=n.up
    return a[::-1]
def seqs(l,node):
    g=l['given']; rows=[]
    for n in chain(node):
        m=n.move; t=n.at[m.train]
        rows.append(dict(train=g.runners[m.train].name,to=m.to,fwd=m.forward,way=m.way,start=m.start,end=m.end,wait=m.wait,by=m.by,ready=t.ready,pen=t.pen,lost=t.lost,
          req=[([names[k] for k in ids],when,need,h) for ids,when,need,h in t.req], rel=[(names[k],w) for k,w in n.writes], hold=[names[k] for k in names if t.hold>>k&1]))
    return rows
def parts(l,node):
    g=l['given']; R=g.runners; d=dict(order=0,home=0,lost=0,moves=0,undone=0,early=0)
    for i,s in enumerate(node.at):
        r=R[i]
        if r.goals:
            for q,x in enumerate(r.goals):
                pass
            if s.goal==len(r.goals): d['order' if any(x.weight>=1 for x in r.goals) else 'home']+=s.cost+r.weight*s.lost
            else: d['order' if any(x.weight>=1 for x in r.goals) else 'home']+=s.value; d['undone']+=0
        else: d['lost']+=s.value
    d['moves']=sum(n.at[n.move.train].pen for n in chain(node))
    d['tot']=sum(d.values()); return d
out['searches']=[]
for l in LOG['all']:
    g=l['given']; node=l['best']
    e=dict(cost=l['cost'],tried=l['tried'],depth=l['depth'],nsafe=len(l['safe']),beam=g.beam,
      runners=[dict(n=x.name,fixed=x.fixed,head=x.head,still=x.still,wait=x.wait,cap=x.cap,acc=x.accel,dec=x.brake,goals=[(q.section,q.at,q.dwell,q.weight) for q in x.goals],lap=x.lap,w=x.weight,car_first=x.car_first,avoid=x.avoid,fast=x.fast,held=x.held) for x in g.runners],
      arrive=[s.ready for s in l['root'].at], parts=parts(l,node), seq=seqs(l,node), done=[s.done for s in node.at])
    # the best finished plans, one for each different order of movements
    seen=set(); alt=[]
    for c,dep,n in sorted(l['safe'],key=lambda e:e[0]):
        k=tuple((x.move.train,x.move.to) for x in chain(n))
        if k in seen: continue
        seen.add(k); alt.append(dict(cost=c,depth=dep,done=[s.done for s in n.at],parts=parts(l,n),seq=[(g.runners[x.move.train].name,x.move.forward,x.move.to,x.move.start,x.move.end,x.move.wait) for x in chain(n)]))
        if len(alt)==400: break
    e['alt']=alt
    ids={}; fr=[]; win=set(id(x) for x in [l['root']]+chain(node)); full={id(n):c for c,_,n in l['safe']}
    for lev,row in enumerate(l['fronts']):
        cur=[]
        for k,n in enumerate(row):
            ids[id(n)]=(lev,k); cur.append(dict(v=n.value,b=n.bound,up=ids[id(n.up)][1] if n.up is not None else None,win=id(n) in win,full=full.get(id(n)),mv=None if n.up is None else (g.runners[n.move.train].name,n.move.to,n.move.forward)))
        fr.append(cur)
    e['fronts']=fr
    R=g.runners; hold=[]; at=[]; pl=[]; tk=track; steps=[]
    halt=lambda st: sum(tk.length[s] for s,_ in st[:-1])+tk.stop(*st[-1])
    def spans(st,lo,hi):
        o=[]; x=0
        for sct,f in st:
            n=tk.length[sct]; a,b=max(lo-x,0),min(hi-x,n)
            if b>a: o.append((sct,a if f else n-b,b if f else n-a))
            x+=n
        return o
    sp=[]
    for x in R:
        far=max(x.head,halt(x.fixed)); hold.append(tp._under(tk,x.fixed,far-x.length-3,far)); sp.append(spans(x.fixed,far-x.length,far)); at.append(far-sum(tk.length[s] for s,_ in x.fixed[:-1])); pl.append(x.fixed[-1])
    steps.append(dict(sp=list(sp),hold=[sorted(h) for h in hold],places=list(pl)))
    for n in chain(node):
        m=n.move; i=m.train; st=(pl[i],)+tuple(m.way); far=halt(st); need=tp._under(tk,st,at[i]+.01,far)
        clash=[j for j in range(4) if j!=i and need&hold[j]]
        run=spans(st,at[i],far)
        hold[i]=tp._under(tk,st,far-R[i].length-3,far); at[i]=tk.stop(*m.way[-1]); pl[i]=m.way[-1]; sp[i]=spans(st,far-R[i].length,far)
        steps.append(dict(i=i,need=sorted(need),clash=clash,run=run,sp=list(sp),hold=[sorted(h) for h in hold],places=list(pl)))
    e['proof']=steps; e['why']=tp.prove(r.planner.movements,R,[n.move for n in chain(node)])
    # head position against time for every movement, as the search computed it
    lines=[]
    for i,s in enumerate(l['root'].at):
        x=R[i]; p=r.planner.movements and tp.Search(r.planner.movements).profile(x,x.fixed,min(x.head,halt(x.fixed) if True else 0),x.fixed and (s.head)); lines.append([])
        base=sum(tk.length[q] for q,_ in x.fixed[:-1]); y=x.head
        while y<=base+s.head+.01: lines[i].append((x.wait*0+p.at(y),)+loc(x.fixed,y)); y+=4
        lines[i].append((p.time,)+loc(x.fixed,base+s.head))
    for n in chain(node):
        m=n.move; i=m.train; o=n.up.at[i]; st=((o.section,o.forward),)+tuple(m.way); t=n.at[i]; p=t.prof
        y=o.head; end=sum(tk.length[q] for q,_ in st[:-1])+t.head; g2=[(off,q[1]) for (off,_),q in zip(p.groups,[(z[0],None) for z in p.groups])]
        # delay so far at each claimed stretch
        lat=[]; q=0; big={a:b for a,b in []}
        rq={z[0]:z[1] for z in t.req}
        base=t.r_at[0]; late0=(R[i].cap/(2*R[i].accel)) if o.stopped else 0.0
        cur=late0
        for off,nm in p.groups:
            k=tuple(nm)
            if k in rq: cur=rq[k]-base-off
            lat.append((off,cur))
        cl=[]
        x0=0; pcs=[]
        for q in st:
            for pc in tk.along(q): pcs.append((x0+pc.a,x0+pc.b,pc.names,pc.points,q[0]))
            x0+=tk.length[q[0]]
        def T(y):
            a=p.at(y); d=late0
            for off,v in lat:
                if off<=a+1e-6: d=v
            return base+a+d
        lines[i].append((base,)+loc(st,y))
        yy=y
        while yy<end:
            lines[i].append((T(yy),)+loc(st,yy)); yy+=4
        lines[i].append((T(end),)+loc(st,end))
        n_req=[]
        rl={}
        for k,w in n.writes: rl[names[k]]=w
        for off,nm in p.groups:
            d=[v for o2,v in lat if o2<=off+1e-6][-1]
            for a,b,nn,pt,sc in pcs:
                if a>y and abs(p.at(a)-off)<1e-6 or (a>y and set(nn)&{names[z] for z in nm} and p.at(a)>=off-1e-6):
                    pass
        e.setdefault('claims',[]).append(dict(train=R[i].name,base=base,late0=late0,groups=[(off,[names[z] for z in nm],v) for (off,nm),(o2,v) in zip(p.groups,lat)],pieces=[(a,b,list(nn),pt,sc,p.at(a),rl.get(nn[0])) for a,b,nn,pt,sc in pcs if b+R[i].length+3>y and a<end],y0=y,end=end,free=p.time,steps=st,
            speed=[(yy2,p.at(yy2)) for yy2 in [y+4*k for k in range(int((end-y)//4)+1)]]))
    e['lines']=lines
    out['searches'].append(e)
out['assigned']=r.last.assigned; out['queue']={k:[(q.step,q.rank,q.start,q.end,q.granted) for q in v] for k,v in r.last.queue.items()}
tr=[]; plans=[]
def rec():
    tr.append((r.now-t0,[(c.path[-1],round(c.head,1),round(c.v,2),c.car_first) for c in r.cars],[(o.stage) for o in r.orders]))
rec(); pa=None; reasons=[]
while r.now<t0+640:
    LOG['all']=[]; r.step(); rec()
    if r.last.planned_at!=pa:
        pa=r.last.planned_at; d=None
        if LOG['all'] and LOG['all'][-1].get('best') is not None:
            x=[s.done for s in LOG['all'][-1]['best'].at if s.done]; d=x[0]+pa-t0 if x else None
        plans.append((pa-t0,d,len(LOG['all']),r.last.valid))
    reasons.append((r.now-1-t0,{k:(a.go,a.reason,round(a.mph,1),[q.step[0] for q in a.reservations if q.granted]) for k,a in r.last.advice.items()}))
out.update(trace=tr,plans=plans,reasons=reasons,delivered=r.delivered,unsafe=r.unsafe,stood=r.stood)
json.dump(out,open('worked.json','w'))
print(out['ms'],'ms; delivered',r.delivered,r.unsafe,'stood',r.stood,'plans',len(plans))
for e in out['searches']: print(round(e['cost'],1),{k:round(v,1) for k,v in e['parts'].items()},e['done'],e['tried'],e['nsafe'],len(e['alt'])); [print('   ',d) for d in e['depth']]
# the same moment with right_of_way as it is today
for nm in ('as is',):
    r2=sim.Railway(track,signals,of,copy.deepcopy(keep[0]),tp.Settings(dwell=30)); r2.now=keep[2]; r2.last=keep[1]; r2.points=keep[3]
    r2.order(1,'D'); LOG['all']=[]
    n0=len(r2.notices); T=time.time()
    while r2.orders and r2.now<t0+1500 and time.time()-T<50: LOG['all']=[]; r2.step()
    print('with right_of_way rules',r2.delivered,r2.unsafe,r2.stood,'refusals',r2.refusals,r2.notices[n0:][:12])
