#!/bin/bash
# loop.sh <name ...>: goes on until all runs of c_<name>.json are in r_<name>.jsonl; 5 browsers at a time, each command under 100 s
cd /c/Users/Matthew/Ron/out-2026-12-24/arms-design/sim; for n in "$@"; do for k in $(seq 25); do o=$(python measure.py c_$n.json r_$n.jsonl 5 85 2>&1 | cut -c1-300 | sort | uniq -c | tail -3); echo "$n $o"; echo "$o" | grep -q 'left: 0 ' && break; done; done
