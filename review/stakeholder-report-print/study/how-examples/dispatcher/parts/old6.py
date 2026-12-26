# ---------------------------------------------------------------- page 6: release
b=''; W=570; bx=26; bw=292; rx=346; rw=W-rx
rows=[('Reports complete and no halt?','every train known, every detection explained',('every train holds','until an operator has settled the cause')),
('Is this train free to run?','no hand stop, no lift at work, direction known',('this train holds','the others go on')),
('Is more track needed yet?','track left &lt; 2 s of running + braking + 0.39 m',('not asked for yet','stays free for other trains')),
('Known clear, and held by no other train?','unknown counts as occupied',('waits before it','asked again in the next cycle')),
('Is it its turn?','no train with an earlier rank still needs it',('waits until that train has passed','the order of the plan stays')),
('Right of way agrees?','next page: turnouts clear, no overtaking, meets',('refused: the train holds','kept for 20 s, a new plan is made')),
('Turnouts confirmed in position?','position switches, not the command',('section set aside, train waits','it goes once they are confirmed'))]
rh=50; y=4
for i,(q,s,(r1,r2)) in enumerate(rows):
    b+=rc(bx,y,bw,37,'#fff',INK,1.2)+tx(bx+9,y+15,q,13,'start',600)+tx(bx+9,y+30,s,12,'start',400,GR)
    b+=f'<circle cx="11" cy="{y+18}" r="9.5" fill="{INK}"/>'+tx(11,y+22.3,i+1,12.5,'middle',600,'#fff')
    b+=arrow(bx+bw,y+18,rx-2,y+18,RED)+tx((bx+bw+rx)/2-1,y+13,'no',12,'middle',400,RED)+rc(rx,y,rw,37,'#fdf3f4',RED,1)+tx(rx+8,y+15,r1,12.5,'start',600)+tx(rx+8,y+30,r2,12,'start',400)
    b+=arrow(bx+60,y+37,bx+60,y+rh)+tx(bx+67,y+47.5,'yes',12,'start',400,'#1f7a45'); y+=rh
b+=rc(bx,y,W-bx,37,'#eef6f0','#1f7a45',1.4)+tx(bx+9,y+15,'Go as far as the end of the section given',13,'start',600)+tx(bx+9,y+30,'speed = lower of the limit and &radic;(2 &times; b &times; distance left); stop line 0.28 m before the next turnout',12)
b+=f'<circle cx="11" cy="{y+18}" r="9.5" fill="#1f7a45"/>'+tx(11,y+22.3,8,12.5,'middle',600,'#fff')
flow=svg(W,y+40,b,'Checks before each section is given')
t8=table(['A new plan is made','When'],[['Without any change','every 20 s'],['Order placed or stage finished, train late or stopped by hand, section blocked, refusal','at once, but at least 1.5 s after the last plan'],['No proven plan in force','every 5 s'],['Turn of a long train to run a lap','every 900 s at most; none starts while a beer is on order, unless it has stood for 1,500 s']],'',['50%','50%'])
t9=table(['What goes wrong','What the program does'],[
['Train late: 1.3 &times; the distance due + 0.42 m (17 in)','plans as if it stood for 60 s; others go first where possible'],
['Not detected: 2.0 &times; the distance due + 0.83 m (33 in)','every train holds; an operator must say where it is'],
['Seen where it has no permission','every train holds, then a plan from the new place'],
['Section given turns unknown or occupied','train stops before it, or on the turnout'],
['Refused for a head-on meet for 15 s','the other train is held, so the first can go'],
['No plan for 120 s','plans without the right-of-way rules, so trains close up as far as those allow'],
['Error in the planner itself','every train holds, with the reason shown']],'',['46%','54%'])
t10=table(['Time for one plan, desktop PC','Typical','Longest'],[['Layout map, one order, 64 runs','9 ms','0.6 s'],['All 720 runs, up to 30 orders/h','32 ms','8.4 s'],['Control program','0.1 s','4.4 s'],['Raspberry Pi 5 (will run it)','not known','not known']],'',['60%','20%','20%'])
t11=table(['Beer delivery time, simulated','Median','90 %','Longest'],[['One order to B, 31 beers','106 s','109 s','146 s'],['One order to D, loaded train there, 33','31 s','31 s','266 s'],['Four orders at once, 192 beers','356 s','663 s','1,068 s']],'',['52%','15%','18%','15%'])
page('Dispatcher: How Each Step Is Released, and What Can Refuse It','A plan moves nothing. Each section is asked for one at a time, at most two ahead, and every check can stop the train.',
 f'<div class="r"><div style="width:{W}px"><h2>Checks for each train, in the order of the plan, in every cycle</h2>{flow}</div><div style="width:370px">{t8}<div style="height:6px"></div>{t9}</div></div><div class="r" style="margin-top:7px"><div style="width:300px">{t10}</div><div style="width:310px">{t11}</div><div style="width:310px"><h2>Limits known today</h2><ul><li><b>No automatic stop at the section end yet.</b> Without it 7 of 8 runs were unsafe at 30 % speed error, 2 of 8 at 10 %, none at exact speed.</li><li><b>An order stays with its train.</b> With four orders the train at D is sometimes sent to B; the order for D then waits 10 min.</li><li><b>Two beer trains carry 20 to 23 beers/h</b> at most.</li></ul></div></div><p class="st" style="margin-top:4px"><b>After step 8:</b> command gate (dry run: prints, sends nothing), then the EX-CSB1 command station, the only unit that drives trains. The planner is not connected to either. The emergency stop does not pass through this program. Delivery times: layout map, Phase 3, stops of 30 s, without right-of-way rules and exact stopping.</p>')
