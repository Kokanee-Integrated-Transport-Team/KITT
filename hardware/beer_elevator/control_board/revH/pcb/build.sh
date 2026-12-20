#!/bin/bash
# Rev F full build: netlist -> placed board -> routed board -> ground ties -> DRC.
set -e
cd "/c/Users/riley/Documents/Beer Elevator PCB/revH/pcb"
K="/c/Users/riley/AppData/Local/Programs/KiCad/10.0/bin"
py board.py > board_skidl.log 2>&1
"$K/python.exe" gen_board.py
PRIORITY=GP8 "$K/python.exe" autoroute.py > autoroute.log 2>&1
tail -2 autoroute.log
"$K/python.exe" tie_ground.py
"$K/python.exe" tie2.py
"$K/python.exe" fix_silk.py
"$K/python.exe" - << 'PYEOF'
import pcbnew
b = pcbnew.LoadBoard("board.kicad_pcb")
b.BuildConnectivity()
c = b.GetConnectivity()
n = 0
for t in list(b.GetTracks()):
    if t.GetClass() == "PCB_VIA" and c.GetConnectedItems(t).__len__() == 0:
        pass
b.Save("board.kicad_pcb")
PYEOF
"$K/kicad-cli.exe" pcb drc --format json -o drc.json board.kicad_pcb > /dev/null 2>&1 || true
py -I -c "
import json, collections
d = json.load(open('drc.json'))
print('unconnected', [([i['description'] for i in u['items']], [i['pos'] for i in u['items']]) for u in d.get('unconnected_items', [])])
print(collections.Counter(v['type'] for v in d['violations']))
for v in d['violations']:
    if v['type'] not in ('starved_thermal',): print(v['type'], [(i['description'][:60], i['pos']) for i in v['items']])
"
