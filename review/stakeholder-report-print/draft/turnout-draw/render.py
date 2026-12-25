# 3D pictures for the turnout pages: the models of signal-parts, seen large and without numbers, on a white ground.
# Writes pics/<scene>.jpg and pics/points.json (where each part lies in the picture, for the labels that draw.py adds).
import base64,io,json,os,re,subprocess,sys,tempfile
D=os.path.dirname(os.path.abspath(__file__)); S=os.path.normpath(os.path.join(D,'..','..','..','signal-parts')); Y=40
SC={ # scene: source page, setup, array, width, height, scale, azimuth, elevation, centre, ground, points
'now':('servo_top_page','','make(false)',400,340,1.95,-238,34,[-62,28,4],-13,{'servo':[-94,Y+12,11.6],'wire':[-70.2,32,12.2],'lead':[-128,Y+26,2],'bar':[-71.4,-15,2.2]}),
'new':('servo_top_page','','make(true)',640,400,2.12,-238,34,[-4,32,4],-13,{'servo':[-94,Y+12,11.6],'sw1':[-54,-24,10],'sw2':[-54,24.5,10],'b1':[-128,0,9],'b2':[128,-2,9],'b3':[119.5,36,9],'frog':[71,8.4,4],'slot':[6,58,2]}),
'closed':('hut','','C',820,470,2.0,-238,26,[122,24,36],-13,{'l0':[0,46,98],'l1':[236,46,98],'w0':[236,46,98],'w1':[236,94,98],'h0':[236,46,0],'h1':[236,46,98],'lamp':[170,38.6,60],'trench':[60,38.6,2.4],'track':[20,0,3]}),
'open':('hut','','A',800,430,2.75,-256,22,[118,24,37],-20,{'ctl':[62,24,66],'timer':[136,10,72],'ka':[126,8,30],'mon':[159,10,72],'servo':[92,8,30],'sup':[173,10,22],'lamp':[150,8,46],'dcc':[214,10,46],'can':[184,10,72],'fuse':[211,12,14],'frog':[36,8,30],'plug':[118,8,-8]}),
'front':('block','','F',760,400,5.6,-90,10,[0,-10,30],0,dict([(k,[x,8.5,44.5]) for k,x in zip('P12345',[25.5,13.5,4.5,-4.5,-16.5,-25.5])]+[('sign',[18.6,4.7,31]),('case',[8,8.6,8])])),
'rear':('block','','A',620,520,6.4,74,14,[2,0,19],-26,{'l5':[-24,-2.7,39.4],'plus':[0,-2.7,45],'l1':[8,-2.7,39.2],'P':[26,-2.1,41.6],'mast':[0,-1.6,19],'res':[3,-5,8.6],'rib':[15,-4,-17.4],'pair':[-13,5,-17.4]})}
def one(n):
    src,setup,arr,w,h,sc,az,el,ctr,gz,pts=SC[n]; t=io.open(os.path.join(S,src+'.html'),encoding='utf-8').read()
    i=t.rindex('\ntry{'); t=t[:i]; assert ',k=4,' in t and 'vec3 b=vec3(.931,.931,.946)' in t
    t=t.replace('vec3 b=vec3(.931,.931,.946)','vec3 b=vec3(1.06)').replace('g.clearColor(.893,.893,.912,1)','g.clearColor(1,1,1,1)')
    if n=='front': a="put(F,'bl_sign_view',[0,-3.5,32],hex('#f3f3ef'),HB0,1)"; assert a in t; t=t.replace(a,"put(F,'bl_sign_view',[0,-3.5,32],hex('#e4e4e0'),HB0)")
    t+=f"""
try{{{setup};const cv=document.createElement('canvas');cv.id='zz';document.body.append(cv);GZ={gz};const f=view('zz',{w},{h},{sc},{az},{el},{json.dumps(ctr)},{arr},null);
const P={json.dumps(pts)},o={{}};for(const k in P)o[k]=f(P[k]).map(v=>+v.toFixed(1));const u=document.getElementById('zz').toDataURL('image/jpeg',.9);document.body.innerHTML='<pre id=out>'+JSON.stringify({{w:{w},h:{h},p:o}})+'@@'+u+'@@</pre>'}}catch(e){{document.body.innerHTML='ERR '+e.stack}}
</script></body></html>"""
    p=os.path.join(tempfile.gettempdir(),f'kitt-tr-{n}.html'); io.open(p,'w',encoding='utf-8').write(t)
    d=subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe','--headless=new','--hide-scrollbars','--window-size=1100,850','--user-data-dir='+os.path.join(tempfile.gettempdir(),'kitt-tr'),'--virtual-time-budget=60000','--dump-dom','file:///'+p.replace('\\','/')],timeout=90,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL).stdout.decode('utf-8','replace'); os.remove(p)
    m=re.search(r'<pre id="out">(.*?)@@data:image/jpeg;base64,(.*?)@@',d,re.S)
    if not m: print(n,'FAILED',d[-600:]); return
    b=base64.b64decode(m[2]); open(f'{D}/pics/{n}.jpg','wb').write(b); f=D+'/pics/points.json'; J=json.load(open(f)) if os.path.exists(f) else {}; J[n]=json.loads(m[1]); json.dump(J,open(f,'w'),indent=0); print(n,len(b)//1024,'KB',J[n]['p'])
for n in sys.argv[1:] or SC: one(n)
