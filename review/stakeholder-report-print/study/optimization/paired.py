"""paired.py: paired differences. diff(G, f, x0, x1): over all designs that differ only in one thing, same mix and seed: mean change of single and four-at-once time with 95 % range (runs clustered by mix+seed)"""
import sys,statistics as S,math,random
from res import *
def runs(G):
    """{design name: {(mix, seed): (one, four)}}"""
    return {k:{((r['id'].split('|')[1][:1] if k[:2]=='P1' else r['id'].split('|')[1][:4]),r['id'].split('|')[2]):val(r)[:2] for r in R if val(r)} for k,R in G.items()}
def ch(d,**k): e=dict(d); e.update(k); return e
def diff(G,sel,change,lab=''):
    """sel(d) -> bool; change(d) -> design to compare with (or None). Change = compared minus d"""
    X=runs(G); D1=[];D4=[];C={}
    for k in G:
        d=BY[k]
        if not sel(d): continue
        e=change(d)
        if e is None: continue
        n=name(e)
        if n not in X: continue
        for q,v in X[k].items():
            w=X[n].get(q)
            if w: D1.append(w[0]-v[0]); D4.append(w[1]-v[1]); C.setdefault(k,[]).append((w[0]-v[0],w[1]-v[1]))
    if len(D1)<2: return print(f'{lab:58s} no pairs')
    ci=lambda v:1.96*S.stdev(v)/math.sqrt(len(v))
    print(f'{lab:58s} pairs {len(D1):4d} | one {60*S.mean(D1):+6.0f} s ±{60*ci(D1):3.0f} | four {60*S.mean(D4):+6.0f} s ±{60*ci(D4):3.0f}')
    return S.mean(D1),S.mean(D4)
gon=lambda x:(lambda d:ch(d,gone=[g for g in('WQ','WB','SS','CR','NL') if g in d['gone'] or g==x]) if x not in d['gone'] else None)
adx=lambda x:(lambda d:ch(d,add=[g for g in('S2','TB','CO') if g in d['add'] or g==x]) if x not in d['add'] else None)
def rule(a,b):
    """'next','nextTB','rest','run','page'"""
    def f(d):
        x=d['rule']+('TB' if 'TB' in d['add'] else '')
        if x!=a: return None
        return ch(d,rule=b.replace('TB',''),add=[g for g in d['add'] if g!='TB']+(['TB'] if 'TB' in b else []))
    return f
