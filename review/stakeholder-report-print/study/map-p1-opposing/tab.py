import io,json,sys,statistics as S
G={}
for f in sys.argv[1:] or ['r.jsonl']:
    for l in io.open(f,encoding='utf-8'):
        r=json.loads(l); G.setdefault((f,r['mode'],r['case']),[]).append(r)
for k,R in G.items():
    B=[b for r in R for b in r['beers']]; h=sum(r['hours'] for r in R); t=sorted(b[0] for b in B); q=lambda p:t[min(len(t)-1,int(p*len(t)))]
    a=f"{k[2]:13} {k[1]:5} beers {len(B):4}"
    if B and k[1]=='one': w=sorted(b[1] for b in B); a+=f" not held {100*sum(x<1 for x in w)/len(w):5.1f} %  longest wait {w[-1]:5.0f}  mean wait {S.mean(w):4.1f}  delivery typ {S.median(t):4.0f} 90% {q(.9):4.0f} worst {t[-1]:4.0f}"
    print(a,f" laps/h {sum(r['laps'] for r in R)/h:5.1f} hours {h:5.1f} stand {max(r['maxstand'] for r in R):4.0f} red {sum(r['red'] for r in R)}/{sum(r['pass'] for r in R)} touch {sum(r['touch'] for r in R)} meets {sum(r['meets'] for r in R)} undelivered {sum(r['left']+r.get('late',0) for r in R)}")
