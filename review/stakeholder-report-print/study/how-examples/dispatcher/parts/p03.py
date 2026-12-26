# ---------------------------------------------------------------- page 3: timing
c=E['claims'][-1]; y0,end=c['y0'],c['end']; W=590; L0=46; fx=lambda u:L0+(u-y0)*(W-L0-6)/(end-y0)
st=c['steps']; b=''; x=0
heads=[]
for s,f_ in st:
    a,z=max(x,y0),min(x+LEN[s],end); heads.append((s,a,z)); x+=LEN[s]
top=16
for s,a,z in heads:
    n=NO.get(s,CONN.get(s)); b+=rc(fx(a),top,fx(z)-fx(a),15,'#eef0f3' if s in NO else '#fff','#b4b6bb',.8)
    if fx(z)-fx(a)>9: b+=tx((fx(a)+fx(z))/2,top+11.7,n,12,'middle',600 if s in NO else 400)
b+=tx(0,top+11.7,'Section',12,'start',400,GR)
# allowed speed
sp=c['speed']; pts=[]; vs=[]
for (u,t0),(u2,t2_) in zip(sp,sp[1:]):
    v=(u2-u)/(t2_-t0)*MM; pts+=[(fx(u),v),(fx(u2),v)]; vs.append(v)
gy=lambda v:102-(v-60)*(50/100)
for v,lab in ((154,'30'),(108,'21')): b+=ln(L0,gy(v),W,gy(v),LT,.8)+tx(L0-5,gy(v)+4,f'{v:.0f}',12,'end')
b+=pl([(a,gy(v)) for a,v in pts],C['FREIGHT-01'],2)+tx(L0+2,47,'Speed allowed, mm/s',12,'start',400,GR)
b+=tx(fx(420),gy(108)+15,'factor 0.7 as long as any part of the train is in a sharp curve',12,'middle')
# time axis downwards
ty=lambda t:124+t*(236/365)
for t in range(0,361,60): b+=ln(L0,ty(t),W,ty(t),LT,.8)+tx(L0-5,ty(t)+4,t,12,'end')
b+=tx(L0+2,ty(0)-6,'Time, s',12,'start',400,GR)
g0={tuple(n):v for o,n,v in c['groups']}
for a,z,nn,pt,sc,o,rel in c['pieces']:
    if z<=y0 or a>=end: continue
    k=next((q for q in c['groups'] if q[1] and set(nn)&set(q[1]) and o>=q[0]-1e-6 and a>y0),None)
    k=[q for q in c['groups'] if q[0]<=o+1e-6][-1] if a>y0 else None
    t0=max(0,c['base']+k[0]+k[2]-(15 if k is not c['groups'][0] else 0)) if k else 0; t1_=rel if rel is not None else 352
    b+=rc(fx(max(a,y0)),ty(t0),fx(min(z,end))-fx(max(a,y0)),ty(min(t1_,362))-ty(t0),C['FREIGHT-01'],'#fff',.5,'fill-opacity=".17"')
who={0:'BEER-01',1:'BEER-02'}
req=E['seq'][-1]['req']
beer=[]
for cl in E['claims'][:-1]:
    for a,z,nn,pt,sc,o,rel in cl['pieces']: beer.append((cl['train'],nn[0],sc,rel))
held={'WW0':('BEER-01',next(n for q,_,n,h in req if 'WW0' in q)),'TN':('BEER-01',next(n for q,_,n,h in req if 'WW0' in q)),'TW':None}
n1=next(n for q,_,n,h in req if 'WW0' in q); n2=next(n for q,_,n,h in req if 'WE0' in q)
hat='<defs><pattern id="dk1" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#1e2f6b" fill-opacity=".1"/><path d="M0 0V6" stroke="#1e2f6b" stroke-width="1.6"/></pattern></defs>'
for s,a,z in heads:
    if s in('WW',): b+=rc(fx(a),ty(0),fx(z)-fx(a),ty(n1)-ty(0),'url(#dk1)',C['BEER-01'],1)

rl=lambda n:max(p[6] for p in E['claims'][2]['pieces'] if p[2][0]==n and p[6])
for a_,z_,n_ in ((382.6,417.6,'FE'),(417.6,521.8,'WE0')): b+=rc(fx(a_),ty(0),fx(z_)-fx(a_),ty(rl(n_))-ty(0),'url(#dk1)',C['BEER-01'],1)
line=[]; Ls=E['lines'][2]; # FREIGHT head
def pos(s,u):
    for s2,a,z in heads:
        if s2==s:
            x=0
            for q,_ in st:
                if q==s: return x+u
                x+=LEN[q]
