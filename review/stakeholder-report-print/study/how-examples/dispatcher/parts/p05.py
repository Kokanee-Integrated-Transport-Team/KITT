# ---------------------------------------------------------------- page 5: cost and choice of train
FREE={'order':393.46,'home':28.25}; P_=E['parts']; assert abs(FREE['order']+FREE['home']-E['fronts'][0][0]['v'])<.01
W=470; H=205; b=''; bars=[('Free way',421.71,None),('Order',P_['order']-FREE['order'],C['BEER-02']),('BEER-01',P_['home']-FREE['home'],C['BEER-01']),('FREIGHT-01',P_['lost'],C['FREIGHT-01']),('Detour',1.8,GR),('Idle train',3.0,GR),('Plan',E['cost'],None)]
gy=lambda v:H-(v-415)*(H-24)/32; bw=48; st_=(W-34)/7
for v in range(415,446,10): b+=ln(30,gy(v),W,gy(v),LT,.8)+tx(25,gy(v)+4,v,12,'end')
z=421.71
for i,(n,v,c_) in enumerate(bars):
    x=36+i*st_
    if c_ is None: y1,y2=gy(v),gy(415); b+=rc(x,y1,bw,y2-y1,'#8f9196' if i==0 else '#3d3f44')+tx(x+bw/2,y1-5,f'{v:.1f}',12.5,'middle',600)
    else: b+=rc(x,gy(z+v),bw,gy(z)-gy(z+v),c_)+tx(x+bw/2,gy(z+v)-5,f'+ {v:.1f}',12.5,'middle',600); z+=v
    b+=tx(x+bw/2,H+14,n,12,'middle')
    if i<6: yk=gy(z if c_ else v); b+=ln(x+bw,yk,x+st_,yk,GR,.8)
for i,l in ((1,'start loss 5 s'),(2,'waits 36 s'),(3,'loses 129 s'),(4,'loop 14'),(5,'moved')): b+=tx(36+i*st_+bw/2,H+28,l,12,'middle',400,GR)
assert abs(z-E['cost'])<.02,z
wf=svg(W,H+33,b,'From the cost of a free way to the cost of the plan')
b=''; X0=40; X1=300; lx_=lambda a:X0+a*(X1-X0)/2100; ly2=lambda w:12+(math.log10(8)-math.log10(w))*(H-12)/(math.log10(8)-math.log10(.004))
for v in (.01,.1,1,6): b+=ln(X0,ly2(v),X1,ly2(v),LT,.8)+tx(X0-5,ly2(v)+4,v,12,'end')
for a in (0,600,1200,1800): b+=ln(lx_(a),12,lx_(a),H,LT,.8)+tx(lx_(a),H+14,f'{a:,}',12,'middle')
b+=tx((X0+X1)/2,H+28,'age of the order, or standing time of the train, s',12,'middle',400,GR)
b+=pl([(lx_(a),ly2(1+min(5,a/300))) for a in range(0,2101,20)],C['BEER-02'],2.8)
b+=pl([(lx_(a),ly2(.02*(1+max(0,min(15,(a-600)/150))))) for a in range(0,2101,20)],C['FREIGHT-01'],2)
for w,c_ in ((3,RED),(.6,C['BEER-01']),(.25,C['BEER-01']),(.1,C['BEER-01']),(.03,C['FREIGHT-01']),(.006,C['BEER-01'])): b+=ln(X0,ly2(w),X1,ly2(w),c_,1.2,'stroke-dasharray="5 3"')
for w,l,dy in ((6,'6: order, 1 to 6 with age',0),(3,'3: beer waits for a long train',2),(.6,'0.6: next order, back to A',0),(.25,'0.25: empty train back at A',3),(.1,'0.1: back, no order waiting',3),(.03,'0.03: long train to its siding',4),(.006,'0.006: empty train, second lost',2)): 
    b+=tx(X1+6,ly2(w)+dy+3,l,12,'start',600 if w==6 else 400,C['BEER-02'] if w==6 else C['FREIGHT-01'] if w in(.2,.03) else RED if w==3 else INK)
