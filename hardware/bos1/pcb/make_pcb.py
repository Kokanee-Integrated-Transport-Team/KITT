import pcbnew, os, sys, uuid, heapq, math
import numpy as np
from design import *
here=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(here,"kitt-node.kicad_pcb")
FP=os.path.join(os.path.dirname(os.path.dirname(sys.executable)),"share","kicad","footprints")
mm=lambda v: pcbnew.FromMM(float(v)); O=100.0
def V(x,y): return pcbnew.VECTOR2I(mm(x+O),mm(y+O))
NS=uuid.UUID("5b0f5f0e-1f1a-4c3e-9b0a-2b1f5d0c0001")
b=pcbnew.BOARD(); ds=b.GetDesignSettings()
ds.m_TrackMinWidth=mm(0.2); ds.m_ViasMinSize=mm(0.6); ds.m_MinThroughDrill=mm(0.3); ds.m_CopperEdgeClearance=mm(0.3); ds.m_MinClearance=mm(0.2)
nets={}
def net(n):
    if n not in nets:
        x=pcbnew.NETINFO_ITEM(b,n); b.Add(x); nets[n]=x
    return nets[n]
fps={}
for ref,(sym,val,fp,x,y,rot,pins,who,lcsc) in PARTS.items():
    lib,name=fp.split(":"); f=pcbnew.FootprintLoad(os.path.join(FP,lib+".pretty"),name)
    f.SetFPID(pcbnew.LIB_ID(lib,name)); f.SetReference(ref); f.SetValue(val); b.Add(f)
    f.SetPosition(V(x,y)); f.SetOrientationDegrees(rot); f.SetPath(pcbnew.KIID_PATH("/"+str(uuid.uuid5(NS,ref))))
    f.Value().SetVisible(False); f.Reference().SetVisible(False)
    for p in f.Pads():
        n=pins.get(int(p.GetNumber())) if p.GetNumber().isdigit() else None
        if n: p.SetNet(net(n))
        elif p.GetNumber().isdigit(): p.SetNet(net("unconnected-(%s-Pin_%s-Pad%s)"%(ref,p.GetNumber(),p.GetNumber())))
    for k_,v_ in (("LCSC",lcsc),("Fitted by",who)):
        if v_: f.SetField(k_,v_); f.GetField(k_).SetVisible(False)
    fps[ref]=f
for i,(x,y) in enumerate(HOLES,1):
    f=pcbnew.FootprintLoad(os.path.join(FP,"MountingHole.pretty"),"MountingHole_2.2mm_M2"); f.SetFPID(pcbnew.LIB_ID("MountingHole","MountingHole_2.2mm_M2"))
    f.SetReference("H%d"%i); b.Add(f); f.SetPosition(V(x,y)); f.Reference().SetVisible(False); f.Value().SetVisible(False)
    f.SetAttributes(pcbnew.FP_BOARD_ONLY|pcbnew.FP_EXCLUDE_FROM_BOM|pcbnew.FP_EXCLUDE_FROM_POS_FILES)
r=pcbnew.PCB_SHAPE(b,pcbnew.SHAPE_T_RECT); r.SetStart(V(0,0)); r.SetEnd(V(W,HT)); r.SetLayer(pcbnew.Edge_Cuts); r.SetWidth(mm(0.1)); b.Add(r)
# ---------- zones ----------
def zone(n,pts,layers,prio,clr=0.25,solid=False):
    z=pcbnew.ZONE(b); ls=pcbnew.LSET()
    for l in layers: ls.AddLayer(l)
    z.SetLayerSet(ls); z.SetNet(net(n)); z.SetAssignedPriority(prio); z.SetLocalClearance(mm(clr)); z.SetMinThickness(mm(0.25))
    z.SetThermalReliefSpokeWidth(mm(0.6)); z.SetThermalReliefGap(mm(0.3)); z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL if solid else pcbnew.ZONE_CONNECTION_THT_THERMAL if n!="GND" else pcbnew.ZONE_CONNECTION_THERMAL)
    ol=z.Outline(); ol.NewOutline()
    for x,y in pts: ol.Append(mm(x+O),mm(y+O))
    b.Add(z); return z
