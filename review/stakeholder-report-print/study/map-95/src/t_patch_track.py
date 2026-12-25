"""patch_track.py <name...>: builds index_<name>.html from track_base.html (= final page of map-dispatch) with new track.
S2 long siding beside S1. S3 the same siding, but from K1 on (whole east side of the kitchen double). CO cut-off from the wye to the kitchen, past the wellness room.
SC short cut-off: L3 and the west end of N2 as they are drawn, plus one curve. WP second track through the wellness room. LS long siding in the lounge. A2 straight track at Arrival."""
import io,sys,json
D='C:/Users/Matthew/Ron/out-2026-12-24/map-95-track/'
S0="M608 296 H612 C627 296 637 308 652 308"
PATH={'S2':'M891.4 440 V458.6 A20.2 20.2 0 0 1 871.2 478.8 H616 C603 478.8 599 469.8 586 469.8',
 'S3':'M891.4 330 C891.4 345 900.4 345 900.4 360 V449.6 A29.2 29.2 0 0 1 871.2 478.8 H616 C603 478.8 599 469.8 586 469.8',
 'CO':S0+' H869.4 A22 22 0 0 1 891.4 330',
 'WP':S0+' H754.3 A20.2 20.2 0 0 0 774.5 287.8 V195.7 A20.2 20.2 0 0 1 794.7 175.5 H842.8 A20.2 20.2 0 0 1 863 195.7 V274 C863 304 891.4 300 891.4 330',
 'SC':'M725 296 H861.4 A30 30 0 0 1 891.4 326 V330',
 'LS':'M463 296 C494 296 498 246 529 246 H659 C690 246 694 296 725 296',
 'A2':'M586 469.8 H529.7 A20.2 20.2 0 0 1 509.5 449.6 V414.8 A28.6 28.6 0 0 0 480.9 386.2 H452'}
