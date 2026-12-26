N=C:/Users/Matthew/Ron/tools/node/node.exe
for r in p1 p3c p2a p3t; do $N sim/run.js runs/$r.json runs/$r.jsonl --workers 10 > runs/$r.log 2>&1; done; echo done
