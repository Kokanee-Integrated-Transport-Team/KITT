"""sizes.py: paper sums for 1 to 6 beer cars. m and in. True lengths: locomotive 0.241 m, beer car 0.200 m (records, 53 ft type; the 60 ft type is 0.225 m). The map draws trains 16 % longer."""
import math,json
LO,CA=.241,.200; inch=lambda m:round(m/.0254)
CLEAR={'A':1.16,'B':2.05,'C':1.22,'Creston':1.22,'Nelson':1.22,'lounge loop':1.82,'D':6.32}   # between the turnouts, from the map (sim/fits.js)
print('cars | train true (map) | track used at one lift, both ways | rule of the map: clear length needed | dead rails A (2.00 for one car) and clear length for them | dead rails B (2.20) | arms from the lift')
R=[]
for n in range(1,7):
    L=LO+n*CA; reach=LO+CA/2+(n-1)*CA; need=L*1.16+13/36.1; dead=2.00+.4*(n-1); clear=dead+.74; arm=.45+CA*(n-1)
    r=dict(n=n,L=L,Lmap=L*1.16,use=2*reach,reach=reach,need=need,deadA=dead,clearA=clear,deadB=2.2+.4*(n-1),arm=arm); R.append(r)
    print(f"{n} | {L:.2f} m ({inch(L)} in), map {L*1.16:.2f} | {2*reach:.2f} m ({inch(2*reach)}), {reach:.2f} each side | {need:.2f} m ({inch(need)}) | {dead:.2f}, {clear:.2f} m ({inch(clear)}) | {2.2+.4*(n-1):.2f} | {arm:.2f} m ({inch(arm)})")
print('\nmissing length by the rule of the map (0 = fits):'); print('cars',list(CLEAR))
for r in R: print(r['n'],[round(max(0,r['need']-v),2) for v in CLEAR.values()])
print('\nmissing at A for dead rails, wall room 1.97 m straight between hatch and corner:',[round(r['clearA']-1.16,2) for r in R])
print('lift A to hatch 1.00 m, to the corner curve 0.97 m; reach on one side',[round(r['reach'],2) for r in R])
print('B: 1.16 m south to the turnout, 0.94 m north to the corner')
print('\ncan temperature, 355 mL, 4 C at the start: room 22 C h=10, room 24 C h=14 (model of lift-design/waiting_model.py)')
a=math.pi*.066*.123+2*math.pi*.033**2; C=.355*4190+15; T=lambda m,h,q:q-(q-4)*math.exp(-h*a/C*60*m)
for m in (5,10,15,20,25,30,40): print(m,'min',round(T(m,10,22),1),round(T(m,14,24),1))
q=24*C*18/1000; print('\ncool 24 cans from 22 to 4 C: %.0f kJ, %.1f h at 50 W net, %.1f h at 30 W'%(q,q/50/3.6,q/30/3.6))
print('24 cans one after the other through one loading lift (57 s): %.0f min; through one wall lift (96 s): %.0f min'%(24*57/60,24*96.4/60))
