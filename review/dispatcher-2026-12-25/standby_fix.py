# Phases 1 and 2: a beer train that stands by gives back the track ahead of it, so the others use the bypass beside it and it need not go round (D-798). Argument: the page.
import io,sys
p=sys.argv[1]; h=io.open(p,encoding='utf-8',newline='').read()
a="if(!g.every(c=>free(c,t))||yl&&"; assert h.count(a)==1,h.count(a)
h=h.replace(a,"if(t.pkd&&!t.job&&!(t.sp>0)||!g.every(c=>free(c,t))||yl&&"); io.open(p,'w',encoding='utf-8',newline='').write(h); print('ok')
