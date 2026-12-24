#!/bin/bash
# usage: ci.sh <full sha> : waits for every CI run on that head and prints the results
R=Kokanee-Integrated-Transport-Team/KITT
for i in $(seq 1 12); do n=$(gh run list -R $R --commit $1 --json databaseId --jq length); [ "$n" -ge 2 ] && break; sleep 5; done
for id in $(gh run list -R $R --commit $1 --json databaseId --jq '.[].databaseId'); do timeout 200 gh run watch $id -R $R --interval 10 >/dev/null 2>&1 & done; wait
gh run list -R $R --commit $1 --json databaseId,event,status,conclusion --jq '.[]|"\(.databaseId) \(.event) \(.status) \(.conclusion)"'
