#!/bin/bash
# loop.sh <name> [1 = with table]: go on with a run for about 80 s; never two at once (5 browsers at most)
cd /c/Users/Matthew/Ron/out-2026-12-24/map-95-rules; for k in $(seq 30); do mkdir lock 2>/dev/null && break; sleep 1; [ $k = 30 ] && echo busy && exit 0; done; trap 'rmdir lock' EXIT
python measure.py c_$1.json r_$1.jsonl 5 72 2>&1 | grep -v "^ *at " | cut -c1-300 | sort | uniq -c | tail -4; [ -n "$2" ] && python tab.py r_$1.jsonl
exit 0
