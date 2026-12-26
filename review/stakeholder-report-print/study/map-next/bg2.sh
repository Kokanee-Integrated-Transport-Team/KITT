#!/bin/bash
# bg.sh with the whole output (log bgf.log)
cd "$(dirname "$0")"; n=$1; shift
for s in "$@"; do for i in $(seq 120); do o=$(python run.py $s $n 88 2>&1); echo "$o"; echo "$o" | grep -q "left 0" && break; done; done
