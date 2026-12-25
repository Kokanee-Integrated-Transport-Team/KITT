# Stop for loading and for unloading: 30 s in place of 45 s (host, D-794). Argument: the page.
import io,re,sys
p=sys.argv[1]; h=io.open(p,encoding='utf-8',newline='').read()
def r(a,b,n):
    global h
    assert h.count(a)==n,(h.count(a),a); h=h.replace(a,b)
m=re.search(r'DWELL=45000',h); assert m
r('DWELL=45000','DWELL=30000',1)
n0=len(re.findall(r',45,(?=0\)|1\+Math|\.6\))',h)); h=re.sub(r',45,(?=0\)|1\+Math|\.6\))',',DWELL/1000,',h)
n1=len(re.findall(r'\?45:0',h)); h=h.replace('?45:0','?DWELL/1000:0')
r('45 seconds each','30 seconds each',1)
print('ok, goals',n0,'waits',n1)
io.open(p,'w',encoding='utf-8',newline='').write(h)