END={'S2':['JC',36,'TS',27],'S3':['K1',28,'TS',27],'CO':['WY',28,'K1',24],'WP':['WY+TL',205,'K1+TE',68],'SC':['TW+TL+N20+TE',150,'K1',60],'LS':['P2',33,'TW',27],'A2':['TS',38,'P3',46]}
def build(name,feat,extra=None,src='track_base.html'):
    F=[f for f in feat if f in PATH]; h=io.open(D+src,encoding='utf-8',newline='').read(); has=lambda *k:any(x in F for x in k)
    def sub(a,b,n=1):
        nonlocal h
        assert h.count(a)==n,(h.count(a),a[:110]); h=h.replace(a,b)
    if F:
        q=lambda L:','.join("'%s'"%k for k in L)
        sub("NA:'M528 296 H608'}","NA:'M528 296 H608',"+','.join("%s:'%s'"%(k,PATH[k]) for k in F)+"}")
        sub("NA:['WY',40,'WY',40]}","NA:['WY',40,'WY',40],"+','.join("%s:%s"%(k,json.dumps(END[k])) for k in F)+"}")
        # the turnout zones at both ends of the old sections grow where a new track leaves beside them
        if has('S2'): sub("S1:['JC',2,'TS',15]","S1:['JC',28,'TS',27]"); sub("S1:'b',","")
        if has('S3'): sub("S1:['JC',2,'TS',15]","S1:['JC',2,'TS',27]"); sub("CM:['K1',11,","CM:['K1',28,"); sub("CR:['K1',14,","CR:['K1',18,")
        n1=[28 if has('CO','WP') else 10,27 if has('LS') else 10]; sub("N1:['WY',10,'TW',10]","N1:['WY',%d,'TW',%d]"%tuple(n1))
        if has('CO','WP','SC'): sub("E1:['TE',40,'K1',12]","E1:['TE',40,'K1',%d]"%(23 if has('SC') else 20))
        if has('WP'): sub("N2:['TE',40,'TL',10]","N2:['TE',58,'TL',10]"); sub("HX=[['h1','WA',at0('WA',800,147.5)],","HX=[['h1','WP',at0('WP',800,175.5)],['h2','WP',at0('WP',863,277)],['h1','WA',at0('WA',800,147.5)],")
        if has('A2'): sub("V501 Q546 527 522 527 Q496.5 527 496.5 501 V414.8","V510 Q546 536 522 536 Q496.5 536 496.5 510 V414.8"); sub("ARRS:['TS',30,'P3',10]","ARRS:['TS',42,'P3',34]")
        # several names per turnout stretch, where a crossing belongs to it
        sub("c.push({a:0,b:L,r:[...new Set([a,b])],t:1});","c.push({a:0,b:L,r:[...new Set([...a.split('+'),...b.split('+')])],t:1});")
        sub("c.push({a:0,b:al,r:[a],t:1});","c.push({a:0,b:al,r:a.split('+'),t:1});"); sub("c.push({a:L-bl,b:L,r:[b],t:1})}","c.push({a:L-bl,b:L,r:b.split('+'),t:1})}")
        sub("OFF=/^(ARRS|","OFF=/^(%s|ARRS|"%'|'.join(F)); sg=[k for k in F if k!='SC']
        if sg: sub("for(const s of ['N1','N2','WE',","for(const s of [%s,'N1','N2','WE',"%q(sg)); sub("sig.push({s,f,r,o:","sig.push({s,f,r:r.split('+')[0],o:")
        # which place leads to which
        J="const add=(a,b,...p)=>{(LK[a]=LK[a]||{})[b]=p};"
        for s in ('S2','S3'):
            if has(s): J+="LK.%s={...LK.S1};"%s
        if has('S2'): J+="for(const a of ['NW',...(n?['NL']:[])])add(a,'S2','S2');"
        if has('S3'): J+="add('WE','S3','E1','S3');"
        if has('A2'): J+="for(const a of ['S1','S2','S3'])if(LK[a])add(a,'A2','A2');LK.A2={...LK.ARRS};"
        J+="const KX=Object.entries(LK.WE).filter(e=>e[0]!=='N2').map(([b,p])=>[b,p.slice(1)]);"
        for k in ('CO','WP'):
            if has(k): J+="for(const a of ['NM','NS'])add(a,'%s','NB','NA','%s');for(const a of ['WC','WB'])add(a,'%s','WJ','WTOP','%s');for(const [b,p] of KX)add('%s',b,...p);"%(k,k,k,k,k)
        if has('SC'): J+="for(const [b,p] of KX)add('N1',b,'SC',...p);"
        if has('LS'): J+="for(const a of ['NM','NS'])add(a,'LS','LS');add('LS','WW','L1','WW');"
        sub("SD=Object.keys(LK);RV={};",J+"SD=Object.keys(LK);RV={};")
        # the plain way of a train that has no plan (signals without a train, estimates)
        f={'S2':"S2:K?'WLOW':'ARRS'",'S3':"S3:K?'WLOW':'ARRS'",'A2':"A2:ss()",'CO':"CO:cs()",'WP':"WP:cs()",'SC':"SC:cs()",'LS':"LS:'L1'"}; b={'S2':"S2:nl()",'S3':"S3:'E1'",'A2':"A2:'S1'",'CO':"CO:K?'WTOP':'NA'",'WP':"WP:K?'WTOP':'NA'",'SC':"SC:'N1'",'LS':"LS:nn()"}
        sub("return[f?{","return[f?{"+','.join(f[k] for k in F)+","); sub(" :{N1:K?"," :{"+','.join(b[k] for k in F)+",N1:K?")
        # old step-by-step logic: same preferences on the new track
        if has('S2','S3'): sub("if(p==='S1'&&t.dir!==false","if(/^S[123]$/.test(p)&&t.dir!==false")
        if has('A2'): sub(":s==='ARRS')",":s==='ARRS'||s==='A2')"); h=h.replace("kitchen:{N2:90,ARRS:90,","kitchen:{N2:90,A2:90,ARRS:90,").replace("kitchen:['N2','ARRS',","kitchen:['N2','ARRS','A2',")
        if has('CO','WP'): sub("||p==='N1'&&t.dir===false&&","||/^(N1|CO|WP)$/.test(p)&&t.dir===false&&")
        if has('SC'): sub("okMove=(P,i,m)=>P.every((q,j)=>j===i||q!==m.to&&!m.via.includes(q))","okMove=(P,i,m)=>{if(m.sc===undefined)m.sc=m.g.some(e=>e[0]==='SC');return P.every((q,j)=>j===i||q!==m.to&&!m.via.includes(q)&&!(m.sc&&q==='N2'))}")
        # long trains keep out of the wellness room while there is another way
        if has('CO','WP','SC'):
            sub("if(s==='WQ')c+=a.A","if(t.L>60&&(s==='WT'||s==='WQ'))c+=4;if(s==='WQ')c+=a.A")
            sub("if(t.L>30&&!t.opt.has('south')){av.SM=14;av.SS=0}","if(t.L>30&&!t.opt.has('south')){av.SM=14;av.SS=0}if(t.L>60&&auto&&!PAR.wellness){av.WT=PAR.wt;av.WQ=PAR.wt}if(b){av.CO=PAR.bco;av.WP=PAR.bco}")
            sub("lowb:1,work","lowb:1,bco:0,hard:0,wt:1500,wellness:0,work")
            sub("never:t.job||b||auto&&O?null:NV[L]","never:t.L>60&&auto&&!PAR.wellness?(O?PAR.hard?['WT','WQ']:null:[...NV[L],'WT','WQ']):t.job||b||auto&&O?null:NV[L]")
            sub("FASTS=['N1',","FASTS=[%s,'N1',"%q([k for k in F if k in('CO','WP','SC')]))
        sub("PL={N1:'in the lounge',","PL={CO:'on the kitchen cut-off',WP:'on the second track',S2:'in the Nelson Line siding',S3:'in the kitchen siding',LS:'in the lounge siding',A2:'on the straight track at Arrival',N1:'in the lounge',")
        lg=[k for k in F if k not in('SC','A2')]
        if lg: sub("['NM','NS','SM','SS','S1']:SD","['NM','NS','SM','SS','S1',%s]:SD"%q(lg))
    sub("{av.SM=14;av.SS=0}","{av.SM=PAR.sm;av.SS=0}")
    if 'beamo:0' in h:
        sub("lowb:1,","lowb:1,sm:14,")
        if F: sub("FAST2=['N1',","FAST2=[%s,'N1',"%q(F))
    else:
        # planner: a beer that has to stand behind a long train costs extra: PAR.ws per second, and PAR.wc seconds more for each stop. beamo = width of the search while an order is open
        sub("c*=.02;if(s.gi>=t.goals.length","c*=.02;if(I.ws&&t.goals.length&&t.goals[0].w>=1&&wt>1&&by>=0&&T[by].long)c+=I.ws*(wt+I.wc);if(s.gi>=t.goals.length")
        sub("lowb:1,","lowb:1,sm:14,ws:0,wc:20,beamo:0,"); sub("beam:PAR.beam,","beam:O&&PAR.beamo||PAR.beam,"); sub("lowb:PAR.lowb,depth","lowb:PAR.lowb,ws:PAR.ws,wc:PAR.wc,depth")
    if extra: h=extra(h,sub) or h
    sub("window.kittTest={","window.kittTest={el,ends,LK:()=>LK,")
    io.open(D+'index_%s.html'%name,'w',encoding='utf-8',newline='').write(h); return h
