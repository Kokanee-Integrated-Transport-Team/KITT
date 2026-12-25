"""One controller for two turnouts: prices, pins, voltage drop.
Reads unit_prices_used.json, a copy of ../cost-book/unit_prices.json of 25 December 2026, 13:51. Writes prices.json and prints the tables. Canadian dollars, before tax and shipping."""
import json,io,math,sys
sys.stdout.reconfigure(encoding="utf-8")
U=json.load(io.open('unit_prices_used.json',encoding='utf-8'))
I={i['id']:i for i in U['items']}; A={a['id']:a for a in (U['assemblies'] if isinstance(U['assemblies'],list) else U['assemblies'].values())}
NEW={ # estimates made here: no price in the records, no seller looked up
 'reg':('Register chip, 8 lines out or in, with socket',(.8,1.2,2.0)),
 'bigboard':('Larger circuit board and terminals for two turnouts',(3,6,10)),
 'cond':('Filter, pull-up and clamp parts for one set of long leads',(2,4,7)),
 'line':('Line driver or line receiver chip, four channels, with socket',(2,3.5,6)),
 'term':('Line end resistors',(.5,1,2)),
 'osc':('38 kHz oscillator for the far light beams',(1,1.5,3)),
 'farboard':('Circuit board, sockets and pins, far end',(6,8,12)),
 'farplug':('Link plugs and small parts at the controller end',(2,4,7)),
 'bigbox':('Printed box for two turnouts, about 48 x 380 x 97 mm (1.9 x 15 x 3.8 in)',(10,14,20)),
 'smallbox':('Printed box for a smaller controller',(5,7,10)),
 'beam8':('Light beam cable, screened, 8 x 0.20 mm2 (24 AWG), per metre',(1.6,2.4,3.6)),
 'rib':('Lamp ribbon, 26 x 0.08 mm2 (28 AWG), per metre',(.8,1.4,2.2)),
 'frog3':('Frog cable, 3 x 0.82 mm2 (18 AWG), per metre',(1.4,2.1,3.1)),
 'jb':('More poles at one shelf joint, 45 conductors',(10,16,28)),
 'j4':('More poles at one shelf joint, 4 conductors',(1,2,4)),
 'jc':('More poles at one shelf joint, 12 conductors',(4,6,10)),
 'nanosafe':('Extra fail-safe parts a Nano type needs (finding J-29)',(4,6,9)),
}
REC={ # known prices from the project records that are not in the cost book
 'every':('Arduino Nano Every (ABX00028)',(20.0,20.0,20.0),'system-review.md, D-539 table, read 2026-12-22'),
 'mcp23017':('Expander chip, 16 lines (MCP23017)',(2.71,2.71,2.71),'node-tc-bom-4-turnouts, line 2'),
 'pca':('Light driver board, 16 channels (PCA9685, Adafruit 815)',(22.45,22.45,22.45),'node-tc-bom-4-turnouts, line 3; price not read again'),
}
def pr(k):
    if k in NEW: return NEW[k][0],NEW[k][1],'ESTIMATE','made here, no record, no seller looked up'
    if k in REC: return REC[k][0],REC[k][1],'KNOWN PRICE',REC[k][2]
    i=I[k]; return i['name'],(i['low'],i['mid'],i['high']),i['class'],'cost-book/unit_prices.json: '+k
# ONE set of controller electronics, split: needed once per box / needed for each turnout
ONCE={'mega':1,'shield':1,'mcp':1,'iso1042':1,'r1sx':1,'smd':1,'rj45':2,'board':1,'keepalive':1,'vmon':1,'fuse12':1,'schottky':1,'resist':.4,'caps':.7,'oki':2,'tapin':2,'tapsup':2,'ptc':2,'plugs':.35}
EACH={'oki':1,'g2r1':2,'g2r2':2,'n2n7000':4,'coilfet':4,'tbd':2,'diodes':1,'ptc':4,'irled':3,'irrx':3,'resist':.6,'caps':.3,'plugs':.65}
def add(*L):
    o={}
    for d,n in L:
        for k,v in d.items(): o[k]=o.get(k,0)+v*n
    return {k:v for k,v in o.items() if abs(v)>1e-9}
