# ---------------------------------------------------------------- page 2: where each train is
ST=json.load(open(HERE+'state.json'))['slow']['rows']; T0_,T1_=58,150; W=960; L0=128; R0=W-14; top=22; H=316
rt=['WE','E1','CM','E2','NW','S1']; Y={}; a=0
for s in rt: Y[s]=a; a+=LEN[s]
YM=Y['S1']+44; gx=lambda t:L0+(t-T0_)*(R0-L0)/(T1_-T0_); gy=lambda u:top+H-u*H/YM
iv={'WE0':(0,76),'TE':(76,126),'E10':(126,140),'K1':(140,163),'CM0':(163,195),'K2':(195,206),'K3':(206,219),'NW0':(219,251),'K4':(251,264),'S10':(264,YM)}
lab={'WE0':'block 2','TE':'turnout','E10':'block b','K1':'turnout','CM0':'block c','K2':'turnout','K3':'turnout','NW0':'block 3','K4':'turnout','S10':'block 4'}
b=''
for k,(u,v) in iv.items():
    blk=k.endswith('0'); b+=rc(L0,gy(v),R0-L0,gy(u)-gy(v),'#f4f5f7' if blk else '#fff'); 
    b+=tx(L0-8,(gy(u)+gy(v))/2+4,lab[k],12,'end',600 if blk else 400,INK if blk else GR)
for t in range(60,151,10): b+=ln(gx(t),top,gx(t),top+H,'#dfe1e5',.8)+tx(gx(t),top+H+14,t,12,'middle')
b+=tx(L0-8,top+H+14,'seconds after the order',12,'end',400,GR)
def spans(f):
    o=[]
    for q in ST:
        if f(q):
            if o and q['t']-o[-1][1]<=1: o[-1][1]=q['t']
            else: o.append([q['t'],q['t']])
    return o
cl=lambda t:max(T0_,min(T1_,t))
for k,(u,v) in iv.items():
    for t0,t1 in spans(lambda q:k in q['w']['BEER-02']['held']):
        if t1<T0_ or t0>T1_: continue
        b+=rc(gx(cl(t0)),gy(v),gx(cl(t1+1))-gx(cl(t0)),gy(u)-gy(v),C['BEER-02'],'#fff',.6,'fill-opacity=".16"')
    for t0,t1 in spans(lambda q:k in q['true'][1][2]):
        if t1<T0_ or t0>T1_: continue
        b+=rc(gx(cl(t0)),gy(v),gx(cl(t1+1))-gx(cl(t0)),gy(u)-gy(v),C['BEER-02'],'none',0,'fill-opacity=".34"')
def rpos(s,u): return Y[s]+u if s in Y else (u-LEN['WX'] if s=='WX' else None)
real=[]; calc=[]; free=[]
for q in ST:
    if not T0_-1<=q['t']<=T1_: continue
    (s,f),h=q['true'][1][0],q['true'][1][1]; w=q['w']['BEER-02']; s2=w['path'][-1][0]; u=rpos(s,h); c_=rpos(s2,w['head'])
    if u is not None and 0<=u<=YM: real.append((gx(q['t']),gy(u)))
    if c_ is not None and 0<=c_<=YM: calc.append((q['t'],c_))
    sn=q['true'][1]; free.append((q['t'],(rpos(sn[3][0],sn[4]+sn[5]) or 0)-(u or 0),sn[3][0]))
