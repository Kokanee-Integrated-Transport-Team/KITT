import json,sys,collections as C
g=C.OrderedDict()
for l in open(sys.argv[1]): r=json.loads(l); g.setdefault(r['case'].split('#')[-1],[]).append(r)
for n,R in g.items():
    h=sum(r['T'] for r in R)/3600; S=[100*r.get('shut',0)/max(1,r['T']) for r in R]
    print('%-8s still %4d runs %d closed %.1f %% of the time -> B %.1f, B and D half and half %.1f | laps/h %.2f %.2f m/h %.0f %.0f two+two %.0f%% maxstand %d dead %d'%(n,max(r.get('still',0) for r in R),len(R),sum(S)/len(S),100-sum(S)/len(S),100-sum(S)/len(S)/2,*[sum(r['laps'].get(t,0) for r in R)/h for t in('fr','pa')],*[sum(r['dist'].get(t,0) for r in R)/h for t in('fr','pa')],100*sum(r['two'] for r in R)/3600/h,max(max(r['maxst'].get('fr',0),r['maxst'].get('pa',0)) for r in R),sum(bool(r['dead']) for r in R)))
