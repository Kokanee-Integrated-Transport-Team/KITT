# grid.sh <seeds> -- name:args ... : tests several versions of the page at once
cd /c/Users/Matthew/Ron/out-2026-12-24; T="$TEMP/kitt-maptest"; M="$(cygpath -m $T)"; S="$1"; shift; L=""
for x in "$@"; do n=${x%%:*}; a=${x#*:}; if [ "$n" = v33 ]; then cp train-paths-v33.html "$T/v33.html"; else IFS=, read -r a1 a3 a4 a5 <<< "$a"; python -I page_v34.py "$a1" "$M/$n.html" "$a3" "$a4" "$a5"; fi; (timeout 100 bash pass_test.sh "$M/$n.html" $S > "$T/res-$n.txt") & L="$L $M/res-$n.txt"; done; wait; python -I sum_pass.py $L