b+=pl(real,C['BEER-02'],3)+pl([(gx(t),gy(u)) for t,u in calc],INK,1.7,'stroke-dasharray="5 3"')
err={}
for t,e,s in free: err[s]=(t,e)
print('error before the next detection, mm',{k:(v[0],round(v[1]*MM)) for k,v in err.items()})
tb=spans(lambda q:q['true'][1][3][0]=='E1')[0][0]; tcl=spans(lambda q:'WE0' in q['true'][1][2])[0][1]+1; tgb=spans(lambda q:'WE0' in q['w']['BEER-02']['held'])[0][1]+1
def num(t,y,n): return f'<circle cx="{gx(t):.1f}" cy="{y:.1f}" r="8.5" fill="#fff" stroke="{INK}"/>'+tx(gx(t),y+4.2,n,12,'middle',600)
tg='stroke="#fff" stroke-width="4" paint-order="stroke"'
b+=num(64,gy(45),1)+num(94,gy(100),2)+num(tb+1.6,gy(139),3)+num((tcl+tgb)/2,gy(38),4)+num(109,gy(182),5)
b+=tx(gx(140),gy(218),'head, real',12.5,'end',600,C['BEER-02'],tg)+tx(gx(91.5),gy(66),'head, calculated',12.5,'start',600,INK,tg)
lx=L0+8; ly_=top+18
b+=rc(lx-4,ly_-13,316,40,'#fff','none',0,'fill-opacity=".9"')+rc(lx,ly_-9,16,11,C['BEER-02'],'none',0,'fill-opacity=".16"')+tx(lx+22,ly_,'track held for the train: closed to all others',12)+rc(lx,ly_+9,16,11,C['BEER-02'],'none',0,'fill-opacity=".50"')+tx(lx+22,ly_+18,'its detector or light beam reports the train as well',12)
b+=tx(0,12,'Distance along the track',12,'start',400,GR)
fig=svg(W,top+H+18,b,'Detected, calculated and held track of a train that runs 10 percent slower than planned')
e1=err['WE'][1]*MM; due=LEN['S1']-2
t2=table(['','What happens at the numbers'],[
 ['<b>1</b>','Between two detections: calculated head = place of the last detection + speed of its speed step &times; time since.'],
 ['<b>2</b>','The calculated head waits at the end of the section until a detector in the next one reports. It never enters a block alone.'],
 ['<b>3</b>',f'Block b reports: the calculated head is set to the start of the block. The error, {e1:.0f} mm ({e1/25.4:.0f} in) after 3.4 m, is gone.'],
 ['<b>4</b>',f'Block 2 is clear at {tcl:.0f} s but stays held until {tgb:.0f} s: a clear report alone never gives track back.'],
 ['<b>5</b>','Given back when both agree: detector clear, and calculated tail 83 mm (3.3 in) past the end.']],'',['5%','95%'])
t3=table(['From the rail to the planner','How it works','Time'],[
 ['Train detector (NCE BD20), one per block, 18','A coil round the supply cable of the block. More than 8 mA in the rails, one turn (data sheet): output closes to 0 V.','not measured'],
 ['Input board (Arduino Mega)','0 V = occupied. The level must hold for 50 ms; sent at each change and once per second.','50 ms'],
 ['Occupancy program','Matches the report to the train that has permission there. Clear counts only after 1.0 s. No report for 5 s: unknown = occupied.','1.0 s for clear'],
 ['Light beam per turnout','Beam broken = wheels on the turnout. No beam report = occupied.','not measured'],
 ['Tag reader, beam at a lift','Name of the train; exact place at a lift. Overrides the calculated place.','not measured']],'',['31%','54%','15%'])
t4=table(['Report missing or wrong, example block 4','Limit','Result'],[
 ['Next report due after',f'{due/M:.1f} m (30 ft)',''],
 ['Late: 1.3 &times; due + 0.42 m',f'{(due*1.3+15)/M:.1f} m (40 ft)','planned as standing for 60 s'],
 ['Lost: 2.0 &times; due + 0.83 m',f'{(due*2+30)/M:.1f} m (62 ft)','every train holds'],
 ['Report from track not given to it','at once','every train holds']],'',['47%','22%','31%'])
page('Dispatcher: How It Knows Where Each Train Is','A detector says that a block is occupied, not where the train is in it. The planner calculates the place in between, and never trusts one source alone.',
 f'<h2>BEER-02 in the simulation, running 10 % slower than its speed table says</h2>{fig}<div class="r" style="margin-top:5px"><div style="width:552px">{t3}</div><div style="width:388px">{t2}</div></div><div class="r" style="margin-top:6px"><div style="width:470px">{t4}</div><ul style="width:470px"><li><b>Open:</b> a broken detector cable also reads clear. Until a cable check is constructed, a clear report counts as unknown, so no train runs automatically.</li><li><b>Cars</b> are detected only with resistor wheelsets, axles that draw a small current.</li><li><b>Not simulated:</b> the 1.05 s until a block counts as clear.</li></ul></div>')

