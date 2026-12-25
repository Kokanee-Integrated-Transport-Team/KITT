import io
f='C:/Users/Matthew/.claude/projects/C--Users-Matthew-Ron/db81e533-3cde-4117-b9b6-5de700bc9dbc/workflows/scripts/long-trains-around-only-for-a-beer-wf_b7821b4b-bd0.js'
h=io.open(f,encoding='utf-8',newline='').read()
def r(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a); h=h.replace(a,b)
r("With TB trains can also turn from counter-clockwise to clockwise.`","""With TB trains can also turn from counter-clockwise to clockwise. STOP TIME, the host's newest order: "revise train stopped time for loading and unloading to 30 seconds for your simulations": 30 s for loading and 30 s for unloading in place of 45 s, everywhere: page, planner, tests, texts. Start from ${O}/map-30/index.html (= the final page of map-95 with 30 s, made by ${O}/dwell30.py) and use it as the plan without TB in every comparison; never mix 45 s numbers with 30 s numbers. The way a long train leaves the room in time changes with the shorter loading: tune again. Also measured with 45 s on 512 beers (${O}/layout-study/rest, python ana.py one): long trains that never rest instead of resting in turn hold 3.5 points more beers and make the average beer 9 s later: repeat that comparison with 30 s and with TB, because with TB resting may no longer be needed.`""")
io.open(f,'w',encoding='utf-8',newline='').write(h); print('ok')
