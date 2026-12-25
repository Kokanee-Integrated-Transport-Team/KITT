import io
f='C:/Users/Matthew/.claude/projects/C--Users-Matthew-Ron/db81e533-3cde-4117-b9b6-5de700bc9dbc/workflows/scripts/train-dispatcher-wf_94454391-186.js'
h=io.open(f,encoding='utf-8',newline='').read()
def r(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a); h=h.replace(a,b)
r("const S = { type: 'object'","""const P = 'C:/Users/Matthew/Ron/KITT-dispatcher'
const REAL = `THE HOST'S ORDER: "THIS ALL NEEDS TO TRANSLATE TO THE ACTUAL TRAIN LOGIC CONTRL ON THE REAL LAYOUT". So the planner is a core of its own, not page code: pure functions without drawing, clock or random numbers, input and output as plain data. Input: the track as sections, turnouts, sidings and lengths; for each train its length, selected route, direction, order and turn wish, its last KNOWN section and the time it was seen there; the measured running times; the open orders. Output: for each train the next reservations with times, the speed step to run at, hold or go with the reason, and the turnouts wanted. It may use only what the real layout can know: block detectors, RFID readers and lift beams, not the exact position the simulation has. It must stand late trains, wrong speeds (plus or minus 30 %), late or missing detections and a train stopped by hand: then it plans again or holds, never guesses. The safety layer decides last: every movement still needs its permission, and without a valid plan the trains simply follow the safety layer.`
const S = { type: 'object'""")
h=h.replace("${ASK}\nBuild the dispatcher","${ASK}\n${REAL}\nBuild the dispatcher",1).replace("${ASK}\nYou did not build","${ASK}\n${REAL}\nTest the real-layout conditions named above too. You did not build",1)
r("(2) control-program.md: how the same dispatcher would sit in the real KITT control program above services/pi_services/right_of_way.py (read it): inputs, outputs,","(2) control-program.md: how the dispatcher in ${P} sits in the real KITT control program above services/pi_services/right_of_way.py: inputs, outputs,")
r("Attacker: ${JSON.stringify(a)}`","Attacker: ${JSON.stringify(a)}. Control program: ${JSON.stringify(p)}. Review of it: ${JSON.stringify(q)}`")
r("return { b, a, w }","return { b, a, p, q, w }")
r("phase('Write up')\n","""const GIT = `Exception to the git and folder rules above: for this step you work in the git worktree ${P} (branch ron/dispatcher, from main). Commit there with the trailers "Coordinator: Ron" and "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" and push only that branch; no pull request, never main. No hardware, no serial port, no track power, no command sent to anything: the module only plans.`
phase('Real program')
const p = await agent(`${RULES}
${ASK}
${REAL}
${GIT}
Bring the same dispatcher into the real control program: services/pi_services/dispatcher.py (Python, standard library only, in the style of the project: read CLAUDE.md, SAFETY.md, right_of_way.py, occupancy.py, link_signals.py and how the Throttle dry run calls right_of_way). It sits ABOVE right_of_way.py and never overrides it: every move it wants is asked there, and a refusal holds the train and causes a new plan. The track comes from the layout folder's files; add the planned full-size layout as clearly marked planned test data (from the map page) and support the present test oval. Export cases from the page's planner (inputs and the plans it gave) as JSON test data and prove that the Python planner gives the same plans; add unit tests for beer first, every direction mix, turning, late train, wrong speed, lost detection, no plan, refusal by the safety layer, no deadlock on a long simulated run. Where right_of_way.py rules hold back a beer without need for safety (a beer train off a delivery ranks as freight, a decided meet never flips, no overtaking), do NOT change them: write the proposed change and its reason into the document for the owners. Dry run only: off by default, shown as a plan. Run the project's tests that this touches.`, { label: 'real program: dispatcher', phase: 'Real program', schema: S })
const q = await agent(`${RULES}
${REAL}
${GIT}
You did not write ${P}/services/pi_services/dispatcher.py. Review it as a safety reviewer: can any input make it bypass right_of_way.py, send something, plan into an unknown or occupied section, or crash and leave a train without a rule? Does it use anything the real layout cannot know? Do the tests prove what they claim? Is the page's planner the same? Fix what is wrong, run the tests, commit, push the branch. Write a pull request text to ${M}/pr-dispatcher.md (what, why, how tested, what is not tested, dry run only). It ends with the line "🤖 Generated with [Claude Code](https://claude.com/claude-code)". Reported: ${JSON.stringify(p)}`, { label: 'review: real program', phase: 'Real program', schema: S })
phase('Write up')
""")
r("{ title: 'Write up' }]","{ title: 'Real program' }, { title: 'Write up' }]")
io.open(f,'w',encoding='utf-8',newline='').write(h); print('ok')