def val(d): return tuple(sum(pr(k)[1][j]*v for k,v in d.items()) for j in (0,1,2))
SET=add((ONCE,1),(EACH,1)); chk=A['controller']; assert abs(val(SET)[1]-chk['mid'])<.02,(val(SET),chk['mid'])
SAME={'psu12':1,'cord':1,'barrel':1,'cat5':8,'cabfix':8}   # for each siding, all options: one 12 V supply, the network cable, clips
FEED={1:12,2:17,3:25}                                       # m of 12 V pair and track signal pair from the cupboard to one box, by phase, as in the cost book
def joints(L): return 0 if L<.6 else max(1,int(L/1.2+.5))
# wire size of the far servo: lead plus plug contacts, 1.0 A out and back, at most 0.25 V. 20 milliohm for each contact is an assumption, two contacts in series at each joint
MO={'0.20 (24)':84.2,'0.33 (22)':53.0,'0.52 (20)':33.3,'0.82 (18)':20.9,'1.31 (16)':13.2,'2.08 (14)':8.29}
CONTACT=.04
def servo_size(run,L):
    for k,w in(('0.52 (20)','w20'),('0.82 (18)','w18'),('1.31 (16)','w16'),('2.08 (14)','w14')):
        if 2*run*MO[k]/1000+CONTACT*joints(L)<=.25: return w
    return 'w14'                                            # the limit is not met by any size here
def opt(o,L,ph=2):
    """parts of the control of two turnouts that stand L metres apart"""
    F=FEED[ph]
    if o=='a': return add((SET,2),({'hutbox':2,'w18':2*F,'w22':2*F},1),(SAME,1))
    pair=add((ONCE,1),(EACH,2),(SAME,1),({'w16' if F<=17 else 'w14':F,'w22':F},1))   # two turnouts on one pair: 2.1 A worst, 8 % drop
    if o in('b_mid','b_end'):
        m=(L+.6) if o=='b_mid' else (L+.3)                  # extra lead beyond the 0.3 m every turnout has
        if L<.6: m=.6
        run=(L/2+.6) if o=='b_mid' else (L+.6); servo=servo_size(run,L)
        x={'reg':4,'bigboard':1,'bigbox':1,'cond':1 if (o=='b_end' or L<.6) else 2,'beam8':m,'rib':m,'frog3':m,'w22':m,'cabfix':m,'jb':joints(L)}; x=add((x,1),({servo:m},1),({'w20':2*m},1))   # position switches: 4 x 0.52 mm2, they carry 0.26 A
        if run>3.7: x['line']=4 if o=='b_end' else 8; x['term']=1 if o=='b_end' else 2
        return add((pair,1),(x,1))
    if o=='c':
        far={'reg':5,'line':4,'term':1,'osc':1,'keepalive':1,'vmon':1,'oki':1,'farboard':1,'rj45':2,'ptc':1,'schottky':1,'caps':.5,'farplug':1}
        m=L+.6
        return add((pair,1),(far,1),({'hutbox':2,'cat5':m,'w18':m,'w22':m,'cabfix':m,'jc':joints(L)},1))
    if o=='d':
        s=add((SET,1),({'mega':-1,'shield':-1,'tbd':-2,'every':1,'mcp23017':1,'pca':1,'nanosafe':1},1))
        return add((s,2),({'smallbox':2,'w18':2*F,'w22':2*F},1),(SAME,1))
EQUAL={'turnout':2}; DR={p['item']:p['quantity']*2 for p in A['drive']['parts']}; SG={p['item']:p['quantity']*2 for p in A['signals']['parts']}
eq=val(add((EQUAL,1),(DR,1),(SG,1)))
def save(o,L,ph=2):
    """saving against (a): (worst, middle, best). Lines that go away and lines that come, each at the end of its range that hurts or helps"""
    a,b=opt('a',L,ph),opt(o,L,ph); w=m=h=0
    for k in set(a)|set(b):
        d=a.get(k,0)-b.get(k,0); p=pr(k)[1]; m+=d*p[1]; w+=d*(p[0] if d>0 else p[2]); h+=d*(p[2] if d>0 else p[0])
    return w,m,h
