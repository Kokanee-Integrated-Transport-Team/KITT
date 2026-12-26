"""beer delivery times per arrangement: order placed to can delivered. python table.py p12 names..."""
import json,sys,statistics as S,os
def rows(f): return [json.loads(l) for l in open(f,encoding='utf-8')]
q=lambda v,p:sorted(v)[max(0,-(-len(v)*p//100)-1)]
out={}
names=[n for n in ('today','moved','A900','A700','A559','B','C24') if os.path.exists('runs/%s%s.jsonl'%(n,sys.argv[1] if len(sys.argv)>1 else ''))]
base={}
for n in names:
    G={}
    for r in rows('runs/%s%s.jsonl'%(n,sys.argv[1] if len(sys.argv)>1 else '')):
        a=r['id'].split('|'); G.setdefault((a[0],a[1]),[]).append((a[2]+a[3],r)); 
        if a[0]!='P3': G.setdefault((a[0],a[1]+' '+a[2]),[]).append((a[2]+a[3],r))
    for k in sorted(G):
        R=[r for _,r in G[k]]; b=[x[1] for r in R for x in r.get('b',[])]; m=S.mean(b); ms={i:S.mean(x[1] for x in r['b']) for i,r in G[k] if r.get('b')}
        if n=='today': base[k]=ms
        d=[ms[i]-base[k][i] for i in ms if i in base[k]]; se=S.stdev(d)/len(d)**.5 if len(d)>1 else 0
        o=dict(beers=len(b),mean=m,med=S.median(b),p90=q(b,90),worst=max(b),diff=S.mean(d),se=se,undel=sum(r.get('undel',0) for r in R),dead=sum(bool(r['dead']) for r in R),red=sum(r['red'] for r in R),touch=sum(r['touch'] for r in R),own=sum(r['own'] for r in R)); out['|'.join((n,)+k)]=o
for k in sorted(out,key=lambda k:(k.split('|')[1:],names.index(k.split('|')[0]))):
    o=out[k]; print('%-26s beers %4d mean %5.0f middle %5.0f slowest tenth %5.0f worst %5.0f | against today %+6.1f s (+-%.1f) | undel %d dead %d red %d touch %d own %d'%(k,o['beers'],o['mean'],o['med'],o['p90'],o['worst'],o['diff'],2*o['se'],o['undel'],o['dead'],o['red'],o['touch'],o['own']))
json.dump(out,open('runs/table%s.json'%(sys.argv[1] if len(sys.argv)>1 else ''),'w'),indent=1)
