#!/bin/bash
# bgc.sh list [list ..]: runs the lists one after the other (resumable)
cd C:/Users/Matthew/Ron/out-2026-12-24/optimization
for l in $*; do C:/Users/Matthew/Ron/tools/node/node.exe simc/run.js runs/$l.json runs/$l.jsonl --workers ${W:-12} >> runs/$l.log 2>&1; done
