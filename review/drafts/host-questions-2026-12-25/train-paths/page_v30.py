# v30: 16 real blocks (5, 10, 16): the wellness places and the south side are one block each, the corner after A belongs to the block of B
import io
p='train-paths/index.html';h=io.open('train-paths-v29.html',encoding='utf-8').read()
def r(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,c)
r("if(k==='S1'||INW.test(k)){const z=(al+L-bl)/2;c.push({a:al,b:z,r:[k+0],t:0},{a:z,b:L-bl,r:[k+1],t:0})}else c.push({a:al,b:L-bl,r:[k+0],t:0});","c.push({a:al,b:L-bl,r:[(k==='WX'?'WE':k)+0],t:0});")
r("if(!q.t){const m=pts[k]","if(!q.t&&k!=='WX'){const m=pts[k]")
r("...chunks.E1.filter(c=>!c.t)]:[c])","...chunks.E1.filter(c=>!c.t)]:k==='WE'?[c,...chunks.WX.filter(c=>!c.t)]:[c])")
r("<span>Block light: lit when a train is in that block</span>","<span>Block light: lit when a train is in that block. Each block has one light, one track detector and one tag reader</span>")
r("['Trains shown',2,3,4]","['Blocks, each with one tag reader',5,10,16],['Trains shown',2,3,4]")
io.open(p,'w',encoding='utf-8',newline='\n').write(h)
