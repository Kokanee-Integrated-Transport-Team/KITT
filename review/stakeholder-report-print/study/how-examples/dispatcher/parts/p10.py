# ---------------------------------------------------------------- page 10: planning again, faults, limits
PN=json.load(open(HERE+'plans.json'))['plans']; W=600; H=176; L0=40; gx=lambda t:L0+t*(W-L0-8)/410; gy=lambda v:18+(414-v)*(H-30)/20
b=''
for v in (396,400,404,408,412): b+=ln(L0,gy(v),W,gy(v),LT,.8)+tx(L0-6,gy(v)+4,v,12,'end')
for t in range(0,401,50): b+=tx(gx(t),H+10,t,12,'middle')
b+=tx((L0+W)/2,H+25,'plan made, seconds after the order',12,'middle',400,GR)+tx(0,11,'Delivery expected at, s',12,'start',400,GR)
b+=ln(L0,gy(400),W,gy(400),RED,1.4,'stroke-dasharray="6 4"')
p=[(0,398.0)]+[(q['t'],q['done']) for q in PN if q['done']]
b+=pl([(gx(t),gy(v)) for t,v in p],C['BEER-02'],2)
ev={0:1,3:2,5:2,32:3,34:4,185:5}
for t,v in p: b+=f'<circle cx="{gx(t):.1f}" cy="{gy(v):.1f}" r="{4.2 if t in ev else 3}" fill="{C["BEER-02"] if t in ev else "#fff"}" stroke="{C["BEER-02"]}" stroke-width="1.5"/>'
tg='stroke="#fff" stroke-width="4" paint-order="stroke"'
b+=tx(gx(62),gy(411.8)+4,'55 s: 412 s expected. BEER-02 was in section a, which reports no place of its own:',12,'start',400,INK,tg)+tx(gx(62),gy(411.8)+19,'the plan counted from the end of section 1. Corrected with the next report.',12,'start',400,INK,tg)
b+=tx(gx(300),gy(400)-7,'delivered after 400 s',12.5,'middle',600,RED,tg)
b+=f'<circle cx="{gx(170)}" cy="{gy(407)}" r="4.2" fill="{C["BEER-02"]}"/>'+tx(gx(170)+9,gy(407)+4,'cause: order 0 s, loading 3 s, car first asked 5 s, loaded',12)+tx(gx(170)+9,gy(407)+18,'32 s, direction reported 34 s, freight train to rest 185 s',12)+f'<circle cx="{gx(170)}" cy="{gy(407)+31}" r="3" fill="#fff" stroke="{C["BEER-02"]}" stroke-width="1.5"/>'+tx(gx(170)+9,gy(407)+35,'no change: after 20 s',12)
exp=svg(W,H+29,b,'Expected delivery at every new plan of the example')
# late and lost, to scale for block 4
b=''; due=(LEN['S1']-2)/M; la=(due*M*1.3+15)/M; lo_=(due*M*2+30)/M; W2=600; fx=lambda m_:4+m_*(W2-12)/22
for a_,z_,f_ in ((0,due,'#eef6f0'),(due,la,'#f4f5f7'),(la,lo_,'#fdf0d5'),(lo_,22,'#fbdfe2')): b+=rc(fx(a_),18,fx(z_)-fx(a_),22,f_)
b+=tx(fx(due/2),33,'report not due yet',12,'middle')+tx(fx((due+la)/2),33,'waited for',12,'middle')+tx(fx((la+lo_)/2),33,'late: planned as standing 60 s',12,'middle')+tx(fx((lo_+22)/2),33,'every train holds',12,'middle',600,RED)
for v,l in ((0,'0'),(due,f'due {due:.1f} m'),(la,f'1.3 &times; due + 0.42 = {la:.1f} m'),(lo_,f'2.0 &times; due + 0.83 = {lo_:.1f} m')): b+=ln(fx(v),14,fx(v),44,INK,1.4)+tx(fx(v)+(0 if v else -4),57,l,12,'middle' if v and v!=due else 'start' if not v else 'end')
b+=tx(4,10,'Block 4: distance calculated since the last report, to scale',12,'start',400,GR)
esc=svg(W2,62,b,'When a missing report counts as late and as lost')
t8=table(['A new plan is made','When'],[['Nothing has changed','after 20 s'],['New order or stage, train late or stopped by hand, block closed, refusal, long train sent to rest, direction changed','at once, but at least 1.5 s after the last plan'],['No proven plan in force','every 5 s'],['Turn of a long train to run a lap','at most every 900 s; none starts while a beer is on order, unless it has stood for 1,500 s']],'',['54%','46%'])
t9=table(['What goes wrong','What the program does'],[
['Train seen where it has no permission','every train holds, then a plan from the new place'],
['Train missing from the reports, or two with one address','every train holds until an operator has settled it'],
['Given block turns unknown or occupied','train stops before it, or on the turnout'],
['Refused for a meet for 15 s','the other train is held, so the first can go'],
['No plan for 120 s','plans without the right-of-way rules; trains close up as far as those allow'],
['Change of direction not reported','the train holds; after 30 s a notice to the operator'],
['Error in the planner itself','every train holds, with the reason shown']],'',['46%','54%'])
t10=table(['Computing time per plan','Typical','Longest'],[['Layout map, one order, 64 runs','9 ms','0.6 s'],['Layout map, 720 runs, up to 30 orders/h','32 ms','8.4 s'],['Control program, desktop computer','0.1 s','4.4 s'],['Raspberry Pi 5, planned to run it','not measured','not measured']],'',['60%','20%','20%'])
t11=table(['Beer delivery time, simulated','Median','90 %','Longest'],[['One order to B, 31 beers','106 s','119 s','146 s'],['One order to D, loaded train there, 33','31 s','31 s','266 s'],['Four orders at once, 192 beers','356 s','667 s','1,068 s']],'',['53%','15%','15%','17%'])
NP=sum(q['t']<400 for q in PN); n0=sum(q['tried'] for q in D['searches'])
page('Dispatcher: When It Plans Again, Faults and Limits','No plan is kept for long: every report can change it, and what the program does not understand stops the trains.',
 f'<div class="r"><div style="width:600px"><h2>The example: {NP} plans until delivery, each from the latest reports</h2>{exp}<h2 style="margin-top:3px">When a report does not come</h2>{esc}</div><div style="width:340px">{t8}<ul style="margin-top:6px"><li><b>Track already given</b> stays given. Only the movements after it are planned anew.</li><li><b>While it calculates,</b> no new track is given: trains run to the end of what they hold and stop there.</li></ul></div></div><div class="r" style="margin-top:7px"><div style="width:500px">{t9}<div style="height:7px"></div>{t11}</div><div style="width:440px">{t10}<ul style="margin-top:4px"><li><b>First decision of the example:</b> {n0:,} tries. At 29,000 per second, measured on a desktop computer: 0.6 s.</li></ul><h2 style="margin-top:6px">Limits known today</h2><ul><li><b>No automatic stop at the block end.</b> Without it 7 of 8 runs were unsafe at 30 % speed error, 2 of 8 at 10 %, 1 of 8 at 5 %, none at exact speed.</li><li><b>Circling:</b> at 30 orders/h, 3 of 48 runs had both empty beer trains circle past A for 3 h. Cause found (step 4 of the search), correction tested in 48 runs, not yet in the program.</li><li><b>An order stays with its train.</b> With four orders the train at D is sometimes sent to B; the order for D then waits 9 min.</li><li><b>Two beer trains carry 20 to 23 beers/h</b> at most.</li></ul></div></div><p class="st">Delivery times: layout map, Phase 3, stops of 30 s, without right-of-way rules and exact stopping.</p>')

