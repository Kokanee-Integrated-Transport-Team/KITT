"""build_quantities_md.py: writes quantities.md, the readable page of quantities.json."""
import io,json,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
J=json.load(io.open(D+'quantities.json',encoding='utf-8')); Q=J['quantities']; O=J['options']; mp=J['map']
LEN=lambda u:u in('m','m of track','m of shelf')
def one(x,u,sg=False):
    s=('+' if sg and x>0 else '')+('%g'%x).replace('-','\u2212')
    if not LEN(u): return s
    s=('+' if sg and x>0 else '')+('%.1f'%x).replace('-','\u2212'); return s
def cell(v,u,sg=False):
    if isinstance(v,dict):
        r=one(v['base'],u,sg)+' ('+one(v['low'],u)+' to '+one(v['high'],u)+')'; return r
    return '0' if v==0 else one(v,u,sg)
f=lambda m:'%.1f m (%d ft)'%(m,round(m/.3048))
o=['# What the layout needs: quantities','',
'- Every component, for each phase and for each track option. **No prices here.** They come in the price files of this folder.',
'- Each phase column holds only what that phase **adds**.',
'- A single number is a count. "15 (12 to 30)" means: use 15, it can be 12 to 30.',
'- Lengths are in metres; the last column adds feet. Nothing is measured on site: the drawing is good to about 15 %.',
'- "On record" says what is bought, ordered or approved. **An approval is not a purchase.**',
'- Made by `build_quantities.py`. Track lengths are read from the map page by `measure_map.py`. All rows, low and high figures and reasons are in `quantities.json`.','',
'## The layout in short','','| | Phase 1 | Phase 2 | Phase 3 | All |','|---|---|---|---|---|']
t=mp['track_m']; r=mp['report_m']; s=mp['shelf_m']; T=mp['turnouts']; U=mp['turnouts_in_use']; b=mp['blocks']; P=('phase_1','phase_2','phase_3')
o+=['| Track on today\'s map | '+' | '.join(f(t[p]) for p in P)+' | **'+f(t['all'])+'** |','| Track in the report | '+' | '.join(f(r[p]) for p in P)+' | '+f(r['all'])+' |',
'| Shelf (sidings share a shelf) | '+' | '.join(f(s[p]) for p in P)+' | '+f(sum(s[p] for p in P))+' |','| Turnouts laid | '+' | '.join(str(T[p]) for p in P)+' | 16 |','| Turnouts in use at the end of the phase | 2 | 8 | 16 | 16 |','| Named blocks | '+' | '.join(str(b[p]) for p in P)+' | 16 |',
'| Lift places | A, B | none | D | 3 |','| Wall hatches with motor | 2 | 0 | 0 | 2 |','',
'- **Map against report:** the map has 5.0 m (16 ft) more track. Phase 1 agrees. Phase 2 is 1.0 m (3 ft) shorter, Phase 3 is 5.8 m (19 ft) longer.','- **Flex track to buy is about the map length:** the turnouts take the place of 8.3 m (27 ft), and 10 % waste puts it back.',
'- **Controllers can come later.** The table has one for every turnout laid. If only turnouts in use get one, four sets move from Phase 1 to Phase 2 and four from Phase 2 to Phase 3. The total stays the same.','',
'## What each track option changes','','- Added to or taken from the layout as drawn. Every turnout comes with its controller, box, clock, signals and feed cable.','',
'| Option | Phase | Track | New shelf | Wider shelf | Turnouts | Detectors | Tag readers | Signal masts | 12 V supplies |','|---|---|---|---|---|---|---|---|---|---|']
tm={'no_passing_A':-mp['sections_m']['WQ'],'no_siding_C':-mp['sections_m']['WB'],'no_office_north':-mp['sections_m']['NS'],'no_office_south':-mp['sections_m']['SS'],'siding_creston':mp['sections_m']['CR'],'siding_nelson':mp['sections_m']['NL']}
def tot(op,id):
    c=O[op]['change'].get(id,{}); L=[0,0,0]
    for v in c.values():
        w=(v['low'],v['base'],v['high']) if isinstance(v,dict) else (v,)*3; L=[a+x for a,x in zip(L,w)]
    return L
def show(op,id):
    L=tot(op,id); u=Q[id]['unit']
    if not any(L): return '0'
    return one(L[1],u,True)+('' if L[0]==L[2] or LEN(u) else ' (%s to %s)'%(one(L[0],u),one(L[2],u)))
def ftm(x): return '0' if abs(x)<.05 else ('+' if x>0 else '\u2212')+'%.1f m (%d ft)'%(abs(x),round(abs(x)/.3048))
track=[k for k in O if not k.startswith(('unload','load'))]
for k in track:
    raw=sum(O[k]['track_m'].values())
    o.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |'%(O[k]['name'],'2 and 3' if k=='new_track' else O[k]['first_phase'],ftm(raw),ftm(O[k]['new_shelf_m']),ftm(O[k]['wider_shelf_m']),show(k,'turnout'),show(k,'detector'),show(k,'reader'),show(k,'signal_mast'),show(k,'supply_12v')))
