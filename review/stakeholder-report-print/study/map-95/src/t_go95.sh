#!/bin/bash
# go95.sh <cases.json> <tag> <variants...>: runs pending cases, 5 browsers, results r_<tag>_<variant>.jsonl, stays under 95 s in all; repeat until "left: 0"
cd /c/Users/Matthew/Ron/out-2026-12-24/map-95-track; c=$1; t=$2; shift 2; S=$SECONDS
for v in "$@"; do L=$((80-SECONDS+S)); [ $L -lt 20 ] && { echo "time is up before $v"; break; }; PAGE=$PWD/index_$v.html CHUNK=${CHUNK:-4} python measure.py $c r_${t}_$v.jsonl 5 $L --split; done
