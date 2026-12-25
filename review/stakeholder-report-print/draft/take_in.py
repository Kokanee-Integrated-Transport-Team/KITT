# copies the finished new pages into chapters/ under the names that give the right order
import os,shutil,sys
D=os.path.dirname(os.path.abspath(__file__)); N={'43-lifts.html':'43-lifts.html','44-unattended.html':'44-unattended.html','45-arms.html':'45-arms.html','71-kitt-link.html':'72b-kitt-link.html','21-test-table.html':'21-test-table.html','46-backing.html':'46-backing.html','47-brewery.html':'47-brewery.html','72-kitt-link-full.html':'72c-kitt-link-full.html'}
for a,b in N.items():
    s=os.path.join(D,'new-pages',a); print(b, 'taken in' if os.path.exists(s) and not shutil.copy2(s,os.path.join(D,'chapters',b))=='' else 'MISSING')
