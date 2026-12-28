#!/bin/bash
# Rev H: route the placed board, tie the ground pours, clean up, then run every check.
cd "/c/Users/riley/Documents/Beer Elevator PCB/revH/pcb"
K="/c/Users/riley/AppData/Local/Programs/KiCad/10.0/bin"
export PYTHONHASHSEED=${SEED:-1}     # fixed seed: the router gives the same result every run
GND_LAST=1 GND_EARLY=${GND_EARLY:-C9.2,C12.2} PRIORITY=GP8,ISO_TXO,ISO_RXI "$K/python.exe" autoroute.py > autoroute.log 2>&1
grep "GND early\|GND routed as a net" autoroute.log | cut -c1-300
tail -2 autoroute.log
"$K/python.exe" tie_ground.py 2>&1 | tail -2
"$K/python.exe" tie2.py 2>&1 | tail -1
"$K/python.exe" post_fix.py 2>&1 | tail -2
"$K/python.exe" fix_silk.py 2>&1 | tail -1
"$K/kicad-cli.exe" pcb drc --severity-all --format json -o drc.json board.kicad_pcb > /dev/null 2>&1
py -I -c "
import json, collections
d = json.load(open('drc.json'))
print('unconnected', len(d.get('unconnected_items', [])), [[i['description'] for i in u['items']] for u in d.get('unconnected_items', [])])
print(collections.Counter((v['severity'], v['type']) for v in d['violations']))
for v in d['violations']: print(v['type'], [(i['description'][:60], i['pos']) for i in v['items']])
"
py via_in_pad.py board.kicad_pcb     # every via against every pad: must print hits: 0