FC,BC=pcbnew.F_Cu,pcbnew.B_Cu
box=lambda a,c,d,e:[(a,c),(d,c),(d,e),(a,e)]
Z5=(5.2,28.2,25.6,35.4); Z5B=(5.2,35.4,11.5,41.5); ZV=(31.6,29.9,35.2,42.6); ZF=(26.0,28.2,30.9,34.7)
zone("GND",box(0.55,0.55,W-0.55,HT-0.55),[FC,BC],0)
zone("+5V",[(5.2,28.2),(25.6,28.2),(25.6,35.4),(11.5,35.4),(11.5,41.5),(5.2,41.5)],[FC],2); zone("VIN",box(*ZV),[FC],3); zone("VIN_F",box(*ZF),[FC],4)
k=pcbnew.ZONE(b); k.SetIsRuleArea(True); ls=pcbnew.LSET(); ls.AddLayer(FC); ls.AddLayer(BC); k.SetLayerSet(ls)
k.SetDoNotAllowZoneFills(True); k.SetDoNotAllowTracks(True); k.SetDoNotAllowVias(True); k.SetDoNotAllowPads(False); k.SetDoNotAllowFootprints(False)
k.Outline().NewOutline(); [k.Outline().Append(mm(x+O),mm(y+O)) for x,y in box(14.5,23.0,25.5,27.8)]; k.SetZoneName("antenna keep-out"); b.Add(k)
# ---------- grid router ----------
G=0.1; NX,NY=int(W/G)+1,int(round(HT/G))+1
X,Yy=np.meshgrid(np.arange(NX)*G,np.arange(NY)*G,indexing="ij")
obst=[] # (layers, net, kind, data)
CLR=0.2
for f in b.GetFootprints():
    for p in f.Pads():
        bb=p.GetBoundingBox(); q=[pcbnew.ToMM(v)-O for v in (bb.GetLeft(),bb.GetTop(),bb.GetRight(),bb.GetBottom())]
        L=[l for l,c in ((0,FC),(1,BC)) if p.IsOnLayer(c)] or [0,1]
        if p.GetAttribute()==pcbnew.PAD_ATTRIB_NPTH: q=[q[0]-.2,q[1]-.2,q[2]+.2,q[3]+.2]; L=[0,1]
        obst.append((L,p.GetNetname(),"r",q))
def dist(kind,d):
    if kind=="r":
        dx=np.maximum(np.maximum(d[0]-X,X-d[2]),0); dy=np.maximum(np.maximum(d[1]-Yy,Yy-d[3]),0); return np.hypot(dx,dy)
    x1,y1,x2,y2,w=d; vx,vy=x2-x1,y2-y1; l=vx*vx+vy*vy
    t=np.clip(((X-x1)*vx+(Yy-y1)*vy)/l,0,1) if l else 0
    return np.hypot(X-x1-t*vx,Yy-y1-t*vy)-w/2
VD,VH=0.6,0.3
def masks(n,w):
    blk=np.zeros((2,NX,NY),bool); vb=np.zeros((NX,NY),bool)
    e=0.55
    for m,rr in ((blk,w/2),(vb,VD/2)):
        bad=(X<e+rr)|(X>W-e-rr)|(Yy<e+rr)|(Yy>HT-e-rr); m|=bad
    kz=(X>14.5-w/2)&(X<25.5+w/2)&(Yy>23.0-w/2)&(Yy<27.8+w/2); blk|=kz; vb|=(X>14.1)&(X<25.9)&(Yy>22.6)&(Yy<28.2)
    for L,nn,kind,d in obst:
        D=dist(kind,d)
        if nn!=n:
            for l in L: blk[l]|=D<CLR+w/2-1e-6
            vb|=D<CLR+VD/2-1e-6
        else: 
            if kind=="r": vb|=D<VD/2     # no via in pad
    return blk,vb
