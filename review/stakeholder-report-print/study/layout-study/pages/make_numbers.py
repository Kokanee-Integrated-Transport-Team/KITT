"""Writes numbers.json from ../pareto.json, ../prices.md, ../results.jsonl and ../cost-book (prices in the records only, never an estimate): every number with its source line.
Run again after the study is repeated, then draw.py. What a person sets by hand ("by_hand") is kept.   python -I make_numbers.py"""
import csv,io,json,os,re
D=os.path.dirname(os.path.abspath(__file__)); S=D+'/../'
rd=lambda f:io.open(S+f,encoding='utf-8').read().split('\n')
PL,RL,CL=rd('pareto.json'),rd('result.md'),rd('prices.md'); PTS=json.loads('\n'.join(PL))['points']
a=next(i for i,l in enumerate(PL) if l.startswith(' "points"')); z=next(i for i,l in enumerate(PL) if i>a and l.startswith(' ]'))
START=[i for i in range(a,z) if PL[i]=='  {']; assert len(START)==len(PTS)
def pt(ph,scope,lay,st=None,orders=None):
    q=[i for i,p in enumerate(PTS) if p['phase']==ph and p['scope'].startswith(scope) and (scope!='plan' or p['scope']=='plan') and p['layout']==lay and (st is None or p['long_trains'].startswith(st)) and (orders is None or p['orders']==orders)]
    assert len(q)==1,(ph,scope,lay,q); return q[0]
def val(i,key):
    n=next(j for j in range(START[i],len(PL)) if PL[j].startswith(f'   "{key}"')); return {'value':PTS[i][key],'source':f'pareto.json line {n+1}'}
def row(*k):
    i=pt(*k); o={x:val(i,y) for x,y in (('never_wait','no_wait_long_pct'),('average_min','delivery_mean_min'),('beers','orders'))}
    l=val(i,'full_laps_per_hour'); l['value']=round(sum(v for v in l['value'].values() if v is not None),1); l['note']='freight train and passenger train together'; o['laps']=l; return o
SD=list(csv.DictReader(io.open(S+'cost-book/cost-book-options.csv',encoding='utf-8-sig'))); UP=lambda q:next(float(x['unit price middle']) for x in csv.DictReader(io.open(S+'cost-book/cost-book.csv',encoding='utf-8-sig')) if x['component'].startswith(q))
def to_buy(name,have=()): # prices in the records, less the parts already acquired: (words of the part, quantity)
    X=[x for x in SD if x['piece']==name and x['in the price']=='yes']; assert X,name; v=sum(float(x['known price part']) for x in X)-sum(q*UP(c) for c,q in have)
    return {'value':round(v),'source':'cost-book-options.csv, column known price part, less the parts acquired; parts without a price on record are not in it'}
READER=('Tag reader (PN532)',1); HAVE_A=[('Large turnout',2),('Turnout controller: servo',2),('Turnout controller: position switch',4),('Flex track',1.2),('Occupancy detector (BD20)',1),READER]   # cost-book/pages/1-siding.html: 153 dollars acquired
def longer(lay):
    v=val(pt(3,'all',lay,'rest',252),'delivery_change_s'); v['note']='[seconds longer than with all four pieces, low, high]; mean over all loading and unloading places studied, 252 beers'; return v
