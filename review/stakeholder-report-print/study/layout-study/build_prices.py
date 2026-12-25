"""build_prices.py: writes prices.json and prices.md. CAD, before tax and shipping on what is still to buy. Prices only from the project's own records."""
import io,json
D='C:/Users/Matthew/Ron/out-2026-12-24/layout-study/'
ME='KITT-coordination/review/drafts/meta-expenses-2026-12-23.json'; FI='KITT-coordination/finances.md'; BC='out-2026-12-24/signal-parts/build_cost.py (table behind chapter 80-cost)'
U={ # unit prices: low, high, unit, source, how sure
'turnout':(39.99,54.95,'each',ME+', track: web listings for a similar large turnout (SL-88), not the SL-E88 and SL-E89 the project uses','low'),
'hut':(265.58,265.58,'each',FI+' F-3: (922.34 + 28.20) / 4 = 237.64, plus 27.94 of later changes ('+ME+', controls). Includes controller, turnout motor (servo), position switches, light beams, signal lamps, 5 V supply. One hut per turnout (D-387)','medium'),
'hut_box':(60,120,'per hut',BC+': allowance for enclosure, lamps and supply','low, assumed rate'),
'fuse':(3,3,'per hut',ME+', wiring: estimate','low'),
'flex':(round(8.99/.9144,2),round(11.98/.9144,2),'per metre',ME+', track: web listings, 8.99 to 11.98 per 0.914 m (3 ft) length','low'),
'shelf':(7,12,'per metre',BC+': allowance, $2 to $4 per foot','low, assumed rate'),
'cable':(4,8,'per metre',BC+': allowance, $1 to $2 per foot','low, assumed rate'),
'detector':(23.99,23.99,'each',FI+' C-1: 431.82 / 18 (NCE BD20)','high'),
'reader':(8.81,8.81,'each',FI+' F-14: 44.06 / 5 (PN532)','high'),
'wall_lift':(156,205,'each',FI+' F-7: mechanical parts','medium'),
'unloader':(72.40,76.40,'each',FI+' F-8, corrected in KITT-coordination/review/riley-notes-2026-12-23.md (unloaders-87); "or more"','medium'),
'towers':(15.90,15.90,'set',FI+' F-8: light and sensor towers','medium'),
'fridge_controls':(154.98,154.98,'set',FI+' section 4: paid for the first fridge (controls and hardware)','medium'),
}
NP_TRACK=['insulated and metal rail joiners','cork roadbed','printed signal masts and hut covers (filament)','hangers, brackets and anchors beyond the shelving allowance','catch edges and trays']
NP_UNL=['24 V supply','catch tray','barrier arms','guards','lift control boards (approved, 97.19 USD for 5, but the report leaves them out, so they are left out here too)']
def piece(name,phase,m=0,t=0,b=(0,0),extra=(),inbase=False,sure='low to medium',note='',np=None,alt=None):
    q=[]
    if t: q+=[('turnout',t,t),('hut',t,t),('hut_box',t,t),('fuse',t,t)]
    if m: q+=[('flex',m,m),('shelf',m,m),('cable',m,m)]
    if b[1]: q+=[('detector',)+b,('reader',)+b]
    q+=[(k,1,1) for k in extra]
    it=[dict(item=k,quantity=a if a==c else [a,c],unit=U[k][2],unit_price=[U[k][0],U[k][1]],total=[round(a*U[k][0],2),round(c*U[k][1],2)],source=U[k][3],how_sure=U[k][4]) for k,a,c in q]
    lo,hi=(round(sum(i['total'][j] for i in it),2) for j in (0,1))
    d=dict(piece=name,first_phase=phase,in_report_total=inbase,items=it,total=dict(low=lo,mid=round((lo+hi)/2,2),high=hi),how_sure=sure,not_priced_in_the_records=np if np is not None else (NP_TRACK if t else []),note=note)
    if alt: d['alternative']=alt
    return d
