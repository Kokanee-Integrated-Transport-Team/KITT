#!/bin/bash
# go.sh <cases> <out.jsonl> [page]: build, run in parallel, table
cd /c/Users/Matthew/Ron/out-2026-12-24/map-dispatch; [ -z "$3" ] && python patch.py; PAGE=$PWD/${3:-index.html} python measure.py $1 $2 18 90 --split; python st2.py $2 $4