PCS={k:next(x['track m'] for x in csv.DictReader(io.open(S+'cost-book/cost-book-pieces.csv',encoding='utf-8-sig')) if x['piece'].startswith(p)) for k,p in (('long_shortcut','Long cut-off past'),('south_kitchen','Kitchen south siding'),('creston','Creston siding'),('nelson','Nelson siding'))}
n=next(i for i,l in enumerate(CL) if 'turn-back leg TB' in l); runs=sum(1 for l in io.open(S+'results.jsonl',encoding='utf-8') if l.strip())
N={'about':'All numbers of the pages. Made by make_numbers.py; draw.py reads only this file. By hand: only the block by_hand.',
 'pieces':{'passing_A':{'to_buy':to_buy('Passing track at A',HAVE_A),'longer_s':longer('no WQ')},'north_office':{'to_buy':to_buy('North office siding'),'longer_s':longer('no NS')},
  'south_office':{'to_buy':to_buy('South office siding'),'longer_s':longer('no SS')},'siding_C':{'to_buy':to_buy('Siding at C',[READER]),'longer_s':longer('no WB')}},
 'extras':{'short_leg':{'length_m':{'value':float(re.search(r'([\d.]+) m \(',CL[n])[1]),'source':f'prices.md line {n+1}'},'length_ft':{'value':int(re.search(r'\((\d+) ft',CL[n])[1]),'source':f'prices.md line {n+1}'}},
  **{k:{'length_m':{'value':float(m),'source':'cost-book-pieces.csv, track m'}} for k,m in PCS.items()}},
 'layouts':{'p1':row(1,'plan','base'),'p1_no_passing_A':row(1,'plan','no WQ'),
  'p2':row(2,'plan','no WB'),'p2_with_C':row(2,'plan','base'),'p2_leg':row(2,'plan','no WB plus TB'),'p2_shortcut':row(2,'plan','no WB plus CO'),
  'p3':row(3,'plan','no WB','rest'),'p3_with_C':row(3,'plan','base','rest'),'p3_no_C_no_south':row(3,'plan','no WB+SS','rest'),'p3_with_C_leg':row(3,'plan','base plus TB','rest'),
  'p3_run':row(3,'plan','no WB','never'),'p3_with_C_run':row(3,'plan','base','never')},
 'by_place':{k:{'value':v,'source':'by_place.json (by_place.py, from results.jsonl)'} for k,v in json.load(io.open(D+'/by_place.json',encoding='utf-8')).items()},
 'waits':{k:{'value':PTS[pt(ph,'plan',l)]['mean_wait_s'],'source':'pareto.json, mean_wait_s'} for k,ph,l in (('p1',1,'base'),('p2',2,'no WB'))},
 'all_places_min':val(pt(3,'all','base','rest',252),'delivery_mean_min'),
 'study':{'beers_per_piece':val(pt(3,'all','no WB','rest',252),'orders'),'runs':{'value':runs,'source':'results.jsonl, lines counted'}}}
f=D+'/numbers.json'
N['by_hand']={k:v for k,v in json.load(io.open(f,encoding='utf-8'))['by_hand'].items() if k!='p3_range'} if os.path.exists(f) else {
 'both_ways':{'never_wait_phase_2':None,'never_wait_phase_3':None,'source':'fill in from ../../map-next/result.md when it is finished; null prints "being simulated"; then change state too','state':'selected, subject to simulation'},
 'stop_study_s':{'value':45,'source':'notes.md line 15 (45 + 45 s dwell)'},'stop_now_s':{'value':30,'source':'KITT-coordination/decisions.md, D-794'},
 'wait_counts_from_s':{'value':3,'source':'result.md, How to read the numbers'},'within_chance':{'value':[96,100],'source':'result.md, bullet under the Phase 3 table'},
 'not_in_times':{'stopping_s':'12 to 15','rules_min':'1 to 2','source':'report/draft/chapters/20-layout.html, note under the first table; barrier arms: result.md, Limits'},
 'sentences_to_check_after_a_repeat':{
  'page 1 note, page 7 answer: keep the siding at C if both long trains always run':'result.md, Phase 3 table, long trains never rest: 88 % without, 97.5 % with',
  'page 3 note: a loaded can already waits at D for half of the orders':'result.md, bullet under the Phase 3 table',
  'page 4 answer and page 4 label: short leg is being simulated':'by_hand, both_ways: change both when the result is in',
  'page 4: long shortcut is an alternative to the short leg (they cross, one or the other); two sidings only for beer stops there; south siding brings no speed':'result.md, Which pieces are worth it',
  'page 5 note: with C as well, going around is slower in Phase 2':'pareto.json, phase 2, unloading at B and C, no WB plus TB: +28.8 s (13.3 to 43.0) against as drawn',
  'page 6 note: Phase 3 needs the passing track at A':'result.md, Phase 1, last bullet',
  'page 7 note: 96 to 100 of 100 is within chance':'result.md, bullet under the Phase 3 table'}}
io.open(f,'w',encoding='utf-8',newline='\n').write(json.dumps(N,indent=1,ensure_ascii=False)); print('numbers.json written,',runs,'runs')
