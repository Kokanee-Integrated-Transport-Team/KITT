# v31: with 16 real blocks a third train could lock up the wellness loop, so it waits before the triangle
import io
p='train-paths/index.html';h=io.open(p,encoding='utf-8').read()
def r(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,c)
r("if(!g.every(c=>free(c,t)))break;","if(!g.every(c=>free(c,t))||g.some(c=>c.r.includes('TW'))&&t.path[t.path.length-1][0]==='N1'&&ring(t)>1)break;")
r("function step(t,dt){","// at most two trains on the wellness loop: a third one waits before the triangle\nconst ring=t=>trains.filter(q=>q!==t&&q.on&&(q.path.some(e=>/^(L[12]|N2|W[WATQXE])$/.test(e[0]))||own.TN===q.id||own.TW===q.id&&q.path.some(e=>e[0]==='N1'))).length;\nfunction step(t,dt){")
r("<li>A beer train without an order waits at A.","<li>At most two trains run on the wellness loop at once. A third one waits before the triangle, so they cannot lock each other in.</li><li>A beer train without an order waits at A.")
io.open(p,'w',encoding='utf-8',newline='\n').write(h)
