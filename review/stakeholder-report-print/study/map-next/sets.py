S('t0',{'base':B,'tb0':N(slot=0),'tb900':N()},['one'],1,60000,size=8)
S('t1',{'base900':B,'base0':dict(B,par={'slot':0}),'tb0':N(slot=0),'tb0go':N(slot=0,rest=0),'tb900':N(),'tb900go':N(rest=0),'arn600':N(arnd=1,slot=600,rest=0),'arn900':N(arnd=1,slot=900,rest=0),'arn900s':N(arnd=1,slot=900)},['oneb'],8,60100)
D=lambda **k:dict(N(**k),page='dev.html')
S('p1',{'base':B,'p2':D(slot2=0),'p2sb':D(slot2=0,sb2=1)},['oneb'],3,61000,phase=2,act='b',size=6)
S('p2',{'base':B,'p2':D(slot2=0),'p2sb':D(slot2=0,sb2=1),'p2sbgo':D(slot2=0,sb2=1,rest=0),'r900':D(slot2=900,sb2=1),'r1300':D(slot2=1300,sb2=1),'a900':D(slot2=900,sb2=1,arnd=1,rest=0),'a1300':D(slot2=1300,sb2=1,arnd=1,rest=0),'a1300lap':D(slot2=1300,arnd=1,rest=0)},['oneb'],24,62000,phase=2,act='b',size=12)
D=lambda **k:dict(N(**k),page='dev2.html')
S('t2',{'base900':B,'c0':D(slot=0),'n0':D(slot=0,clr=0),'c0go':D(slot=0,rest=0),'c900':D(),'c600':D(slot=600),'ca600':D(arnd=1,slot=600,rest=0),'ca900':D(arnd=1,slot=900,rest=0)},['oneb'],8,60100)
S('p3',{'c0':D(slot2=0,sb2=1),'n0':D(slot2=0,sb2=1,clr=0)},['oneb'],3,61000,phase=2,act='b',size=6)
R0={'base900':B,'base0':dict(B,par={'slot':0}),'n0':D(slot=0,clr=0),'c0':D(slot=0),'c600':D(slot=600),'c900':D(),'ca600':D(arnd=1,slot=600,rest=0),'ca900':D(arnd=1,slot=900,rest=0)}
S('h1',R0,['hour'],2,63000,size=4)
S('h2',{'base':B,'p2':D(slot2=0),'p2n':D(slot2=0,clr=0),'p2sb':D(slot2=0,sb2=1),'r600':D(slot2=600,sb2=1),'r900':D(slot2=900,sb2=1),'a900':D(slot2=900,sb2=1,arnd=1,rest=0),'a900lap':D(slot2=900,arnd=1,rest=0),'a1300':D(slot2=1300,sb2=1,arnd=1,rest=0)},['hour'],8,64000,phase=2,act='b',size=8)
D3=lambda **k:dict(N(**k),page='dev3.html')
R3={'base900':B,'base0':dict(B,par={'slot':0}),'c0':D(slot=0),'i0':D3(slot=0),'i0x3':D3(slot=0,inr=3),'i600':D3(slot=600),'i900':D3(),'ia600':D3(arnd=1,slot=600,rest=0)}
S('h3',R3,['hour'],2,63000,size=4)
S('h4',{'base':B,'l0':D3(slot2=0),'l0n':D3(slot2=0,inr=0),'sb0':D3(slot2=0,sb2=1),'l600':D3(slot2=600),'l900':D3(slot2=900),'l1300':D3(slot2=1300),'sb900':D3(slot2=900,sb2=1),'la900':D3(slot2=900,arnd=1,rest=0),'la1300':D3(slot2=1300,arnd=1,rest=0)},['hour'],8,64000,phase=2,act='b',size=8)
S('t5',{'base900':B,'i900':D3(),'i900go':D3(rest=0),'i600go':D3(slot=600,rest=0),'i450go':D3(slot=450,rest=0),'i300go':D3(slot=300,rest=0),'i0go':D3(slot=0,rest=0),'i0':D3(slot=0)},['four','one'],4,65000,size=8)
D4=lambda **k:dict(N(**k),page='dev4.html')
S('h5',{'base':B,'a0':D4(slot2=0),'a0n':D4(slot2=0,nbs=0,enr=0),'a0e':D4(slot2=0,nbs=4,enr=0),'a0e1':D4(slot2=0,enr=1),'a600':D4(slot2=600),'a900':D4(slot2=900),'a1300':D4(slot2=1300),'a900sb':D4(slot2=900,sb2=1)},['hour'],8,64000,phase=2,act='b',size=8)
S('h6',{'base900':B,'a0':D4(slot=0),'a0n':D4(slot=0,nbs=0,enr=0),'a450':D4(slot=450),'a600':D4(slot=600),'a900':D4()},['hour'],2,63000,size=4)
D5=lambda **k:dict(N(**dict(dict(rest=0),**k)),page='dev5.html')
S('t6',{'base900':B,'s900':D5(),'s900r':D5(r2=1),'s700':D5(slot=700),'s500':D5(slot=500),'s500r':D5(slot=500,r2=1),'s300':D5(slot=300),'s0':D5(slot=0)},['one','four'],4,66000,size=8)
S('q6',{'base':B,'s900':D5(slot2=900),'s900r':D5(slot2=900,r2=1),'s1200':D5(slot2=1200),'s1500':D5(slot2=1500),'s600':D5(slot2=600),'s0':D5(slot2=0)},['one'],48,67000,phase=2,act='b',size=12)
D6=lambda **k:dict(N(**dict(dict(rest=0),**k)),page='dev6.html')
S('q7',{'s900':D5(slot2=900),'w900':D6(slot2=900),'w900d0':D6(slot2=900,pdn=0),'w900p1':D6(slot2=900,pw=1),'w900p0':D6(slot2=900,pw=0),'w900d5':D6(slot2=900,pdn=5),'w1200':D6(slot2=1200),'w0':D6(slot2=0)},['one'],48,67000,phase=2,act='b',size=12)
D7=lambda **k:dict(N(**dict(dict(rest=0),**k)),page='dev7.html')
S('t7',{'base900':B,'s900':D7(),'s900p3':D7(pw=3),'s700':D7(slot=700),'s500':D7(slot=500),'s0':D7(slot=0),'s500r':D7(slot=500,r2=1),'s500nr':D7(slot=500,rest=1)},['one','four'],4,66000,size=8)
S('q8',{'s1200':D7(slot2=1200),'s1500':D7(slot2=1500),'s1800':D7(slot2=1800),'s1500r':D7(slot2=1500,r2=1)},['one'],64,68000,phase=2,act='b',size=12)
S('q9',{'base':B,'s0':D7(slot2=0),'s900':D7(slot2=900),'s1200':D7(slot2=1200),'s1500':D7(slot2=1500),'s1800':D7(slot2=1800)},['one'],64,69000,phase=2,act='b',size=12)
S('h7',{'base':B,'s0':D7(slot2=0),'s900':D7(slot2=900),'s1200':D7(slot2=1200),'s1500':D7(slot2=1500),'s1800':D7(slot2=1800)},['hour'],8,64000,phase=2,act='b',size=8)
# ---- FINAL: page index.html (frozen.html), base.html = the plan without TB (map-30). New seeds 80000+
F=lambda gone=(),**k:dict(N(gone,**k),page='frozen.html')
BC=dict(B,var={'gone':['WB'],'add':[],'hold':1})
FR={'plan':B,'new':F(),'new never rests':F(slot=0,slot2=0)}
FB={'plan':B,'new':F()}
S('f31',dict(FR,**{'plan never rests':dict(B,par={'slot':0})}),['one'],16,80000,size=8)
S('f32',FR,['two'],8,81000,size=8)
S('f34',FR,['four'],8,82000,size=4)
S('f3t',FR,['ten'],3,83000,size=4)
S('f3h',dict(FR,**{'plan never rests':dict(B,par={'slot':0})}),['hour'],4,84000,size=4)
S('f3a',FB,['one'],4,85000,act='bcdn',size=8)
S('f3a4',FB,['two','four'],3,86000,act='bcdn',size=4)
S('f3c',{'plan, no C':BC,'new, no C':F(['WB']),'new never rests, no C':F(['WB'],slot=0,slot2=0)},['one'],8,87000,size=8)
S('f3c4',{'plan, no C':BC,'new, no C':F(['WB'])},['two','four'],4,88000,size=4)
P=dict(phase=2,act='b',size=8)
S('f21',dict(FR,**{'new goes around, no rest':F(arnd=1)}),['one'],128,90000,**P)
S('f22',dict(FR,**{'new goes around, no rest':F(arnd=1)}),['two','four'],32,91000,**P)
S('f2t',FR,['ten'],16,92000,**P)
S('f2h',dict(FR,**{'new goes around, no rest':F(arnd=1)}),['hour'],16,93000,**P)
S('f2a',FB,['one'],48,94000,phase=2,act='bcn',size=8)
S('f2a4',FB,['two','four'],24,95000,phase=2,act='bcn',size=8)
S('f2c',{'plan, no C':BC,'new, no C':F(['WB']),'new never rests, no C':F(['WB'],slot=0,slot2=0)},['one','two','four'],48,96000,**P)
def turns(pg='frozen.html'):
    o=[]
    for ph in(2,3):
        for t in('b1','b2','fr','pa'):
            if ph==2 and t=='pa': continue
            for d in '><':
                for s in range(8):
                    lt=t in('fr','pa'); m=M3[(s*5+3)%16]; ds=dict(zip(('b1','b2','fr','pa'),m)); ds[t]=d
                    j=dict(id='turn%s|turn|%d%s|%s|%d'%(' long' if lt else '',ph,d,t,s),phase=ph,load='A',act='bd' if ph==3 else 'b',to='b',seed=97000+s*50+ph*10+(d=='<'),turn=t)
                    if ph==3: j['dirs']=ds
                    else: j['way']=1 if d=='>' else -1
                    o.append(dict(s=s,page=pg,var={'gone':[],'add':['TB'],'lt':1 if lt else 0},par={},j=j,size=8,warm=[600,900]))
    return o
