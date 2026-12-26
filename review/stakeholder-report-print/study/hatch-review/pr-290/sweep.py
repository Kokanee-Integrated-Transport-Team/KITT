# Own check of the swept width at both hatches. mm. Plan view: s = distance along the straight track from the
# turnout toe, x = sideways towards the diverging side. Cars are rigid, both truck centres on the path.
import math
def path(R,PI=120,L=258,a=12.0,straight=False,turnout=True):
    pts=[];ds=1.0
    if straight: return [(i*ds-700,0.0) for i in range(2200)]
    pts=[(-700+i*ds,0.0) for i in range(700)]
    th=0;s=0;x=0
    if turnout:                       # curve inside the turnout, PI at 120 from the toe, 12 degrees, 258 long
        T=PI; r=T/math.tan(math.radians(a/2)); n=int(r*math.radians(a)); 
        for i in range(n): th+=ds/r; s+=ds*math.cos(th); x+=ds*math.sin(th); pts.append((s,x))
        while s<L: s+=ds*math.cos(th); x+=ds*math.sin(th); pts.append((s,x))
    while th<math.radians(89) : th+=ds/R; s+=ds*math.cos(th); x+=ds*math.sin(th); pts.append((s,x))
    for i in range(400): s+=ds*math.cos(th); x+=ds*math.sin(th); pts.append((s,x))
    return pts
CARS={'85 ft car':(298,208,[(298,37)]),'SD40-2':(230,152,[(230,37)]),'60 ft box car':(232,162,[(232,37)]),
 'can car 53 ft':(200,140,[(200,35),(122,66)]),'can car 60 ft':(215,155,[(215,35),(122,66)])}
def sweep(pts,car,planes):
    B,tc,boxes=CARS[car];out={p:[1e9,-1e9] for p in planes};n=len(pts)
    for i in range(0,n-int(tc)-5,3):
        ax,ay=pts[i]
        j=i+int(tc)-2
        while j<n-1 and math.hypot(pts[j][0]-ax,pts[j][1]-ay)<tc: j+=1
        bx,by=pts[j]; d=math.hypot(bx-ax,by-ay); ux,uy=(bx-ax)/d,(by-ay)/d; cx,cy=(ax+bx)/2,(ay+by)/2
        for l,w in boxes:
            c=[(cx+sx*l/2*ux-sy*w/2*uy, cy+sx*l/2*uy+sy*w/2*ux) for sx,sy in((1,1),(1,-1),(-1,-1),(-1,1))]
            for p in planes:
                for k in range(4):
                    (s1,x1),(s2,x2)=c[k],c[(k+1)%4]
                    if (s1-p)*(s2-p)<=0 and s1!=s2:
                        x=x1+(x2-x1)*(p-s1)/(s2-s1); out[p][0]=min(out[p][0],x); out[p][1]=max(out[p][1],x)
    return out
def at(pts,p):
    for a,b in zip(pts,pts[1:]):
        if a[0]<=p<b[0]: return a[1]+(b[1]-a[1])*(p-a[0])/(b[0]-a[0]), math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
    return None
if __name__=='__main__':
    for toe in (538,368):
        c=toe; names={'frame outer':c-98.75,'panel':c-78.75,'room face':c-58.75,'other face':c+58.75,'trim outer':c+78.75}
        for R in (559,700,813,914,1007):
            P=path(R); print('\nHATCH 2 toe',toe,'before wall centre, curve R',R)
            print('  centre line x, angle:',{k:(round(at(P,v)[0]),round(at(P,v)[1])) if at(P,v) else None for k,v in names.items()})
            for car in ('85 ft car','can car 53 ft','60 ft box car'):
                o=sweep(P,car,list(names.values())); print('  ',car.ljust(14),{k:[round(q) for q in o[v]] for k,v in names.items()})
    print('\nHATCH 1, curve on the lounge side starting at distance g from the far face; plain curve')
    for R,g in ((559,483),(813,229),(914,128)):   # tangent point moves back as the corner widens
        P=path(R,turnout=False); names={'other face':-g,'room face':-g-117.5,'panel':-g-137.5}
        for car in ('85 ft car','can car 53 ft'):
            o=sweep(P,car,list(names.values())); print(R,g,car,{k:[round(q,1) for q in o[v]] for k,v in names.items()})
    print('\nHATCH 1, bypass toe 49 (map) from the room face')
    P=path(559); names={'room face':-49,'panel':-29,'other face':-166.5}
    for car in ('85 ft car','can car 53 ft'):
        o=sweep(P,car,list(names.values())); print(car,{k:[round(q,1) for q in o[v]] for k,v in names.items()})
