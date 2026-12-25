"""ana.py: loads results, paired comparisons. Used by the final tables (result.md, pareto.json)."""
import json,sys,os,collections,itertools,random
D=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,D)
from mkrunlist import canon,cid,key,subsets,LOAD,UN,M3
from table import price
P=json.load(open(D+'prices.json')); RL=json.load(open(D+'runlist.json')); LY={l['id']:l for l in RL['layouts']}; STUDY=[LY[i] for i in RL['study']]
def load(*files):
    R={}
    for f in files:
        for q in open(D+f,encoding='utf-8'):
            r=json.loads(q); k=r['id'].split('|')
            if len(k)>7 or 'exc' in r: continue
            R[(k[0],int(k[1]),k[2],k[3],k[4],k[5],int(k[6]))]=r
    return R
def arrs(ph): return [(lo,a) for lo in LOAD[ph] for a in subsets(UN[ph])]