b+=tx(lx_(60),ly2(.02)+15,'0.02 to 0.32: long train, second lost',12,'start',400,C['FREIGHT-01'],'stroke="#fff" stroke-width="4" paint-order="stroke"')
wc=svg(W,H+33,b,'Weights of the cost terms over age')
t5=table(['Cost term','How it is calculated','Free way','Plan'],[
 ['Order','(1 + age / 300 s, at most 6) &times; time of delivery','393.5','398.0'],
 ['Empty beer train','0.25 &times; time back at A + 0.006 &times; each second lost','28.3','39.4'],
 ['Long train','0.02 &times; each second lost, up to 0.32 after a long stand','0','2.6'],
 ['Detour','0.02 &times; penalty: 90 s for 14 to 16, 12 s for sidings 7 and 10, 100 s for long trains in 6','0','1.8'],
 ['Idle train moved','3 per movement while a beer is on order','0','3.0'],
 ['Beer behind a long train','3 &times; each second waited','0','0'],
 ['Goal not reached','weight &times; (400 + 20 &times; movements missing)','0','0'],
 ['<b>Total</b>','1 = one second of a new order','<b>421.7</b>','<b>444.8</b>']],'',['24%','56%','11%','9%'])
S_=D['searches']
t6=table(['Which train for the order to D','Tries','Cost','Result'],[
 ['BEER-01, running past A in 13',f'{S_[0]["tried"]:,}',f'{S_[0]["cost"]:.0f}','no delivery: +100,000'],
 ['BEER-02, locomotive first: FREIGHT-01 is head-on',f'{S_[1]["tried"]:,}',f'{S_[1]["cost"]:.0f}','no delivery: +100,000'],
 ['<b>BEER-02, car first, 20 scale mph</b>',f'{S_[2]["tried"]:,}','<b>444.8</b>','<b>398 s: taken</b>']],'',['53%','9%','9%','29%'])
t6b=table(['Complete plans compared for BEER-02, car first','Cost','Because'],[
 ['Plan taken','444.8',''],['FREIGHT-01 goes on to 5 instead of 4','444.8','equal: first found stays'],['BEER-02 planned to 5 before FREIGHT-01','445.1','delivery 0.3 s later'],['BEER-02 leaves D again for 8','448.3','+ 3: idle train moved'],['PASS-01 to siding 7, BEER-01 stays in 14','540.1','+ 100: BEER-01 not at A']],'',['54%','11%','35%'])
how=f'''<h2>How an order gets its train</h2><ol style="margin-top:2px">
<li>Orders are taken by age, the oldest first.</li>
<li>For each free beer train a whole plan for all trains is calculated, with the orders already given out. A train that stands clear of the turnouts is calculated both ways round.</li>
<li>Added: 100,000 for each order the plan does not deliver; 200 if the loaded train waiting at D would go elsewhere.</li>
<li>The cheapest wins. If it may not take the order yet because its new rank would lock trains in, the next one may, if at most 30 dearer; otherwise it is tried again every 5 s, and after 20 s given in any case.</li>
<li>Car first must be more than 5 cheaper, and the locomotive must have passed its reversing test. None has yet.</li>
<li>The order stays with its train. A second order waits: it adds the goal &ldquo;back to A&rdquo; with weight 0.6.</li></ol>'''
page('Dispatcher: What a Plan Costs, and Which Train Gets the Order','Every plan gets one number: seconds until each beer is delivered, plus small amounts for everything else. The lowest number wins.',
 f'<div class="r"><div style="width:470px"><h2>From a free way to the plan: where 23 points come from</h2>{wf}</div><div style="width:470px"><h2>Weight per second</h2>{wc}</div></div><div class="r" style="margin-top:5px"><div style="width:530px">{t5}<div style="height:7px"></div>{t6b}</div><div style="width:410px">{how}<div style="height:6px"></div>{t6}</div></div><p class="st"><b>If no plan delivers the oldest beer:</b> search again with 56 part plans and 15 movements, then with 70 and no laps for long trains. The weights are settings chosen by simulation, not derived.</p>')

