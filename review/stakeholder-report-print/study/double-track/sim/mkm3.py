"""mkm3.py: writes sim/m3.js = the harness driver ../m3.js plus observation only (nothing it adds changes a train).
Added per run:
  r.mz.hold[t]  = number of times long train t stood still 3 s or more (any cause: signal, block, planner)
  r.mz.hs[t]    = seconds long train t stood still in those stops
  r.mz.rv[t]    = times train t changed its running direction on the spot (backing up or reversing; page endFor)
  r.mz.ev       = passes on the kitchen east and south stretch, per beer train and long train pair and kind:
                  met (opposite directions), bo (beer train overtook a moving long train), bs (beer train passed a
                  standing long train), lo (long train overtook a moving beer train), ls (long train passed a standing beer train)
  r.mz.side[t]  = seconds train t had its middle on the stretch, as [on the track A side (side offset below -4.5 map units),
                  on track B's line (offset -4.5 to 4.5), inside it (above 4.5)]; track A lies at -9, the Creston and Nelson sidings at about +11
  r.mz.ks[t]    = times the middle of train t passed the kitchen south side at stretch point 260 (map x about 731), on any track,
                  either direction: one per lap of any route that runs along the kitchen south side
The stretch = the line of track B in the double track model (variants.py S2L, K1 to TS), sampled every 1 map unit.
A pass = the middles of a beer train and a long train change order along that line while both are within 25 map units
of it and their side offsets differ by more than 4.5 map units (half the 9 unit track spacing), so they are on different tracks.
Run: python mkm3.py   (reads ../m3.js and ../variants.py, writes m3.js beside this file)"""
import io, os, re, json, math
D = os.path.dirname(os.path.abspath(__file__))
src = io.open(os.path.join(D, '..', 'm3.js'), encoding='utf-8').read()
S2L = re.search(r"S2L='([^']+)'", io.open(os.path.join(D, '..', 'variants.py'), encoding='utf-8').read()).group(1)
assert S2L == 'M891.4 335.4 C891.4 347 882.4 343 882.4 355 V438.8 A22 22 0 0 1 860.4 460.8 H602 C594 460.8 592 469.8 586 469.8', S2L

def bez(p0, p1, p2, p3, n=60):
    return [tuple((1-u)**3*p0[k] + 3*(1-u)**2*u*p1[k] + 3*(1-u)*u*u*p2[k] + u**3*p3[k] for k in (0, 1)) for u in [i/n for i in range(n+1)]]
pts = []
pts += bez((891.4, 335.4), (891.4, 347), (882.4, 343), (882.4, 355))
pts += [(882.4, y) for y in [355 + (438.8-355)*i/80 for i in range(1, 81)]]
# arc radius 22 from (882.4,438.8) to (860.4,460.8), sweep 1: centre (860.4,438.8)
pts += [(860.4 + 22*math.cos(a), 438.8 + 22*math.sin(a)) for a in [math.pi/2*i/30 for i in range(1, 31)]]
pts += [(x, 460.8) for x in [860.4 - (860.4-602)*i/250 for i in range(1, 251)]]
pts += bez((602, 460.8), (594, 460.8), (592, 469.8), (586, 469.8))[1:]
# resample every 1 unit
out = [pts[0]]; acc = 0.0
for a, b in zip(pts, pts[1:]):
    d = math.dist(a, b)
    if d == 0: continue
    acc += d
    while acc >= 1.0:
        acc -= 1.0; f = 1 - acc/d
        out.append((a[0] + (b[0]-a[0])*f, a[1] + (b[1]-a[1])*f))
P = [[round(x, 2), round(y, 2)] for x, y in out]

