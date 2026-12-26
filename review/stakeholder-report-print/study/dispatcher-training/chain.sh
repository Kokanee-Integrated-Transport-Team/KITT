#!/bin/bash
# runs the lists one after the other, 6 workers, lowest priority; can be started again at any time (goes on where it was). Stop: create the file STOP
cd C:/Users/Matthew/Ron/out-2026-12-24/dispatcher-training; N=C:/Users/Matthew/Ron/tools/node/node.exe
for p in ${@:-base3 base2 alone alone2 rank big hind}; do [ -f STOP ] && break; o=${p/base3a/base3}; $N run.mjs plans/$p.json r_$o.jsonl 6 >> logs/$p.txt 2>&1; echo "$(date +%H:%M) $p $(tail -1 logs/$p.txt)" >> logs/chain.txt; done; tail -8 logs/chain.txt
