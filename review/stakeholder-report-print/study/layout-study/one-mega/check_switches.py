"""Every single wire or switch fault at one turnout: what do the three switch wires report?
Wiring as in the hut check, H-071 to H-083, and the test oval system, section 6.4:
SW-N: common = 5 V, pressed -> wire A ("main"), at rest -> wire B ("siding").
SW-R: common = wire X ("proven"), pressed -> wire B, at rest -> wire A.  A, B and X are pulled to 0 V by resistors.
A report counts as proven only if X is live and exactly ONE of A and B is live. Prints and writes check_switches.json."""
import json,itertools
def solve(n,r,shorts=(),opens=()):
    e=[]
    def j(a,b,name):
        if name not in opens: e.append((a,b))
    j('5V','Nc','feed'); j('Nc','An' if n else 'Bn','SW-N contact'); j('Xr','Br' if r else 'Ar','SW-R contact')
    j('An','A','A at SW-N'); j('Ar','A','A at SW-R'); j('Bn','B','B at SW-N'); j('Br','B','B at SW-R'); j('Xr','X','X at SW-R')
    j('A','Ap','lead A'); j('B','Bp','lead B'); j('X','Xp','lead X')
    e+=list(shorts); live={'5V'}
    while True:
        m={b for a,b in e if a in live}|{a for a,b in e if b in live}
        if m<=live: break
        live|=m
    return tuple(int(w in live) for w in('Ap','Bp','Xp'))
def says(v): a,b,x=v; return 'main, proven' if (a,b,x)==(1,0,1) else 'siding, proven' if (a,b,x)==(0,1,1) else 'fault: both ends' if a and b else 'not proven'
def loose(v): a,b,x=v; return ('siding, proven' if b else 'main, proven') if x else 'not proven'     # a careless program that never looks at A and B together
POS={'main':(1,0),'halfway':(0,0),'siding':(0,1)}; W=['5V','A','B','X']; OP=['feed','SW-N contact','SW-R contact','A at SW-N','A at SW-R','B at SW-N','B at SW-R','X at SW-R','lead A','lead B','lead X']
bad=[]; bad_loose=[]; n=0
def test(name,pos,v):
    global n; n+=1; true=pos+', proven' if pos!='halfway' else None
    for f,L in((says,bad),(loose,bad_loose)):
        if 'proven' in f(v) and f(v)!='not proven' and f(v)!=true: L.append({'fault':name,'points':pos,'A_B_X':v,'reads':f(v)})
for p,(a,b) in POS.items():
    test('none',p,solve(a,b))
    for s in itertools.combinations(W,2): test('short '+'-'.join(s),p,solve(a,b,[s]))
    for o in OP: test('open: '+o,p,solve(a,b,(),(o,)))
    for nm,x in(('SW-N stuck pressed',(1,b)),('SW-N stuck released',(0,b)),('SW-R stuck pressed',(a,1)),('SW-R stuck released',(a,0))): test(nm,p,solve(*x))
dbl=[]
for p,(a,b) in POS.items():
    for s in itertools.combinations(W,2):
        for o in OP:
            v=solve(a,b,[s],(o,)); t=says(v)
            if t in('main, proven','siding, proven') and t!=p+', proven': dbl.append({'fault':'short '+'-'.join(s)+' and open: '+o,'points':p,'A_B_X':v,'reads':t})
R={'cases':n,'false_proven_single_fault':bad,'false_proven_if_program_ignores_both_ends_live':bad_loose,'false_proven_one_short_and_one_open':dbl}
if __name__=='__main__':
    json.dump(R,open('check_switches.json','w',encoding='utf-8'),indent=1)
    for p,(a,b) in POS.items(): print(p,solve(a,b),says(solve(a,b)),'| with B-X short:',solve(a,b,[('B','X')]),says(solve(a,b,[('B','X')])))
    print(n,'cases'); print('SINGLE',*bad,sep='\n '); print('LOOSE PROGRAM',*bad_loose,sep='\n '); print('DOUBLE',*dbl,sep='\n ')