V={'0':[],'a':['S2'],'b':['S2','LS'],'c':['WP'],'d':['CO'],'s':['SC'],'ad':['S2','CO'],'as':['S2','SC'],'ac':['S2','WP'],'e':['S3','CO'],'es':['S3','SC'],'adg':['S2','CO','A2'],'eg':['S3','CO','A2'],'asg':['S2','SC','A2'],'ag':['S2','A2'],'l':['LS'],'esg':['S3','SC','A2'],'g':['A2'],'eg2':['S3','CO','A2']}
BEST=['S3','CO','A2']; SET={'flip:0':'flip:1','rb:0':'rb:1.1','pw:0':'pw:3','beamo:0':'beamo:40','fv:0':'fv:30','sm:14':'sm:60'}
def bake(h,sub):
    for a,b in SET.items(): sub(','+a+',' if a!='sm:14' else 'sm:14,',','+b+',' if a!='sm:14' else 'sm:60,')
    sub("['Working turnouts',2,8,16]","['Working turnouts',2,8,22]"); sub("['Blocks, each with one tag reader',5,10,16]","['Blocks, each with one tag reader',5,10,19]")
if __name__=='__main__':
    if sys.argv[1:]==['best']: build('best',BEST,bake,'track_rules.html'); print('ok best'); sys.exit()
    for n in sys.argv[1:] or V: build(n,V[n[1:] if n[0]=='R' else n],src='track_rules.html' if n[0]=='R' else 'track_base.html'); print('ok',n)