P={
'passing_A':piece('Passing track at A (map WQ; WT if WQ stays)',1,2.10,2,(1,1),inbase=True,alt='remove WT instead: 1.77 m, about $9 less',note='Its 2 turnouts and its reader are already bought (the report reuses the test table track in Phase 1). If the piece is left out they go to Phase 2 and save money there.'),
'double_C':piece('Double track at C (map WB; WC if WB stays)',2,2.93,2,(1,1),inbase=True,alt='remove WC instead: 2.44 m, about $13 less'),
'office_north':piece('North office siding (map NS; NM if NS stays)',3,8.18,2,(1,1),inbase=True,alt='remove NM instead: 7.84 m, about $9 less'),
'office_south':piece('South office siding (map SS; SM if SS stays)',3,7.89,2,(1,1),inbase=True,alt='remove SM instead: 7.53 m, about $10 less',note='SM stands beside place D. If SM is removed, D has no place as drawn.'),
'siding_creston':piece('Creston siding (map CR)',2,2.00,2,(1,2),note='Not in the report total. 1 or 2 extra blocks, because the main track beside it needs its own block too.'),
'siding_nelson':piece('Nelson siding (map NL)',2,2.00,2,(1,2),note='Not in the report total. 1 or 2 extra blocks, as at Creston.'),
'siding_kitchen_south':piece('NEW long siding, south side of the kitchen loop, beside S1 (map S2)',2,9.34,2,(1,1),note='Length of the drawn option S2 in map-95-track. The part clear of the turnouts is 7.6 m; FREIGHT-01 needs 5.1 m and PASS-01 4.9 m, plus clearance. The shortest that fits FREIGHT-01 as the map counts it is about 8.1 m of track, $26 to $41 less. It crosses no wall, so it needs no hatch. Room for a wider shelf is not measured.'),
'turn_TB':piece('NEW turn-back leg TB, beside the wellness room (map TB)',2,1.71,2,(1,2),np=NP_TRACK+['rail cuts for the blocks'],note='Length from the plan (../turning). Quarter circle, radius 1.09 m. It is also the short cut-off past the wellness room. It uses the third side of the triangle (map L3) and its two turnouts, which are in the report already. 1 or 2 extra blocks, because N2 is divided. No gap place and no reversing district of its own. A shelf in a corner of about 1.1 x 1.1 m; room not measured. If Creston and Nelson are built, they move 0.15 m south: no price difference.'),
'turn_TS':piece('NEW turn-back leg TS, at the arrival, with the arrival bend redrawn (map TS)',3,1.66,2,(1,1),np=NP_TRACK+['rail cuts at one more gap place (P-G4)'],note='TS itself 1.50 m, and 0.16 m more in the redrawn bend around it. The bend costs the same per metre if it is built this way from the start; changing a finished bend is not priced. No third reversing district, but it only works with the district of the Port Line.'),
'cutoff_long':piece('NEW long cut-off past the wellness room (map CO)',2,8.26,2,(1,1),note='From the wye turnout to the kitchen, beside the lounge track, no wall, no hatch. Long enough for a full FREIGHT-01 or PASS-01 to stand on. It crosses TB as drawn, so a layout has one or the other. It cannot turn a train. Room for a wider shelf is not measured.'),
'unload_B':piece('Unloading place B',1,extra=('wall_lift','unloader','towers'),inbase=True,sure='medium',np=NP_UNL,note='Track and reader are counted with the line.'),
'unload_C':piece('Unloading place C',2,extra=('wall_lift','unloader','towers'),sure='medium',np=NP_UNL,note='Same machine as B.'),
'unload_Nelson':piece('Unloading place Nelson',2,extra=('wall_lift','unloader','towers'),sure='medium',np=NP_UNL,note='Same machine as B. The siding is a piece of its own.'),
'unload_D':piece('Unloading place D',3,extra=('wall_lift','unloader','towers'),inbase=True,sure='medium',np=NP_UNL),
'load_second_place':piece('Second loading place (A and Creston both)',2,extra=('fridge_controls',),sure='low: only one part has a price',np=['second fridge','loading lift','24 V supply','catch tray'],note='INCOMPLETE. The report holds the loading lift inside its Phase 1 allowance, not on its own. What is left there after shelf, cable, huts and one auto-reverser is $322 to $594 for the lift, the stop buttons and other small parts together, so the lift costs at most about that. Not added to the total. Creston instead of A: the same fridge and lift stand in another place, $0 difference on these records.'),
}
P['load_second_place']['priced_part_only']=True
NOT_PRICED={'reversing_districts':dict(what='Two reversing districts: one round the wellness room (from Phase 2, in Phase 1 only if the triangle is used), one for the whole Port Line (Phase 3)',status='not priced',in_records='The report holds 1 auto-reverser of $40 to $80 in the allowance of Phase 1 and 1 in Phase 2. The records have no price for the third track output (motor shield) of Phase 3, the rail cuts at seven or eight gap places, or the work.',needed_by='The track of today already: the triangle and the wye short-circuit without them. TB and TS add no district; TS adds one gap place.'),
'soft_start':dict(what='Soft start for each lift section (resistor first, bridged about 0.1 s later)',status='not priced',in_records='no price anywhere',needed_by='every lift inside a reversing district; not by TB or TS themselves')}
# Phase 1: turnouts, track and reader of the passing track at A are already paid for (inside the 4,920). Without the piece they lie in the drawer until Phase 2, so in Phase 1 they are not saved
_b=[round(2*U['turnout'][j]+2.10*U['flex'][j]+U['reader'][j],2) for j in(0,1)]
P['passing_A']['already_bought']=dict(phase=1,low=_b[0],mid=round(sum(_b)/2,2),high=_b[1],what='2 turnouts, 2.1 m of flex track, 1 tag reader')
# check of the base against the report
SP=4920
REP={'1':{'huts, computer, detectors, readers':(2490,2850),'lift and unloader':(240,300),'protection':(60,130),'wheels, labels':(60,340),'allowance':(940,1790)},
'2':{'track':(540,710),'huts, computer, detectors, readers':(1910,2380),'rolling stock':(740,990),'protection':(30,30),'allowance':(720,1380)},
'3':{'track':(600,810),'huts, computer, detectors, readers':(1340,2030),'rolling stock':(1900,2700),'lift and unloader':(240,300),'protection':(20,20),'allowance':(760,1430)}}
LAID={'1':(19.8,6),'2':(26.9,6),'3':(44.2,4)}
cum=[SP,SP]; base={}; chk=[]
for k in '123':
    new=[sum(v[j] for v in REP[k].values()) for j in (0,1)]; cum=[cum[j]+new[j] for j in (0,1)]
    base[k]=dict(added_in_phase=new,report_total=dict(low=cum[0],mid=sum(cum)/2,high=cum[1]))
