# ---------------------------------------------------------------- page 8: release
b=''; W=500; bx=26; bw=262; rx=314; rw=W-rx
rows=[('Reports complete and no halt?','every train known, every detection explained',('every train holds','until an operator has settled it')),
('Is this train free to run?','no hand stop, no lift at work, direction known',('this train holds','the others go on')),
('Is more track needed yet?','next block: always. The one after it: if the',('not asked for yet','stays free for other trains'),'track left &lt; 2 s of running + braking + 0.39 m'),
('Reported clear, held by no other train?','unknown counts as occupied',('waits before it','asked again in the next cycle')),
('Is it its turn?','no train with an earlier number needs it',('waits until that one has passed','the order of the plan stays')),
('Does right of way agree?','clear, no overtaking, meets: next page',('refused: the train holds','kept for 20 s, a new plan is made')),
('Turnouts confirmed in position?','position switches, not the command sent',('block stays held, train waits','the turnout is commanded'))]
y=3
for i,q in enumerate(rows):
    h=51 if len(q)>3 else 37; r1,r2=q[2]
    b+=rc(bx,y,bw,h,'#fff',INK,1.2)+tx(bx+9,y+15,q[0],13,'start',600)+tx(bx+9,y+30,q[1],12,'start',400,GR)+(tx(bx+9,y+44,q[3],12,'start',400,GR) if len(q)>3 else '')
    m_=y+h/2; b+=f'<circle cx="11" cy="{m_}" r="9.5" fill="{INK}"/>'+tx(11,m_+4.3,i+1,12.5,'middle',600,'#fff')
    b+=arrow(bx+bw,m_,rx-2,m_,RED)+tx((bx+bw+rx)/2-1,m_-5,'no',12,'middle',400,RED)+rc(rx,y,rw-1,h,'#fdf3f4',RED,1)+tx(rx+8,m_-3.5,r1,12.5,'start',600)+tx(rx+8,m_+11.5,r2,12,'start',400)
    b+=arrow(bx+60,y+h,bx+60,y+h+13)+tx(bx+67,y+h+10.5,'yes',12,'start',400,'#1f7a45'); y+=h+13
b+=rc(bx,y,W-bx-1,51,'#eef6f0','#1f7a45',1.4)+tx(bx+9,y+15,'Go as far as the end of the block given',13,'start',600)+tx(bx+9,y+30,'speed = lower of the limit and &radic;(2 &times; b &times; distance left), at least 2 scale mph',12)+tx(bx+9,y+44,'distance left: to the stop line, 0.28 m (11 in) before the next turnout',12)
b+=f'<circle cx="11" cy="{y+25}" r="9.5" fill="#1f7a45"/>'+tx(11,y+29.3,8,12.5,'middle',600,'#fff')
flow=svg(W,y+54,b,'Checks before each block is given')
X_=json.load(open(HERE+'state.json'))['exact']['rows']
def sp1(n,k,i=None):
    o=[]
    for q in X_:
        if (k in q['w'][n]['held'] if i is None else k in q['true'][i][2]):
            if o and q['t']-o[-1][1]<=1: o[-1][1]=q['t']
            else: o.append([q['t'],q['t']])
    return o
lg=[]
for k,l in (('WE0','2'),('E10','b'),('CM0','c'),('NW0','3'),('S10','4'),('ARRS0','5'),('SM0','6, D')):
    h=sp1('BEER-02',k)[0]; o=sp1('BEER-02',k,1)[0]; last=h[1]>420
    lg.append([l,f'{h[0]:.0f}',f'{o[0]:.0f}','' if last else f'{o[1]+1:.0f}','' if last else f'{h[1]+1:.0f}'])
tl=table(['BEER-02:<br>block','Given<br>at, s','Head<br>enters','Tail<br>clear','Given<br>back'],lg,'q',['28%','18%','18%','18%','18%'])
tw=table(['FREIGHT-01:<br>block','Waits from<br>to, s','Check that said no, and what ended it'],[
 ['12','0 to 57','4: BEER-01 held it until 54 s, then its turnout until 56 s'],
 ['a, 2','142 to 154','4: BEER-01 held the turnout from a to 1 until 153 s'],
 ['5','253 to 332','4: BEER-02 held it until 331 s']],'',['24%','22%','54%'])
cmd=table(['From the plan to the rail','How it works','State'],[
 ['Speed step','Speed in scale mph &rarr; step 0 to 126 from the measured table of this locomotive, straight line between two points, rounded down. No table: no step','no table measured'],
 ['Command gate','One command at a time; checks link, power, halt and detectors again directly before sending','written, sends nothing'],
 ['Command station (EX-CSB1)','Sends the step over the rails to the decoder in the locomotive (DCC)','not installed'],
 ['Stop at the end of a block','For example a detector there that stops the train without the planner','not designed']],'',['24%','56%','20%'])
page('Dispatcher: How Each Step Is Released, and What Can Refuse It','A plan moves nothing. Each block is asked for on its own, at most two ahead of the head, and every check can stop the train.',
 f'<div class="r"><div style="width:{W}px"><h2>Checks for each train, in the order of the plan, in every cycle</h2>{flow}</div><div style="width:440px"><h2>The checks at work in the example, seconds after the order</h2>{tl}<div style="height:7px"></div>{tw}<ul style="margin-top:6px"><li><b>Block 2</b> is clear at 88 s and given back at 96 s, when block b reports the head: detector and calculated tail must agree.</li><li><b>Block given, then no longer clear:</b> the train brakes to a stop before it, or on the turnout if it is already there.</li><li><b>Standing train with no permission:</b> its block is taken back, so that others can use it.</li><li><b>Track asked for ahead</b> at 20 scale mph, beer: 0.21 + 0.26 + 0.39 = 0.85 m (2.8 ft). At 30, long train: 0.31 + 2.31 + 0.39 = 3.01 m (9.9 ft).</li></ul></div></div><div style="margin-top:7px">{cmd}</div><p class="st">Cycle: 1 s in the simulation; not fixed for the real layout. The simulation takes for granted that a train stops at the end of its last block. The emergency stop does not pass through this program.</p>')