o+=['','Notes:','']+['- **%s:** %s'%(O[k]['name'],O[k]['note']) for k in track if O[k]['note']]
o+=['','## What each lift place adds','','- An unloading place is far more than its wall lift and unloader. The report prices only those two and the light towers.','']
pl=['unload_C','unload_Nelson','load_creston_extra']; rows=[i for i in Q if any(i in O[k]['change'] for k in pl)]
o+=['| Part | One more unloading place (C or Nelson) | Second loading place (Creston) |','|---|---|---|']
for i in rows: o.append('| %s | %s | %s |'%(Q[i]['name']+(' (m)' if LEN(Q[i]['unit']) else ' (kg)' if Q[i]['unit']=='kg' else ''),show('unload_C',i),show('load_creston_extra',i)))
o+=['','- **D** (in the layout from Phase 3) has the same parts as C, one detector more and longer cables.','- **Creston in place of A:** no new machine. Everything moves, about 9 m (30 ft) more feed cable for each controller and machine.','- **C and Nelson need more length than is drawn:** the dead rails of an unloading place take 2.20 m (87 in), which needs about 2.9 m (9 ft 6 in) between the turnouts. 1.2 m (4 ft) is drawn at each. At A, 2.00 m (79 in) of dead rail against 1.16 m (3 ft 10 in) drawn. About 1.5 to 1.7 m (5 to 6 ft) longer sidings solve it: little track, but the room is not measured.','',
'## Every component, by phase','']
gr=None
for i,q in Q.items():
    if q['group']!=gr:
        gr=q['group']; o+=['','### '+gr,'','| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |','|---|---|---|---|---|---|---|']
    a=q['all_phases']; o.append('| %s | %s | %s | %s | %s | %s | %s |'%(q['name'],q['unit'],*(cell(q[p],q['unit']) for p in P),f(a) if LEN(q['unit']) else '%g'%a,q['on_record'] or 'None'))
o+=['','## Inside one turnout controller','','- So that nothing is counted twice or forgotten.','','| Part | For each turnout | In the corrected price of one set | Note |','|---|---|---|---|']
for x in J['inside_controller_set']: o.append('| %s | %g | %s | %s |'%(x['part'],x['per_turnout'],x['in_the_set_price'],x.get('note','')))
o+=['','## Where the old estimate counted wrongly','','**Too much:**','',
'- **Shelf of a siding:** charged as a full shelf of its own. A siding lies on the same shelf and needs only about 100 mm (4 in) more width.','- **Lamps:** 16 lights with resistors are in the controller price already, and were charged again in the hut allowance.','- **Supplies:** one 12 V supply feeds two huts. It was in the controller price and in the hut allowance.',
'- **Cable of a siding:** charged for each metre of siding. What really counts is the feed to its two huts and one block wire.','- **Separate reversing units:** one in Phase 1 and one in Phase 2. The newest design needs none: the boards reverse by themselves.','- **Third command station in Phase 3:** the newest design uses a small output board instead. One motor shield is bought already; whether it is the right type is not recorded.',
'- **Bought parts charged again:** 8 servos and 16 position switches are bought and are also in the price of every controller set.','',
'**Too little or missing:**','',
'- **Hut parts in no price:** two DCC inputs, the fourth relay, resettable fuses, voltage monitor, coil transistors, plugs, clock.','- **Zone controllers** at A, B and D, and two hatch controllers. The report does not list them.','- **Safety parts of the lifts:** 10 safety relay modules, 50 force-guided relays, 4 brakes and 6 machine cards. The 14 stop buttons and 12 push buttons sit in a lump sum.',
'- **24 V supplies:** 6 for the machines, 2 for the hatches, 1 for the stop circuit.','- **Barrier arms:** 6, each with its own signal, servo, supply and light beam.','- **Hatches with motors:** motor, control board, two light curtains, contact edge and clutch for each.','- **Tag readers:** 17 are needed, not 16, because each loading place has an entry reader. 15 are ordered.',
'- **Servos:** 22 are needed for huts and arms, 8 are bought, and 4 of those are on the test table.','- **From Phase 2:** the hatches need a rail section of their own, with up to 4 more relays, so that the kitchen can run while a hatch is shut.','- **Two relays more for each lift place beyond B,** because the first four supply relays are full with six supplies.',
'- **"New track" proposal:** %s of track, not 26.3 m (86 ft). Redrawing the arrival bend was left out.'%f(sum(O['new_track']['track_m'].values())),'- **Supports:** 20 hangers and 20 cross rails with 234 anchors, and steel rails under all 75 m (245 ft) of shelf. The report has a rate for each metre that covers little more than the board.','',
'## Not settled','',
'- **Room and heights:** no site measurement exists. Shelf, supports, openings and all cable lengths depend on it. The supports are a draft: not approved, not checked by a second engineer.','- **Lounge triangle in Phase 1:** 3.5 m (12 ft) of track and shelf and one of its turnouts are needed there only if trains turn in Phase 1. Else they can wait for Phase 2.','- **Hatch controllers:** the machine board of a motorized hatch may take over their job. Then two fall away.','- **Third turnout of the wye:** counted in Phase 2 as decided. It joins two Phase 3 tracks, so it can wait for Phase 3.',
'- **Machine boards:** 10 are reported ordered, 8 are needed as drawn. With C, Nelson and Creston it would be 14. If the shared inputs fail their test, each unloading place needs 2 more.','- **Curves:** the map draws several corners at about 410 mm (16 in) radius. The limit is 559 mm (22 in). That hardly changes the track length, but it needs room.',
'- **Street lamps:** 48, decoration only, no type chosen.','- **Test table:** 4 of the 6 turnouts and about 10 m (33 ft) of the bought track lie on it. This page counts the need of the big layout; whether the table is taken apart decides how much must be bought.','']
txt='\n'.join(o); assert '\u2014' not in txt and '\u2013' not in txt and '!' not in txt
io.open(D+'quantities.md','w',encoding='utf-8',newline='\n').write(txt)
