"""Copies the simulator once per track arrangement and puts the new track lengths in. Lengths come from sweep2.py (mm from the wall centre), 36.1 map units = 1 m.
wall centre = map y 277.3, Phase 2 track = map x 891.4, south leg today = map y 296, west leg = map x 760.5."""
import json,math,os,shutil,io
from sweep2 import variant,Path
B='C:/Users/Matthew/Ron/out-2026-12-24/'; M=.0361; Y0=277.3; X0=891.4
def poly(pts):
    """map points at every unit of length, and the length"""
    L=0;out=[pts[0]];k=1
    for a,b in zip(pts,pts[1:]):
        d=math.hypot(b[0]-a[0],b[1]-a[1])
        while d>0 and k<=L+d+1e-9: f=(k-L)/d; out.append([a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f]); k+=1
        L+=d
    return L,out,pts[-1]
def sbend(off,R):
    """offset off (mm) with two equal arcs of radius R: points (along, across)"""
    a=math.acos(1-off/(2*R)); p=Path(0,0,0); p.turn(math.degrees(a),R).turn(0,R); return p.p
def tomap(p): return [[X0-x*M,Y0+s*M] for s,x in p]
V={ 'today':None,
 'moved':('2tracks',dict(toe=-538,R=1007)),
 'A900':('2tracks',dict(toe=100,R=900)),'A700':('2tracks',dict(toe=100,R=700)),'A559':('2tracks',dict(toe=100,R=559)),
 'B':('B',dict(toe=-600,R=900,g=61,c=0)), 'C24':('C',dict(toe=100,R=900,th=24)) }
def geometry(kind,k):
    a,b=variant(kind,**k); toe=k['toe']; D=a.depth; yl=Y0+D*M; off=getattr(b,'off',0); R=k['R']; sh=D-(296-Y0)/M
    # WE: from map y 178 straight (with the curve of C) to the toe
    pre=[q for q in b.p if q[0]>=(178-Y0)/M and q[0]<=toe]; we=[[X0,178.0]]+tomap(pre)
    n2=tomap([q for q in a.p if q[0]>=toe-.5 and (q[0]<D-1 or q[1]<a.xc+1)]); n2=[p for p in n2 if p[0]>796]+[[796.0,yl]]
    e1=[q for q in b.p if q[0]>=toe]
    if off>1:                                   # C: the kitchen track comes back to its line with an S-bend
        s0=next(q[0] for q in e1 if abs(q[1]-off)<.5); S=[(s0+u,off-v) for u,v in sbend(off,R)]; e1=[q for q in e1 if q[0]<=s0]+S
    end=(330-Y0)/M; assert e1[-1][0]<=end+1 or off<=1,('S-bend too long',e1[-1][0],end); e1=[q for q in e1 if q[0]<end]+[(end,0)]; e1=tomap(e1)
    d=round(yl-296,2); y=round(yl,2); z=round(262+d,2)
    if abs(d)<.3: n1=[[608.0,296.0],[725.0,yl]]
    else:
        S=sbend(abs(sh),max(R,900) if abs(sh)<1700 else R); w=S[-1][0]*M; x0=608+(117-w)/2; g=1 if d>0 else -1; n1=[[608.0,296.0]]+[[x0+u*M,296+g*v*M] for u,v in S]+[[725.0,yl]]
    r={'N1':n1,'WE':we,'N2':n2,'E1':e1}
    q=lambda x1:[[(1-t)**2*x1+2*t*(1-t)*760.5+t*t*760.5,(1-t)**2*yl+2*t*(1-t)*yl+t*t*z] for t in [i/400 for i in range(401)]]
    r['L1']=q(725);r['L2']=q(796);r['L3']=[[725,yl],[796,yl]]
    from math import comb
    ww=[[760.5,z],[760.5,167.6]]+[[(1-t)**2*760.5+2*t*(1-t)*760.5+t*t*780.6,(1-t)**2*167.6+2*t*(1-t)*147.5+t*t*147.5] for t in [i/400 for i in range(1,401)]]+[[790,147.5]]
    r['WW']=ww; return r,dict(shift=sh,depth=D,off=off,start=getattr(a,'start',None))
