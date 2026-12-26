import io,re
p='STYLE.md'; h=io.open(p,encoding='utf-8').read(); a='\n## Section titles'
if 'Bullet points in every box' not in h:
    assert h.count(a)==1
    io.open(p,'w',encoding='utf-8',newline='\n').write(h.replace(a,'\n12. **Bullet points in every box, drawing and new page** (host): one thought per bullet, short, the key figure or word first; no paragraph of more than two lines. "This will be read by technical people but potentially not closely so needs to be clear separation of thoughts." The existing text pages stay as they are.\n'+a))
# 1. oscilloscope in the cirKITT panel
p='new-pages/71-kitt-link.html'; h=io.open(p,encoding='utf-8').read(); i=h.index('<rect x="4" y="45" width="216" height="66"',h.index('cirKITT DESIGNER · DEVELOPER MODE')); j=h.index('<rect x="4" y="115" width="312" height="41"',i)
t='font-size="13" fill="#202020"'; g=['<rect x="4" y="45" width="146" height="66" fill="#fff" stroke="#c9c9ce"/><rect x="8" y="53" width="48" height="50" rx="2" fill="#fff" stroke="#5f5f5f" stroke-width="1.4"/><text x="32" y="82" text-anchor="middle" font-weight="600" '+t+'>Supply</text><rect x="104" y="53" width="42" height="50" rx="2" fill="#fff" stroke="#5f5f5f" stroke-width="1.4"/><text x="125" y="82" text-anchor="middle" font-weight="600" '+t+'>Hut</text>']
for y,c,w,d in ((60,'#C62828',4,''),(73,'#111',4,''),(86,'#1A7F37',2,''),(97,'#E69500',2,' stroke-dasharray="5 3"')): g.append(f'<path d="M56 {y}H104" fill="none" stroke="{c}" stroke-width="{w}"{d}/>')
# DCC square wave, 12 V either way, 116 microseconds per period, 0.5 ms window, as the program simulates it
g.append('<rect x="154" y="45" width="162" height="66" fill="#fff" stroke="#c9c9ce"/><text x="158" y="58" font-weight="600" '+t+'>Scope</text><text x="312" y="58" text-anchor="end" font-size="13" fill="#6f6f6f">simulated, 12 V</text>')
g.append('<g stroke="#e0e0e0" stroke-width="1">'+''.join(f'<path d="M{158+15.4*k:.1f} 63V107"/>' for k in range(11))+''.join(f'<path d="M158 {63+11*k}H312"/>' for k in range(5))+'</g><path d="M158 85H312" stroke="#b2b2b2"/>')
H=154/500*116/2; x=158.0; q='M158 98'; up=False
while x<312-1e-6: q+='V72' if not up else 'V98'; up=not up; x=min(x+H,312); q+=f'H{x:.1f}'
g.append(f'<path d="{q}" fill="none" stroke="#1a9933" stroke-width="1.8"/>'); io.open(p,'w',encoding='utf-8',newline='\n').write(h[:i]+'\n'.join(g)+'\n'+h[j:])
# 2. the box on the code page as bullets
p='chapters/73-code.html'; h=io.open(p,encoding='utf-8').read(); L=h.split('\n'); a=next(k for k,l in enumerate(L) if 'How the code was divided' in l); b=next(k for k,l in enumerate(L) if 'reach, and the pass rate, were not measured' in l); assert 10<b-a<18
B=[('How the Code Was Divided',[('Counting:',' each file once, by its main purpose'),('Train control:',' moves a train, or carries the command'),('Safety:',' permits, refuses or stops a movement, or',' establishes which track is occupied'),('792 lines',' are early or superseded versions, included')]),
   ('Safety Functions in All Groups',[('25 files',' contain one, for example a speed limit'),('10,385 lines,',' or 27 % of the product code'),('10.6 %',' of it is in the safety group itself')]),
   ('Test Code',[('Purpose:',' runs the product code, compares the results'),('0.87 test lines',' per product line overall'),('1.92 test lines',' per product line in the safety group'),('Not measured:',' code reached by the tests, pass rate')])]
o=[]; y=146
for n,(T,S) in enumerate(B):
    if n: y+=10
    o.append(f'<text x="626" y="{y}" font-size="14" font-weight="600" fill="#2f3034">{T}</text>'); y+=18
    for s in S:
        o.append(f'<circle cx="631" cy="{y-4.4}" r="2.6" fill="#0000dd"/><text x="641" y="{y}" font-size="13" fill="#2f3034"><tspan font-weight="600">{s[0]}</tspan>{s[1]}</text>'); y+=17
        for e in s[2:]: o.append(f'<text x="641" y="{y}" font-size="13" fill="#2f3034">{e.strip()}</text>'); y+=17
print('last line at',y-17,'box ends 404'); io.open(p,'w',encoding='utf-8',newline='\n').write('\n'.join(L[:a]+o+L[b+1:]))
