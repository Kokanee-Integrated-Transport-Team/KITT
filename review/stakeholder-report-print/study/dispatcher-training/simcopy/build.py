"""build.py: takes the train logic out of the frozen page (page.html) and writes sim/core.js. Nothing is retyped: the page is patched by variants.py (the layout study's tool),
its two scripts are cut out as they are, and only the drawing functions are switched off. Settings that the page does not have are added as switches (OPT) by switches.py; with OPT empty the code runs exactly as on the page.
python build.py [--show track]   (track: the "New track" proposal of the page built in, written to sim/core_track.js)"""
import io,re,sys,os,hashlib,json
sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')+'/'; sys.path.insert(0,D); import variants
src=io.open(D+'page.html',encoding='utf-8',newline='').read(); assert hashlib.md5(src.encode()).hexdigest()=='96d3e6137c21b067d41ace18cc7769d6','page.html is not the frozen page'
def logic(show=''):
    h=variants.patched(src,show); S=re.findall(r'<script>(.*?)</script>',h,re.S); S=[s for s in S if 'KittDispatch' in s]; assert len(S)==2,len(S)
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
    for show,out in (('','core.js'),('track','core_track.js')):
        h,c=logic(show); c=off(c); c=switches.add(c,show)
        head='// made by build.py from page.html, do not edit\nexport default function(window,document,location,matchMedia,addEventListener,localStorage,requestAnimationFrame,innerWidth,CTLOG){\n'
        io.open(D+'sim/'+out,'w',encoding='utf-8',newline='\n').write(head+c+'\nreturn window.kittTest}\n'); print(out,len(c))
        if not show: io.open(D+'sim/patched.html','w',encoding='utf-8',newline='').write(h)
