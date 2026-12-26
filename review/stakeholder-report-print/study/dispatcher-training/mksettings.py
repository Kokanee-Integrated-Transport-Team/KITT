# makes settings.json (for the tuner) and settings.md (to read). group | name | today | low | high | step kind | meaning
import json,re,io
T=r'''
How far ahead|H|600|300|1200|num|Plans look this many seconds ahead
How far ahead|every|20000|5000|40000|num|A new plan is made at least this often, in ms, also when nothing has changed
How far ahead|mingap|1500|400|5000|num|Shortest time between two plans, in ms
How many plans|beam|14|8|60|int|Plans kept side by side while nothing is on order
How many plans|beamo|120|30|600|int|Plans kept side by side while a beer is on order
How many plans|depth|11|8|20|int|Longest chain of movements in a plan
How many plans|work|15000|5000|200000|log|Search ends after this many tried movements, once a plan is found
How many plans|wide|4|1|10|int|How much wider the second search is, when the first finds no way or a later delivery
How many plans|vw|0|0|8|int|Second, wider search also while trains are compared for an order (0 = off)
How many plans|cg|9|5|20|int|Movements looked at per step for a train with an order
How many plans|cl|7|4|14|int|The same for a train without an order
How many plans|det|60|20|300|num|Longest detour, in seconds, that is still looked at for a beer
How many plans|gik|0|0|1|flag|CORRECTION from map-next: a step counts as seen before only if as many goals are done. 1 = correction on
How many plans|wid|3|2|6|int|Movements worked out in full, times the plans kept
Weights of the plan score|agem|5|0|15|num|Extra weight an old order can reach (a new order counts 1)
Weights of the plan score|agei|300|100|900|num|Seconds of age that add 1 to the weight of an order
Weights of the plan score|wnext|0.6|0.1|1.5|num|Weight of driving to the fridge for the next waiting order
Weights of the plan score|whome|0.1|0|0.5|num|Weight of going back to the fridge without a waiting order
Weights of the plan score|widle|0.25|0.05|1|num|Weight of an idle beer train reaching its waiting place
Weights of the plan score|wlong|0.02|0.002|0.15|log|Cost of a second lost by a long train (an order counts 1 or more)
Weights of the plan score|wbeer|0.006|0.001|0.05|log|Cost of a second lost by a beer train without an order
Weights of the plan score|wberth|0.03|0.005|0.2|log|Weight of a long train reaching its resting place
Weights of the plan score|fair|2|0|6|num|Extra weight of the long train that has run less
Weights of the plan score|old|15|0|40|num|Extra weight of a long train that has stood for a long time
Weights of the plan score|oldb|12|0|40|num|The same for an idle beer train
Weights of the plan score|wait0|240000|60000|900000|log|Standing time, in ms, after which that extra weight starts
Weights of the plan score|undone|400|150|1500|log|Cost of an order that the plan does not finish, in seconds
Weights of the plan score|wfar|20|0|60|num|Cost per movement still missing to such an order
Weights of the plan score|farw|6|0|25|num|The same while plans are being sorted
Weights of the plan score|lowb|1|0|1|flag|Sorting also looks at how soon an idle beer train could move
Weights of the plan score|pw|3|0|12|num|Extra cost when a beer has to wait for a long train
Weights of the plan score|gap|0|0|240|num|Shortest time between two long trains in the wellness room, seconds, no orders
Weights of the plan score|idlo|3|0|20|num|Cost of moving a train that has nothing to do, orders open
Weights of the plan score|idln|40|0|100|num|The same without orders
Weights of the plan score|avk|4|0|10|num|How strongly long trains are kept off tracks that are not theirs (times 90 s)
Weights of the plan score|avwt|20|0|100|num|Cost of passing through the fridge track, seconds
Weights of the plan score|avmain|9|0|60|num|Cost of passing at Creston, Nelson and C, seconds
Weights of the plan score|avsid|12|0|60|num|Cost of a siding against the main track beside it, seconds
Weights of the plan score|avtb|1500|50|3000|log|With the short leg only: keeps long trains out of the way past the fridge
Clearing the way and resting|rest|1|0|4|int|Long trains start no lap when this many orders are open (0 = they always may)
Clearing the way and resting|resc|1500|300|3000|num|A long train that stood this long, in seconds, may run even so
Clearing the way and resting|slot|900|0|1800|num|One long train starts a lap at most every so many seconds, the other rests (0 = no rest)
Clearing the way and resting|relc|650|300|1000|num|Shortest rest after a late lap, thousandths of slot
Clearing the way and resting|smx|100|0|400|num|Keeps long trains off the south main track, where the can at D waits, seconds
Clearing the way and resting|lcap|20|15|30|num|Speed of long trains without orders, scale mph (never over 30)
Clearing the way and resting|roam|1|0|1|flag|An idle beer train in the way goes round once more
Clearing the way and resting|rmst|45|15|180|num|After standing this many seconds
Clearing the way and resting|rmdu|60|20|180|num|For this many seconds
Standby places and choice of train|pre|2|0,2|0,2|pick|2 = one loaded beer train waits at D. 0 = no can is loaded before it is ordered
Standby places and choice of train|pick|1|0|1|flag|Every free beer train is tried for an order (0 = the nearest one)
Standby places and choice of train|pfar|200|0|600|num|How unwillingly the loaded train at D takes an order for another place, seconds
Standby places and choice of train|ord|1|1|5|int|NEW: how many waiting orders are compared (1 = always the oldest first)
Standby places and choice of train|flipm|5|0|40|num|Leaving car first must save at least this many seconds
Standby places and choice of train|flst|30|5|120|num|An idle beer train may change its way of leaving after this many seconds
Standby places and choice of train|late|15000|0|60000|num|A new plan that brings the beer later than this, in ms, is not taken at once
Standby places and choice of train|keep|4|1|10|int|How often in a row the old plan is kept for that reason
Standby places and choice of train|no2|0|0|60|num|Cost for idle beer trains to use the lounge loop, seconds
'''
FIX=[('adopt(), safeSet(), hops','The safety check of a plan: every plan is proven free of collisions and jams before a train moves. A setting only changes which plan is offered to it.'),('own, ahead(), ends, chunks','Block logic and the lengths of the turnout stretches'),('sig, latch()','Signals and turnout locks'),('rb = 1.0, rbo = 14','Braking distance that a long train sets aside in front of it (full braking distance plus 0.39 m)'),('la, lb, laa = 0; accOf, decOf','Acceleration and braking of the trains'),('fast = 1, fv = 30, TOP = 30','Highest speed: 30 scale mph'),('rcap = 20','Highest speed car first: 20 scale mph'),('lcv = 0','Speed in curves'),('DWELL = 30 s','Stop for loading and for unloading'),('flip = 1','Beer trains may leave a lift either way round. Needed so that no direction is preferred'),('lrest = 0, laps = 1','Old rules that slot replaced; laps 1 = beer trains without a task move out of the way')]
S=[]
for l in T.strip().split('\n'):
    g,n,t,a,b,k,m=l.split('|'); S.append(dict(group=g,name=n,today=float(t),kind=k,meaning=m,**({'values':[0,2]} if k=='pick' else {'low':float(a),'high':float(b)})))
