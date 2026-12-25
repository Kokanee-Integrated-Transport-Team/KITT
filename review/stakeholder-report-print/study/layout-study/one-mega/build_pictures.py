"""Side views of the options, svg and png (headless Edge, local files only)."""
import io,os,subprocess,tempfile,shutil
E='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'; W,H=1100,470
INK='#26272b'; GR='#6c6d6f'; BL='#0000dd'; OR='#d9730d'; RED='#c22330'; GN='#12863c'
t=lambda x,y,s,a='middle',z=15,b=400,c=INK:f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{z}" font-weight="{b}" fill="{c}">{s}</text>'
box=lambda x,y,w,h,f='#fff',s=INK,k=1.8:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{f}" stroke="{s}" stroke-width="{k}"/>'
ln=lambda d,c=INK,w=3,da='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"'+(f' stroke-dasharray="{da}"' if da else '')+'/>'
Y=230
def base(title,sub,dist,L=250,R=850,jo=(430,670)):
    o=box(40,Y,1020,22,'#e6cfa6','#a98a55',1.2)+ln(f'M40 {Y-6}H1060','#8b8f9b',4)
    o+=t(40,34,title,'start',21,600)+t(40,58,sub,'start',15,400,GR)
    for x in jo: o+=ln(f'M{x} {Y-24}V{Y+46}',GR,1.6,'5 4')
    if jo: o+=t(sum(jo)/len(jo),Y-32,'joints between shelf sections' if len(jo)>1 else 'joint between shelf sections','middle',13,400,GR)
    for x,n in((L,'turnout 1'),(R,'turnout 2')): o+=ln(f'M{x-45} {Y-6}L{x+45} {Y-16}',INK,4)+f'<circle cx="{x}" cy="{Y-11}" r="6" fill="{INK}"/>'
    o+=ln(f'M{L} 86V94M{L} 90H{R}M{R} 86V94',GR,1.4)+t((L+R)/2,84,dist,'middle',14,400,GR)
    return o