def R(phase,row,lo,hi,why): a=REP[phase][row]; chk.append(dict(phase=int(phase),report_row=row,report=list(a),rebuilt=[round(lo),round(hi)],difference_mid=round((lo+hi)/2-sum(a)/2),why=why))
g=lambda k,j:U[k][j]
for k in '23': m,t=LAID[k]; R(k,'track',m*g('flex',0)+t*g('turnout',0),m*g('flex',1)+t*g('turnout',1),'the difference is probably rail joiners and waste')
NODE=94.66
R('1','huts, computer, detectors, readers',6*265.58+576.97+23.99+2*NODE,6*265.58+595.55+3*23.99+4*NODE,'6 huts, computer, 1 to 3 detectors, 2 to 4 huts without a turnout at 94.66; the rest of the row has no breakdown on record')
R('2','huts, computer, detectors, readers',6*265.58+5*23.99+NODE,6*265.58+5*23.99+2*NODE,'6 huts, 5 detectors, 1 to 2 huts without a turnout; the rest of the row has no breakdown on record')
R('3','huts, computer, detectors, readers',4*265.58+6*23.99+8.81+164,4*265.58+6*23.99+8.81+189+2*NODE,'4 huts, 6 detectors, 1 reader, third command station (164 to 189), 0 to 2 huts without a turnout; the rest of the row has no breakdown on record')
for k in '13': R(k,'lift and unloader',244.30,297.30,'one unloading place')
for k in '123':
    m,t=LAID[k]; R(k,'allowance',m*11+t*60+(40 if k<'3' else 0),m*20+t*120+(80 if k<'3' else 0),'shelf, cable, hut boxes'+(', 1 auto-reverser' if k<'3' else '')+('; what is left is the loading lift, stop buttons and small parts' if k=='1' else '; what is left is stop buttons and small parts'))
for c in chk: c['agrees']='yes' if c['rebuilt'][0]>=.9*c['report'][0] and c['rebuilt'][1]>=.9*c['report'][1] else 'low end yes, high end no' if c['rebuilt'][0]>=.9*c['report'][0] else 'no: the rest is not itemized'
rule='layout price = report_total of the phase - pieces left out that are in the report + pieces added that are not (use only pieces with first_phase <= phase). Do it for low, mid and high alike. In Phase 1 a layout without passing_A gets its already_bought amount added back.'
IN={k for k,p in P.items() if p['in_report_total']}
def price(ph,out=(),add=()):
    b=base[str(ph)]['report_total']
    for k in out: assert k in IN and P[k]['first_phase']<=ph,k
    for k in add: assert k not in IN and P[k]['first_phase']<=ph,k
    return {j:round(b[j]-sum(P[k]['total'][j] for k in out)+sum(P[k]['total'][j] for k in add)+(P['passing_A']['already_bought'][j] if ph==1 and 'passing_A' in out else 0)) for j in('low','mid','high')}