N={'a':'(a) one Mega for each turnout','b_mid':'(b) one Mega in the middle','b_end':'(b) one Mega at one end','c':'(c) Mega at one end, dependent board at the other','d':'(d) one Nano Every for each turnout'}
LEN={'next to each other, 0.2 m':.2,'close, 1 m':1.0,'2 m siding':2.0,'3 m siding':3.0,'8 m siding':8.0}
T=[]; out=T.append; f=lambda v:('−' if v<-.5 else '')+'$%d'%round(abs(v))
R={'title':'One controller for the two turnouts of a siding: prices','currency':'CAD, before tax and shipping, no labour','made_by':'build_prices.py','basis':'unit_prices_used.json, a copy of the cost book of 25 December 2026, 13:51; new items are ESTIMATES made here; no seller looked up',
 'new_estimates':{k:{'name':v[0],'low':v[1][0],'mid':v[1][1],'high':v[1][2]} for k,v in NEW.items()},'record_prices':{k:{'name':v[0],'price':v[1][1],'source':v[2]} for k,v in REC.items()},
 'one_set':{'design_of_today':round(val(SET)[1],2),'by_the_records':193.69,'needed_once_per_box':round(val(ONCE)[1],2),'needed_for_each_turnout':round(val(EACH)[1],2)},
 'same_in_every_option_two_turnouts':{'what':'2 turnouts, 2 servos, 4 position switches, links, 6 signal masts, 24 lights','low':round(eq[0],2),'mid':round(eq[1],2),'high':round(eq[2],2)},'options':{},'saving_against_a':{}}
out('### Price table\n\n| Distance | '+' | '.join(N[o] for o in N)+' |\n|---|'+'---|'*len(N))
for ln,L in LEN.items():
    row=[]
    for o in N:
        d=opt(o,L); v=val(d); R['options'].setdefault(o,{'name':N[o]})[ln]={'control_low':round(v[0],2),'control_mid':round(v[1],2),'control_high':round(v[2],2),'with_turnouts_servos_signals_mid':round(v[1]+eq[1],2),
          'parts':[{'item':k,'name':pr(k)[0],'number':round(q,2),'unit_mid':pr(k)[1][1],'mid':round(q*pr(k)[1][1],2),'low':round(q*pr(k)[1][0],2),'high':round(q*pr(k)[1][2],2),'class':pr(k)[2],'source':pr(k)[3]} for k,q in d.items()]}
        s=save(o,L); R['saving_against_a'].setdefault(o,{})[ln]={'worst':round(s[0],2),'mid':round(s[1],2),'best':round(s[2],2)}
        row.append('%s'%f(v[1]) if o=='a' else '%s, saves **%s** (%s to %s)'%(f(v[1]),f(s[1]),f(s[0]),f(s[2])))
    out('| '+ln+' | '+' | '.join(row)+' |')
# whole layout
PH={'siding ends to 3 m':[('Phase 1','passing track at A',1.77),('Phase 2','siding at C',2.44)],
    'all siding ends':[('Phase 1','passing track at A',1.77),('Phase 2','siding at C',2.44),('Phase 3','north office siding',7.84),('Phase 3','south office siding',7.54)],
    'near neighbours':[('Phase 2','wye south turnout and siding at C, north end',.17),('Phase 2','siding at C, south end, and arrival turnout',.97)],
    'all neighbours in one district':[('Phase 1','passing track at A, both ends',1.77),('Phase 1','triangle, the two turnouts outside the wellness room district',1.97),('Phase 2','wye south turnout and siding at C, north end',.17),('Phase 2','siding at C, south end, and arrival turnout',.97)],
    'the same without the siding at C':[('Phase 1','passing track at A, both ends',1.77),('Phase 1','triangle, the two turnouts outside the wellness room district',1.97)]}
