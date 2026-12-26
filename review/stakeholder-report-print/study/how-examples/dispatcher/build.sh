cd C:/Users/Matthew/Ron/out-2026-12-24/how-examples/dispatcher/parts
cat 00.py p01.py p02.py p03.py p04.py p05.py p06.py p07.py p08.py p09.py p10.py > ../draw.py
printf "io.open(HERE+'73-dispatcher.html','w',encoding='utf-8',newline='\\\\n').write('\\\\n'.join(pages))\nprint('pages',len(pages))\n" >> ../draw.py
cd .. && python -I draw.py
