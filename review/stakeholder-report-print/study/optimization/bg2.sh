N=C:/Users/Matthew/Ron/tools/node/node.exe
for r in $*; do $N sim/run.js runs/$r.json runs/$r.jsonl --workers 12 > runs/$r.log 2>&1; done; echo done
