import sys
from ana2 import *
ph=int(sys.argv[1]); w=sys.argv[2]
arr={'plan':[('A','bd' if ph==3 else 'b')],'all':arrs(ph)}[w]
show(table(ph,arr,(S if sys.argv[3]=='fine' else C)[ph]),'%d %s %s'%(ph,w,sys.argv[3]))