EX=[('Phase 1, as in the report',1,(),()),('Phase 1, no passing track at A',1,('passing_A',),()),
('Phase 2, as in the report (load A, unload B)',2,(),()),('Phase 2, no passing tracks',2,('passing_A','double_C'),()),('Phase 2, with the long south siding',2,(),('siding_kitchen_south',)),
('Phase 2, Creston Turn: load Creston, unload Nelson only, both sidings',2,('unload_B',),('siding_creston','siding_nelson','unload_Nelson')),
('Phase 2, load A and Creston, unload B, C and Nelson, both sidings (second fridge and lift not priced)',2,(),('siding_creston','siding_nelson','unload_C','unload_Nelson','load_second_place')),
('Phase 3, as in the report (load A, unload B and D)',3,(),()),('Phase 3, no passing tracks or office sidings',3,('passing_A','double_C','office_north','office_south'),()),('Phase 3, with the long south siding',3,(),('siding_kitchen_south',)),
('Phase 2, with TB',2,(),('turn_TB',)),('Phase 2, with the long cut-off',2,(),('cutoff_long',)),('Phase 3, with TB',3,(),('turn_TB',)),('Phase 3, with TS',3,(),('turn_TS',)),('Phase 3, with TB and TS',3,(),('turn_TB','turn_TS')),
('Phase 3, everything (second fridge and lift not priced)',3,(),tuple(k for k in P if k not in IN and k!='cutoff_long'))]
ex=[dict(layout=n,phase=p,left_out=list(o),added=list(a),price=price(p,o,a)) for n,p,o,a in EX]
J=dict(currency='CAD',basis='Money already spent includes tax. What is still to buy is before tax and shipping. Prices were not looked up again. No contingency line exists in the project: it works with low and high figures, and so does this file.',rule=rule,
 excluded_everywhere=['wall openings and hatches','catch trays','24 V supplies','lift control boards','fridge','tax and shipping'],unit_prices={k:dict(low=v[0],high=v[1],unit=v[2],source=v[3],how_sure=v[4]) for k,v in U.items()},
 pieces=P,not_priced=NOT_PRICED,base_per_phase=base,base_contains=dict(track=['passing_A','double_C (Phase 2)','office_north, office_south (Phase 3)'],loading='A',unloading='B, and D from Phase 3'),base_check=chk,test_table_kept=dict(adds=[round(4*39.99+6*8.99,2),round(4*54.95+6*11.98,2)],why='BUY-LIST-phase-1-and-test-table.md buys 4 turnouts and 6 flex lengths for Phase 1; the report reuses those of the test table. Not in any total here.'),examples=ex)
