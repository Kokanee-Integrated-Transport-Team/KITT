import re,sys
for f in sys.argv[1:]:
    R={}
    for l in open(f,encoding='utf-8'):
        m=re.match(r'([^:=]+): first ([\d.-]+), moving (\d+) %, longest ([\d.]+) min; freight moving (\d+) %, longest ([\d.]+); beers (\d+)(?: avg ([\d.]+) middle [\d.]+ min, worst ([\d.]+))?(.*)',l)
        if m: R.setdefault(m[1],[]).append([float(x or 0) for x in m.groups()[1:9]]+[1 if 'STUCK' in l else 0])
        elif not l.startswith('=='): print(f[-14:],l[:300].strip())
    print(f.replace('\\\\','/').split('/')[-1], ' | '.join(f"{k}: pass {sum(x[1] for x in v)/len(v):.0f}% max {max(x[2] for x in v):.0f}m, fr {sum(x[3] for x in v)/len(v):.0f}% {max(x[4] for x in v):.0f}m, beers {sum(x[5] for x in v)/len(v):.0f} avg {sum(x[5]*x[6] for x in v)/max(1,sum(x[5] for x in v)):.1f} worst {max(x[7] for x in v):.0f}"+(' STUCK' if any(x[8] for x in v) else '') for k,v in R.items()))
