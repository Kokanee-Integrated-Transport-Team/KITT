import json,itertools
M=list(itertools.product('><',repeat=4)); D=lambda d:dict(zip(('b1','b2','fr','pa'),d))
def mix(tag,n,seeds,show='',par=None,**x):
    return [{"id":"2b_%s%s_%s%s_A_%d#%s"%(*d,n,tag),"beers":2,"dirs":D(d),"act":["b","d"],"orders":n,"to":["b","d"],"seeds":seeds,"even":1,"warm":[1500,1800],"par":par or {},**({'show':show} if show else {}),**x} for d in M]
R=lambda a,b:list(range(a,b+1)); W=lambda f,L:json.dump(L,open('c_%s.json'%f,'w'))
W('f1live',mix('live',1,R(9241,9248))); W('f1first',mix('first',1,R(9241,9248)))
W('f1std',mix('std',1,R(9241,9256))+mix('no can waiting',1,R(9241,9248),par={'pre':0})+mix('full laps',1,R(9241,9248),par={'slot':0}))
W('f1blocks',mix('blocks',1,R(9241,9256),'blocks')); W('f1track',mix('track',1,R(9241,9256),'track'))
W('f4live',mix('live',4,R(9311,9313))); W('f4first',mix('first',4,R(9311,9313))); W('f4std',mix('std',4,R(9311,9313))); W('f4blocks',mix('blocks',4,R(9311,9313),'blocks')); W('f4track',mix('track',4,R(9311,9313),'track'))
def modes(tag,show=''):
    b={"beers":2,"dirs":{"b1":">","b2":">","fr":">","pa":"<"},"act":["b","d"],"to":["b","d"],"even":1,"warm":[900,600],"par":{},**({'show':show} if show else {})}
    return [dict(b,id="2b_%s__A_6#%s"%(m,tag+' '+m),orders=6,every=600,seeds=R(9421,9432),mode=m,auto=m=='auto') for m in('auto','fixed')]
for t in('first','std','blocks','track'): W('fm'+t,modes(t,t if t in('blocks','track') else ''))
for t in('live','first','std','blocks','track'): W('f0'+t,mix(t,0,[9511],t if t in('blocks','track') else ''))
P=json.load(open('../map-dispatch/x_ph.json')); 
for c in P: c['seeds']=R(9611,9618); c['id']+='#P'
W('fp',P)
Q=json.load(open('../map-dispatch/x_r.json'))
for t in('std','blocks','track'):
    L=json.loads(json.dumps(Q))
    for c in L:
        c['seeds']=R(9711,9718 if t=='std' else 9713); c['id']+='#'+t
        if t!='std': c['show']=t
    W('fr'+t,L)
