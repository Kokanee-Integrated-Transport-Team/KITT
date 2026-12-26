"""costs.py: what each option costs, CAD, middle (low to high). From layout-study/cost-book; (E) = estimated here, nothing looked up."""
CAR=(53,54,57)      # flat car 51.47 known + cradle 1 (E) + tag 0.56 known + vane under the car (E)
LOCO=(281,346,422)  # locomotive with sound and decoder, cost-book (E), + tag
STOP=(20,40,80)     # per lift place from 2 cars on: one more beam, arms further out with longer cables, longer dead rails with one more feeder (E)
SID={3:(4,6,10),4:(150,250,500),5:(150,250,500),6:(150,250,500)}  # siding A longer: 30 $/m of track and shelf (cost-book); from 4 cars on also a wider wall opening and hatch panel (E). No new turnout
FASTW=(65,110,180)  # belt drive for one wall lift in place of the screw, 30 s round trip, plus longer tray (E, belt parts of the loading lift in the cost book)
RACK=(80,140,250)   # rack of 6 cans beside the track at A with gate and two beams (E)
S=lambda *a:tuple(sum(x) for x in zip(*a)); K=lambda k,a:tuple(k*x for x in a); f=lambda a:'$%d ($%d to $%d)'%(a[1],a[0],a[2])
print('trains, cars | cars and locomotives beyond today (2 trains, 1 car; third locomotive) | stop places A, B, D | siding A | sum | with 2 faster wall lifts | with the rack at A too')
for t in (1,2,3):
    for n in range(1,7):
        a=K(t*n-min(t,2),CAR)
        if t==3: a=S(a,LOCO)
        b=K(3 if t>1 else 2,STOP) if n>1 else (0,0,0); c=SID.get(n,(0,0,0)); s=S(a,b,c); w=S(s,K(2 if t>1 else 1,FASTW)); print(t,n,'|',f(a),'|',f(b),'|',f(c),'|',f(s),'|',f(w),'|',f(S(w,RACK)))
print('second loading place at Creston: $3,570 ($2,140 to $5,950) and siding $880 ($670 to $1,150), cost-book; one more wall lift, machine only: $361 ($279 to $510)')