def hut(x,a,b,c=BL,w=170,h=74): return box(x-w/2,Y-24-h-12,w,h,'#eef0ff' if c==BL else '#fff4e8',c,2.2)+t(x,Y-24-h+17,a,'middle',15,600,c)+t(x,Y-24-h+37,b,'middle',13)
near=lambda x,s='short leads, under 0.3 m (12 in)':ln(f'M{x} {Y-36}V{Y-18}',OR,5)
net=lambda x:ln(f'M{x} {Y+22}V{Y+78}',GN,3.5)
P={}
o=base('(a) One controller for each turnout, as decided','Each box checks, moves and reports its own turnout.','2, 3 or 8 m (7, 10 or 26 ft) between the turnouts: no difference')
o+=hut(250,'controller 1','Mega, 52 to 60 of 68 pins')+hut(850,'controller 2','Mega, 52 to 60 of 68 pins')+near(250)+near(850)
o+=ln(f'M40 {Y+80}H1060',GN,3.5)+net(250)+net(850)+t(550,Y+72,'network cable, 1 plug at each joint','middle',14,400,GN)
o+=ln(f'M285 {Y+22}V{Y+160}M885 {Y+22}V{Y+160}',RED,3)+t(585,Y+128,'12 V and track signal from the cupboard, one feed for each box','middle',14,400,RED)
o+=t(250,Y+190,'sensor and servo leads under 0.3 m (12 in)','middle',14,400,OR)+t(850,Y+190,'sensor and servo leads under 0.3 m (12 in)','middle',14,400,OR)+t(550,Y+222,'Nothing of a turnout crosses a joint. Each shelf section can be tested alone.','middle',15,600)
P['a-one-each']=o
o=base('(b) One Mega at one end, all leads run to it','45 conductors to the far turnout. The two confirmations of a pair then come from one controller.','2 or 3 m (7 or 10 ft) between the turnouts. Not at 8 m (26 ft)')
o+=hut(250,'one controller','Mega + 4 registers, 56 of 68 pins',BL,250)+near(250)
o+=ln(f'M330 {Y+22}V{Y+70}H820V{Y-8}',OR,9)+t(575,Y+96,'servo 4, position switches 4, light beams 8, frog 3,','middle',14,400,OR)+t(575,Y+115,'signals 20, block light 6 = 45 conductors through every joint','middle',14,400,OR)
o+=ln(f'M40 {Y+140}H1060',GN,3.5)+ln(f'M250 {Y+22}V{Y+140}',GN,3.5)+t(850,Y+158,'network cable','middle',14,400,GN)
o+=ln(f'M215 {Y+22}V{Y+180}',RED,3)+t(228,Y+178,'one thicker 12 V feed, 3 A fuse','start',14,400,RED)+t(550,Y+222,'Both shelf sections must be joined before turnout 2 can be tested.','middle',15,600)
P['b-one-mega']=o
o=base('(b) for turnouts that stand next to each other','The case where one Mega fits best. On the map: the wye and the siding at C; the siding at C and the arrival.','0.2 to 1 m (8 in to 3 ft) between the turnouts',420,680,())
o+=hut(550,'one controller','Mega + 4 registers, 56 of 68 pins',BL,330)+ln(f'M430 {Y-36}V{Y-18}M670 {Y-36}V{Y-18}',OR,5)
o+=t(550,Y+48,'leads 0.3 to 0.8 m (12 to 32 in)','middle',14,400,OR)
o+=ln(f'M40 {Y+80}H1060',GN,3.5)+net(400)+t(850,Y+72,'network cable','middle',14,400,GN)+ln(f'M700 {Y+22}V{Y+160}',RED,3)+t(714,Y+150,'one thicker 12 V feed, 3 A fuse','start',14,400,RED)
o+=t(550,Y+222,'Needs both turnouts on one shelf section and in one power district.','middle',15,600)
P['b-close-pair']=o
o=base('(c) Mega at one end, dependent board at the other','The far board only carries out and reports. It goes dead by itself when the link stops.','2 to 8 m (7 to 26 ft) between the turnouts')
o+=hut(250,'controller','Mega, 63 of 68 pins')+hut(850,'dependent board','registers, relays, 5 V supplies, timer',OR,250)+near(250)+near(850)
o+=ln(f'M330 {Y+22}V{Y+66}H800V{Y+22}',OR,5)+t(565,Y+90,'link: network-type cable (8), 12 V (2), servo pulse (2) = 12 conductors','middle',14,400,OR)
o+=ln(f'M40 {Y+126}H1060',GN,3.5)+ln(f'M250 {Y+22}V{Y+126}',GN,3.5)+t(850,Y+144,'network cable','middle',14,400,GN)
o+=ln(f'M215 {Y+22}V{Y+180}',RED,3)+t(228,Y+178,'one thicker 12 V feed, 3 A fuse','start',14,400,RED)+t(550,Y+222,'Short leads at both turnouts, but a new board to design and one judge for both.','middle',15,600)
P['c-dependent-board']=o
o=base('(d) A smaller controller for each turnout','As (a), with an Arduino Nano Every. One small board for two turnouts does not fit.','2, 3 or 8 m (7, 10 or 26 ft) between the turnouts: no difference')
o+=hut(250,'controller 1','Nano Every, 23 of 23 pins')+hut(850,'controller 2','Nano Every, 23 of 23 pins')+near(250)+near(850)
o+=ln(f'M40 {Y+80}H1060',GN,3.5)+net(250)+net(850)+t(550,Y+72,'network cable, 1 plug at each joint','middle',14,400,GN)
o+=ln(f'M285 {Y+22}V{Y+160}M885 {Y+22}V{Y+160}',RED,3)+t(585,Y+128,'12 V and track signal from the cupboard, one feed for each box','middle',14,400,RED)
o+=t(550,Y+190,'one tag reader and one block for each box, no pin left','middle',14,400,OR)+t(550,Y+222,'Keeps two independent controllers. Saves little, and the program must be adapted.','middle',15,600)
P['d-nano-each']=o
for n,o in P.items():
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Segoe UI, Arial, sans-serif"><rect width="{W}" height="{H}" fill="#fff"/>{o}</svg>'
    io.open(n+'.svg','w',encoding='utf-8',newline='\n').write(s)
    d=tempfile.mkdtemp(prefix='kom'); io.open(d+'/p.html','w',encoding='utf-8').write('<style>body{margin:0}</style>'+s)
    subprocess.run([E,'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run','--user-data-dir='+d+'/u','--force-device-scale-factor=2',f'--window-size={W},{H}','--screenshot='+os.path.abspath(n+'.png'),'file:///'+d.replace('\\','/')+'/p.html'],capture_output=True,timeout=60); shutil.rmtree(d,ignore_errors=True)
    print(n,os.path.exists(n+'.png') and os.path.getsize(n+'.png'))
