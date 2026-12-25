#!/bin/bash
# loop.sh <name> [1 = with table] [seconds]: go on with run c_<name>.json -> r_<name>.jsonl; never two at once
cd /c/Users/Matthew/Ron/out-2026-12-24/map-95; for k in $(seq 30); do mkdir lock 2>/dev/null && break; sleep 1; [ $k = 30 ] && echo busy && exit 0; done; trap 'rmdir lock' EXIT
python measure.py c_$1.json r_$1.jsonl 5 ${3:-78} 2>&1 | grep -v "^ *at " | cut -c1-300 | sort | uniq -c | tail -4; [ -n "$2" ] && python tab.py r_$1.jsonl
exit 0
