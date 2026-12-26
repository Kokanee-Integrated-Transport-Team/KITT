"""mkcosts.py: writes costs.json, the ONE price file of the search, from the cost book. New prices: change costs.json (or the cost book and run this again); no run is needed again."""
import json,csv
CB='C:/Users/Matthew/Ron/out-2026-12-24/layout-study/cost-book/'
b=json.load(open(CB+'cost-book.json',encoding='utf-8')); P={p['option']:p for p in b['pieces']}
R=list(csv.DictReader(open(CB+'cost-book-options.csv',encoding='utf-8-sig',errors='replace')))
cr=[r for r in R if r['piece'].startswith('Second loading place')]
s=lambda f:[round(sum(float(r[k]) for r in cr if f(r)),2) for k in('low','middle','high')]
# second lift at A: everything of a second loading place but the fridge itself, its outlet and its relay box; low = the dispenser serves both lifts, middle and high = a second dispenser
nofr=lambda r:not any(x in r['component'] for x in('Small fridge','Certified relay box','New 120 V','GFCI'))
disp=lambda r:'dispenser' in r['component']
aa=s(nofr); dl=s(disp); aa[0]=round(aa[0]-dl[0],2)
pr=lambda k:P[k]['price']; ph=lambda p,k:[round(x,2) for x in b['phases_as_drawn'][str(p)]['with_earlier_phases'][k]]
neg=lambda v:[-x for x in v]
C={'currency':'CAD','as_of':b['as_of'],'levels':['low','middle','high'],'made_by':'mkcosts.py from layout-study/cost-book/cost-book.json (finished 25 December 2026)',
'note':'Before tax and shipping for what is still to buy, no labour. Totals include the earlier phases. total = whole project cost, paid parts included; to_spend = still to spend. delta_to_spend is given only where it differs from the price.',
'base':{str(p):{'total':ph(p,'total'),'to_spend':ph(p,'to_spend'),'what':w} for p,w in((1,'as drawn: load A, unload B, one beer train'),(2,'as drawn: load A, unload B, two beer trains, siding at C'),(3,'as drawn: load A, unload B and D, two beer trains, siding at C, both office sidings'))},
'remove':{'WQ':{'price':pr('no_passing_A'),'to_spend_phase1':[556.15,708.49,992.57],'name':'passing track at A'},'WB':{'price':pr('no_siding_C'),'name':'siding at C'},'NS':{'price':pr('no_office_north'),'name':'north office siding'},'SS':{'price':pr('no_office_south'),'name':'south office siding'}},
'add':{'S2':{'price':pr('siding_kitchen_south'),'name':'kitchen south siding'},'TB':{'price':pr('short_leg_TB'),'name':'short leg TB beside the wellness room'},'TS':{'price':pr('short_leg_TS'),'name':'short leg TS at the offices'},'CO':{'price':pr('long_shortcut'),'high_own_shelf':pr('long_shortcut_own'),'name':'long cut-off past the wellness room, wider shelf'},'track':{'price':pr('new_track'),'name':'whole New track proposal'}},
'siding_Creston':{'price':pr('siding_creston')},'siding_Nelson':{'price':pr('siding_nelson')},
'unload':{'c':{'price':pr('unload_C')},'n':{'price':pr('unload_Nelson')},'d':{'price':pr('unload_D_out')},'b':{'price':[0,0,0],'note':'in every design, from Phase 1'}},
'load':{'A':{'price':[0,0,0]},'Creston':{'price':pr('load_creston_instead'),'name':'fridge and lift stand at Creston in place of A'},'both':{'price':pr('load_creston_extra'),'name':'second fridge and lift at Creston'},
 'AA':{'price':aa,'estimate':True,'name':'second loading lift at A on the passing track, same fridge','basis':'ESTIMATE of this study: the cost book parts of the second loading place without fridge, relay box and receptacle. Low: one dispenser serves both lifts. The passing track is too short as drawn; more track is not in it.'}},
'beer_train':{'second':{'price':[348.27,348.27,349.27],'to_spend':[0.5,1,2],'name':'BEER-02','note':'already bought: leaving it out saves nothing worth naming'},
 'third':{'price':[331.97,397.47,593.47],'estimate':True,'name':'BEER-03','basis':'ESTIMATE of this study: locomotive $280 / $345 / $420 and flat car $51.47 at the cost book prices, printed cradle, high figure with $120 for a separate decoder. No standing track of its own, no control hardware.'}},
'can_all':{'price':[0,0,0],'note':'software only: every waiting beer train holds a loaded can'},'rules':{'price':[0,0,0],'note':'software only'},
'other_books':{'lean':{'made_by':'layout-study/cost-lean/book/totals.csv (its conditions are not accepted yet)','base_total':{'1':[13757,21156,34220],'2':[20419,30544,48665],'3':[33196,49048,78355]},'unload_place':[1938,2991,5046],'unload_D':[1988,3070,5181],'load_both':[2082,3411,5666]}}}
json.dump(C,open('costs.json','w',encoding='utf-8'),indent=1); print('AA',aa,'both',C['load']['both']['price'],b['layouts']['1'][1]['difference_to_spend'])