SETS['turn']=dict(gen=turns)
def cre(pg='frozen.html'):
    o=[]
    for rn,row in {'new':F()}.items():
        for ph in(2,3):
            for load in('Creston','both'):
                for mi,m in enumerate(M3 if ph==3 else ['>','<']):
                    for s in range(3 if ph==3 else 16):
                        for to in 'nb':
                            j=dict(id='|'.join([rn,'cre',str(ph)+load+m,to,str(s)]),phase=ph,load=load,act='bn' if ph==2 else 'bdn',to=to,seed=98000+s*100+mi*4+(to=='n'))
                            if ph==3: j['dirs']=dict(zip(('b1','b2','fr','pa'),m))
                            else: j['way']=1 if m=='>' else -1
                            o.append(dict(s=s,page=pg,var=row['var'],par={},j=j,size=8,warm=[1500,1800]))
    return o
SETS['cre']=dict(gen=cre); SETS['cre2']=dict(gen=lambda:[x for x in cre('dev8.html') if x['s']<6 and x['j']['phase']==2])
SETS['turn2']=dict(gen=lambda:[x for x in turns('dev8.html') if x['s']<4])
D8=lambda **k:dict(N(**k),page='dev8.html')
S('t8',{'r0':D8(rest=0),'r2':D8(rest=0,r2=1),'rest1':D8(rest=1)},['four'],5,68200,size=6)
S('q11',{'base':B,'r0':D8(rest=0),'r2':D8(rest=0,r2=1)},['one','four'],40,68600,phase=2,act='b',size=10)
D10=lambda **k:dict(N(**k),page='dev10.html')
S('q12',{'d7':D7(slot2=1800),'d10':D10(rest=0),'d10r':D10(rest=0,r2=1),'d10x':D10(rest=0,rlx=0)},['four','two'],10,68600,phase=2,act='b',size=5)
D11=lambda **k:dict(N(**k),page='dev11.html')
S('t9',{'base':B,'r0':D11(rest=0),'r2':D11(rest=0,r2=1),'r0s0':D11(rest=0,slot=0)},['four'],5,68200,size=5)
S('t10',{'base':B,'d7':D7(pw=3,slot=600),'g1':D11(rest=0),'g0':D11(rest=0,gk=0),'g0s0':D11(rest=0,gk=0,swap=0),'g1s0':D11(rest=0,swap=0),'g1p0':D11(rest=0,pdn=0)},['four'],4,68200,size=4)
D12=lambda **k:dict(N(**k),page='dev12.html')
S('t11',{'base':B,'e0':D12(rest=0),'e0r1':D12(rest=1),'r1d16':D12(rest=1,depth=16,work=40000),'r1d16p6':D12(rest=1,depth=16,work=40000,pw=6),'r0d16':D12(rest=0,depth=16,work=40000)},['four'],4,68200,size=4)
D13=lambda **k:dict(N(**k),page='dev13.html')
S('t12',{'c0r1':D13(rest=1),'c0r0':D13(rest=0),'c0r1n0':D13(rest=1,nbs=0),'c0r1e1':D13(rest=1,enro=1)},['four'],4,68200,size=4)
S('t13',{'c0r0n0':D13(rest=0,nbs=0),'c0r0n0p6':D13(rest=0,nbs=0,pw=6),'c0r1n0p6':D13(rest=1,nbs=0,pw=6)},['four'],4,68200,size=4)
D14=lambda **k:dict(N(**k),page='dev14.html')
S('q14',{'d10':D10(rest=0),'d14':D14(),'d14s0':D14(slot2=0)},['one','two','four'],20,68700,phase=2,act='b',size=8)
S('q15',{'base':B,'d14':D14()},['one','four'],16,68900,phase=2,act='bcn',size=8)
SETS['turn3']=dict(gen=lambda:[x for x in turns('dev14.html') if x['s']<4])
SETS['cre3']=dict(gen=lambda:[x for x in cre('dev14.html') if x['s']<2])
D15=lambda **k:dict(N(**k),page='dev15.html')
S('q16',{'base':B,'d15':D15()},['one','four'],12,68900,phase=2,act='bcn',size=6)
S('q17',{'d15':D15(),'r0':D15(r22=0),'rx0':D15(rlx=0),'p2off':D15(p2=0),'dp':D15(depth=16,work=40000),'pw3':D15(pw2=3)},['four'],8,68900,phase=2,act='bcn',size=6)
D16=lambda **k:dict(N(**k),page='dev16.html')
S('t16',{'base':B,'s600':D16(),'s900':D16(slot=900)},['oneb'],10,69500,size=8)
NW={'new':F()}
S('fm',FB,['ten'],2,99000,size=4,extra={'fixed':1})
S('fe1',NW,['four'],1,99100,size=4,extra={'err':30})
S('fe2',NW,['four'],1,99200,size=4,extra={'late':20})
S('fe3',NW,['four'],1,99300,size=4,extra={'miss':20})
S('fe4',NW,['four'],1,99400,size=4,extra={'err':30,'late':20,'miss':20})
S('fe5',NW,['four'],1,99500,size=4,extra={'hand':['fr',900]})
S('fe6',NW,['four'],10,99600,phase=2,act='b',size=8,extra={'err':30,'late':20,'miss':20})
S('fp1',FB,['one','four'],24,99700,phase=1,act='b',size=8)
# ---- SHORT: the machine is full, fewer starts per set (same seeds as above, results stay valid)
def short(k,n,drop=(),kinds=None,size=None):
    q=SETS[k]; q['n']=n; q['rows']={a:b for a,b in q['rows'].items() if a not in drop}
    if kinds: q['kinds']=kinds
    if size: q['size']=size
