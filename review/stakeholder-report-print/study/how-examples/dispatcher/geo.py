import re, math
P={'N1':'M608 296 H725','L1':'M725 296 Q760.5 296 760.5 262','L2':'M796 296 Q760.5 296 760.5 262','L3':'M725 296 H796','N2':'M891.4 264 Q891.4 296 862 296 H796','WW':'M760.5 262 V167.6 Q760.5 147.5 780.6 147.5 H790','WA':'M790 147.5 H804','WT':'M804 147.5 H868','WQ':'M804 147.5 C814 147.5 813 161.5 823 161.5 H849 C859 161.5 858 147.5 868 147.5','WX':'M868 147.5 H871 Q891.4 147.5 891.4 167.6 V178','WE':'M891.4 178 V264','E1':'M891.4 264 V330','CM':'M891.4 330 V384','CR':'M891.4 330 C891.4 340 871 343 871 353 V361 C871 371 891.4 374 891.4 384','E2':'M891.4 384 V386','NW':'M891.4 386 V440','NL':'M891.4 386 C891.4 396 871 399 871 409 V417 C871 427 891.4 430 891.4 440','S1':'M891.4 440 V450 Q891.4 469.8 871 469.8 H586','WLOW':'M586 469.8 Q568 469.8 568 452 V446','WC':'M568 446 V358','WB':'M568 446 C568 436 548 433 548 423 V381 C548 371 568 368 568 358','WJ':'M568 358 V352','WTOP':'M568 352 V336 Q568 296 608 296','WYE':'M528 296 Q568 296 568 336 V352','ARRS':'M586 469.8 H566 Q546 469.8 546 490 V501 Q546 527 522 527 Q496.5 527 496.5 501 V414.8 Q496.5 386.2 468 386.2 H452','SM':'M452 386.2 H180','SS':'M452 386.2 L429 368 H203 L180 386.2','UT':'M180 386.2 H176.4 A45 45 0 0 1 176.4 296 H180','NM':'M180 296 H463','NS':'M180 296 L203 314 H440 L463 296','NB':'M463 296 H528','NA':'M528 296 H608'}
def flat(d):
    t=re.findall(r'[MHVQCLA]|-?[\d.]+',d); i=0; o=[]; x=y=0; c=''
    f=lambda: float(t[i])
    while i<len(t):
        if t[i].isalpha(): c=t[i]; i+=1
        n={'M':2,'H':1,'V':1,'Q':4,'C':6,'L':2,'A':7}[c]; a=[float(v) for v in t[i:i+n]]; i+=n
        if c in 'ML': 
            if c=='L': o+=[(x+(a[0]-x)*k/40,y+(a[1]-y)*k/40) for k in range(1,41)]
            x,y=a; o+=[] if c=='L' else [(x,y)]
        elif c=='H': o+=[(x+(a[0]-x)*k/60,y) for k in range(1,61)]; x=a[0]
        elif c=='V': o+=[(x,y+(a[0]-y)*k/60) for k in range(1,61)]; y=a[0]
        elif c=='Q':
            for k in range(1,41):
                s=k/40; o.append(((1-s)**2*x+2*s*(1-s)*a[0]+s*s*a[2],(1-s)**2*y+2*s*(1-s)*a[1]+s*s*a[3]))
            x,y=a[2:]
        elif c=='C':
            for k in range(1,41):
                s=k/40; o.append(tuple((1-s)**3*p+3*s*(1-s)**2*q+3*s*s*(1-s)*r+s**3*w for p,q,r,w in ((x,a[0],a[2],a[4]),(y,a[1],a[3],a[5]))))
            x,y=a[4:]
        elif c=='A':
            cx,cy=x,(y+a[6])/2; R=(y-a[6])/2
            for k in range(1,81):
                w=math.pi/2+math.pi*k/80; o.append((cx+45*math.cos(w),cy+R*math.sin(w)))
            x,y=a[5:]
    return o
PT={k:flat(v) for k,v in P.items()}
def at(s,d):
    """Point d units into section s."""
    p=PT[s]; a=0
    for q,r in zip(p,p[1:]):
        l=math.dist(q,r)
        if a+l>=d and l: k=(d-a)/l; return (q[0]+(r[0]-q[0])*k,q[1]+(r[1]-q[1])*k)
        a+=l
    return p[-1]
def length(s): return sum(math.dist(q,r) for q,r in zip(PT[s],PT[s][1:]))