def inpad(q):
    cx,cy,a,c=(q[0]+q[2])/2,(q[1]+q[3])/2,max((q[2]-q[0])*.2,.08),max((q[3]-q[1])*.2,.08)
    return (abs(X-cx)<=a)&(abs(Yy-cy)<=c)
zones={"+5V":[Z5,Z5B],"VIN":[ZV],"VIN_F":[ZF]}
fail=[]
def route(n,w):
    pads=[(L,q) for L,nn,kd,q in obst if nn==n and kd=="r"]
    if len(pads)<2: return
    blk,vb=masks(n,w); groups=[]
    z=zones.get(n)
    zg=[]
    for L,q in pads:
        cx,cy=(q[0]+q[2])/2,(q[1]+q[3])/2
        g=[(l,)+tuple(c) for l in L for c in np.argwhere(inpad(q)).tolist()]
        if z and any(q_[0]<=cx<=q_[2] and q_[1]<=cy<=q_[3] for q_ in z): zg+=g
        else: groups.append(g)
    if zg: groups.insert(0,zg)
    if len(groups)<2: return
    pen=np.zeros((2,NX,NY))
    for zn,a in [(k_,v_) for k_,vs in zones.items() for v_ in vs]:
        if zn!=n: pen[0][(X>a[0])&(X<a[2])&(Yy>a[1])&(Yy<a[3])]=12
    pen[1]+=0.6
    tree=set(groups[0]); rest=groups[1:]
    while rest:
        goal={}
        for i,g in enumerate(rest):
            for c in g: goal[c]=i
        boxes=[(min(c[1] for c in g),max(c[1] for c in g),min(c[2] for c in g),max(c[2] for c in g)) for g in rest]
        def h(c): return min(math.hypot(max(a-c[1],c[1]-d,0),max(e-c[2],c[2]-f_,0)) for a,d,e,f_ in boxes)
        dst={c:0 for c in tree}; prev={}; pq=[(h(c),c) for c in tree]; heapq.heapify(pq); done=set(); end=None
        while pq:
            _,c=heapq.heappop(pq)
            if c in done: continue
            done.add(c)
            if c in goal: end=c; break
            l,x,y=c; g0=dst[c]
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
                xx,yy=x+dx,y+dy
                if not(0<=xx<NX and 0<=yy<NY) or blk[l,xx,yy]: continue
                turn=0
                if c in prev and prev[c][0]==l and (x-prev[c][1],y-prev[c][2])!=(dx,dy): turn=0.6
                v=g0+math.hypot(dx,dy)*(1+pen[l,xx,yy])+turn; m=(l,xx,yy)
                if v<dst.get(m,1e9): dst[m]=v; prev[m]=c; heapq.heappush(pq,(v+h(m),m))
            m=(1-l,x,y)
            if not vb[x,y] and not blk[1-l,x,y]:
                v=g0+25
                if v<dst.get(m,1e9): dst[m]=v; prev[m]=c; heapq.heappush(pq,(v+h(m),m))
        if end is None: fail.append((n,len(rest))); return
        path=[end]
        while path[-1] in prev: path.append(prev[path[-1]])
        path.reverse(); tree|=set(path); tree|=set(rest[goal[end]]); rest.pop(goal[end])
        i=0
        while i<len(path)-1:
            a=path[i]; c=path[i+1]
            if a[0]!=c[0]:
                v=pcbnew.PCB_VIA(b); v.SetPosition(V(a[1]*G,a[2]*G)); v.SetWidth(mm(VD)); v.SetDrill(mm(VH)); v.SetNet(net(n)); b.Add(v)
                obst.append(([0,1],n,"s",(a[1]*G,a[2]*G,a[1]*G,a[2]*G,VD))); i+=1; continue
            d=(c[1]-a[1],c[2]-a[2]); j=i+1
            while j<len(path)-1 and path[j+1][0]==a[0] and (path[j+1][1]-path[j][1],path[j+1][2]-path[j][2])==d: j+=1
            e=path[j]; t=pcbnew.PCB_TRACK(b); t.SetStart(V(a[1]*G,a[2]*G)); t.SetEnd(V(e[1]*G,e[2]*G)); t.SetWidth(mm(w)); t.SetLayer(FC if a[0]==0 else BC); t.SetNet(net(n)); b.Add(t)
            obst.append(([a[0]],n,"s",(a[1]*G,a[2]*G,e[1]*G,e[2]*G,w))); i=j
