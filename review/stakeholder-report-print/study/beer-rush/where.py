"""where.py: 24 mixed: where the time goes per beer (min), how busy the lifts are, last can in a hand, age of the cans, laps"""
from final import *
G=groups(load('runs/c3.jsonl'))
for to in ('mix','b'):
  for t in (2,3):
    for m in ('real','dump','both'):
      for c in range(1,7):
        g=G.get(('P3 T%d C%d %s'%(t,c,m),'burst24',to))
        if not g: continue
        s=summ(g); last=[max(x[10] for x in r['b'])/60 for r in g]
        A=S.mean(sum(r['t'][k]['ld']+r['t'][k]['lw'] for k in r['t'] if k[0]=='b')/60/max(x[10] for x in r['b'])*60 for r in g)   # trains at the lifts (loading and waiting for a lift), share of the time until the last beer
        tr=[sum(r['t'][k][q] for r in g for k in r['t'] if k[0]=='b')/sum(max(x[10] for x in r['b'])*t for r in g)*100 for q in ('dr','ld','un','lw','st','idle')]
        age=[(x[1]-x[3])/60 for r in g for x in r['b'] if x[3]>0]; hd=S.mean(hand(r) for r in g)
        print('%s T%d %-4s C%d last %4.1f hand %4.1f | per beer: before a train %4.1f, stand %.1f load %.1f unload %.1f lift %.1f drive %.1f | trains %% drive %d load %d unload %d lift %d stand %d idle %d | can on train mean %.1f max %.1f min, %.0f C | trips %.1f laps/h %.1f'%(to,t,m,c,S.mean(last),hd,s['wtrain'],s['stand'],s['load'],s['unload'],s['lift'],s['drive'],*tr,S.mean(age),max(age),warm(max(age)+1),24/s['ltrip'] if s['ltrip'] else 0,s['laps']))