core=io.open('core.js',encoding='utf-8').read(); P=dict((a,b) for a,b in re.findall(r'(\w+):([\d.e+-]+)',re.search(r'PAR=\{(.*?)\}',core).group(1)))
known={s['name'] for s in S}|{'rb','rbo','la','lb','laa','fast','fv','rcap','lcv','flip','lrest','laps'}
for s in S: assert float(P[s['name']])==s['today'],(s['name'],P[s['name']])
assert set(P)==known,(set(P)^known)
json.dump(dict(tune=S,fixed=[dict(what=a,why=b) for a,b in FIX]),io.open('settings.json','w',encoding='utf-8',newline='\n'),indent=1)
f=lambda x:('%g'%x if abs(x)<1e4 else f'{x:,.0f}')
o=['# Settings of the present dispatcher','',f'- {len(S)} settings may be tuned. They only change which plan is proposed. They act in Phase 3 only: Phases 1 and 2 use older rules without a planner.','- Checked by program: every value below is the one in the code, and no setting of the code is missing.','','## Fixed, never tuned and never learned','','| In the code | What it is |','|---|---|']+[f'| {a} | {b} |' for a,b in FIX]
g=''
for s in S:
    if s['group']!=g: g=s['group'];o+=['',f'## {g}','','| Setting | Today | Sensible range | What it does |','|---|---|---|---|']
    o.append(f"| {s['name']} | {f(s['today'])} | {'0 or 2' if s['kind']=='pick' else f(s['low'])+' to '+f(s['high'])} | {s['meaning']} |")
io.open('settings.md','w',encoding='utf-8',newline='\n').write('\n'.join(o)+'\n'); print(len(S),'settings, all match the code')