io.open(D+'prices.json','w',encoding='utf-8',newline='\n').write(json.dumps(J,indent=1,ensure_ascii=False))
# short page
f=lambda t:'$%s to $%s'%(format(round(t['low'],-1),',.0f'),format(round(t['high'],-1),',.0f')) if t['low']!=t['high'] else '$%s'%format(round(t['low'],-1),',.0f')
mid=lambda t:'$'+format(round(t['mid'],-1),',.0f')
Q={'passing_A':'2.1 m (7 ft) track, 2 turnouts, 2 huts, 1 block','double_C':'2.9 m (10 ft) track, 2 turnouts, 2 huts, 1 block','office_north':'8.2 m (27 ft) track, 2 turnouts, 2 huts, 1 block','office_south':'7.9 m (26 ft) track, 2 turnouts, 2 huts, 1 block','siding_creston':'2.0 m (7 ft) track, 2 turnouts, 2 huts, 1 to 2 blocks','siding_nelson':'2.0 m (7 ft) track, 2 turnouts, 2 huts, 1 to 2 blocks','siding_kitchen_south':'9.3 m (31 ft) track, 2 turnouts, 2 huts, 1 block','turn_TB':'1.7 m (6 ft) track, 2 turnouts, 2 huts, 1 to 2 blocks','turn_TS':'1.7 m (5 ft) track, 2 turnouts, 2 huts, 1 block','cutoff_long':'8.3 m (27 ft) track, 2 turnouts, 2 huts, 1 block','load_second_place':'fridge controls only; **fridge and lift not priced in the records**'}
o=['# Prices of the track pieces and beer places','','- Canadian dollars. Before tax and shipping for what is still to buy.','- Prices come only from the project records. Nothing was looked up again.','- The project has no contingency line. It uses low and high figures; so does this page.','- Made by `build_prices.py`. All items and sources are in `prices.json`.','','## Price of each piece','','| Piece | From phase | In the report total | What it needs | Low to high | Middle |','|---|---|---|---|---|---|']
for k,p in P.items(): o.append('| %s | %d | %s | %s | %s | %s |'%(p['piece'],p['first_phase'],'yes' if k in IN else 'no',Q.get(k,'wall lift, unloader, light towers'),f(p['total']),mid(p['total'])))
o+=['','- About $%d to $%d of each piece with turnouts is the pair of turnouts with their huts. Track length matters little.'%(round(2*(39.99+265.58+63),-1),round(2*(54.95+265.58+123),-1)),'- Creston in place of A for loading: $0 difference on the records, because the fridge and lift only move.','- Passing track at A: its 2 turnouts, track and reader are already bought (about $%d to $%d). Leaving it out saves that part only from Phase 2 on, and the Phase 1 prices below count it that way.'%(round(_b[0],-1),round(_b[1],-1)),'- The long south siding crosses no wall on the map, so it needs no hatch. Room for the wider shelf is not measured.','- If one unloading place is moved, not added, the difference is about $0.','- TB and the short cut-off past the wellness room are the same piece: one price, both jobs. The long cut-off is a different piece, and it crosses TB as drawn: a layout has one or the other.','- None of the three new pieces needs a wall opening. Room for them is not measured.','','## Unit prices','','| Item | Price | Source | How sure |','|---|---|---|---|']
nm=dict(turnout='Turnout',hut='Hut electronics with turnout motor',hut_box='Hut box, lamps, supply',fuse='Fuse and holder',flex='Flex track',shelf='Shelving',cable='Cable',detector='Occupancy detector',reader='Tag reader',wall_lift='Wall lift parts',unloader='Unloader',towers='Light and sensor towers',fridge_controls='Fridge controls and hardware')
for k,v in U.items(): o.append('| %s | $%s %s | %s | %s |'%(nm[k],'%.2f'%v[0] if v[0]==v[1] else '%.2f to $%.2f'%v[:2],v[2],v[3].split(':')[0],v[4]))
o+=['','## Price of a layout','','- '+rule[0].upper()+rule[1:],'','| Layout | Low to high | Middle |','|---|---|---|']+['| %s | %s | %s |'%(e['layout'],f(e['price']),mid(e['price'])) for e in ex]
o+=['','## Check against the report','','- The totals per phase are the report\'s own: middle $9,520, $14,235 and $20,310. The report rounds them to $9,500, $14,200 and $20,300.','- The rows were rebuilt from the unit prices above:','','| Phase | Report row | Report | Rebuilt | Difference, middle | Why |','|---|---|---|---|---|---|']
for c in chk: o.append('| %d | %s | $%s to $%s | $%s to $%s | %s | %s |'%(c['phase'],c['report_row'],*(format(x,',') for x in c['report']+c['rebuilt']),format(c['difference_mid'],'+,d').replace('-','−'),c['why']))
o+=['','- The row with huts and computer has no breakdown on record. The mix above is a reading of it, not a record.','- Track by today\'s map is 95.9 m (315 ft) in Phase 3 without the Creston and Nelson sidings. The report has 90.9 m (298 ft). The map grew a little after the estimate. That is about $%d to $%d, not corrected here.'%(round(5*(9.83+11),-1),round(5*(13.1+20),-1)),'- The report reuses the test table\'s track and turnouts in Phase 1. The buy list keeps the test table, and buys 4 turnouts and 6 lengths of flex track. That adds $%d to $%d to every phase, not counted here.'%(round(4*39.99+6*8.99,-1),round(4*54.95+6*11.98,-1)),'- Cross-check: the records price the north office siding at $611 to $641 for turnouts and hut electronics only. The same two items here give $%d to $%d.'%(round(2*(39.99+265.58)),round(2*(54.95+265.58))),'','## Not priced in the records','','- **Every track piece:** '+', '.join(NP_TRACK)+'.','- **Every unloading place:** '+', '.join(NP_UNL)+'.','- **Second loading place:** fridge, loading lift, 24 V supply, catch tray. The lift is hidden in the Phase 1 allowance; at most about $322 to $594 is left there for the lift, the stop buttons and small parts together.','- **Reversing districts:** not priced. The report holds one auto-reverser of $40 to $80 in the allowance of Phase 1 and one in Phase 2. The records have no price for the third track output of Phase 3 or for the rail cuts. Today\'s triangle and wye need both districts already; TB and TS add no district, TS adds one gap place.','- **Soft start of the lift sections:** not priced. No record has it.','- **Wall hatches:** no price anywhere. No piece on this page needs one, but every layout with the wellness room needs two.','']
io.open(D+'prices.md','w',encoding='utf-8',newline='\n').write('\n'.join(o))
print('ok')
