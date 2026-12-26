"""shortlist.py: writes shortlist.json (short list per phase and service, prices from costs.json, results of the final lists) and prints it. Changes in seconds are against the layout as drawn on the same starts, 95 % range"""
from paired import *
import json,os
SL={1:{'b':['1T A>B -WQ +0 page can:all same','1T A>B -0 +0 page can:no same','1T A>B -0 +0 page can:no opp','1T A>B -0 +0 page can:all opp']},
2:{'b':['2T A>B -0 +0 page can:no','2T A>B -WQ,WB +0 page can:all','2T A>B -WB +0 next can:all','2T A>B -WB +S2 next can:all','2T both>B -0 +0 next can:all','2T both>B -WB +S2 next can:all'],
 'bc':['2T A>BC -0 +0 page can:no','2T A>BC -WQ +0 page can:all','2T A>BC -0 +S2 next can:all','2T both>BC -WQ,CR +0 page can:all','2T both>BC -0 +S2 next can:all'],
 'bn':['2T A>BN -0 +0 page can:no','2T A>BN -WQ,WB,NL +0 page can:all','2T A>BN -WB,NL +S2 next can:all','2T Creston>BN -WB +S2 next can:all','2T both>BN -WB,NL +S2 next can:all'],
 'bcn':['2T A>BCN -0 +0 page can:no','2T A>BCN -WQ,NL +0 page can:all','2T Creston>BCN -WQ,CR,NL +S2 page can:all','2T both>BCN -NL +S2 next can:all']},
3:{'bd':['2T A>BD -0 +0 rest can:D','2T A>BD -WB,SS +0 next can:all','2T A>BD -WB +0 rest can:all','2T A>BD -WB +0 next can:all','2T AA>BD -WB +0 next can:all','2T both>BD -WB +0 next can:all','3T A>BD -WB +0 next can:all','3T both>BD -WB +0 next can:all','3T both>BD -WB +S2 next can:all'],
 'bcd':['2T A>BCD -0 +0 rest can:D','2T A>BCD -SS +0 rest can:all','2T A>BCD -0 +0 rest can:all','2T A>BCD -0 +0 next can:all','2T both>BCD -0 +0 next can:all','3T A>BCD -0 +0 next can:all','3T both>BCD -0 +0 next can:all','3T both>BCD -0 +S2 next can:all'],
 'bdn':['2T A>BDN -0 +0 rest can:D','2T A>BDN -WB +0 next can:all','2T Creston>BDN -WQ,WB +0 next can:all','2T Creston>BDN -WB +0 next can:all','2T both>BDN -WB +0 next can:all','3T A>BDN -WB +0 next can:all','3T Creston>BDN -WB +0 next can:all','3T both>BDN -WB +0 next can:all','3T both>BDN -WB +S2 next can:all'],
 'bcdn':['2T A>BCDN -0 +0 rest can:D','2T A>BCDN -0 +0 rest can:all','2T Creston>BCDN -WQ +0 next can:all','2T Creston>BCDN -WQ +TB next can:all','2T both>BCDN -0 +0 next can:all','3T A>BCDN -0 +0 next can:all','3T both>BCDN -0 +0 next can:all','3T both>BCDN -0 +S2 next can:all']}}
DR={1:'P1 1T A>B -0 +0 page can:no same',2:'P2 2T A>%s -0 +0 page can:no',3:'P3 2T A>%s -0 +0 rest can:D'}
out=[]
def ld(fs): return load(','.join(f for f in fs if os.path.exists(f'runs/{f}.jsonl')))
L={(p,s):ld([f'f{p}{x}'] + ([f'f3t{x}'] if p==3 else [])) for p in(1,2,3) for s,x in((30,''),(45,'_45'))}
for p in SL:
    for act,N in SL[p].items():
        dr=DR[p] if p==1 else DR[p]%act.upper()
        for n in N:
            n=f'P{p} '+n; d=BY[n]; o=dict(design=n,setup=setup(d),price_total=price(d),to_spend=price(d,'to_spend'),against_drawn=[a-b for a,b in zip(price(d),price(BY[dr]))],drawn=n==dr); t=''
            for s in(30,45):
                G=L[p,s]
                if n not in G: continue
                X=runs({k:G[k] for k in(n,dr)}); q=[(X[n][x],X[dr][x]) for x in X[n] if x in X[dr]]; z=stat(G[n]); c=[]
                for i in(0,1):
                    D=[60*(a[i]-b[i]) for a,b in q]; c.append((round(S.mean(D)),round(1.96*S.stdev(D)/math.sqrt(len(D)))))
                o[f'load{s}']=dict(one=round(z['one'],2),four=round(z['four'],2),last_of_four=round(z['last'],1),worst=round(z['worst'],1),not_held_pct=round(z['free']),laps=[round(x,1) for x in z['laps']],scale_km_h=[round(x,1) for x in z['km']],change_one_s=c[0],change_four_s=c[1],starts=len(q),undelivered=z['undel'],bad=z['bad'],runs=z['runs'])
                t+=f" | {s}s {z['one']:.2f} {z['four']:.2f} L{z['last']:.1f} W{z['worst']:.1f} f{z['free']:.0f} d {c[0][0]:+d}~{c[0][1]} {c[1][0]:+d}~{c[1][1]} n{len(q)} laps {z['laps'][0]:.1f}/{z['laps'][1]:.1f} u{z['undel']} b{z['bad']}"
            out.append(o); print(f"{n:42s} ${price(d)[1]} {o['against_drawn'][1]:+d}{t}")
json.dump(out,open('shortlist.json','w'),indent=1)
