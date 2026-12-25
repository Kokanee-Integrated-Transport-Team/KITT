import json,itertools
M=list(itertools.product('><',repeat=4)); D=lambda d:dict(zip(('b1','b2','fr','pa'),d))
def mix(tag,n,seeds,show='',par=None,**x):
    return [{"id":"2b_%s%s_%s%s_A_%d#%s"%(*d,n,tag),"beers":2,"dirs":D(d),"act":["b","d"],"orders":n,"to":["b","d"],"seeds":seeds,"even":1,"warm":[1500,1800],"par":par or {},**({'show':show} if show else {}),**x} for d in M]
R=lambda a,b:list(range(a,b+1)); W=lambda f,L:json.dump(L,open('c_%s.json'%f,'w'))
if __name__=='__main__':
    W('one',mix('std',1,R(20101,20132)))
    W('two',mix('two',2,R(20201,20204))); W('four',mix('four',4,R(20301,20304))); W('eight',mix('eight',4,R(20401,20402),every=0,orders=8))
