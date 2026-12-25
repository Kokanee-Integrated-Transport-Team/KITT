# overlap.sh <page> : pictures of Phase 1 to 3 and a list of everything that lies on something else
cd /c/Users/Matthew/Ron/out-2026-12-24; T="$TEMP/kitt-maptest"; M="$(cygpath -m $T)"; E="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
for n in 1 2 3; do python -I ov_make.py "$1" $n "$T"; (timeout 50 "$E" --headless=new --window-size=1700,1000 --user-data-dir="$T/ov$n" --virtual-time-budget=1500 --dump-dom "file:///$M/ov$n.html" 2>/dev/null > "$T/ov$n.out") & (timeout 50 "$E" --headless=new --hide-scrollbars --window-size=1700,1000 --user-data-dir="$T/ovs$n" --virtual-time-budget=1500 --screenshot="$(cygpath -w $PWD)\\ov-$n.png" "file:///$M/ov$n.html" >/dev/null 2>&1) & done; wait
for n in 1 2 3; do echo "== Phase $n"; python -I -c "
import re,html,sys;d=open(sys.argv[1],encoding='utf-8',errors='replace').read();m=re.search(r'<pre id=\"R\"[^>]*>(.*?)</pre>',d,re.S);print(html.unescape(m.group(1)) if m else 'NO RESULT')" "$M/ov$n.out"; done
