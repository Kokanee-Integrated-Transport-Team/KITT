#!/bin/bash
# go.sh <name> [chunk] [sec] : run c_<name>.json -> r_<name>.jsonl ; pages: *live base.html, *first first.html
cd /c/Users/Matthew/Ron/out-2026-12-24/map-95/check; P=C:/Users/Matthew/Ron/out-2026-12-24/map-95; case $1 in *live) export PAGE=$P/base.html;; *orig) export PAGE=$P/check/orig.html;; *first) export PAGE=$P/first.html;; esac
[ -n "$2" ] && export CHUNK=$2; python measure.py c_$1.json r_$1.jsonl 5 ${3:-85} 2>&1 | cut -c1-300 | sort | uniq -c | tail -5
