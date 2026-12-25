"""v.py <seconds> <cases,cases> <name=pre> ...: measure variants, 5 pages at a time, resumes. Results in r_<name>_<cases>.jsonl"""
import sys,os,subprocess,time
D='C:/Users/Matthew/Ron/out-2026-12-24/map-95-blocks/';T=time.time();L=float(sys.argv[1])
V=dict(l.rstrip('\n').split('|',2)[::2] if 0 else (l.split('|')[0],l.rstrip('\n').split('|')[1:]) for l in open(D+'variants.txt',encoding='utf-8') if '|' in l)
left=0
for v in sys.argv[3:]:
    pg,pre=V[v]
    for c in sys.argv[2].split(','):
        rem=L-(time.time()-T)
        if rem<26: print('time is up at',v,c);sys.exit()
        e=dict(os.environ,PRE=pre,PAGE=D+pg,CHUNK=os.environ.get('CHUNK',{'w1':'6','w4':'2','n1':'6','n4':'2','w27':'4','w12':'6','n1h':'6','n4h':'2','i0':'3'}.get(c,'24')))
        o=subprocess.run([sys.executable,D+'measure.py',D+c+'.json',D+'r_%s_%s.jsonl'%(v,c),'5',str(rem),'--split'],env=e,capture_output=True,text=True)
        print(v,c,o.stdout.strip()[-300:],o.stderr.strip()[-300:])
