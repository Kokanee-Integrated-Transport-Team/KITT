# print.sh: both 3D sheets at print quality into the report
cd /c/Users/Matthew/Ron/out-2026-12-24/signal-parts
P() { "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --hide-scrollbars --user-data-dir="$TEMP/kitt-edge-p-$1" --force-device-scale-factor=3 --window-size=1100,850 --virtual-time-budget=20000 --screenshot="C:\\Users\\Matthew\\Ron\\out-2026-12-24\\report\\fig\\$2" "file:///C:/Users/Matthew/Ron/out-2026-12-24/signal-parts/$1" >/dev/null 2>&1; }
P index.html signal-parts.png & P wiring.html signal-wiring.png & wait; ls -la ../report/fig
