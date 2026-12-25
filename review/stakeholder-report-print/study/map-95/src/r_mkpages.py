"""mkpages.py: index_A.html, index_AP.html, index_B.html, index_BP.html = index.html with other PAR defaults"""
import io,re
h=io.open('index.html',encoding='utf-8',newline='').read()
A=dict(flip=1,rb=1.1,pw=3,fv=30,pick=1,beamo=120,roam=1,rest=1,smx=100);K=dict(la=2,lb=2,laa=1,lcv=1,fv=40)
for n,p in dict(A=A,AP={**A,'pre':2},B={**A,**K},APr600={**A,'pre':2,'lrest':600},BP={**A,**K,'pre':2}).items():
    m=re.search(r'PAR=\{[^}]*\}',h);d=m.group(0)
    for k,v in p.items(): d,c=re.subn(r'\b%s:[^,}]*'%k,'%s:%s'%(k,v),d);assert c==1,k
    io.open('index_%s.html'%n,'w',encoding='utf-8',newline='').write(h[:m.start()]+d+h[m.end():])
print('ok')
