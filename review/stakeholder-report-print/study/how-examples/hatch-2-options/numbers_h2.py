"""Every number of the hatch 2 pages that is not already in hatch-review/hatch-2-smaller/notes.md, with that study's own functions. python -B numbers_h2.py (reads only)"""
import sys, os, json, math, statistics as S
H='C:/Users/Matthew/Ron/out-2026-12-24/hatch-review/hatch-2-smaller/'; sys.path.insert(0,H); sys.dont_write_bytecode=True
import sweep2 as W, check_sweep as K, make_sims as M
two=lambda t,R:W.variant('2tracks',t,R)
V={'cur':two(-538,900),'cur1007':two(-538,1007),'A900':two(100,900),'A700':two(100,700),'A559':two(100,559),'B':W.variant('B',-600,900,g=61,c=0),'C12':W.variant('C',100,900,th=12),'C24':W.variant('C',100,900,th=24),'D10':W.variant('D',th=10),'D20':W.variant('D',th=20)}
r=790
for r in range(780,800):
    if abs(two(-368,r)[0].depth-518)<.5: break
V['map']=two(-368,r); V['map+50']=two(-418,r); V['cur+50']=two(-588,900)
def rule(name):
    """parked panel, the hatch author's rule: 75 overlap + panel (finished + 2 x 20) + 20 jamb + 60 drive, from the kitchen track; exact finished edges at the panel and the room face"""
    e,ro=W.need(W.width(V[name])); a=min(e['panel'][0],e['room face'][0]); b=max(e['panel'][1],e['room face'][1]); w=b-a
    return dict(room=[round(x) for x in e['room face']],far=[round(x) for x in e['far face']],panel=[round(x) for x in e['panel']],fin_room=round(e['room face'][1]-e['room face'][0]),fin_far=round(e['far face'][1]-e['far face'][0]),rough=[round(x) for x in ro],rough_w=round(ro[1]-ro[0]),east=round(-a+75+w+40+80),glass=round(b+75+w+40+80),leg=round(getattr(V[name][0],'depth',0)))
if __name__=='__main__':
    print('map radius',r)
    for n in V: print(n,rule(n))
    # terms at the far face, 900 mm curve, can car
    t=K.leg(-538,900); lo,hi=0,t.L
    for _ in range(60):
        m=(lo+hi)/2
        if t.at(m)[0]<K.W: lo=m
        else: hi=m
    s,x,h=t.at(lo); print('far face: track',round(x,1),'angle',round(math.degrees(h),1),'half can /cos',round(33/math.cos(h),1),'throw can 60 ft /cos',round(155**2/8/900/math.cos(h),1)); print('reach can',K.reach([t],['can','can60'],K.W-.01,K.W+.01),'85',K.reach([t],['85ft'],K.W-.01,K.W+.01))
    lo,hi=0,t.L
    for _ in range(60):
        m=(lo+hi)/2
        if t.at(m)[0]<-K.W: lo=m
        else: hi=m
    s,x,h=t.at(lo); print('room face: track',round(x,1),'angle',round(math.degrees(h),1),'half/cos',round(33/math.cos(h),1)); print('reach can',K.reach([t],['can','can60'],-K.W-.01,-K.W+.01),'85',K.reach([t],['85ft'],-K.W-.01,-K.W+.01))
    for R in (559,700,900,1007,1142): print('R',R,'85 ft: middle %.1f end %.1f truck angle %.1f'%(R-math.sqrt(R*R-104**2),math.hypot(math.sqrt(R*R-104**2)+18.5,149)-R-18.5,math.degrees(math.asin(104/R))),'approx mid %.1f end %.1f'%(208**2/8/R,(298**2-208**2)/8/R),'can53 mid %.1f can60 mid %.1f'%(140**2/8/R,155**2/8/R))
    # lengths
    L=json.load(open(H+'lengths.json'))
    try:
        g,i=M.geometry('C',dict(toe=100,R=900,th=12)); G0=json.load(open(M.B+'optimization/sim/geom.json')); d={k:round(M.poly(p)[0]/36.1,2) for k,p in g.items()}
        WX=G0['M868 147.5 H871 Q891.4 147.5 891.4 167.6 V178']['L']/36.1; d['phase1_loop']=round(d['WW']+(14+64)/36.1+WX+d['WE']+d['N2']+d['L2'],2); d['B_to_toe']=round(d['WE']-34/36.1,2); L['C12']=d; print('C12',d,i)
    except AssertionError as e: print('C12 S-bend',e)
    k5=('N1','N2','WW','WE','E1')
    for n,a in L.items(): print(n,'loop',a['phase1_loop'],'d loop vs moved',round(a['phase1_loop']-L['moved']['phase1_loop'],2),'all phase 2 vs moved',round(sum(a[k]-L['moved'][k] for k in k5),2),'vs map',round(sum(a[k]-L['today'][k] for k in k5),2),'B to toe',a['B_to_toe'],'E1',a['E1'])
    # delivery times against the current plan
    def g(*fs):
        o={}
        for f in fs:
            f=H+'runs/'+f
            if os.path.exists(f): o.update({x['id']:x for x in map(json.loads,open(f,encoding='utf-8'))})
        return o
    mean=lambda x:S.mean(b[1] for b in x['b'])
    for n in ('today','A900','A700','A559','B','C24'):
        for lab,F in (('first',['%s.jsonl']),('all',['%s.jsonl','%s_check12.jsonl'])):
            a=g(*[f%n for f in F]); t=g(*[f%'moved' for f in F]); c={}
            for i in a:
                if i in t: c.setdefault(' '.join(i.split('|')[:2]),[]).append((mean(a[i]),mean(t[i]),len(a[i]['b'])))
            if lab=='all' and n not in('today','A900'): continue
            for k,v in sorted(c.items()): d=[x-y for x,y,_ in v]; print(n,lab,k,'runs',len(v),'beers',sum(z for *_,z in v),'cur %.0f this %.0f change %+.1f +- %.1f'%(S.mean(y for _,y,_ in v),S.mean(x for x,*_ in v),S.mean(d),2*S.stdev(d)/len(d)**.5))