# left out: the lounge turnout with a triangle neighbour (1.56 m) and the two upper wye turnouts (2.22 m). turning/turning-design.md, table 2.2, puts a district gap between them, and one controller serves one district (D-412)
out('\n### Whole layout\n\n| Rule | Option | Boxes saved | Phase 1 | Phase 2 | Phase 3 | All, middle | Worst to best |\n|---|---|---|---|---|---|---|---|'); R['whole_layout']=[]
for rule,L in PH.items():
    for o in('b_mid','b_end','c'):
        ph=[0,0,0]; w=h=0
        for p,_,l in L: s=save(o,l,int(p[-1])); ph[int(p[-1])-1]+=s[1]; w+=s[0]; h+=s[2]
        R['whole_layout'].append({'rule':rule,'option':o,'pairs':[{'phase':p,'where':n,'distance_m':l,'saving_mid':round(save(o,l,int(p[-1]))[1],2)} for p,n,l in L],'controllers_fewer':len(L),'saving_phase_1_2_3':[round(x,2) for x in ph],'saving_all_mid':round(sum(ph),2),'saving_all_worst':round(w,2),'saving_all_best':round(h,2)})
        out('| %s | %s | %d | %s | %s | %s | **%s** | %s to %s |'%(rule,o,len(L),*[f(x) for x in ph],f(sum(ph)),f(w),f(h)))
R['control_all_turnouts_by_phase_option_a']=[round(val(opt('a',2,p))[1]/2*n,2) for p,n in((1,6),(2,6),(3,4))]; out('\nControl of all turnouts, (a): '+str(R['control_all_turnouts_by_phase_option_a'])+'\n')
s=save('d',2); ph=[s[1]/2*n for n in(6,6,4)]; out('| all 16 turnouts | d | 0 | %s | %s | %s | **%s** | %s to %s |'%(*[f(x) for x in ph],f(sum(ph)),f(s[0]*8),f(s[2]*8)))
R['whole_layout'].append({'rule':'all 16 turnouts','option':'d','controllers_fewer':0,'saving_phase_1_2_3':[round(x,2) for x in ph],'saving_all_mid':round(sum(ph),2),'saving_all_worst':round(s[0]*8,2),'saving_all_best':round(s[2]*8,2)})
# second reading: two wires from the end contacts to the next box
def second(d): return {'opto':2,'w24':d+.6,'j4':joints(d)}
NEXT={'A west':1.77,'A east':1.77,'triangle west':1.56,'lounge':1.56,'triangle east':1.56,'after B':3.21,'wye south':.17,'C north':.17,'C south':.97,'arrival':.97,'wye west':1.8,'wye east':2.22,'office 1':1.8,'office 2':4.12,'office 3':4.12,'office 4':7.54}  # m along the track to the nearest other turnout, from cost-book/map_sections.json
tot=add(*[(second(d),1) for d in NEXT.values()]); v=val(tot); pair=add((second(2.44),4)); vp=val(pair)
R['second_reading']={'what':'two status optos, four-core cable to the nearest other box, 4 poles at each joint','distance_m':NEXT,'one_turnout_low_mid_high':[round(x/16,2) for x in v],'all_16_low_mid_high':[round(x,2) for x in v],'at_8_m_mid':round(val(second(8))[1],2),'two_close_pairs_with_one_mega_each_mid':round(vp[1],2)}
out('\nSecond reading: %s'%R['second_reading'])
near=[w for w in R['whole_layout'] if w['rule']=='near neighbours' and w['option']=='b_end'][0]; R['close_pairs_saving_after_second_reading_mid']=round(near['saving_all_mid']-vp[1],2)
R['clock_if_every_box_has_one']=25.11
R['already_acquired']={'controller_parts':'none recorded as bought in any option','in_hand':['8 servos','16 position switches (8 turnouts)','6 turnouts, 4 of them on the test table'],'ordered':['1 clock module','15 tag readers'],'effect_on_the_difference_between_options':0}
# pins
C=dict(network=5,track_inputs=2,keep_alive=1,carrier=1,clock=2,box_number=5); TU=dict(servo=1,servo_supply=1,servo_supply_check=1,frog=1,beam_enable=3,beam_receive=3,contacts=3,switched_supply_check=1,signal_lights=12); STREET=3
def pins(t,b,r): return sum(C.values())+STREET+t*sum(TU.values())+b*4+1+r*2
R['pins']={'usable':68,'a_one_block_one_reader':pins(1,1,1),'a_most':pins(1,2,3),'b_most_with_3_readers_and_second_reading':pins(2,2,3)-32+4+2,'b_direct':pins(2,2,2),'b_with_registers':pins(2,2,2)-32+4,'c_controller_end':pins(1,2,2)+5}
NANO=dict(network=5,track_inputs=2,keep_alive=1,servo=1,carrier=1,reader=2,contacts=3,beam_receive=3,detector=1,frog=1,servo_supply=1,expander_bus=2); R['pins']['d_on_the_chip']=sum(NANO.values()); R['pins']['d_on_the_expander_of_16']=3+5+2+1+3   # beam senders, box number, two supply checks, detector test, street lamps
out('\nPins: '+json.dumps(R['pins'])+' common %d, turnout %d'%(sum(C.values()),sum(TU.values())))
# voltage drop, 1.0 A out and back
out('\n| Wire run | '+' | '.join(MO)+' |\n|---|'+'---|'*len(MO)); R['servo_drop_volts_at_1A']={}
for run,t in((1.6,'2 m siding, box in the middle'),(2.1,'3 m siding, box in the middle'),(2.6,'2 m siding, box at one end'),(3.6,'3 m siding, box at one end'),(4.6,'8 m siding, box in the middle'),(8.6,'8 m siding, box at one end')):
    d=[2*run*x/1000 for x in MO.values()]; R['servo_drop_volts_at_1A'][t]={'run_m':run,**{k:round(x,2) for k,x in zip(MO,d)}}; out('| %s, %.1f m | '%(t,run)+' | '.join('%.2f V'%x for x in d)+' |')
