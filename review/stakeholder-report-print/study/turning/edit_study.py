import io
f='C:/Users/Matthew/.claude/projects/C--Users-Matthew-Ron/db81e533-3cde-4117-b9b6-5de700bc9dbc/workflows/scripts/layout-study-prepare-wf_a5e62bf5-c63.js'
h=io.open(f,encoding='utf-8',newline='').read()
def r(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a); h=h.replace(a,b)
r('''Coordinator's reading of the lap rule: where Creston is a loading place, the shortest beer lap is the turn through Creston (as the "Windermere Turn" is with loading at A), and the dispatcher must use it.''','''THE CRESTON TURN, explained by the host: "no. the very quick delivery kitchen route. no lap just load unload", and the unloading spot is Nelson ("yes"). So it is NOT a lap: the beer train loads at Creston, rolls the short way to Nelson right next to it, unloads, and is done; then it goes back to stand by at Creston the shortest way (backing up, as the "Windermere Turn" does between A and B). Wherever both Creston (loading) and Nelson (unloading) are in the arrangement, this is the fastest beer run and the dispatcher uses it for orders to Nelson; other orders go to other places as usual. It must work whichever way the train stands and whichever way the other trains run.''')
r("with Creston in use its turn must be the shortest beer lap (add that route if the page lacks it, and say how the beer train goes)","with Creston and Nelson in use the Creston turn must exist and be used for orders to Nelson (add that route if the page lacks it, and measure its time)")
r("does Creston's turn work both ways round","does the Creston turn (Creston to Nelson, no lap) work both ways round")
r("laps per hour of the long trains, shortest beer lap.","laps per hour of the long trains, time of the Creston turn and of the Windermere Turn.")
io.open(f,'w',encoding='utf-8',newline='').write(h); print('ok')
