"""build.py: takes the train logic out of the frozen page (page.html) and writes sim/core.js. Nothing is retyped: the page is patched by variants.py (the layout study's tool),
its two scripts are cut out as they are, and only the drawing functions are switched off. Settings that the page does not have are added as switches (OPT) by switches.py; with OPT empty the code runs exactly as on the page.
python build.py [folder=sim]   writes core.js (the plan), core_track.js ("New track" proposal built in), core_next.js (map-next: leg TB from Phase 2, long trains go around the wellness room while a beer needs it, planner in Phase 2 too).
extra/ = copies of the other helpers' patches: patch_opposing.py (map-p1-opposing, Phase 1 with the trains against each other; switched on by the run) and next_*.py (map-next)."""
import io,re,sys,os,hashlib,json
sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')+'/'; sys.path.insert(0,D); import variants
sys.path.insert(0,D+'extra'); import patch_opposing
src=io.open(D+'page.html',encoding='utf-8',newline='').read(); assert hashlib.md5(src.encode()).hexdigest()=='96d3e6137c21b067d41ace18cc7769d6','page.html is not the frozen page'
def nextrules(h):
    """the patches of map-next, run as they are (they work on a variable h with a function sub)"""
    g={'h':h,'re':re,'io':io,'json':json,'NL':'\r\n'}
    def sub(a,b,n=1):
        c=g['h'].count(a); assert c==n,('map-next patch: found %d, wanted %d'%(c,n),a[:140]); g['h']=g['h'].replace(a,b)
    g['sub']=sub
    for f in ('rule','phase2','clear','swap'): exec(io.open(D+'extra/next_%s.py'%f,encoding='utf-8').read(),g)
    return g['h']
def opposing(h):
    for a,b in patch_opposing.R: assert h.count(a)==1,('opposing patch',h.count(a),a[:90]); h=h.replace(a,b)
    return h
def logic(show='',opp=True):
    h=variants.patched(src,'' if show=='next' else show)
    if show=='next': h=nextrules(h)
    if opp: h=opposing(h)
    S=re.findall(r'<script>(.*?)</script>',h,re.S); S=[s for s in S if 'KittDispatch' in s]; assert len(S)==2,len(S)
    return h,'\n'.join(S).replace('\r\n','\n')
def off(c):
    """drawing off: same names, empty bodies. mark() keeps the one thing the logic needs, dirty=1"""
    def sub(a,b):
        nonlocal c
        assert c.count(a)==1,(c.count(a),a); c=c.replace(a,b)
    sub('function draw(){','function draw(){return;'); sub('function clocks(){','function clocks(){return;'); sub('function hi(){','function hi(){return;')
    sub('function mark(){dirty=1;','function mark(){dirty=1;return;'); sub('function fitClk(){','function fitClk(){return;')
    sub('function show(){',"function show(){dirty=1;trains.forEach(t=>$('p-'+t.id).setAttribute('aria-pressed',t.on&&sel&&t===cur));return;")
    sub('function top(g0,v,t){','function top(g0,v,t){return;'); sub('function side(id,col){',"function side(id,col){return'';")
    return c
if __name__=='__main__':
    import switches
    O=(sys.argv[1] if len(sys.argv)>1 else 'sim')+'/'; os.makedirs(D+O,exist_ok=True)
    import beer_cars,ideas
    for show,out in (('','core.js'),):
        h,c=logic(show); c=off(c); c=switches.add(c,show); c=beer_cars.add(c); c=ideas.add(c)
        head='// made by build.py from page.html, do not edit\nexport default function(window,document,location,matchMedia,addEventListener,localStorage,requestAnimationFrame,innerWidth,CTLOG){\n'
        io.open(D+O+out,'w',encoding='utf-8',newline='\n').write(head+c+'\nreturn window.kittTest}\n'); print(out,len(c))
        if not show: io.open(D+O+'patched.html','w',encoding='utf-8',newline='').write(h)