short('f31',16,('plan never rests','new never rests')); short('f34',8); short('f22',32); short('f3h',4); short('f32',8,('new never rests',)); short('f3t',3,('new never rests',))
short('f3a',4); short('f3c',8,('new never rests, no C',)); short('f2t',16,('new never rests',)); short('f2a',32); short('f2c',32,('new never rests, no C',)); short('f2a4',16); short('f3a4',2); short('f3c4',4,kinds=['four'])
SETS['f31n']=dict(SETS['f31'],n=8,rows={'plan never rests':dict(B,par={'slot':0}),'new never rests':F(slot=0,slot2=0)})
O=dict(clr=0,nbs=0,enr=0,inr=0,swap=0,pdn=0)
S('ab1',{'plan':B,'new':F(),'clr0':F(clr=0),'nbsenr0':F(nbs=0,enr=0),'inr0':F(inr=0),'swap0':F(swap=0,pdn=0),'rest1':F(rest=1),'off':F(**O),'off rest1':F(rest=1,**O)},['oneb'],16,69600,size=8)
NT=dict(page='frozen.html',var={'gone':[],'add':[]},par={'rest':1})
S('nt1',{'plan':B,'new':F(),'new without TB':NT},['one','four'],16,69800,phase=2,act='b',size=8)
S('ab4',{'plan':B,'new':F(),'off':F(**O),'off rest1':F(rest=1,**O),'off swap':F(**dict(O,swap=20)),'off swap pdn':F(**dict(O,swap=20,pdn=2))},['four'],5,69650,size=5)
for k in('f31','f34','f21','f22'): SETS[k]['rows']=dict(SETS[k]['rows'],**{'new without TB':NT})
SETS['f22']['rows'].pop('new goes around, no rest'); SETS['f34']['n']=8; SETS['f31']['n']=16