order=[("MISO",.25),("SS_A",.25),("PI_TXD",.25),("PI_RXD",.25),("PI_TX",.25),("VZERO",.8),("LED_5V",.25),("GATE",.25),("SS_B",.25),
 ("SCK",.25),("MOSI",.25),("IR1",.25),("IR2",.25),("IR3",.25),("IR4",.25),("IR5",.25),("+5V",.6),("PI_RX",.25),("LED_3V3",.25),("SERVO1",.25),("SERVO2",.25),("LED_DIN",.25),
 ("+3V3",.3),("SV1_SIG",.25),("SV2_SIG",.25),("IR1_SIG",.25),("IR2_SIG",.25),("IR3_SIG",.25),("IR4_SIG",.25),("IR5_SIG",.25)]
# PLACE: "NET:before" pairs, moves a net earlier when the router cannot fit it last
PLACE=os.environ.get("PLACE","IR5_SIG:+3V3")
for pr in PLACE.split():
    n_,bf=pr.split(":"); it=next(o for o in order if o[0]==n_); order.remove(it); order.insert(next(i for i,o in enumerate(order) if o[0]==bf),it)
# ---------- GND: a via beside each surface pad, then stitching ----------
blk,vb=masks("GND",.4)
def addvia(i,j):
    x,y=i*G,j*G; v=pcbnew.PCB_VIA(b); v.SetPosition(V(x,y)); v.SetWidth(mm(VD)); v.SetDrill(mm(VH)); v.SetNet(net("GND")); b.Add(v)
    obst.append(([0,1],"GND","s",(x,y,x,y,VD))); vb[(np.hypot(X-x,Yy-y)<0.9)]=True
keep=(X>14.2)&(X<25.8)&(Yy>22.6)&(Yy<28.1); vb|=keep
for L,nn,kd,q in list(obst):
    if nn=="GND" and kd=="r" and L==[0]:
        D=dist("r",q); ok=(~vb)&(D<3.2); c=np.argwhere(ok)
        c=sorted(map(tuple,c),key=lambda t:D[t])
        for i,j in c:
            cx,cy=min(max(i*G,q[0]+.2),q[2]-.2),min(max(j*G,q[1]+.2),q[3]-.2)
            n_=int(math.hypot(i*G-cx,j*G-cy)/.05)+1
            if all(not blk[0,int(round((cx+(i*G-cx)*s/n_)/G)),int(round((cy+(j*G-cy)*s/n_)/G))] for s in range(n_+1)):
                addvia(i,j); t=pcbnew.PCB_TRACK(b); t.SetStart(V(cx,cy)); t.SetEnd(V(i*G,j*G)); t.SetWidth(mm(.4)); t.SetLayer(FC); t.SetNet(net("GND")); b.Add(t)
                obst.append(([0],"GND","s",(cx,cy,i*G,j*G,.4))); break
        else: fail.append(("GND via",q))
