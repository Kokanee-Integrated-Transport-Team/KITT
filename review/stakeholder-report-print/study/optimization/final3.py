"""final3.py: finalists of Phase 3 (same seeds for 2 and 3 trains)"""
from final import *
T2='''A>BD -0 +0 rest can:D
A>BD -0 +0 rest can:all
A>BD -WB +0 rest can:all
A>BD -WB +0 next can:all
A>BD -WB +TB next can:all
A>BD -WB,SS +0 next can:all
AA>BD -WB +0 next can:all
both>BD -WB +0 next can:all
Creston>BD -WQ,WB +0 next can:all
A>BCD -0 +0 rest can:D
A>BCD -0 +0 rest can:all
A>BCD -0 +0 next can:all
A>BCD -0 +TB next can:all
A>BCD -SS +0 rest can:all
both>BCD -0 +0 next can:all
A>BDN -0 +0 rest can:D
A>BDN -WB +0 next can:all
Creston>BDN -WQ,WB +0 next can:all
Creston>BDN -WB +0 next can:all
Creston>BDN -WQ,WB +TB next can:all
both>BDN -WB +0 next can:all
A>BCDN -0 +0 rest can:D
A>BCDN -0 +0 rest can:all
Creston>BCDN -WQ +0 next can:all
Creston>BCDN -WQ +TB next can:all
both>BCDN -0 +0 next can:all'''.split('\n')
T3='''A>BD -WB +0 next can:all
both>BD -WB +0 next can:all
both>BD -WB +S2 next can:all
A>BCD -0 +0 next can:all
both>BCD -0 +0 next can:all
both>BCD -0 +S2 next can:all
A>BDN -WB +0 next can:all
Creston>BDN -WB +0 next can:all
both>BDN -WB +0 next can:all
both>BDN -WB +S2 next can:all
A>BCDN -0 +0 next can:all
both>BCDN -0 +0 next can:all
both>BCDN -0 +S2 next can:all'''.split('\n')
if __name__=='__main__':
    a=[B['P3 2T '+x] for x in T2]+[d for d in refs() if d['phase']==3]; b=[B['P3 3T '+x] for x in T3]
    save('runs/f3.json',jobs(a,1000,32)); save('runs/f3t.json',jobs(b,1000,16)); save('runs/f3_45.json',jobs(a,1000,16,dict(loadS=45))); save('runs/f3t_45.json',jobs(b,1000,8,dict(loadS=45)))
