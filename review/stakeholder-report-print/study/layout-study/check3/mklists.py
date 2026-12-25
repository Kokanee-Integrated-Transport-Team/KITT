import sys,os,json; C=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,C+'/../laps'); sys.path.insert(0,C+'/..')
import mk
F=[1,101,102,103,104]
def wr(n,cells,lays): json.dump(dict(layouts=lays,rounds=dict(a=dict(cells=cells)),chunk=12 if 'p2' not in n else 40,warm=mk.rl['warm']),open(C+'/'+n,'w')); print(n,mk.MK.count(cells))
wr('rl_p2c.json',mk.cl(['base','no WB','base plus S2'],['A'],['b'],(2,),[],range(101,117)),mk.rl['layouts'])
Y={'no WB plus S2':dict(id='no WB plus S2',gone=['WB'],add=['S2'])}
wr('rl_s2full.json',mk.cl(['no WB plus S2'],['A'],['bd'],(3,),F,[],lays=Y),list(Y.values()))
Z={'no WB plus S2+CO':dict(id='no WB plus S2+CO',gone=['WB'],add=['S2','CO'])}
wr('rl_cres.json',mk.cl(['no WB plus S2+CO'],['Creston','both'],['bcd','bcdn'],(3,),[1],[],lays=Z),list(Z.values()))
