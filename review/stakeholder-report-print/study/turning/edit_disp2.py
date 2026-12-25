import io
f='C:/Users/Matthew/.claude/projects/C--Users-Matthew-Ron/db81e533-3cde-4117-b9b6-5de700bc9dbc/workflows/scripts/train-dispatcher-wf_94454391-186.js'
h=io.open(f,encoding='utf-8',newline='').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a); h=h.replace(a,b)
r("services/pi_services/dispatcher.py (Python, standard library only","services/pi_services/traffic_planner.py (Python, standard library only")
r("read CLAUDE.md, SAFETY.md, right_of_way.py,","read CLAUDE.md, SAFETY.md, docs/dispatch-design.md, dispatcher.py, train_orchestrator.py, right_of_way.py,")
r("It sits ABOVE right_of_way.py and never overrides it:","ATTENTION: services/pi_services/dispatcher.py ALREADY EXISTS and is something else, the gate that checks and releases commands; do not change or rename it. The order of control is: traffic_planner (plans ahead, new) then right_of_way (may this train go) then dispatcher.py (checks and releases the command, dry run) then the command station. The planner sits ABOVE right_of_way.py and never overrides it:")
r("You did not write ${P}/services/pi_services/dispatcher.py.","You did not write ${P}/services/pi_services/traffic_planner.py.")
r("bypass right_of_way.py, send something,","bypass right_of_way.py or dispatcher.py, send something,")
r("how the dispatcher in ${P} sits","how traffic_planner.py in ${P} sits")
r("above services/pi_services/right_of_way.py: inputs","above services/pi_services/right_of_way.py and the command gate dispatcher.py: inputs")
io.open(f,'w',encoding='utf-8',newline='').write(h); print('ok')
