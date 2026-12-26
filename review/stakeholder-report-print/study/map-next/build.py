"""build.py: map-30/index.html (final page of map-95, 30 s stops) -> variants.py (leg TB, Creston turn, idle beer trains) -> the rule of map-next -> index.html and base.html (the plan without TB, through the same tool, for comparisons)."""
import io,re,sys,json,os
sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')+'/'; sys.path.insert(0,D); import variants
SRC=D+'src30.html'
src=io.open(SRC,encoding='utf-8',newline='').read()
base=variants.patched(src)
if not os.path.exists(D+'base.html'): io.open(D+'base.html','w',encoding='utf-8',newline='').write(base)
h=base; NL='\r\n'
PH2=dict(clr=1,nbs=4,enr=1,inr=1,swap=20,pdn=2); PH3=dict(clr=0,nbs=0,enr=0,inr=1,swap=20,pdn=2)
def sub(a,b,n=1):
    global h
    c=h.count(a); assert c==n,('found %d, wanted %d'%(c,n),a[:140]); h=h.replace(a,b)
for f in ('rule.py','phase2.py','clear.py','swap.py','perphase.py','words.py'):
    if os.path.exists(D+f): exec(io.open(D+f,encoding='utf-8').read())
OUT=sys.argv[1] if len(sys.argv)>1 else 'dev.html'
io.open(D+OUT,'w',encoding='utf-8',newline='').write(h); print('ok',OUT,len(h))
