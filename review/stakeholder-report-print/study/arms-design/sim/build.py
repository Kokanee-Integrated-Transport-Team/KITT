"""build.py: puts the barrier arms into a copy of the map page. ../../map-95/index.html -> index.html. The source page is only read."""
import io, os, sys
D = os.path.dirname(os.path.abspath(__file__)); h = io.open(os.path.join(D, '..', '..', 'map-95', 'index.html'), encoding='utf-8').read(); J = io.open(os.path.join(D, 'arms.js'), encoding='utf-8').read()
def sub(a, b, n=1):
    global h
    i = h.index('<script>\n{\nconst P={'); e = h.index('// proposals: the same page'); m = h[i:e]
    assert m.count(a) == n, (m.count(a), a[:90]); h = h[:i] + m.replace(a, b) + h[e:]
sub("function traffic(){", J.strip() + "\nfunction traffic(){")
sub("DWELL=45000", "DWELL=(window.KITT_DW||[45,45])[0]*1000,DWU=(window.KITT_DW||[45,45])[1]*1000")
sub("t.wait=j?DWELL:20000;", "t.wait=j?(k?DWU:DWELL):20000;")
sub("g.push(goal(t,j.lp,LX(j.lp),45,0))", "g.push(goal(t,j.lp,LX(j.lp),DWELL/1000,0))")
sub("g.push(goal(t,U[j.to],UX(j.to),45,", "g.push(goal(t,U[j.to],UX(j.to),DWU/1000,")
sub("if(t===trains.find(q=>q.on)){T0+=q;", "if(t===trains.find(q=>q.on)){T0+=q;armTick(q);")
sub("D=Math.max(0,D);const w=Math.min(", "D=Math.max(0,D);{const g=PAR.arms?armGate(t):1e9;if(g<D){const v=d=>Math.min((t.sp||0)+UPS(t)*q,allow(t),Math.sqrt(2*DNS(t)*d));if(v(g)<v(D)-1e-9){t.armT=(t.armT||0)+q;if(!(T0-(t.armL||-1e9)<2000))ALOG.push([Math.round(T0/1000),t.id,g>0?'in':'out',t.job?t.job.st:-1,t.path[t.path.length-1][0],0]);t.armL=T0;const a=ALOG[ALOG.length-1];if(a&&a.length>5)a[5]+=q/1000}D=g}}const w=Math.min(")
sub("wait:t.wait>0?t.wait/1000:0,", "wait:armAdd(t),")
sub("window.kittTest={", "window.kittTest={arms:()=>({AS,VIS,ALOG}),armReset,armInit,")
exec(io.open(os.path.join(D, 'show.py'), encoding='utf-8').read()) if os.path.exists(os.path.join(D, 'show.py')) else None
io.open(os.path.join(D, sys.argv[1] if len(sys.argv) > 1 else 'index.html'), 'w', encoding='utf-8', newline='\n').write(h); print(len(h))