seg=[(p[0],pos(p[1],p[3])) for p in Ls if p[1] in [h[0] for h in heads]]; seg=[p for p in seg if p[1] is not None and p[1]>=y0-1]
b+=pl([(fx(u),ty(t)) for t,u in seg],C['FREIGHT-01'],2.6)
tail=[(t,u-214.66) for t,u in seg if u-214.66>=y0]; b+=pl([(fx(u),ty(t)) for t,u in tail],C['FREIGHT-01'],1.6,'stroke-dasharray="6 4"')
b+=tx(fx(790),ty(278),'head',12.5,'end',600,C['FREIGHT-01'])+tx(fx(620),ty(330),'tail, 5.95 m behind',12.5,'end',600,C['FREIGHT-01'])
xw=fx([h for h in heads if h[0]=='WW'][0][1]); xe=fx([h for h in heads if h[0]=='WX'][0][1])
b+=tx(xw+4,ty(n1)-5,'BEER-01',12,'start',600,C['BEER-01'],'stroke="#fff" stroke-width="4" paint-order="stroke"')
b+=tx(fx(532),ty(48),'BEER-02 (order), then BEER-01 have the turnout',12.5,'start',600,C['BEER-01'])+tx(fx(532),ty(48)+14.5,f'and section 2 first: turnout free at {n2:.0f} s',12.5,'start',600,C['BEER-01'])
b+=arrow(fx(556),ty(172),fx(372),ty(172),GR,1)+tx(fx(562),ty(172)-2,'the head waits 44 s before the turnout;',12.5)+tx(fx(562),ty(172)+12.5,'braking and restarting cost 30 s more',12.5)
b+=tx(fx(612),ty(214),'green: track held for this train, from 15 s',12)+tx(fx(612),ty(214)+14,'before the head until the tail has passed',12)
fig=svg(W,367,hat+b,'Speed and track use of one freight movement')
names_={'TW':'k, 12','JB':'m, 13','FE':'a','JA':'2','TE':'b','K1':'c','K2':'d, 3','K4':'4'}
rows=[]; late=30.0; base=c['base']
for (off,nn,_),(ids,when,need,h) in zip(c['groups'],req):
    arr=base+off+late; by=arr-(15 if rows else 0); e=max(0,need-by) if need>-1e8 else 0; loss=0 if not rows else 30*min(1,e/12); late+=e+loss
    assert abs(base+off+late-when)<.06,(ids,base+off+late,when)
    rows.append([names_[ids[0]],f'{off:.0f}',f'{arr:.0f}',f'{by:.0f}',f'{need:.0f}',f'<b>{e:.0f}</b>' if e else '0',f'<b>{loss:.0f}</b>' if loss else '0',f'{when:.0f}'])
rows.append(['stop in 4',f'{c["free"]:.0f}',f'{base+c["free"]+late:.0f}','','','','','<b>352</b>'])
tq_=table(['Stretch<br>ahead','Running<br>time alone','Arrives<br>here at','Must be<br>free by','Is free<br>at','Waits<br>e','Restart<br>costs','Enters<br>at'],rows,'q',['16%']+['12%']*7)
t3=table(['Train data in this example','Beer','Long'],[
 ['Length, m (ft)','0.51 (1.7)','5.95 (19.5), 5.74 (18.8)'],['V in scale mph, order open','30','30'],['V, no order','20','20 in 6 to 10, else 30'],['V, beer car ahead of locomotive','20','not used'],['Acceleration a, scale mph/s','2.0','0.5'],['Braking b, scale mph/s','4.0','1.0'],['Loss at start, V / 2a','7.5 s','30 s'],['Braking lead, V / 2b','3.8 s','15 s'],['Braking distance at 30, m (ft)','0.58 (1.9)','2.31 (7.6)']],'',['50%','18%','32%'])
frm=f'''<h2>How the 352 s are calculated</h2><ol>
<li><b>Speed under way:</b> v = 5.13 mm/s &times; V &times; c. V: scale mph allowed (speed &times; 87.1). c: smallest curve factor under the whole train: 1.0 straight, 0.85 below 1.8 m (71 in) radius, 0.7 below 0.85 m (33 in).</li>
<li><b>Running time alone:</b> sum of 111 mm (4.4 in) / v, step by step over 25.3 m (83 ft) = <b>223 s</b>.</li>
<li><b>Start from rest:</b> while accelerating the mean speed is V / 2, so half of V / a is lost: 30 / (2 &times; 0.5) = <b>30 s</b>.</li>
<li><b>Each stretch ahead</b> must be free V / 2b = 15 s before the head reaches it, or the train has to brake. The missing time e is added: <b>25 + 44 s</b>.</li>
<li><b>Restart after a wait:</b> V / 2a &times; min(1, e / 12 s) = <b>30 s</b>. A wait of 12 s or more counts as a full stop (setting). At 12 the train has not started yet: nothing added.</li>
<li><b>Track given back</b> when the tail is 83 mm (3.3 in) past its end. That is the time &ldquo;is free at&rdquo; for the next train.</li></ol>'''
page('Dispatcher: How One Movement Is Timed','Each movement gets a running time from speed, curves and length, then waits for every stretch another train still holds.',
 f'<style>.dk .q td,.dk .q th{{text-align:right}}.dk .q td:first-child,.dk .q th:first-child{{text-align:left}}</style><div class="r"><div style="width:{W}px"><h2>FREIGHT-01, lounge (11) to kitchen south (4), as the planner calculated it</h2>{fig}<div style="margin-top:4px">{tq_}</div></div><div style="width:350px">{frm}<div style="height:7px"></div>{t3}<ul style="margin-top:5px"><li><b>A turnout and the block behind it are asked for together,</b> so that no head stops on a turnout.</li><li><b>At a lift</b> 30 s are added for the stop.</li><li><b>Row a, checked:</b> 71 + 30 + 25 = 126 s; 15 s earlier = 111 s; free only at 155 s: 44 s missing.</li><li><b>Row k, 12:</b> no 15 s lead, because the train still stands.</li></ul></div></div><p class="st">Seconds after the order. 223 + 30 + 25 + 44 + 30 = 352 s. Acceleration and braking are assumptions, not measured; the layout map uses 2.0 and 2.0 for a beer on order, 0.25 and 0.7 for long trains.</p>')

