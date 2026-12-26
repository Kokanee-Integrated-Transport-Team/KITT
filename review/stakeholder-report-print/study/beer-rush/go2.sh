while [ ! -f runs/c3.done ]; do sleep 5; done
N=/c/Users/Matthew/Ron/tools/node/node.exe
$N sim/run2.js runs/c4.json runs/c4.jsonl > runs/c4.log 2>&1
$N sim/run2.js runs/c5.json runs/c5.jsonl > runs/c5.log 2>&1
