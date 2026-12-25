"""lap kinds from the route strings of laps/m3.js. O offices (UT), K kitchen south side (S1,S2,S3), W wellness room (WE), X past it (CO, TC), C place C, A straight track at arrival, Y wye.
Returns per train: rates per hour of O, K, W, X passes and of the lap kinds: whole (offices and kitchen, by the room or past it), offices only, kitchen only"""
import json,collections,re
def kinds(s):
    """count passes and what lay between two passes of the same place. whole = O...K...O"""
    c=collections.Counter(s); r=dict(O=c['O'],K=c['K'],W=c['W'],X=c['X']); a=re.sub('[^OK]','',s); p=collections.Counter(a[i:i+2] for i in range(len(a)-1)); r.update(OK=p['OK']+p['KO'],OO=p['OO'],KK=p['KK']); return r
def rates(rows):
    """rows: list of (weight, run). pass rates per hour (sum of both long trains) and share of passes at the offices that came from the kitchen"""
    T=0; S=collections.Counter()
    for w,r in rows:
        T+=w*r['T']
        for t in('fr','pa'):
            for k,v in kinds(r['rt'].get(t,'')).items(): S[t+k]+=w*v
            S[t+'m']+=w*r.get('dist',{}).get(t,0)
    return {k:3600*v/T for k,v in S.items()}
