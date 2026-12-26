#!/bin/bash
# nbg.sh <workers> <set> ...: runs sets in Node in slices until nothing is left
cd "$(dirname "$0")"; n=$1; shift
for s in "$@"; do for i in $(seq 60); do o=$(python nrun.py $s $n 75 2>&1); echo "$o" | cut -c1-1200; echo "$o" | grep -q "left 0" && break; done; done
