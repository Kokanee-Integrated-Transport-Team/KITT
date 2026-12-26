# draws page-1.png and page-2.png as they will print: copies under a zz- name into the report chapters, previews, removes at once
cd "$(dirname "$0")"; H=$(pwd); R=C:/Users/Matthew/Ron/out-2026-12-24/report/draft
for i in 1 2; do n=zz-one-mega-$i; cp page-$i.html $R/chapters/$n.html; python -I $R/preview.py $n.html; rm -f $R/chapters/$n.html; mv $R/previews/$n.png "$H/page-$i.png"; done
ls $R/chapters | grep zz- || echo "no zz- file left"