OLD={'N1':'M608 296 H725','L1':'M725 296 Q760.5 296 760.5 262','L2':'M796 296 Q760.5 296 760.5 262','L3':'M725 296 H796','N2':'M891.4 264 Q891.4 296 862 296 H796','WW':'M760.5 262 V167.6 Q760.5 147.5 780.6 147.5 H790','WE':'M891.4 178 V264','E1':'M891.4 264 V330'}
if __name__=='__main__':
    T={}; G0=json.load(open(B+'optimization/sim/geom.json'))
    for name,v in V.items():
        for src,tag in ((B+'optimization/sim/',''),(B+'beer-rush/sim/','_cars')):
            o='sim/'+name+tag+'/'; shutil.rmtree(o,ignore_errors=True); shutil.copytree(src,o,ignore=lambda d,f:[x for x in f if x in('prof','patched.html') or x.startswith('proof') or x.endswith('.log')])
            g=json.load(open(o+'geom.json')); c=io.open(o+'core.js',encoding='utf-8').read()
            if v:
                r,i=geometry(*v)
                for k,p in r.items():
                    L,pp,e=poly(p); key='new '+k; g[key]={'L':L,'p':pp,'e':list(e)}; t="%s:'%s'"%(k,OLD[k]); assert c.count(t)==1,(k,c.count(t)); c=c.replace(t,"%s:'%s'"%(k,key))
                if tag:                          # beer trains with 4 to 6 cars use the longer siding, which starts on the west leg
                    z=r['WW'][0][1]; t='M760.5 262 V189.6'; assert c.count(t)==1; c=c.replace(t,'new W6'); g['new W6']=dict(zip('Lpe',(lambda a:(a[0],a[1],list(a[2])))(poly([[760.5,z],[760.5,189.6]]))))
                    t='M760.5 262 V167.6 Q760.5 147.5 780.6 147.5 H783'; c=c.replace(t,'new W3'); g['new W3']=dict(zip('Lpe',(lambda a:(a[0],a[1],list(a[2])))(poly(r['WW'][:-1]+[[783,147.5]]))))
                if g['new E1']['L']<56:          # turnout after B outside: only 1.36 m to the place of the Creston turnout. Creston is not in use here, so its 0.33 m of clearance is not kept (the page's own rule when that siding is left out); without this the signal stands inside the turnout
                    t="E1:['TE',40,'K1',12]"; assert c.count(t)==1; c=c.replace(t,"E1:['TE',40,'K1',2]")
                io.open(o+'core.js','w',encoding='utf-8',newline='\n').write(c); json.dump(g,open(o+'geom.json','w'),separators=(',',':'))
                T[name]=dict({k:round(g['new '+k]['L']/36.1,2) for k in OLD},**{k:(round(x) if x is not None else None) for k,x in i.items()})
            else: T[name]={k:round(G0[p]['L']/36.1,2) for k,p in OLD.items()}
    WT=64/36.1; WA=14/36.1; WX=G0['M868 147.5 H871 Q891.4 147.5 891.4 167.6 V178']['L']/36.1
    for n,t in T.items():
        t['phase1_loop']=round(t['WW']+WA+WT+WX+t['WE']+t['N2']+t['L2'],2); t['B_to_toe']=round(t['WE']-(212-178)/36.1,2)
        t['A_to_B_clockwise']=round(32/36.1+WX+34/36.1,2); t['A_to_B_other_way']=round(t['phase1_loop']-t['A_to_B_clockwise'],2)
        t['phase2_kitchen_lap_change']=round(sum(t[k]-T['today'][k] for k in('N1','L1','WW','WE','E1')),2); t['N2_E1_WE']=(t['N2'],t['E1'],t['WE']); print(n,t)
    json.dump(T,open('lengths.json','w'),indent=1)