M = r'''const MP=%s,MZ={hold:{},hs:{},rv:{},ev:{},side:{},ks:{}},MC={},MS={},MPV={},MKS={};
const mproj=p=>{let bi=0,bd=1e9;for(let i=0;i<MP.length;i++){const dx=p[0]-MP[i][0],dy=p[1]-MP[i][1],d=dx*dx+dy*dy;if(d<bd){bd=d;bi=i}}if(bi===0||bi===MP.length-1)return null;const a=MP[bi-1],b=MP[bi+1],tx=b[0]-a[0],ty=b[1]-a[1],tl=Math.hypot(tx,ty),lat=(tx*(p[1]-MP[bi][1])-ty*(p[0]-MP[bi][0]))/tl;return Math.abs(lat)<25?{s:bi,lat}:null};
const meas=()=>{const T_=on(),pos={};for(const t of T_){const lg=LG(t);if(MS[t.id]===undefined)MS[t.id]=t.rev;if(t.rev!==MS[t.id]){MZ.rv[t.id]=(MZ.rv[t.id]||0)+1;MS[t.id]=t.rev}
  if(lg){if(!(t._m>0)){MC[t.id]=(MC[t.id]||0)+Q;if(MC[t.id]>=3&&MC[t.id]-Q<3)MZ.hold[t.id]=(MZ.hold[t.id]||0)+1}else{if((MC[t.id]||0)>=3)MZ.hs[t.id]=Math.round(((MZ.hs[t.id]||0)+MC[t.id])*100)/100;MC[t.id]=0}}
  let p=null;try{p=mproj(K.spot(t,K.headAt(t)-t.L/2))}catch(e){p=null}pos[t.id]=p;if(p){const sd=MZ.side[t.id]||(MZ.side[t.id]=[0,0,0]),j=p.lat<-4.5?0:p.lat>4.5?2:1;sd[j]=Math.round((sd[j]+Q)*100)/100}const s0=MKS[t.id];if(p&&s0!=null&&((s0<260&&p.s>=260)||(s0>=260&&p.s<260)))MZ.ks[t.id]=(MZ.ks[t.id]||0)+1;MKS[t.id]=p?p.s:null}
 for(const b of T_)if(!LG(b))for(const l of T_)if(LG(l)){const k=b.id+'~'+l.id,pb=pos[b.id],pl=pos[l.id],ok=pb&&pl&&Math.abs(pb.lat-pl.lat)>4.5,pv=MPV[k];
  if(ok&&pv&&pv.ok){const d0=pv.sb-pv.sl,d1=pb.s-pl.s;if(d0!==0&&d1!==0&&(d0>0)!==(d1>0)){const vb=pb.s-pv.sb,vl=pl.s-pv.sl,mb=Math.abs(vb)>0,ml=Math.abs(vl)>0;let kd;if(mb&&ml)kd=(vb>0)!==(vl>0)?'met':Math.abs(vb)>Math.abs(vl)?'bo':'lo';else kd=mb?'bs':ml?'ls':'jump';MZ.ev[k+':'+kd]=(MZ.ev[k+':'+kd]||0)+1}}
  MPV[k]=ok?{ok:1,sb:pb.s,sl:pl.s}:{ok:0}}};
''' % json.dumps(P, separators=(',', ':'))

# insert the measuring code inside run(), before step is defined; call it at the end of every step; flush and report at the end
a = "const step=()=>{"
assert src.count(a) == 1
src2 = src.replace(a, M + a)
b = "quiet=any?0:quiet+Q;T+=Q};"
assert src2.count(b) == 1
src2 = src2.replace(b, "quiet=any?0:quiet+Q;T+=Q;meas()};")
c = "r.T=Math.round(T);r.laps=lap;r.dist={};"
assert src2.count(c) == 1
src2 = src2.replace(c, "for(const id in MC)if(MC[id]>=3)MZ.hs[id]=Math.round(((MZ.hs[id]||0)+MC[id])*100)/100;r.mz=MZ;" + c)
src2 = "// SIM COPY (study/double-track/sim): ../m3.js plus observation only, made by mkm3.py. Adds r.mz (see mkm3.py).\n" + src2
io.open(os.path.join(D, 'm3.js'), 'w', encoding='utf-8', newline='').write(src2)
print('m3.js written,', len(P), 'points on the stretch,', round(len(P)/36.1, 2), 'm')
