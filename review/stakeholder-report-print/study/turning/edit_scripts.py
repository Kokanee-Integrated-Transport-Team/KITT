import io
W='C:/Users/Matthew/.claude/projects/C--Users-Matthew-Ron/db81e533-3cde-4117-b9b6-5de700bc9dbc/workflows/scripts/'
def ed(f,pairs):
    h=io.open(W+f,encoding='utf-8',newline='').read()
    for a,b in pairs:
        assert h.count(a)==1,(h.count(a),a); h=h.replace(a,b)
    io.open(W+f,'w',encoding='utf-8',newline='').write(h); print('ok',f)
REQ='HARD REQUIREMENT from the host: "THERE IS NO NORMAL DIRECTION. THIS MUST WORK IN EVERY DIRECTION". Every train must be able to run, load, deliver, meet other trains and turn either way round, in any mix of directions at the same time. Never solve a problem by forbidding or preferring a direction, and never call one direction normal. Where something physical really works one way only, prove it and design the change that makes it work both ways.'
ed('turn-full-length-trains-wf_f14edab8-1a4.js',[('const S = {','const REQ = `'+REQ+'`\nconst S = {'),
 ('${FACTS}\nVerify that finding','${FACTS}\n${REQ}\nVerify that finding'),('${FACTS}\nYou did not write','${FACTS}\n${REQ}\nYou did not write'),
 ('Work the faults in','${REQ}\nWork the faults in'),
 ('(7) beer trains stand the wrong way round at the lifts after turning: what follows;','(7) beer trains stand the other way round at the lifts after turning: design what lets them load and unload either way round (car position, sensors, lift, read also ${O}/backing-design if it exists);')])
ed('beer-times-third-train-wf_78b2d90d-e3c.js',[('RECOMEND A THRID BEER TRAIN FOR PHASE 3?"`','RECOMEND A THRID BEER TRAIN FOR PHASE 3?" '+REQ+'`'),
 ('PASS-01 clockwise, counter-clockwise, and parked in a siding while beer is on order;','every mix of running directions (each beer train, PASS-01 and FREIGHT-01 clockwise or counter-clockwise, trains running against each other included; if the page cannot run a train or deliver a beer in one direction, list that as a fault);'),
 ('no turning while beer is on order; ','beer trains that load and deliver in both directions; '),
 ('Repeat the same cases with the same seeds','No train may be forbidden to turn because beer is on order. Repeat the same cases with the same seeds')])
