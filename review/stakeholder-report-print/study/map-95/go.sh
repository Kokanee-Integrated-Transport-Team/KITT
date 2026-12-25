#!/bin/bash
# go.sh <name> [chunk]: final run c_f<name>.json -> r_f<name>.jsonl on the right page (live, first or the new page)
cd /c/Users/Matthew/Ron/out-2026-12-24/map-95; case $1 in *live) export PAGE=$PWD/base.html;; *first) export PAGE=$PWD/first.html;; esac
[ -n "$2" ] && export CHUNK=$2; bash loop.sh f$1 "" ${3:-80}
