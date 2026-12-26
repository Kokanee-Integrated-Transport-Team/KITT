# ---------------------------------------------------------------- page 3: search
F=[q for q in E['fronts'] if q]; dep=E['depth']; W=600; H=198; nl=len(F); gx=lambda i:44+i*(W-90)/(nl-1)
lo,hi=418,470; gv=lambda v:24+(min(v,hi)-lo)/(hi-lo)*(H-62)
b=''
for v in range(420,461,10): b+=ln(26,gv(v),W,gv(v),LT,.8)+tx(20,gv(v)+4,v,12,'end')
est=lambda n:n['v']+n['b']
pos_={}
for i,row in enumerate(F):
    for k,n in enumerate(row): pos_[i,k]=(gx(i),gv(est(n)))
for i,row in enumerate(F):
    for k,n in enumerate(row):
        if i: x1,y1=pos_[i-1,n['up']]; x2,y2=pos_[i,k]; b+=ln(x1,y1,x2,y2,'#c4c7cd' ,.7)
for i,row in enumerate(F):
    for k,n in enumerate(row):
        x,y=pos_[i,k]
        b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{3.3 if n["full"] else 2.2}" fill="{"#1f7a45" if n["full"] else "#8f9196"}"/>'
wn=[(i,k) for i,row in enumerate(F) for k,n in enumerate(row) if n['win']]
b+=pl([pos_[w] for w in wn],C['BEER-02'],2.6)
lab={}
seq=E['seq']; frm_=['A (1)','west (12)','loop (14)','kitchen (3)','lounge (11)']; to=['kitchen (3)','lounge loop (14)','A (1)','D (6)','kitchen (4)']
for j,w in enumerate(wn):
    x,y=pos_[w]; b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="{C["BEER-02"]}" stroke="#fff"/>'
x,y=pos_[wn[-1]]; b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#1f7a45" stroke="#fff"/>'
for i in range(nl):
    b+=tx(gx(i),H-8,i,13,'middle',600)
    if 1<=i<=5: q=seq[i-1]; b+=tx(gx(i),H+7,q['train'],12,'middle',600,C[q['train']])+tx(gx(i),H+21,['A to 3','12 to 14','14 to A','3 to D','11 to 4'][i-1],12,'middle')
b+=tx(gx(0),H+7,'start',12,'middle')+tx(gx(6)-30,H+7,'only dearer plans left',12)
for i,v,l in ((1,501,'501'),(6,638,'497 to 638'),(7,580,'500 to 580')): b+=tx(gx(i)+(7 if i<7 else 38),gv(999)+(4 if i<7 else -8),l,12,'start' if i<7 else 'end')
b+=f'<circle cx="200" cy="{H+37}" r="2.4" fill="#8f9196"/>'+tx(208,H+41,'part plan kept',12)+f'<circle cx="310" cy="{H+37}" r="3.6" fill="#1f7a45"/>'+tx(318,H+41,'complete and safe',12)+ln(432,H+37,452,H+37,C['BEER-02'],2.6)+tx(458,H+41,'plan taken',12)
b+=tx(0,H+41,'number of movements in the plan',12,'start',400,GR)+tx(0,10,'Cost so far + least cost still to come. Best at the top; values above 470 at the lower edge.',12,'start',400,GR)
tree=svg(W,H+46,b,'Search tree of the example')
dd=dep[:nl]
t4=table(['After movement No.']+[str(i+1) for i in range(len(dep))],[
 ['Movements timed']+[f'{q["cand"]}' for q in dep],['Refused: track under a standing train']+[q['refused'] for q in dep],['Dearer than the best plan so far']+[q['dear'] for q in dep],['Same places, same time: dropped']+[q['same'] for q in dep],['Part plans kept, at most 40']+[q['kept'] for q in dep]],'num',['215px']+['auto']*len(dep))
P_=E['parts']; a1=next(s for s in E['seq'] if s['train']=='BEER-01' and s['to']=='WT')['end']
t5=table(['Cost term','How it is calculated','Here'],[
 ['Order','(1 + age / 300 s, at most 6) &times; time of delivery','398.0'],
 ['Empty beer train','0.25 &times; time back at A + 0.006 &times; each second lost','39.4'],
 ['Long train','0.02 &times; each second lost (129 s); up to 0.32 after a long stand','2.6'],
 ['Detour','0.02 &times; penalty of the track: 90 s for 14 to 16, 12 s sidings, 100 s long trains in 6','1.8'],
 ['Idle train moved','3 per movement while a beer is on order','3.0'],
 ['Beer behind a long train','3 &times; each second waited','0'],
 ['Order not delivered','weight &times; (400 + 20 &times; movements still missing)','0'],
 ['<b>Total</b>','1 = one second of a new order','<b>444.8</b>']],'cost',['25%','62%','13%'])
S_=D['searches']
t6=table(['Three plans for one order to D','Delivered','Tries','Cost','Result'],[
 ['BEER-01, now running past A on the bypass','no plan with a delivery',f'{S_[0]["tried"]:,}',f'{S_[0]["cost"]:.0f}','rejected: + 100,000'],
 ['BEER-02 at A, locomotive first: FREIGHT-01 is head-on','no plan with a delivery',f'{S_[1]["tried"]:,}',f'{S_[1]["cost"]:.0f}','rejected: + 100,000'],
 ['<b>BEER-02 at A, car first, 20 scale mph</b>','<b>398 s</b>',f'{S_[2]["tried"]:,}','<b>444.8</b>','<b>taken</b>']],'',['44%','20%','9%','9%','18%'])
t6b=table(['Complete plans compared for this train','Cost','Difference'],[
 ['Plan taken','444.8',''],['FREIGHT-01 goes on to 5 instead of 4','444.8','equal: the first one found stays'],['BEER-02 is sent as far as 5 before FREIGHT-01 is planned','445.1','+ 0.3'],['PASS-01 changes to siding 7, BEER-01 stays in 14','540.1','+ 95.3: BEER-01 not back at A']],'',['58%','10%','32%'])
how='''<h2>One round of the search</h2><ol><li><b>Extend:</b> every part plan &times; every train &times; its 7 to 9 best movements.</li><li><b>Time</b> each one behind all earlier movements (previous page).</li><li><b>Drop</b> the impossible, the dearer and the doubles (same places, within 4 s).</li><li><b>Rank</b> by cost so far + least cost still to come: unavoidable wait of the beer, 6 per movement still missing.</li><li><b>Keep 40</b> (layout map: 120); 14 without an order.</li><li><b>Stop</b> when nothing cheaper is left, after 11 movements, or after 15,000 tries once a plan exists.</li></ol>'''
page('Dispatcher: How the Search Builds a Joint Plan','The search adds one movement of one train at a time, keeps the 40 most promising part plans and ends with the cheapest complete one.',
 f'<div class="r"><div style="width:600px"><h2>One beer, A to D: a free way for every train would cost 422, the plan costs 445</h2>{tree}<div style="margin-top:6px">{t4}</div><div style="margin-top:7px">{t6b}</div></div><div style="width:340px">{how}<h2 style="margin-top:6px">Cost of the plan taken</h2>{t5}</div></div><div style="margin-top:7px">{t6}</div><p class="st" style="margin-top:5px"><b>Which train gets the order:</b> the oldest order first; each free beer train is planned both ways round; lowest cost wins. Car first is used only if it saves more than 5 and only by a locomotive that has passed its reversing test (none has yet). <b>If no plan delivers the beer:</b> search again with 56 part plans and 15 movements, then with 70 and no laps for long trains.</p>')