# lead plus plug contacts, and the frog relay coil: 4.28 V today (test oval system, 6.4) less 0.262 A through two 0.52 mm2 wires and the joints
R['far_end']={}
for L in(2,3,8):
    run=L+.6; j=joints(L); w=servo_size(run,L); k={'w20':'0.52 (20)','w18':'0.82 (18)','w16':'1.31 (16)','w14':'2.08 (14)'}[w]
    R['far_end'][str(L)+' m']={'joints':j,'servo_wire':k,'servo_lead_V':round(2*run*MO[k]/1000,2),'servo_contacts_V':round(CONTACT*j,2),'servo_together_V':round(2*run*MO[k]/1000+CONTACT*j,2),'frog_relay_coil_V':round(4.28+.01-.262*(2*run*MO['0.52 (20)']/1000+CONTACT*j),2)}
out('\nFar end: '+json.dumps(R['far_end']))
# power
lo=.15+.01+.0035+.15+.003+.02+.023; te=.106+.106+.035; P=lambda n,serv:(lo+n*te+.05, 0)
for nm,n,acc,rd in(('a',1,1.5,.181),('b, both servos stalled',2,3.0,.362),('b, one servo moves',2,2.0,.362)):
    l=lo+n*te+.05; w=(l+acc+rd)*5; out('power %s: logic %.2f A, all 5 V %.2f A, %.1f W, 12 V %.2f A'%(nm,l,l+acc+rd,w,(w/.85+.5)/12))
    R.setdefault('power',{})[nm]={'logic_5V_A':round(l,2),'all_5V_A':round(l+acc+rd,2),'at_12V_A':round((w/.85+.5)/12,2)}
io.open('prices.json','w',encoding='utf-8',newline='\n').write(json.dumps(R,indent=1,ensure_ascii=False)); print('\n'.join(T)); print(R['one_set'],[round(x,2) for x in eq])
