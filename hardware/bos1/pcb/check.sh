KP="$LOCALAPPDATA/Programs/KiCad/10.0/bin"; py make_sch.py && "$KP/kicad-cli.exe" sch erc --severity-all --format json -o erc.json kitt-node.kicad_sch | tail -2
PYTHONIOENCODING=utf8 py -c "import json;[print(v[\"severity\"],v[\"type\"],[i[\"description\"][:60] for i in v[\"items\"]]) for s in json.load(open(\"erc.json\",encoding=\"utf8\"))[\"sheets\"] for v in s[\"violations\"]]" | sort | uniq -c | head -30
KP="$LOCALAPPDATA/Programs/KiCad/10.0/bin"; "$KP/python.exe" make_pcb.py 2>&1 | tail -8
"$KP/kicad-cli.exe" pcb drc --refill-zones --save-board --schematic-parity --severity-all --format json -o drc.json kitt-node.kicad_pcb | tail -3
PYTHONIOENCODING=utf8 py -c "
import json,collections
d=json.load(open('drc.json',encoding='utf8'));v=d['violations'];print(collections.Counter((x['severity'],x['type']) for x in v));print('unconnected',len(d['unconnected_items']),'parity',len(d['schematic_parity']));[print('PAR',x['type'],x['description'][:110]) for x in d['schematic_parity'][:12]]
for x in d['unconnected_items']+[y for y in v if y['severity']=='error'][:25]: print(x['type'],[(i['description'][:70],round(i['pos']['x']-100,2),round(i['pos']['y']-100,2)) for i in x['items']])"
for s in top bottom; do "$KP/kicad-cli.exe" pcb render --side $s -w 1100 --height 1080 --zoom 1 -o r_$s.png kitt-node.kicad_pcb >/dev/null 2>&1; done; ls
