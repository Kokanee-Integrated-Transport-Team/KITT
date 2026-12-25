#!/bin/bash
# bg.sh <browsers> <set> [set ...]: runs sets one after the other in slices under 100 s until nothing is left
cd "$(dirname "$0")"; n=$1; shift
for s in "$@"; do for i in $(seq 60); do o=$(python run.py $s $n 88 2>&1); echo "$o" | tail -3; echo "$o" | grep -q "left 0" && break; done; done