for n,w in order: route(n,w)
blk,vb=masks("GND",.4); vb|=keep
for a in np.arange(1.5,39,3.5):
    for c in np.arange(1.5,38,3.5):
        i,j=int(round(a/G)),int(round(c/G))
        inz=any(z[0]-.5<a<z[2]+.5 and z[1]-.5<c<z[3]+.5 for zs in zones.values() for z in zs)
        if not vb[i,j] and not inz: addvia(i,j)
# ---------- silkscreen ----------
def text(s,x,y,layer=pcbnew.F_SilkS,h=0.8,rot=0,just=0):
    t=pcbnew.PCB_TEXT(b); t.SetText(s); t.SetPosition(V(x,y)); t.SetLayer(layer); t.SetTextSize(pcbnew.VECTOR2I(mm(h),mm(h))); t.SetTextThickness(mm(h*.15)); t.SetTextAngleDegrees(rot)
    t.SetHorizJustify({-1:pcbnew.GR_TEXT_H_ALIGN_LEFT,0:pcbnew.GR_TEXT_H_ALIGN_CENTER,1:pcbnew.GR_TEXT_H_ALIGN_RIGHT}[just])
    if layer==pcbnew.B_SilkS: t.SetMirrored(True)
    b.Add(t)
BS=pcbnew.B_SilkS
RD=["SCK","MISO","MOSI","SS","VCC","GND"]
for ref,ls_ in {"J3":RD,"J4":RD,"J5":["TXD","RXD","GND"],"J6":["DIN","GND","5V"]}.items():
    x,y=PARTS[ref][3:5]; left=x<20
    for i,t_ in enumerate(ls_):
        yy=y+2.54*i
        text(t_,x+(1.4 if left else -1.4),yy,BS,0.9,0,1 if left else -1)
        if ref!="J6" or i==0: text(t_,x+(1.5 if left else -1.5),yy,h=0.8,just=-1 if left else 1)
for ref,nm,v in (("J7","SV1","5V"),("J8","SV2","5V"),("J10","IR1","3V3"),("J11","IR2","3V3"),("J12","IR3","3V3"),("J13","IR4","3V3"),("J14","IR5","3V3")):
    x,y=PARTS[ref][3:5]
    for l_ in (BS,pcbnew.F_SilkS): text(nm,x,y-1.97,l_,0.75)
    text(v,x,y+7.5,h=0.8); text(v,x,y+7.5,BS,0.8)
text("S",4.4,37.9,h=0.8); text("V",4.4,40.44,h=0.8); text("G",4.4,42.98,h=0.8)
text("S",4.4,37.9,BS,0.8); text("V",4.4,40.44,BS,0.8); text("G",4.4,42.98,BS,0.8)
text("GND",28.8,38.4,BS,0.9); text("+5V IN",33.4,38.4,BS,0.9)
text("READER A",8.6,17.3,BS,1.0,90); text("READER B",31.4,17.3,BS,1.0,90); text("LED",8.4,28.6,BS,1.0); text("PI",33,25.2,BS,1.0)
text("KITT NODE v3",20,9,BS,1.2); text("BOS-1 / TURNOUT",20,11.2,BS,0.9); text("5 V ONLY",20,13.2,BS,1.0); text("USB END",20,2.2,BS,0.9)
text("USB END",20,2.0,h=0.9)
text("A",2.6,8.5,h=1.0); text("B",37.4,8.5,h=1.0); text("LED",6.4,25.6,h=0.9); text("PI",34.8,25.4,h=0.8)
text("GND",28.9,35.9,h=0.8); text("+5V",33.6,35.9,h=0.8)
b.BuildListOfNets(); b.BuildConnectivity(); b.SetFileName(OUT); pcbnew.SaveBoard(OUT,b); b=pcbnew.LoadBoard(OUT); pcbnew.ZONE_FILLER(b).Fill(b.Zones())
b.SetFileName(OUT); pcbnew.SaveBoard(OUT,b)
print("failed:",fail); print("tracks",len(b.GetTracks()))
