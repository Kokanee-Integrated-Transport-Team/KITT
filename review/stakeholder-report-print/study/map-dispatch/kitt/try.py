import sys,time,json
sys.path[:0]=['C:/Users/Matthew/Ron/KITT-dispatcher']
from tests.unit import traffic_sim as ts
from services.pi_services import traffic_planner as tp
dirs=sys.argv[1]; seed=int(sys.argv[2]); T=float(sys.argv[3]); orders=sys.argv[4] if len(sys.argv)>4 else ''; opt=json.loads(sys.argv[5]) if len(sys.argv)>5 else {}
tr,si,of=ts.planned(opt.get('config','bd')); D=dict(zip(ts.FULL,[c=='>' for c in dirs]))
S=tp.Settings(mode=opt.get('mode',tp.PICKS_ROUTES),both_ways=opt.get('both',True),beam=opt.get('beam',14),depth=opt.get('depth',11))
R=ts.Railway(tr,si,of,ts.cars(tr,D,seed,opt.get('turn',()),opt.get('err',{}),opt.get('lines',{}),None if opt.get('gate') else si),S,seed,opt.get('miss',0),opt.get('slow',0),opt.get('gate') and type('G',(tp.Permission,),{'ask':lambda s,n,a,b:tp.Answer(True,'',next(r.needs for r in tp.rw.Topology(si).routes(a[0],tr.leaving(a)) if r.block==b[0]))})())
a=time.time(); lim=opt.get('lim',85); N=0
for h in opt.get('hand',[]): R.cars[h[0]].hand_until=h[1]
while R.now<T and time.time()-a<lim and not R.unsafe:
    for k,o in enumerate(orders):
        if R.now==60+k*opt.get('every',0): N+=1; R.order(N,o)
    R.step()
    if R.still>400: print('STILL',[(c.name,c.path,c.v,R.last.advice[c.name].reason,[(x.step,x.rank,x.granted) for x in R.last.queue[c.name]][:4]) for c in R.cars],R.last.valid); break
print(dirs,seed,'t %d'%R.now,'plans',R.last.plans,'fail',R.last.failures,'refused',R.refusals,'still %d'%R.longest_still,'unsafe',R.unsafe[:2],'delivered',{k:round(v/60,1) for k,v in R.delivered.items()},'left',len(R.orders),'laps',[c.laps for c in R.cars],'m/h',[round(c.run/36.1/R.now*3600) for c in R.cars],'longest',[round(c.longest) for c in R.cars],'opp %d%%'%(100*R.opposed/R.now),'2+2 %d%%'%(100*R.two/R.now),'turns',R.turns,'%.0f s'%(time.time()-a))
if opt.get('say'): print('\n'.join(R.notices[:opt['say']]))
